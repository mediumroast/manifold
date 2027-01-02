#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Mediumroast, Inc.
"""Find lines in the guard logs of every checkout of this repository. Read-only, standard library only.

    python3 .manifold/guard_log.py [text ...]

It reads `.manifold/guard-log.jsonl` in each checkout listed by `git worktree list --porcelain` (the main checkout
and every linked worktree, from whichever one you run it in) and prints the lines that contain every given text,
each prefixed with the checkout's path. With no text it prints every line.

Exit codes: 0 done (also when nothing matched), 2 git could not list the checkouts or a log could not be read.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys

LOG_FILE = ".manifold/guard-log.jsonl"


def checkouts():
    out = subprocess.run(["git", "worktree", "list", "--porcelain"], capture_output=True, text=True, check=True).stdout
    return [line[len("worktree "):] for line in out.splitlines() if line.startswith("worktree ")]


def contains(line, text):
    """The log is JSON, so a quote or a non-ASCII character stands escaped in the line: look for both spellings."""
    return text in line or json.dumps(text)[1:-1] in line


def main(argv=None):
    texts = sys.argv[1:] if argv is None else argv
    if texts in (["-h"], ["--help"]):
        print(__doc__)
        return 0
    try:
        roots = checkouts()
    except (OSError, subprocess.CalledProcessError) as exc:
        sys.stderr.write("guard_log: git could not list the checkouts: %s\n" % (getattr(exc, "stderr", None) or exc))
        return 2
    code = 0
    for root in roots:
        path = os.path.join(root, LOG_FILE)
        if not os.path.exists(path):
            continue
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                for line in fh:
                    line = line.rstrip("\n")
                    if all(contains(line, t) for t in texts):
                        print("%s: %s" % (root, line))
        except OSError as exc:
            sys.stderr.write("guard_log: could not read %s: %s\n" % (path, exc))
            code = 2
    return code


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Mediumroast, Inc.
"""Print the names of the variables an env file sets, never a value. Read-only, standard library only.

    python3 .manifold/env_names.py <file> [<file> ...]

It prints the name of every `NAME=` and `export NAME=` line, where NAME is letters, digits and `_`. A line with a space
before `=`, with `+=`, or with `.` or `-` in the name is read but not printed. On every such line the continuation lines
of a quoted or backslash-continued value, and of a `-----BEGIN` block, are skipped, so a line inside a multi-line key is
never read as a name. With more than one file, each name is prefixed with its file.

It stops, and does not guess, at a line outside a value that is not an assignment, a comment or a bare `export NAME`,
and at a value whose end it cannot tell: a heredoc, `\\'` inside single quotes, a quote that opens mid-value and does not
close on its line, or a substitution or bracket that does not close on its line. One case cannot be told apart: a
value wrapped onto a second line with no quote or backslash, whose second line reads as `NAME=`.

Exit codes: 0 printed, 2 no file given, or a file could not be read or holds an unclosed quote or block or a line this
helper cannot follow. In that case nothing of that file is printed and the run stops.
"""
from __future__ import annotations

import re
import sys

# name, what stands between the name and `=`, value
LINE_RE = re.compile(r"^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_.\-]*)(\s*\+?)=(.*)$")
NAME_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*\Z")
BARE_EXPORT_RE = re.compile(r"^\s*export(?:\s+[A-Za-z_][A-Za-z0-9_]*)+\s*$")


class Unclosed(Exception):
    """A value that opens a quote or a block and never closes it. Holds the line number only."""


class Unreadable(Exception):
    """A line this helper cannot follow. Holds the line number only."""


def scan_value(text, quote, number):
    """Read one line of a value that starts with `quote` open (or None).

    Returns (quote still open, True when the line ends in a continuing backslash, index in `text` where the open quote
    began or None when it was carried in, unquoted bracket depth change). Raises Unreadable at line `number`.
    """
    k, opened, depth = 0, None, 0
    while k < len(text):
        c = text[k]
        if quote == "'":
            if c == "\\" and text[k + 1:k + 2] == "'":  # shells end the value here, dotenv readers do not
                raise Unreadable(number)
            quote = None if c == "'" else quote
        elif c == "\\":
            if k + 1 >= len(text):
                return quote, True, opened, depth
            k += 1
        elif quote:
            quote = None if c == quote else quote
        elif c in "'\"`":
            quote, opened = c, k
        elif c == "#" and k > 0 and text[k - 1] in " \t":
            break
        elif text.startswith("<<", k):
            raise Unreadable(number)
        elif c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        k += 1
    return quote, False, opened if quote else None, depth


def skip_value(lines, start, value):
    """The index of the last line of the value that starts as `value` on line `start`. Raises Unclosed, Unreadable."""
    stripped, k = value.lstrip(), start
    if "-----BEGIN" in value and not stripped.startswith(("'", '"')):  # an unquoted key block
        while "-----END" not in lines[k]:
            k += 1
            if k >= len(lines):
                raise Unclosed(start + 1)
        return k
    quote, more, opened, depth = scan_value(value, None, start + 1)
    if quote and opened != len(value) - len(stripped):
        raise Unreadable(start + 1)
    substitution = "$(" in value or "${" in value or "`" in value
    if substitution and (quote or more or depth > 0):
        raise Unreadable(start + 1)
    if depth > 0 and stripped.startswith(("(", "[", "{")):
        raise Unreadable(start + 1)
    while quote or more:
        k += 1
        if k >= len(lines):
            if quote:
                raise Unclosed(start + 1)
            return k
        quote, more, opened, _ = scan_value(lines[k], quote, k + 1)
        if quote and opened is not None:
            raise Unreadable(k + 1)
    return k


def names(lines):
    """The variable names set by `lines`. Raises Unclosed or Unreadable."""
    found, k = [], 0
    while k < len(lines):
        line = lines[k]
        match = LINE_RE.match(line)
        if match:
            name, gap, value = match.groups()
            if value and not value.strip("="):  # `abc==` is more likely the padded end of a wrapped value
                raise Unreadable(k + 1)
            k = skip_value(lines, k, value)
            if not gap and NAME_RE.match(name):
                found.append(name)
        elif line.strip() and not line.lstrip().startswith("#") and not BARE_EXPORT_RE.match(line):
            raise Unreadable(k + 1)
        k += 1
    return found


def main(argv=None):
    files = sys.argv[1:] if argv is None else argv
    if not files or files in (["-h"], ["--help"]):
        print(__doc__)
        return 0 if files else 2
    for path in files:
        try:
            with open(path, encoding="utf-8-sig") as fh:
                found = names(fh.read().split("\n"))
        except OSError as exc:
            sys.stderr.write("env_names: could not read %s: %s\n" % (path, exc.strerror))
            return 2
        except UnicodeDecodeError:  # its text would quote bytes of the file
            sys.stderr.write("env_names: %s is not UTF-8 text\n" % path)
            return 2
        except Unclosed as exc:
            sys.stderr.write("env_names: %s: the value starting at line %d is never closed\n" % (path, exc.args[0]))
            return 2
        except Unreadable as exc:
            sys.stderr.write("env_names: %s: line %d is not a form this helper can follow\n" % (path, exc.args[0]))
            return 2
        for name in found:
            print("%s: %s" % (path, name) if len(files) > 1 else name)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Mediumroast, Inc.
"""Print what is still open in one plan, or the state of every intent and plan. Read-only, standard library only.

    python3 .manifold/phase_status.py <key> [--root <repository>] [--pr-body <file>]
    python3 .manifold/phase_status.py --list [--root <repository>]

A key names one plan in docs/plans/ under the root (default: the current
directory), with its optional test plan and review:

    <N>                PHASE_<N>_PLAN.md, PHASE_<N>_TEST_PLAN.md, REVIEW_PLAN_<N>.md
    INT-<n>            INT-<n>_PLAN.md, INT-<n>_TEST_PLAN.md, INT-<n>_REVIEW.md
    INT-<n>_<suffix>   INT-<n>_PLAN_<suffix>.md, INT-<n>_TEST_PLAN_<suffix>.md, INT-<n>_REVIEW_<suffix>.md
    PLAN_<slug>        PLAN_<slug>.md, TEST_PLAN_<slug>.md, REVIEW_<slug>.md

--list shows every intent/INT-*.md and every plan file on the current branch with
its state, then the problems found in those states and links. It opens files for
reading only and writes nothing. The output is sorted and is the same on every
run over the same files.

Exit codes: 0 printed, 2 bad argument or missing plan.
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

APPROVAL_RE = re.compile(r"^\*\*(Amendment approved by|Approved by):\*\*(.*)$")
TODO_RE = re.compile(r"^\s*\*\*Todo:\*\*\s*\[( |~)\](.*)$")
TASK_RE = re.compile(r"^###\s+(Task\s+\S+.*|A\d+.*|M\d+.*)$")
CHECK_RE = re.compile(r"^\s*-\s+\[( |~)\]\s*(.*)$")
FINDING_RE = re.compile(r"^\*\*(F\d+)\b")
STATE_RE = re.compile(r"^-\s+\*\*State:\*\*\s*(.*)$")
REVISION_RE = re.compile(r"^\|\s*(\d+)\s*\|")
COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
SLUG_RE = re.compile(r"<Insert [^<>]*>")
# The fields where a human writes a name and a date. A slug anywhere else (a worked example in prose) is not reported.
HUMAN_LABELS = frozenset({"Approved by", "Amendment approved by", "Confirmed by", "Human confirmation",
                          "Intent accepted by", "accepted_by"})
# A line's start: optional quote, table and list markers, then the label (asterisks around it allowed), then a colon, a table border or a space.
MARKER_RE = re.compile(r"^[\s>|]*(?:(?:[-*]|[0-9]+\.)\s+)?[\s>|]*")
LABEL_RE = re.compile(r"^\**\s*(%s)\**\s*(?::|\||\s|$)" % "|".join(re.escape(x) for x in sorted(HUMAN_LABELS, key=len, reverse=True)))

# Names, states and fields: docs/process/ARTIFACT_LIFECYCLE.md is their one home.
NAME = r"[a-z0-9]+(?:-[a-z0-9]+)*"
KEY_RE = re.compile(r"(?:(?P<phase>[0-9]+)|INT-(?P<intent>[0-9]+)(?:_(?P<suffix>%s))?|PLAN_(?P<slug>%s))" % (NAME, NAME))
PLAN_FILE_RE = re.compile(r"(?:PHASE_(?P<phase>[0-9]+)_PLAN|INT-(?P<intent>[0-9]+)_PLAN(?:_(?P<suffix>%s))?|PLAN_(?P<slug>%s))\.md"
                          % (NAME, NAME))
INTENT_FILE_RE = re.compile(r"INT-([0-9]+)(?![0-9]).*\.md")
STATES = ("draft", "accepted", "in progress", "implemented", "abandoned", "superseded")
STOPPED = ("abandoned", "superseded")
NOT_RECORDED = "not recorded"
FIELDS = {"state": "Status", "status_by": "Status by", "delivered_by": "Delivered by", "replaces": "Replaces",
          "replaced_by": "Replaced by", "built": "Built", "left_to_clean_up": "Left to clean up"}
PLAN_FIELD_RE = re.compile(r"^\*\*(%s):\*\*(.*)$" % "|".join(FIELDS.values()))
FRONT_FIELD_RE = re.compile(r"^([a-z_]+):(.*)$")
SOURCE_INTENT_RE = re.compile(r"^\*\*Source intents?:\*\*(.*)$")
DROPPED_RE = re.compile(r"^\s*\*\*Todo:\*\*\s*\[-\]")
MD_LINK_RE = re.compile(r"\]\(([^)\s]+)\)")


def blank_comments(text: str) -> str:
    """Replace HTML comments by blank lines, so line numbers stay true and template hints are not read as content."""
    return COMMENT_RE.sub(lambda m: "\n" * m.group(0).count("\n"), text)


def read_lines(path: Path):
    return blank_comments(path.read_text(encoding="utf-8")).split("\n")


def is_blank_approval(value: str) -> bool:
    value = value.strip()
    return not value or (value.startswith("<") and value.endswith(">")) or bool(SLUG_RE.search(value))


def human_label(line: str):
    """The human-field label a line starts with, or None.

    A leading list marker (-, *, a number and a dot), quote marker (>) or table marker (|) and the asterisks
    around the label are skipped. The label may be followed by a colon, a table border or a space.
    """
    m = LABEL_RE.match(line[MARKER_RE.match(line).end():])
    return m.group(1) if m else None


def slugs(lines, every=False):
    """(line, field) for each unreplaced slug, in line order.

    By default only a line that starts with a human-field label counts (see human_label); a line with any
    other start (for example a task's Change line that quotes a slug as an example) is not reported. A slug
    inside a code span on a human-field line is reported (GitHub may hide a bare tag; the span is allowed).
    With every=True (the pull request description, a generated page) a slug on any line is reported, under
    its label if the line has one, else under "(description)".
    """
    rows = []
    for number, line in enumerate(lines, 1):
        found = SLUG_RE.findall(line)
        if not found:
            continue
        field = human_label(line)
        if field is None:
            if not every:
                continue
            field = "(description)"
        rows += [(number, field) for _ in found]
    return rows


def approvals(lines, rel):
    """One (line, label, filled) row per approval line. A filled line is never reported blank."""
    rows = []
    for number, line in enumerate(lines, 1):
        m = APPROVAL_RE.match(line)
        if m:
            rows.append((number, m.group(1), not is_blank_approval(m.group(2))))
    return rows


def tasks(lines):
    """(line number, title of the task above, line) for every line, so a Todo line can be matched to its task."""
    title = "(before the first task)"
    for number, line in enumerate(lines, 1):
        m = TASK_RE.match(line)
        if m:
            title = m.group(1).strip()
            continue
        yield number, title, line


def open_tasks(lines):
    """(line, marker, title) for each task whose Todo is [ ] or [~]."""
    rows = []
    for number, title, line in tasks(lines):
        m = TODO_RE.match(line)
        if m and m.group(1) in (" ", "~"):
            rows.append((number, "[ ]" if m.group(1) == " " else "[~]", title))
    return rows


def dropped_tasks(lines):
    """(line, title) for each task whose Todo is [-]."""
    return [(number, title) for number, title, line in tasks(lines) if DROPPED_RE.match(line)]


def header(lines):
    """The lines before the first '## ' heading."""
    for index, line in enumerate(lines):
        if line.startswith("## "):
            return lines[:index]
    return lines


def field_value(value: str) -> str:
    """The value of a state field; empty for nothing, a template placeholder or an unreplaced slug."""
    value = value.strip()
    if len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1].strip()
    placeholder = value.startswith("<") and value.endswith(">") and "://" not in value
    return "" if placeholder or SLUG_RE.search(value) else value


def read_state(lines, is_intent: bool):
    """The fields of an intent (frontmatter) or a plan (header lines) as a dict; a field not found is ''.

    'state' is 'not recorded' when there is none. A plan that says draft and has a filled Approved by is accepted.
    """
    found = dict.fromkeys(FIELDS, "")
    if is_intent:
        if lines and lines[0].lstrip("\ufeff").strip() == "---":
            for line in lines[1:]:
                if line.strip() == "---":
                    break
                m = FRONT_FIELD_RE.match(line)
                if not m:
                    continue
                key, value = "state" if m.group(1) == "status" else m.group(1), m.group(2)
                if key == "state":  # only here is ' #' read as a YAML comment: elsewhere it may be a pull request number
                    value = re.sub(r"\s+#.*$", "", value)
                if key in found:
                    found[key] = field_value(value)
    else:
        labels = {label: key for key, label in FIELDS.items()}
        for line in header(lines):
            m = PLAN_FIELD_RE.match(line)
            if m:
                found[labels[m.group(1)]] = field_value(m.group(2))
    found["state"] = " ".join(found["state"].lower().split()) or NOT_RECORDED
    if not is_intent and found["state"] == "draft":
        if any(label == "Approved by" and filled for _, label, filled in approvals(header(lines), "")):
            found["state"] = "accepted"
    return found


def files_for(key):
    """(plan, test plan, review) paths for a key (see the module docstring), or None if it is not a key."""
    m = KEY_RE.fullmatch(str(key))
    if not m:
        return None
    if m.group("phase"):
        number = int(m.group("phase"))
        names = ("PHASE_%d_PLAN" % number, "PHASE_%d_TEST_PLAN" % number, "REVIEW_PLAN_%d" % number)
    elif m.group("intent"):
        intent, suffix = "INT-" + m.group("intent"), "_" + m.group("suffix") if m.group("suffix") else ""
        names = (intent + "_PLAN" + suffix, intent + "_TEST_PLAN" + suffix, intent + "_REVIEW" + suffix)
    else:
        slug = m.group("slug")
        names = ("PLAN_" + slug, "TEST_PLAN_" + slug, "REVIEW_" + slug)
    return tuple("docs/plans/%s.md" % name for name in names)


def checklist_open(lines):
    """Unticked lines of the Completion checklist."""
    rows, inside = [], False
    for number, line in enumerate(lines, 1):
        if line.startswith("## "):
            inside = line.strip() == "## Completion checklist"
            continue
        if inside:
            m = CHECK_RE.match(line)
            if m and m.group(1) == " ":
                rows.append((number, m.group(2).strip()))
    return rows


def review_state(lines):
    """(latest revision, sorted open finding ids, sorted finding ids with no State line)."""
    revision, current, states = 0, None, {}
    in_log = False
    for line in lines:
        if line.startswith("## "):
            in_log = line.strip() == "## Revision log"
            current = None
            continue
        if in_log:
            m = REVISION_RE.match(line)
            if m:
                revision = max(revision, int(m.group(1)))
        m = FINDING_RE.match(line)
        if m:
            current = m.group(1)
            states.setdefault(current, None)
            continue
        m = STATE_RE.match(line)
        if m and current is not None and states.get(current) is None:
            states[current] = m.group(1).strip().lower()
    key = lambda fid: int(fid[1:])
    open_ids = sorted((f for f, s in states.items() if s is not None and s.startswith("open")), key=key)
    unknown = sorted((f for f, s in states.items() if s is None), key=key)
    return revision, open_ids, unknown


def report(key, root: Path, pr_body: Path | None = None):
    """Return (lines of output, error message or None). pr_body is a saved copy of the pull request description."""
    paths = files_for(key)
    if paths is None:
        return [], "phase_status: not a phase number, INT-<n> or PLAN_<slug>: %s" % key
    plan_rel, test_rel, review_rel = paths
    plan_path = root / plan_rel
    if not plan_path.is_file():
        return [], "phase_status: %s not found under %s" % (plan_rel, root)
    plan = read_lines(plan_path)
    state = read_state(plan, False)["state"]
    title = "Phase %d" % int(str(key)) if str(key).isdigit() else str(key)
    out = ["%s status" % title, "Status: %s" % state, ""]
    reasons = []

    test_path, review_path = root / test_rel, root / review_rel
    test = read_lines(test_path) if test_path.is_file() else None
    review = read_lines(review_path) if review_path.is_file() else None
    out.append("Files: %s; %s; %s" % (
        plan_rel,
        test_rel if test is not None else "%s (not present)" % test_rel,
        review_rel if review is not None else "%s (not present)" % review_rel))
    out.append("")

    out.append("Approvals")
    rows = [(plan_rel, r) for r in approvals(plan, plan_rel)]
    if test is not None:
        rows += [(test_rel, r) for r in approvals(test, test_rel)]
    for rel, (line, label, filled) in sorted(rows, key=lambda x: (x[0], x[1][0])):
        out.append("  %s:%d %s: %s" % (rel, line, label, "filled" if filled else "BLANK"))
        if not filled:
            reasons.append("%s is blank (%s:%d)" % (label, rel, line))
    if not rows:
        out.append("  no approval line found")
    out.append("")

    sources = [(plan_rel, plan)] + ([(test_rel, test)] if test is not None else [])
    found = [(rel, line, field) for rel, lines in sources for line, field in slugs(lines)]
    if pr_body is not None:
        if not pr_body.is_file():
            return [], "phase_status: --pr-body file not found: %s" % pr_body
        found += [(str(pr_body), line, field) for line, field in slugs(read_lines(pr_body), every=True)]
    out.append("Unreplaced slugs: %d" % len(found))
    out += ["  %s:%d %s" % row for row in sorted(found)]
    if pr_body is None:
        out.append("  The pull request description was not read (give a saved copy with --pr-body <file>).")
    out.append("")
    if found:
        reasons.append("%d unreplaced slug(s)" % len(found))

    unticked, blocked = [], []
    for rel, lines in sources:
        for line, marker, title in open_tasks(lines):
            (unticked if marker == "[ ]" else blocked).append((rel, line, title))
    out.append("Unticked tasks ([ ]): %d" % len(unticked))
    out += ["  %s:%d %s" % row for row in sorted(unticked)]
    out.append("Blocked tasks ([~]): %d" % len(blocked))
    out += ["  %s:%d %s" % row for row in sorted(blocked)]
    dropped = [(rel, line, title) for rel, lines in sources for line, title in dropped_tasks(lines)]
    out.append("Dropped tasks ([-]): %d" % len(dropped))
    out += ["  %s:%d %s" % row for row in sorted(dropped)]
    out.append("")
    if unticked:
        reasons.append("%d unticked task(s)" % len(unticked))
    if blocked:
        reasons.append("%d blocked task(s)" % len(blocked))

    checks = []
    for rel, lines in sources:
        checks += [(rel, line, text) for line, text in checklist_open(lines)]
    out.append("Unticked Completion checklist lines: %d" % len(checks))
    out += ["  %s:%d %s" % row for row in sorted(checks)]
    out.append("")
    if checks:
        reasons.append("%d unticked Completion checklist line(s)" % len(checks))

    if review is None:
        out.append("Review: %s not present" % review_rel)
    else:
        revision, open_ids, unknown = review_state(review)
        out.append("Review: latest revision %d, open findings: %d%s" % (
            revision, len(open_ids), " (%s)" % ", ".join(open_ids) if open_ids else ""))
        if unknown:
            out.append("  findings with no State line: %s" % ", ".join(unknown))
        out.append("  A decision to defer or reject a finding is recorded in the pull request, not in this file.")
    out.append("")

    if state in STOPPED:
        out.append("Level: not applicable (plan %s); do not start its tasks" % state)
    elif reasons:
        out.append("Level: below mergeable (%s)" % "; ".join(reasons))
    else:
        out.append("Level: the files support mergeable")
    out.append("  CI of the exact commit and the human tick: cannot tell from files (they live in the pull request)")
    out.append("  releasable and done: cannot tell from files (the merge, the version and the closure are not in them)")
    return out, None


def link_targets(value: str, source: str, root: Path):
    """The repository paths named by a Replaces or Replaced by value of the file at `source` (repository-relative).

    A value holds one path or several separated by commas, as plain text, in backticks or as Markdown links.
    A plain path is read from the repository root, or else from the folder of the file that names it.
    """
    found = MD_LINK_RE.findall(value)
    items = found or [x.strip(" `\"'") for x in value.strip("[]").split(",")]
    targets = []
    for item in items:
        item = item.split("#", 1)[0]
        if not item:
            continue
        beside = os.path.normpath(os.path.join(os.path.dirname(source), item))
        direct = os.path.normpath(item)
        if found or (not (root / direct).is_file() and (root / beside).is_file()):
            direct = beside
        targets.append(Path(direct).as_posix())
    return targets


def inside(rel: str) -> bool:
    return not os.path.isabs(rel) and rel.split("/", 1)[0] != ".."


def intent_files(root: Path):
    """(number, repository path) for each intent, in number order."""
    rows = []
    for path in (root / "intent").glob("INT-*.md"):
        m = INTENT_FILE_RE.fullmatch(path.name)
        if m and path.is_file():
            rows.append((int(m.group(1)), "intent/" + path.name))
    return sorted(rows)


def plan_files(root: Path):
    """(sort key, key, repository path, intent number in the name or None) for each plan file of any form."""
    rows = []
    for path in (root / "docs" / "plans").glob("*.md"):
        m = PLAN_FILE_RE.fullmatch(path.name)
        if not m or not path.is_file():
            continue
        intent = None
        if m.group("phase"):
            key, order = m.group("phase"), (0, int(m.group("phase")), "")
        elif m.group("intent"):
            intent, suffix = int(m.group("intent")), m.group("suffix") or ""
            key, order = "INT-%s%s" % (m.group("intent"), "_" + suffix if suffix else ""), (1, intent, suffix)
        else:
            key, order = "PLAN_" + m.group("slug"), (2, 0, m.group("slug"))
        rows.append((order, key, "docs/plans/" + path.name, intent))
    return sorted(rows)


def list_report(root: Path):
    """The lines of --list: every intent, every plan, then what is wrong with their states and links."""
    docs, problems, plans_of = {}, [], {}
    intents, plans = [], []

    for number, rel in intent_files(root):
        docs[rel] = read_state(read_lines(root / rel), True)
        intents.append((number, "INT-%d" % number, rel, docs[rel]["state"]))

    for _, key, rel, named in plan_files(root):
        lines = read_lines(root / rel)
        docs[rel] = read_state(lines, False)
        state = docs[rel]["state"]
        covered = {named} if named is not None else set()
        for line in header(lines):  # an older plan names its intents only in its Source intent line
            m = SOURCE_INTENT_RE.match(line)
            if m:
                covered |= {int(n) for n in re.findall(r"\bINT-([0-9]+)", m.group(1))}
        still_open = len(open_tasks(lines))
        for number in covered:
            plans_of.setdefault(number, []).append((rel, state, still_open))
        shown = state
        if state == "implemented" and still_open:
            shown = "implemented, NOT COMPLETE (%d open)" % still_open
            problems.append((rel, "implemented, but %d task(s) are still [ ] or [~]" % still_open))
        plans.append((key, rel, shown))

    for rel, fields in docs.items():
        state = fields["state"]
        known = STATES + (NOT_RECORDED,) + (("closed",) if rel.startswith("intent/") else ())
        if state not in known:
            problems.append((rel, "unknown state: %s" % state))
        if state == "implemented" and not fields["delivered_by"]:
            problems.append((rel, "implemented, but nothing says what delivered it"))
        if state == "superseded" and not fields["replaced_by"]:
            problems.append((rel, "superseded, but nothing says what replaced it"))
        if state == "abandoned":
            missing = [FIELDS[k] for k in ("status_by", "built", "left_to_clean_up") if not fields[k]]
            if missing:
                problems.append((rel, "abandoned, but missing: %s" % ", ".join(missing)))
        for here, there in (("replaces", "replaced_by"), ("replaced_by", "replaces")):
            for target in link_targets(fields[here], rel, root):
                path = root / target
                if not inside(target) or not path.is_file():
                    problems.append((rel, "%s names a missing file: %s" % (FIELDS[here], target)))
                    continue
                other = docs.get(target) or read_state(read_lines(path), target.startswith("intent/"))
                if rel not in link_targets(other[there], target, root):
                    problems.append((rel, "%s names %s, which has no %s link back" % (FIELDS[here], target, FIELDS[there])))

    for number, _, rel, state in intents:
        if state == "implemented":
            for plan_rel, plan_state, count in plans_of.get(number, []):
                if plan_state in ("draft", "accepted", "in progress"):
                    problems.append((rel, "implemented, but its plan %s is %s" % (plan_rel, plan_state)))
                elif plan_state == "implemented" and count:
                    problems.append((rel, "implemented, but its plan %s has %d task(s) still [ ] or [~]"
                                     % (plan_rel, count)))
                elif plan_state == NOT_RECORDED and count:  # an older plan: no state line, work visibly left
                    problems.append((rel, "implemented, but its plan %s has no state line and %d task(s) still [ ] or [~]"
                                     % (plan_rel, count)))

    def row(key, state, rel):
        parts = ["  %s %s %s" % (key, state, rel)]
        for field, label in (("delivered_by", "delivered by"), ("replaced_by", "replaced by")):
            if docs[rel][field]:
                parts.append("%s %s" % (label, docs[rel][field]))
        return " ".join(parts)

    out = ["Intents"]
    out += [row(key, state, rel) for _, key, rel, state in intents] or ["  none"]
    out += ["", "Plans"]
    out += [row(key, state, rel) for key, rel, state in plans] or ["  none"]
    out.append("")
    if not problems:
        return out + ["Problems: none"]
    return out + ["Problems"] + ["  %s: %s" % problem for problem in sorted(problems)]


def main(argv=None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    root = Path.cwd()
    if "--root" in args:
        i = args.index("--root")
        if i + 1 >= len(args):
            print("phase_status: --root needs a folder", file=sys.stderr)
            return 2
        root = Path(args[i + 1])
        del args[i:i + 2]
    pr_body = None
    if "--pr-body" in args:
        i = args.index("--pr-body")
        if i + 1 >= len(args):
            print("phase_status: --pr-body needs a file", file=sys.stderr)
            return 2
        pr_body = Path(args[i + 1])
        del args[i:i + 2]
    if args == ["--list"] and pr_body is None:
        print("\n".join(list_report(root)))
        return 0
    if len(args) != 1 or files_for(args[0]) is None:
        print("usage: phase_status.py <phase number | INT-<n> | PLAN_<slug>> [--root <repository>] [--pr-body <file>]\n"
              "       phase_status.py --list [--root <repository>]", file=sys.stderr)
        return 2
    lines, error = report(args[0], root, pr_body)
    if error:
        print(error, file=sys.stderr)
        return 2
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())

# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Mediumroast, Inc.
"""Tests for scripts/phase_status.py: the read-only phase status."""
import ast
import importlib.util
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "phase_status.py"
_spec = importlib.util.spec_from_file_location("phase_status_under_test", SCRIPT)
ps = importlib.util.module_from_spec(_spec)
sys.modules["phase_status_under_test"] = ps
_spec.loader.exec_module(ps)

PLAN = """# PHASE_7_PLAN.md

**Approved by:** Pat Example on 2026-01-02

## Tasks

<!-- **Todo:** [ ] a hint inside a comment is not a task -->

### Task 1 - done
**Todo:** [x]

### Task 2 - not done
**Todo:** [ ]

### Task 3 - stuck
**Todo:** [~] blocked: needs an answer

## Completion checklist

- [x] All tasks marked
- [ ] Summary note added

## Review amendment (round 1)

**Amendment approved by:**
"""

TEST_PLAN = """# PHASE_7_TEST_PLAN.md

**Approved by:** <!-- left blank until a human approves -->

### A1 - a case
**Todo:** [ ]
"""

REVIEW = """# REVIEW_PLAN_7.md

## Revision log

| Revision | Timestamp | Commit reviewed | What this revision did |
|---|---|---|---|
| 1 | 2026-01-01 | `aaa` | First review |
| 2 | 2026-01-02 | `bbb` | Re-review |

## Findings

**F1 (Important) - one**
- **State:** repaired (rev 2)

**F2 (Nit) - two**
- **State:** open

**F10 (Nit) - ten**
- **State:** open

**F3 (Nit) - no state line yet**
"""


def make_repo(tmp_path, plan=PLAN, test_plan=TEST_PLAN, review=REVIEW):
    plans = tmp_path / "docs" / "plans"
    plans.mkdir(parents=True)
    if plan is not None:
        (plans / "PHASE_7_PLAN.md").write_text(plan, encoding="utf-8")
    if test_plan is not None:
        (plans / "PHASE_7_TEST_PLAN.md").write_text(test_plan, encoding="utf-8")
    if review is not None:
        (plans / "REVIEW_PLAN_7.md").write_text(review, encoding="utf-8")
    return tmp_path


def status(tmp_path, capsys, number="7"):
    code = ps.main([number, "--root", str(tmp_path)])
    captured = capsys.readouterr()
    return code, captured.out, captured.err


def snapshot(root):
    return {str(p.relative_to(root)): (p.read_bytes(), p.stat().st_mtime_ns) for p in sorted(root.rglob("*")) if p.is_file()}


def test_lists_open_blocked_checklist_review_and_approvals(tmp_path, capsys):
    make_repo(tmp_path)
    code, out, err = status(tmp_path, capsys)
    assert code == 0 and err == ""
    assert "Unticked tasks ([ ]): 2" in out  # Task 2 and the test plan case A1; the commented hint is not a task
    assert "Task 2 - not done" in out and "A1 - a case" in out
    assert "Blocked tasks ([~]): 1" in out and "Task 3 - stuck" in out
    assert "Task 1 - done" not in out
    assert "Unticked Completion checklist lines: 1" in out and "Summary note added" in out
    assert "latest revision 2, open findings: 2 (F2, F10)" in out
    assert "findings with no State line: F3" in out
    assert "Approved by: filled" in out
    assert "PHASE_7_PLAN.md:25 Amendment approved by: BLANK" in out
    assert "PHASE_7_TEST_PLAN.md:3 Approved by: BLANK" in out
    assert "Level: below mergeable" in out
    assert "cannot tell from files" in out


def test_line_numbers_point_at_the_marker_lines(tmp_path, capsys):
    make_repo(tmp_path)
    _, out, _ = status(tmp_path, capsys)
    lines = PLAN.split("\n")
    for needle, marker in (("Task 2 - not done", "**Todo:** [ ]"), ("Task 3 - stuck", "**Todo:** [~]")):
        number = next(i for i, line in enumerate(lines, 1) if line.startswith(marker))
        assert "docs/plans/PHASE_7_PLAN.md:%d %s" % (number, needle) in out


def test_same_output_twice_and_nothing_changed(tmp_path, capsys):
    make_repo(tmp_path)
    before = snapshot(tmp_path)
    first = status(tmp_path, capsys)
    second = status(tmp_path, capsys)
    assert first == second
    assert snapshot(tmp_path) == before  # contents and mtimes; no file added or removed


def test_script_runs_as_a_program_and_writes_nothing(tmp_path):
    make_repo(tmp_path)
    before = snapshot(tmp_path)
    runs = [subprocess.run([sys.executable, str(SCRIPT), "7", "--root", str(tmp_path)], capture_output=True, text=True)
            for _ in range(2)]
    assert [r.returncode for r in runs] == [0, 0]
    assert runs[0].stdout == runs[1].stdout and "Phase 7 status" in runs[0].stdout
    assert snapshot(tmp_path) == before


def test_default_root_is_the_current_directory(tmp_path):
    make_repo(tmp_path)
    p = subprocess.run([sys.executable, str(SCRIPT), "7"], capture_output=True, text=True, cwd=tmp_path)
    assert p.returncode == 0 and "Unticked tasks ([ ]): 2" in p.stdout


@pytest.mark.parametrize("value", ["Pat Example on 2026-01-02", "Pat", "yes <!-- a note -->"])
def test_a_filled_approval_is_never_reported_blank(tmp_path, capsys, value):
    make_repo(tmp_path, plan="**Approved by:** %s\n\n**Amendment approved by:** %s\n" % (value, value),
              test_plan=None, review=None)
    code, out, _ = status(tmp_path, capsys)
    assert code == 0 and "BLANK" not in out
    assert out.count(": filled") == 2


@pytest.mark.parametrize("value", ["", "   ", "<!-- left blank -->", "<name and date>"])
def test_a_blank_approval_is_reported_blank(tmp_path, capsys, value):
    make_repo(tmp_path, plan="**Approved by:** %s\n" % value, test_plan=None, review=None)
    code, out, _ = status(tmp_path, capsys)
    assert code == 0 and "Approved by: BLANK" in out and "Level: below mergeable" in out


def test_a_clean_phase_reaches_only_the_level_the_files_support(tmp_path, capsys):
    clean = "**Approved by:** Pat on 2026-01-02\n\n### Task 1 - x\n**Todo:** [x]\n\n## Completion checklist\n\n- [x] done\n"
    make_repo(tmp_path, plan=clean, test_plan=None, review=None)
    code, out, _ = status(tmp_path, capsys)
    assert code == 0 and "Level: the files support mergeable" in out
    assert "CI of the exact commit and the human tick: cannot tell from files" in out
    assert "releasable and done: cannot tell from files" in out
    assert "REVIEW_PLAN_7.md not present" in out


SLUG = "<Insert Name of approver on Date of approval, ex. M. Kusanagi on Jan-01-2027>"
EXAMPLE_PROSE = "**Change:** the slug `%s` is an example here, not a human field.\n" % SLUG


def test_a_plan_with_a_slug_reports_it_and_is_below_mergeable(tmp_path, capsys):
    """Phase 4 CP1 (INT-27 S6): an unreplaced slug on a human-field line is listed by field name."""
    plan = ("**Approved by:** Pat on 2026-01-02\n\n" + EXAMPLE_PROSE +
            "Intent accepted by: %s\n\n## Completion checklist\n\n- [x] done\n" % SLUG)
    make_repo(tmp_path, plan=plan, test_plan=None, review=None)
    code, out, _ = status(tmp_path, capsys)
    assert code == 0
    assert "Unreplaced slugs: 1" in out and "docs/plans/PHASE_7_PLAN.md:4 Intent accepted by" in out
    assert "Level: below mergeable (1 unreplaced slug(s))" in out
    assert "The pull request description was not read" in out  # no --pr-body given


def test_a_slug_in_the_approved_by_line_is_blank_and_listed(tmp_path, capsys):
    make_repo(tmp_path, plan="**Approved by:** %s\n" % SLUG, test_plan=None, review=None)
    _, out, _ = status(tmp_path, capsys)
    assert "Approved by: BLANK" in out and "PHASE_7_PLAN.md:1 Approved by" in out
    make_repo_dir = tmp_path / "again"
    make_repo_dir.mkdir()
    make_repo(make_repo_dir, plan="**Approved by:** `%s`\n" % SLUG, test_plan=None, review=None)
    _, out, _ = status(make_repo_dir, capsys)
    assert "Approved by: BLANK" in out  # a slug inside a code span is still a slug


def test_a_plan_with_the_slug_replaced_lists_none(tmp_path, capsys):
    plan = "**Approved by:** Pat on 2026-01-02\n\n" + EXAMPLE_PROSE + "Intent accepted by: Pat on Jan-02-2026\n"
    make_repo(tmp_path, plan=plan, test_plan=None, review=None)
    code, out, _ = status(tmp_path, capsys)
    assert code == 0 and "Unreplaced slugs: 0" in out and "Level: the files support mergeable" in out


def test_pr_body_lists_each_slug_by_field_name(tmp_path, capsys):
    make_repo(tmp_path, plan="**Approved by:** Pat on 2026-01-02\n", test_plan=None, review=None)
    body = tmp_path / "pr.md"
    body.write_text("# x\n**Confirmed by:** %s\n\n**Human confirmation:** %s\n<!-- **Confirmed by:** %s -->\n" % (SLUG, SLUG, SLUG),
                    encoding="utf-8")
    code = ps.main(["7", "--root", str(tmp_path), "--pr-body", str(body)])
    out = capsys.readouterr().out
    assert code == 0 and "Unreplaced slugs: 2" in out
    assert "pr.md:2 Confirmed by" in out and "pr.md:4 Human confirmation" in out  # the commented one is hidden, not read
    assert "was not read" not in out and "Level: below mergeable" in out
    body.write_text("**Confirmed by:** Pat on Jan-02-2026\n**Human confirmation:** Pat on Jan-02-2026\n", encoding="utf-8")
    ps.main(["7", "--root", str(tmp_path), "--pr-body", str(body)])
    assert "Unreplaced slugs: 0" in capsys.readouterr().out


def test_pr_body_output_is_identical_on_two_runs_and_a_missing_file_exits_2(tmp_path, capsys):
    make_repo(tmp_path, plan="**Approved by:** Pat on 2026-01-02\n", test_plan=None, review=None)
    body = tmp_path / "pr.md"
    body.write_text("**Confirmed by:** %s\n" % SLUG, encoding="utf-8")
    before = snapshot(tmp_path)
    args = ["7", "--root", str(tmp_path), "--pr-body", str(body)]
    ps.main(args)
    first = capsys.readouterr()
    ps.main(args)
    assert first == capsys.readouterr()
    assert snapshot(tmp_path) == before
    assert ps.main(["7", "--root", str(tmp_path), "--pr-body", str(tmp_path / "none.md")]) == 2
    assert "--pr-body file not found" in capsys.readouterr().err


@pytest.mark.parametrize("line, label", [
    ("**Confirmed by:** %s" % SLUG, "Confirmed by"),  # the forms that already worked
    ("Confirmed by: %s" % SLUG, "Confirmed by"),
    ("Approved by: `%s`" % SLUG, "Approved by"),
    ('accepted_by: "%s"' % SLUG, "accepted_by"),
    ("- **Confirmed by:** %s" % SLUG, "Confirmed by"),  # the four forms the review found missed
    ("> **Confirmed by:** %s" % SLUG, "Confirmed by"),
    ("| **Confirmed by** | %s |" % SLUG, "Confirmed by"),
    ("**Confirmed by** %s" % SLUG, "Confirmed by"),
    ("1. **Human confirmation:** %s" % SLUG, "Human confirmation"),
])
def test_slugs_are_found_behind_list_quote_and_table_markers(line, label):
    """Phase 4 CP7 (review F5): a slug on a human-field line is reported whatever marker or delimiter the line has."""
    assert ps.slugs(["x", line]) == [(2, label)]


def test_pr_body_reports_every_slug(tmp_path, capsys):
    """Phase 4 CP7 (review F5): the description is a generated page, so a slug on a line with no human label is reported too."""
    make_repo(tmp_path, plan="**Approved by:** Pat on 2026-01-02\n", test_plan=None, review=None)
    body = tmp_path / "pr.md"
    body.write_text("# x\nPlease write your name here: %s\n- **Confirmed by:** %s\n" % (SLUG, SLUG), encoding="utf-8")
    code = ps.main(["7", "--root", str(tmp_path), "--pr-body", str(body)])
    out = capsys.readouterr().out
    assert code == 0 and "Unreplaced slugs: 2" in out
    assert "pr.md:2 (description)" in out and "pr.md:3 Confirmed by" in out


def test_prose_slug_in_a_plan_is_still_not_reported(tmp_path, capsys):
    """Phase 4 CP7 (review F5): the plan is prose with examples; only a human-field line counts there."""
    plan = ("**Approved by:** Pat on 2026-01-02\n\n### Task 1 - x\n\n"
            "**Change:** replace the line `Approved by: %s` with a name, as in `%s`.\n"
            "- an example: **Change** %s\n**Todo:** [x]\n" % (SLUG, SLUG, SLUG))
    make_repo(tmp_path, plan=plan, test_plan=None, review=None)
    code, out, _ = status(tmp_path, capsys)
    assert code == 0 and "Unreplaced slugs: 0" in out


@pytest.mark.parametrize("name", ["phase-status.md", "phase-status.prompt.md"])
def test_command_files_describe_pr_body_and_the_intent_limit(name):
    """Phase 4 CP7 (review F7): description, argument-hint and body name --pr-body; intent files are said not to be read."""
    text = (ROOT / "commands" / name).read_text(encoding="utf-8")
    front, body = text.split("\n---\n", 1)
    lines = {ln.split(":", 1)[0]: ln for ln in front.splitlines() if ":" in ln}
    assert "--pr-body" in lines["description"] and "--pr-body" in lines["argument-hint"]
    assert "--pr-body" in body
    assert "does not read intent files" in body
    if name.endswith(".prompt.md"):  # the Copilot file cannot be assumed to pass the option through ${input:phase}
        assert "unverified" in body or "code.visualstudio.com" in body


def test_missing_plan_exits_2_with_a_plain_message(tmp_path, capsys):
    make_repo(tmp_path, plan=None)
    code, out, err = status(tmp_path, capsys)
    assert code == 2 and out == ""
    assert err.strip() == "phase_status: docs/plans/PHASE_7_PLAN.md not found under %s" % tmp_path
    assert "Traceback" not in err


@pytest.mark.parametrize("argv", [[], ["x"], ["1", "2"], ["-3"], ["7", "--root"], ["7", "--pr-body"]])
def test_bad_arguments_exit_2_without_a_traceback(capsys, argv):
    assert ps.main(argv) == 2
    captured = capsys.readouterr()
    assert captured.out == "" and "Traceback" not in captured.err and captured.err.strip()


# ---- INT-30: keys for every name form, plan states, dropped tasks and --list


def write(root, rel, text):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def plan_text(state=None, approved="Pat on 2026-01-02", extra="", body="### Task 1 - x\n**Todo:** [x]\n"):
    status_line = "**Status:** %s\n" % state if state is not None else ""
    return "# plan\n\n**Approved by:** %s\n%s%s\n## Tasks\n\n%s" % (approved, status_line, extra, body)


def intent_text(state, extra=""):
    return "---\nid: x\nstatus: %s\n%s---\n\n# Intent\n" % (state, extra)


def listed(root, capsys):
    code = ps.main(["--list", "--root", str(root)])
    captured = capsys.readouterr()
    assert code == 0 and captured.err == ""
    return captured.out


def problems(out):
    if out.rstrip().endswith("Problems: none"):
        return []
    return [line.strip() for line in out.split("\nProblems\n", 1)[1].split("\n") if line.strip()]


@pytest.mark.parametrize("key, names", [
    ("7", ("PHASE_7_PLAN", "PHASE_7_TEST_PLAN", "REVIEW_PLAN_7")),
    ("INT-30", ("INT-30_PLAN", "INT-30_TEST_PLAN", "INT-30_REVIEW")),
    ("INT-30_naming", ("INT-30_PLAN_naming", "INT-30_TEST_PLAN_naming", "INT-30_REVIEW_naming")),
    ("PLAN_login-timeout", ("PLAN_login-timeout", "TEST_PLAN_login-timeout", "REVIEW_login-timeout")),
])
def test_each_name_form_resolves_to_its_three_files(tmp_path, capsys, key, names):
    for name in names:
        write(tmp_path, "docs/plans/%s.md" % name, plan_text() if "REVIEW" not in name else REVIEW)
    code, out, err = status(tmp_path, capsys, key)
    assert code == 0 and err == ""
    assert out.startswith("%s status\n" % ("Phase 7" if key == "7" else key))
    assert "Files: %s\n" % "; ".join("docs/plans/%s.md" % name for name in names) in out


@pytest.mark.parametrize("key", ["INT-30_Naming", "INT-30_", "INT-x", "PLAN_", "PLAN_a_b", "PLAN_../x", "PHASE_7"])
def test_a_key_that_is_not_a_name_form_exits_2(tmp_path, capsys, key):
    code, out, err = status(tmp_path, capsys, key)
    assert code == 2 and out == "" and "usage:" in err


def test_a_second_plan_for_an_intent_is_separate_from_the_first(tmp_path, capsys):
    write(tmp_path, "docs/plans/INT-30_PLAN.md", plan_text("in progress"))
    write(tmp_path, "docs/plans/INT-30_PLAN_naming.md", plan_text("draft", approved="", body="### Task 9 - y\n**Todo:** [ ]\n"))
    _, first, _ = status(tmp_path, capsys, "INT-30")
    _, second, _ = status(tmp_path, capsys, "INT-30_naming")
    assert "Status: in progress" in first and "Task 9 - y" not in first
    assert "Status: draft" in second and "Task 9 - y" in second
    out = listed(tmp_path, capsys)
    assert "  INT-30 in progress docs/plans/INT-30_PLAN.md" in out
    assert "  INT-30_naming draft docs/plans/INT-30_PLAN_naming.md" in out


@pytest.mark.parametrize("state, approved, shown", [
    (None, "Pat on 2026-01-02", "not recorded"),
    ("", "Pat on 2026-01-02", "not recorded"),
    ("draft", "Pat on 2026-01-02", "accepted"),  # derived: no extra act is asked
    ("draft", "", "draft"),
    ("draft", SLUG, "draft"),
    ("In Progress <!-- a note -->", "Pat on 2026-01-02", "in progress"),
])
def test_the_plan_state_is_reported_and_derived(tmp_path, capsys, state, approved, shown):
    write(tmp_path, "docs/plans/PHASE_7_PLAN.md", plan_text(state, approved))
    _, out, _ = status(tmp_path, capsys)
    assert out.split("\n")[1] == "Status: %s" % shown
    assert "  7 %s docs/plans/PHASE_7_PLAN.md" % shown in listed(tmp_path, capsys)


def test_a_status_line_below_the_header_is_not_the_plan_state(tmp_path, capsys):
    write(tmp_path, "docs/plans/PHASE_7_PLAN.md", plan_text(body="**Status:** abandoned\n"))
    _, out, _ = status(tmp_path, capsys)
    assert "Status: not recorded" in out


def test_an_intent_state_comes_from_its_frontmatter(tmp_path, capsys):
    write(tmp_path, "intent/INT-2-b.md", intent_text("closed"))
    write(tmp_path, "intent/INT-10-c.md", intent_text('"draft"  # a YAML comment'))
    write(tmp_path, "intent/INT-1-a.md", "# no frontmatter\n\nstatus: accepted\n")
    write(tmp_path, "intent/INT-11-d.md", intent_text("implemented", 'delivered_by: "pull request #44: x"\n'))
    write(tmp_path, "intent/INT-12-e.md", intent_text("implemented", "delivered_by: pull request #44\n"))
    out = listed(tmp_path, capsys)
    assert out.split("\n\n")[0].split("\n") == [
        "Intents",
        "  INT-1 not recorded intent/INT-1-a.md",
        "  INT-2 closed intent/INT-2-b.md",  # number order, and closed stays readable in an intent
        "  INT-10 draft intent/INT-10-c.md",
        "  INT-11 implemented intent/INT-11-d.md delivered by pull request #44: x",
        "  INT-12 implemented intent/INT-12-e.md delivered by pull request #44",
    ]
    assert problems(out) == []


@pytest.mark.parametrize("state", ["abandoned", "superseded"])
def test_a_stopped_plan_counts_dropped_tasks_and_says_not_to_start(tmp_path, capsys, state):
    body = ("### Task 1 - done\n**Todo:** [x]\n\n### Task 2 - gone\n**Todo:** [-] dropped: not wanted (owner, 2026-01-02)\n\n"
            "### Task 3 - left open by mistake\n**Todo:** [ ]\n")
    write(tmp_path, "docs/plans/PHASE_7_PLAN.md", plan_text(state, body=body))
    _, out, _ = status(tmp_path, capsys)
    assert "Dropped tasks ([-]): 1\n  docs/plans/PHASE_7_PLAN.md:12 Task 2 - gone" in out
    assert "Level: not applicable (plan %s); do not start its tasks" % state in out
    assert "Level: below mergeable" not in out and "Unticked tasks ([ ]): 1" in out


@pytest.mark.parametrize("mark", [" ", "~"])
def test_problem_a_implemented_with_an_open_task_is_shown_not_complete(tmp_path, capsys, mark):
    body = "### Task 1 - x\n**Todo:** [%s]\n\n### Task 2 - dropped\n**Todo:** [-] dropped: no (owner, today)\n" % mark
    write(tmp_path, "docs/plans/INT-3_PLAN.md", plan_text("implemented", extra="**Delivered by:** 1.0\n", body=body))
    out = listed(tmp_path, capsys)
    assert "  INT-3 implemented, NOT COMPLETE (1 open) docs/plans/INT-3_PLAN.md delivered by 1.0" in out
    assert problems(out) == ["docs/plans/INT-3_PLAN.md: implemented, but 1 task(s) are still [ ] or [~]"]


def test_problem_b_implemented_without_delivered_by(tmp_path, capsys):
    write(tmp_path, "intent/INT-3-a.md", intent_text("implemented", 'delivered_by: "%s"\n' % SLUG))
    write(tmp_path, "docs/plans/PLAN_x.md", plan_text("implemented"))
    assert problems(listed(tmp_path, capsys)) == [
        "docs/plans/PLAN_x.md: implemented, but nothing says what delivered it",
        "intent/INT-3-a.md: implemented, but nothing says what delivered it",
    ]


@pytest.mark.parametrize("rel, extra", [
    ("docs/plans/INT-3_PLAN_more.md", ""),  # by its name
    ("docs/plans/PHASE_7_PLAN.md", "**Source intent:** [INT-3 a](../../intent/INT-3-a.md), all of it\n"),  # an older plan
])
@pytest.mark.parametrize("state", ["draft", "accepted", "in progress"])
def test_problem_c_an_implemented_intent_with_an_open_plan(tmp_path, capsys, rel, extra, state):
    write(tmp_path, "intent/INT-3-a.md", intent_text("implemented", "delivered_by: 1.0\n"))
    write(tmp_path, rel, plan_text(state, approved="", extra=extra))
    write(tmp_path, "docs/plans/INT-30_PLAN.md", plan_text("in progress"))  # another intent's plan is not INT-3's
    assert problems(listed(tmp_path, capsys)) == ["intent/INT-3-a.md: implemented, but its plan %s is %s" % (rel, state)]


def test_an_implemented_intent_with_a_plan_that_has_no_state_line_and_open_tasks(tmp_path, capsys):
    write(tmp_path, "intent/INT-3-a.md", intent_text("implemented", "delivered_by: 1.0\n"))
    source = "**Source intent:** INT-3\n"
    write(tmp_path, "docs/plans/PHASE_7_PLAN.md", plan_text(extra=source, body="### Task 1 - x\n**Todo:** [ ]\n"))
    write(tmp_path, "docs/plans/PHASE_8_PLAN.md", plan_text(extra=source))
    assert problems(listed(tmp_path, capsys)) == [
        "intent/INT-3-a.md: implemented, but its plan docs/plans/PHASE_7_PLAN.md has no state line "
        "and 1 task(s) still [ ] or [~]"]


def test_an_implemented_intent_is_flagged_for_an_implemented_plan_with_open_tasks(tmp_path, capsys):
    write(tmp_path, "intent/INT-3-a.md", intent_text("implemented", "delivered_by: 1.0\n"))
    delivered = "**Delivered by:** 1.0\n"
    write(tmp_path, "docs/plans/INT-3_PLAN.md",
          plan_text("implemented", extra=delivered, body="### Task 1 - x\n**Todo:** [ ]\n"))
    write(tmp_path, "docs/plans/INT-3_PLAN_done.md", plan_text(
        "implemented", extra=delivered,
        body="### Task 1 - x\n**Todo:** [x]\n\n### Task 2 - y\n**Todo:** [-] dropped: no (owner, today)\n"))
    assert problems(listed(tmp_path, capsys)) == [
        "docs/plans/INT-3_PLAN.md: implemented, but 1 task(s) are still [ ] or [~]",
        "intent/INT-3-a.md: implemented, but its plan docs/plans/INT-3_PLAN.md has 1 task(s) still [ ] or [~]"]


def test_problem_d_superseded_without_replaced_by(tmp_path, capsys):
    write(tmp_path, "docs/plans/PLAN_x.md", plan_text("superseded"))
    assert problems(listed(tmp_path, capsys)) == ["docs/plans/PLAN_x.md: superseded, but nothing says what replaced it"]


def test_problem_e_a_one_way_link_and_a_missing_file(tmp_path, capsys):
    write(tmp_path, "intent/INT-1-a.md", intent_text("superseded", "replaced_by: intent/INT-2-b.md\n"))
    write(tmp_path, "intent/INT-2-b.md", intent_text("accepted"))
    write(tmp_path, "docs/plans/PLAN_x.md", plan_text("accepted", extra="**Replaces:** `PLAN_gone.md`\n"))
    assert problems(listed(tmp_path, capsys)) == [
        "docs/plans/PLAN_x.md: Replaces names a missing file: PLAN_gone.md",
        "intent/INT-1-a.md: Replaced by names intent/INT-2-b.md, which has no Replaces link back",
    ]


def test_problem_e_the_link_back_is_checked_from_the_new_file_too(tmp_path, capsys):
    write(tmp_path, "docs/plans/PLAN_old.md", plan_text("accepted"))
    write(tmp_path, "docs/plans/PLAN_new.md", plan_text("accepted", extra="**Replaces:** docs/plans/PLAN_old.md\n"))
    assert problems(listed(tmp_path, capsys)) == [
        "docs/plans/PLAN_new.md: Replaces names docs/plans/PLAN_old.md, which has no Replaced by link back"]


def test_a_link_out_of_the_repository_is_reported_missing(tmp_path, capsys):
    write(tmp_path, "outside.md", plan_text())
    root = tmp_path / "repo"
    write(root, "docs/plans/PLAN_x.md", plan_text("accepted", extra="**Replaces:** ../outside.md\n"))
    assert problems(listed(root, capsys)) == ["docs/plans/PLAN_x.md: Replaces names a missing file: ../outside.md"]


def test_problem_f_abandoned_without_its_record(tmp_path, capsys):
    write(tmp_path, "docs/plans/PLAN_x.md", plan_text("abandoned", extra="**Built:** nothing\n"))
    write(tmp_path, "intent/INT-1-a.md", intent_text(
        "abandoned", 'status_by: "owner, today: not wanted"\nbuilt: nothing\nleft_to_clean_up: none\n'))
    assert problems(listed(tmp_path, capsys)) == ["docs/plans/PLAN_x.md: abandoned, but missing: Status by, Left to clean up"]


def test_problem_g_an_unknown_state_and_closed_on_a_plan(tmp_path, capsys):
    write(tmp_path, "intent/INT-1-a.md", intent_text("done"))
    write(tmp_path, "docs/plans/PLAN_x.md", plan_text("closed"))
    assert problems(listed(tmp_path, capsys)) == [
        "docs/plans/PLAN_x.md: unknown state: closed", "intent/INT-1-a.md: unknown state: done"]


@pytest.mark.parametrize("new_value, old_value", [
    ("intent/INT-2-b.md", "intent/INT-1-a.md"),
    ("[INT-2](INT-2-b.md)", "`INT-1-a.md`"),
])
def test_a_consistent_superseded_pair_reports_no_problem(tmp_path, capsys, new_value, old_value):
    write(tmp_path, "intent/INT-1-a.md", intent_text("superseded", 'status_by: "owner"\nreplaced_by: "%s"\n' % new_value))
    write(tmp_path, "intent/INT-2-b.md", intent_text("accepted", 'replaces: "%s"\n' % old_value))
    out = listed(tmp_path, capsys)
    assert problems(out) == []
    assert "  INT-1 superseded intent/INT-1-a.md replaced by %s" % new_value in out


def test_list_names_every_plan_form_and_leaves_out_test_plans_and_reviews(tmp_path, capsys):
    for name in ("PHASE_10_PLAN", "PHASE_2_PLAN", "INT-4_PLAN", "PLAN_a", "PHASE_2_TEST_PLAN", "REVIEW_PLAN_2",
                 "INT-4_TEST_PLAN", "INT-4_REVIEW", "TEST_PLAN_a", "REVIEW_a", "README"):
        write(tmp_path, "docs/plans/%s.md" % name, plan_text())
    plans = listed(tmp_path, capsys).split("\nPlans\n", 1)[1].split("\n\n")[0]
    assert [line.split()[0] for line in plans.split("\n")] == ["2", "10", "INT-4", "PLAN_a"]


def test_list_on_an_empty_repository(tmp_path, capsys):
    assert listed(tmp_path, capsys) == "Intents\n  none\n\nPlans\n  none\n\nProblems: none\n"


def test_list_takes_no_key_and_no_pr_body(tmp_path, capsys):
    for argv in (["--list", "7"], ["--list", "--pr-body", "x"]):
        assert ps.main(argv + ["--root", str(tmp_path)]) == 2
        captured = capsys.readouterr()
        assert captured.out == "" and "usage:" in captured.err


def test_list_runs_as_a_program_is_stable_and_writes_nothing(tmp_path):
    make_repo(tmp_path)
    write(tmp_path, "intent/INT-1-a.md", intent_text("superseded", "replaced_by: docs/plans/PHASE_7_PLAN.md\n"))
    before = snapshot(tmp_path)
    runs = [subprocess.run([sys.executable, str(SCRIPT), "--list", "--root", str(tmp_path)], capture_output=True, text=True)
            for _ in range(2)]
    assert [r.returncode for r in runs] == [0, 0]
    assert runs[0].stdout == runs[1].stdout and "Intents" in runs[0].stdout
    assert snapshot(tmp_path) == before


@pytest.mark.skipif(shutil.which("git") is None, reason="git is not installed")
def test_two_branches_with_their_own_plan_and_review_merge_without_conflict(tmp_path, capsys):
    # a hook that runs the tests sets GIT_DIR and friends, which would point git at the real repository
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}

    def git(*args):
        done = subprocess.run(["git", *args], cwd=tmp_path, env=env, capture_output=True, text=True)
        assert done.returncode == 0, "git %s: %s%s" % (" ".join(args), done.stdout, done.stderr)

    def commit(message):
        git("add", "docs")
        git("commit", "-q", "-m", message)

    git("init", "-q")
    git("config", "user.name", "Pat Example")
    git("config", "user.email", "pat@example.invalid")
    git("config", "commit.gpgsign", "false")
    write(tmp_path, "docs/plans/README.md", "# Plans\n")
    commit("start")
    git("branch", "-M", "base")
    for number in (1, 2):
        git("checkout", "-q", "-b", "work-%d" % number, "base")
        write(tmp_path, "docs/plans/INT-%d_PLAN.md" % number, plan_text("in progress"))
        write(tmp_path, "docs/plans/INT-%d_REVIEW.md" % number, "# review %d\n" % number)
        commit("work %d" % number)
    git("checkout", "-q", "base")
    for number in (1, 2):
        git("merge", "-q", "--no-ff", "--no-edit", "work-%d" % number)

    plans = listed(tmp_path, capsys).split("\nPlans\n", 1)[1].split("\n\n")[0]
    assert [line.split()[0] for line in plans.split("\n")] == ["INT-1", "INT-2"]


def _calls(tree):
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            yield node


def test_no_call_in_the_script_writes_or_changes_a_file():
    tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
    banned_attrs = {"write_text", "write_bytes", "write", "writelines", "mkdir", "makedirs", "unlink", "remove", "rmdir",
                    "rename", "replace", "touch", "chmod", "symlink_to", "hardlink_to", "truncate", "copy", "copyfile",
                    "move", "rmtree", "open"}
    for call in _calls(tree):
        name = call.func.attr if isinstance(call.func, ast.Attribute) else getattr(call.func, "id", "")
        assert name != "open", "the script must read with Path.read_text, not open()"
        assert name not in banned_attrs, "call to %s() could write or change a file" % name
        if name == "print":  # printing to a file object is a write too
            assert all(k.arg != "file" or ast.unparse(k.value) == "sys.stderr" for k in call.keywords)


def test_the_script_imports_only_the_standard_library():
    sys.path.insert(0, str(ROOT / "tools"))
    try:
        spec = importlib.util.spec_from_file_location("build_for_phase_status", ROOT / "tools" / "build.py")
        build = importlib.util.module_from_spec(spec)
        sys.modules["build_for_phase_status"] = build
        spec.loader.exec_module(build)
    finally:
        sys.path.remove(str(ROOT / "tools"))
    assert build.lint_hook(SCRIPT, "scripts/phase_status.py") == []

# INT-29_REVIEW.md

**Phase:** `docs/plans/INT-29_PLAN.md`, CP1 (whole plan)
**Intent:** INT-29, `intent/INT-29-process-friction.md`
**Commit reviewed:** `a8b6ba9a9ec33a29564e035ad017c750c0863efc`, branch `claude/next-intent` (range `d3eb342..a8b6ba9`)
**Plan version:** Approved by Michael Hay on Dec 30, 2026; no amendment
**Policy used:** `REVIEW.md`. The `Review process` second-approver rule does not apply (solo repository)
**Revision:** 1, 2026-12-30 14:59

## Revision log

| Revision | Timestamp | Commit reviewed | What this revision did |
|---|---|---|---|
| 1 | 2026-12-30 14:59 | `a8b6ba9` | First review (run 1) |

## Counts by severity

| Severity | Open | Repaired |
|---|---|---|
| Important | 2 | 0 |
| Nit | 6 (5 listed, 1 counted) | 0 |

Deferred and rejected findings are a human's decision and are counted in the pull request, not here.

## Findings

No defect was found in the guard route's matching. `PR_BODY_RE` (`bundles/base/hooks/guard.py:213`) admits one file-name shape for the coordinator only, the resolved path of a symlink is judged too, and protected files and definitions are judged first. The run-it-as-a-script gap is the one the approved plan accepted (concern 2). Every human tick, signature and approval, the second approver for teams and the held-out rule remain.

### Bugs

**F1 (Important) — One exceptions comparison per pull request leaves later agent runs uncompared**
- **Location:** `bundles/base/agents/reviewer.agent.md:27,35`; `bundles/base/process/BREACH_PROCEDURE.md:8`; `bundles/base/process/REVIEW_CYCLE.md:27,29`; `bundles/base/agents/coordinator.agent.md` "Watching the guardrails"
- **Evidence:** Intent outcome 4 says the guard log is compared once, "at the end", by the reviewer. The shipped text says "once per pull request" and drops "at the end". A re-review is scoped to "the open findings and the diff since the last reviewed commit", which names no exceptions lines. So after run 1, the lines of the repair `coder`, the amendment `planner` and the coordinator are compared only if the guard log shows a refusal. A breach that nothing refused (the diff and commit-log kind) in those runs is then never compared, and a re-reviewer can read "once" as "already done". Only the coder's line is kept in a file (its completion summary), so without a coordinator the other lines may never reach the reviewer.
- **Why it matters:** S4, "Must never: Hide a breach, skip recording one".
- **Direction:** say that the last revision covers every line not yet compared (or that each revision compares the lines of the runs since the last one), and say where the reviewer gets lines when there is no coordinator.
- **State:** `open`

### Security

**F2 (Important) — The go-ahead for editing the description is read from text anyone editing the description can write**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:91`; `bundles/base/agents/coordinator.agent.md` "The pull request description", step 2; `bundles/base/templates/PULL_REQUEST_TEMPLATE.md:20`
- **Evidence:** a later session relies on the `**Description updates:** allowed by the owner, in chat, <date>` line in the body. `REVIEW.md` "Security" says: "Authorization must not depend on data the caller can edit". The body is editable by the pull request's author, by anyone with write access, and by any agent that runs `gh pr edit` (the guard does not limit it). An author could pre-write the line in their own description. In a team repository it applies too.
- **Note for the decider:** the owner chose this knowingly (plan Open question 2, which states this risk), for body updates only. The change matches the plan. The finding is that it conflicts with the written policy, so the decision should be recorded in the pull request, or the policy or the rule changed.
- **Direction:** reject it with that reason, or have each session ask once, or have the line honored only when the session can tell who wrote it.
- **State:** `open`

### Compliance

**F3 (Nit) — Shipped documents still say the coordinator compares each agent's line**
- **Location:** `bundles/base/README.md:86`; `bundles/base/INSTALL.md:91`
- **Evidence:** both say the coordinator compares the "Rule exceptions" line with the diff. The coder noted the README only; INSTALL.md is also stale. No task names either file.
- **Direction:** say the reviewer compares once per pull request, and the coordinator only on a refusal or without a review.
- **State:** `open`

**F4 (Nit) — The guard's residual-gap text names a control that changed**
- **Location:** `bundles/base/hooks/guard.py:73-74` (installed copy `.manifold/hooks/guard.py`)
- **Evidence:** it says the control for a script writing `guard-allow.json` is "the coordinator's listing" and its review of each `exception-used` line. The coordinator now does this only where the log shows a refusal or there is no review, and `exception-used` is not a refusal. The reviewer does it once per pull request.
- **Direction:** name the reviewer, with the coordinator's narrower case.
- **State:** `open`

**F5 (Nit) — Whole-body replacement can lose a tick made in between**
- **Location:** `bundles/base/agents/coordinator.agent.md` "The pull request description", steps 1 to 4
- **Evidence:** the body is read, retyped into a file, then written back with `gh pr edit --body-file`. A tick or edit the owner makes between the read and the write is overwritten. The CI line uses this route under the standing permission.
- **Direction:** read again just before the edit and compare, then read back and check that every human tick and field is unchanged.
- **State:** `open`

**F6 (Nit) — The wider light path "skips the repairs", while a code Nit still needs a signed amendment to be repaired**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:39-42,112`
- **Evidence:** before this change every light-path change was text, so its Nits were small repairs. Now it can change code, where a Nit is not a small repair (line 39) and "takes the signed amendment" (line 42), which the light path says it skips (line 112).
- **Direction:** say what happens to a Nit in a light-path change that alters code (deferred or rejected, or leaves the light path).
- **State:** `open`

One more Nit is not listed (count: 1).

### Tests

No finding. The only existing tests edited are the eight in plan Open question 1, with the owner's answer recorded before the edit (`bundles/base/tests/test_bundle.py` diff). `test_int29_cycle`, `test_int29_howto` and `test_int29_pr_template` were not run before their change, against the plan's instruction; the deviation is recorded. By reading the diff, each asserts text the old files did not have. This is new behavior, not a bug fix.

### Context files

`AGENTS.md` and `REVIEW.md` are updated to match. No further finding beyond F3.

## Rule exceptions compared

| Line reported | Compared with | Result |
|---|---|---|
| planner: none | diff, commit log | no mismatch seen |
| coder, Tasks 1 to 7: none (notes the Task 7 build and unzip in `.manifold/scratch/dist`) | diff, commit log, guard log | matches; the plan prescribes those commands |
| coder, Task 8 record: none | commit `a8b6ba9`, installed files | matches; the plan and commit say the owner ran `install.py --apply`, and I could not check who ran it |

- Guard log (main checkout `.manifold/guard-log.jsonl`): the two Dec 30 entries (03:59Z coder, 04:11Z reviewer, `no-heredocs`) are from the evening of Dec 29 local time, before the first INT-29 commit; I read them as earlier work. No entry and no `exception-used` line during this change. The worktree has no log.
- `.manifold/guard-allow.json`: absent in both checkouts, so no entries.
- Transcripts: not compared (not given to me). The calling session's own line was not given; it reported editing the intent and plan with the Edit tool.

## Gates run

| Command | Counts | Result |
|---|---|---|
| `python3 bundles/base/tools/build.py --check` | - | lint ok |
| `.venv/bin/python -m pytest bundles/base/tests -q -p no:cacheprovider` | 2297 passed, 1 skipped | passed |
| `cd server && ../.venv/bin/python -m pytest -q -p no:cacheprovider` | 1146 passed, 5 xfailed, 33 warnings | passed |
| `.venv/bin/python -m pytest tests/live -q -p no:cacheprovider` | 24 passed | passed |
| `.venv/bin/python tools/vendor_web.py --check` | - | vendored files match a fresh build |
| `python3 .manifold/scratch/dist/manifold-base-*/install.py --target . --status` | no `MODIFIED` or `MISSING` line | installed copies unchanged since install |
| `cmp bundles/base/hooks/guard.py .manifold/hooks/guard.py` | - | identical |
| `python3 .manifold/phase_status.py --list` | Problems: none | INT-29 in progress |

## CI on the pushed commit

Not checked: the branch is not on `origin` (`git ls-remote --heads origin claude/next-intent` is empty), and `gh run list --commit <full hash>` returns `[]`.

## Tests run and changed

No bug fix. Changed existing tests: the eight of plan Open question 1 (owner, Dec 30, 2026, "those eight only"), including the helper `_ci_confirmation_places` and the constant `PR_TEMPLATE_HEADINGS` they use.

## Could not check

- Real use, per "Reviewing documents and agent instructions" (d): **no evidence yet** for S1 (the coordinator updates a description with no refusal), S4 (one comparison) and S5 (a short review), and none for S2, S3 and S6 in a real pull request. The plan says this (concern 4).
- `gh pr edit --body-file` against a live pull request: not run (an outward action).
- Copilot agent identity for the new allowlist route: unverified, as the guard's header already states.
- Owner approval of the changed agent text (standard (g)): the plan is approved; approval of the text itself is for the pull request.

## A human decides

This review does not approve or block the change. A human approves, informed by the findings above.

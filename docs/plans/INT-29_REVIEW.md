# INT-29_REVIEW.md

**Phase:** `docs/plans/INT-29_PLAN.md`, CP1 and review amendment round 1 (whole plan)
**Intent:** INT-29, `intent/INT-29-process-friction.md`
**Commit reviewed:** `8fc4ab345a368c09cc1e979361e9d608d4cf916e`, branch `claude/next-intent` (since the last review: `a8b6ba9..8fc4ab3`; whole change `d3eb342..8fc4ab3`)
**Plan version:** Approved by Michael Hay on Dec 30, 2026; Amendment approved by Michael Hay on Dec 30, 2026
**Policy used:** `REVIEW.md`. The `Review process` second-approver rule does not apply (solo repository)
**Revision:** 2, 2026-12-30 18:32

## Revision log

| Revision | Timestamp | Commit reviewed | What this revision did |
|---|---|---|---|
| 1 | 2026-12-30 14:59 | `a8b6ba9` | First review (run 1) |
| 2 | 2026-12-30 18:32 | `8fc4ab3` | Re-review (run 2): F1, F3, F5 and F6 repaired; F7 and F8 added; corrected run 1's Nit listing |

## Counts by severity

| Severity | Open | Repaired |
|---|---|---|
| Important | 1 (F2) | 1 (F1) |
| Nit | 4 (F4, F7, F8, and 1 counted) | 3 (F3, F5, F6) |

Deferred and rejected findings are a human's decision and are counted in the pull request, not here. The plan amendment records the owner's decisions: F2 rejected (the reason goes in the pull request), F4 and the one unlisted Nit deferred. F7 and F8 have no decision yet.

**Correction to revision 1:** it said "5 listed, 1 counted" but listed only four Nits (F3 to F6). The fifth was left out by mistake, so the owner has not seen or decided it. It is F7 below. The counted Nit, which the owner deferred, is `bundles/base/HOWTO.md:47` still naming only "the writer's" line among the reviewer's inputs.

## Findings

No defect was found in the guard route's matching. `PR_BODY_RE` (`bundles/base/hooks/guard.py:213`) admits one file-name shape for the coordinator only, the resolved path of a symlink is judged too, and protected files and definitions are judged first. The run-it-as-a-script gap is the one the approved plan accepted (concern 2). Every human tick, signature and approval, the second approver for teams and the held-out rule remain. The guard is unchanged since run 1.

### Bugs

**F1 (Important) — One exceptions comparison per pull request leaves later agent runs uncompared**
- **Location:** `bundles/base/agents/reviewer.agent.md:27,35`; `bundles/base/process/BREACH_PROCEDURE.md:8`; `bundles/base/process/REVIEW_CYCLE.md:27,29`; `bundles/base/agents/coordinator.agent.md` "Watching the guardrails"
- **Evidence:** Intent outcome 4 says the guard log is compared once, "at the end", by the reviewer. The shipped text said "once per pull request" and dropped "at the end", and a re-review's scope named no exceptions lines. So the lines of the repair `coder`, the `planner` and the coordinator could go uncompared.
- **Why it matters:** S4, "Must never: Hide a breach, skip recording one".
- **Direction:** say that each revision compares the lines of the runs since the last one, and say where the reviewer gets lines when there is no coordinator.
- **State:** `repaired` (Task 9). The reviewer, coordinator, cycle, breach procedure, rule, guide and template now say that every revision compares the lines of all runs not yet compared and that the last revision is the check at the end; the source without a coordinator is stated. `test_int29_review_repairs` passes, and the installed copies match. A run after the last revision is still not compared by the reviewer; that follows the intent's "at the end".

### Security

**F2 (Important) — The go-ahead for editing the description is read from text anyone editing the description can write**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:91`; `bundles/base/agents/coordinator.agent.md` "The pull request description", step 2; `bundles/base/templates/PULL_REQUEST_TEMPLATE.md:20`
- **Evidence:** a later session relies on the `**Description updates:** allowed by the owner, in chat, <date>` line in the body. `REVIEW.md` "Security" says: "Authorization must not depend on data the caller can edit". The body is editable by the pull request's author, by anyone with write access, and by any agent that runs `gh pr edit`. An author could pre-write the line in their own description. In a team repository it applies too.
- **Note for the decider:** the owner chose this knowingly (plan Open question 2), for body updates only. The change matches the plan.
- **Direction:** reject it with that reason, or have each session ask once, or have the line honored only when the session can tell who wrote it.
- **State:** `open`. Unchanged. The owner's rejection is recorded in the plan amendment; `REVIEW_CYCLE.md` and the pull request still need it as the pull request's decision (there is no pull request yet).

### Compliance

**F3 (Nit) — Shipped documents still say the coordinator compares each agent's line**
- **Location:** `bundles/base/README.md:86`; `bundles/base/INSTALL.md:91`
- **Evidence:** both said the coordinator compares the "Rule exceptions" line with the diff.
- **Direction:** say the reviewer compares, and the coordinator only on a refusal or without a review.
- **State:** `repaired` (small repair, named in the amendment and the coder's summary). Both lines now say so (`git diff a8b6ba9..8fc4ab3`).

**F4 (Nit) — The guard's residual-gap text names a control that changed**
- **Location:** `bundles/base/hooks/guard.py:73-74` (installed copy `.manifold/hooks/guard.py`)
- **Evidence:** it says the control for a script writing `guard-allow.json` is "the coordinator's listing" and its review of each `exception-used` line. The coordinator now does this only where the log shows a refusal or there is no review; the reviewer does it at each revision.
- **Direction:** name the reviewer, with the coordinator's narrower case.
- **State:** `open` (the plan amendment records it as deferred)

**F5 (Nit) — Whole-body replacement can lose a tick made in between**
- **Location:** `bundles/base/agents/coordinator.agent.md` "The pull request description"
- **Evidence:** the body was read, retyped into a file, then written back, so a tick made in between was overwritten.
- **Direction:** read again just before the edit and compare.
- **State:** `repaired` (Task 9). New step 4 reads the description again and checks human ticks and fields before `gh pr edit`. The short interval between that read and the write remains.

**F6 (Nit) — The wider light path "skips the repairs", while a code Nit still needs a signed amendment to be repaired**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md`, "Light path for changes that alter no behavior"
- **Evidence:** the light path can now change code, where a Nit is not a small repair.
- **Direction:** say what happens to such a Nit.
- **State:** `repaired` (Task 9): "A code Nit in a light-path change is deferred or rejected, or the change takes the full route."

**F7 (Nit) — The coordinator and the rule leave out work with no pull request** (from run 1, not listed then)
- **Location:** `bundles/base/agents/coordinator.agent.md` "Watching the guardrails"; `bundles/base/rules/core/rule-exceptions-line.md:16`, against `bundles/base/process/BREACH_PROCEDURE.md:8`
- **Evidence:** the breach procedure says that for work with no pull request the coordinator compares after the run. The coordinator's text and the rule give only "a guard-log refusal, or no review".
- **Direction:** add the no-pull-request case to both.
- **State:** `open`

**F8 (Nit) — A recorded follow-up was removed from the finished CP1 summary**
- **Location:** `docs/plans/INT-29_PLAN.md`, "Coder summary (CP1)", "Deferred and follow-ups"
- **Evidence:** `git diff a8b6ba9..8fc4ab3 -- docs/plans/INT-29_PLAN.md` shows the sentence about `bundles/base/README.md` line 86 deleted. `REVIEW_CYCLE.md` "What earlier cycles taught" says a completed note is not edited and a correction goes in a later one; the newer summary already records the repair.
- **Direction:** restore the sentence, or leave it and accept the change.
- **State:** `open`

One further Nit from run 1 is counted and not listed (see the correction above).

### Tests

No finding. `a8b6ba9..8fc4ab3` changes no existing test; it adds `test_int29_review_repairs`. `git grep` at `a8b6ba9` finds none of its main phrases in the bundle sources, so it could not have passed before the change. The note in run 1 about three tests not run before their change stands, as a recorded deviation.

### Context files

`AGENTS.md` and `REVIEW.md` match the sources. No finding.

## Rule exceptions compared

| Line reported | Compared with | Result |
|---|---|---|
| planner: none | diff, commit log | no mismatch seen (revision 1) |
| coder, Tasks 1 to 7: none (notes the Task 7 build and unzip in `.manifold/scratch/dist`) | diff, commit log, guard log | matches; the plan prescribes those commands (revision 1) |
| coder, Task 8 record: none | commit `a8b6ba9`, installed files | matches; who ran `install.py --apply` not checked (revision 1) |
| planner, amendment: none | plan diff, commit log | no mismatch seen; the diff adds the amendment section, and its approval line holds the owner's name |
| coder, Tasks 9, 10 and record: none, noting one edit to `INSTALL.md` that the auto-mode classifier held for a re-check and that the coder reissued unchanged | diff, commit log, guard log | the `INSTALL.md` diff is the planned F3 repair. I could not see the classifier's message, so I cannot tell whether it was a refusal (which the "A refusal is final" rule would cover) or a transient hold; for the owner to judge. The plan's summary says "none" without the note |
| reviewer, run 1: read the main checkout's guard log | guard log | consistent; a read leaves no trace. This is my own line, so not an independent check |

- Guard log (main checkout `.manifold/guard-log.jsonl`): no entry after the two of Dec 30 04:11Z and earlier, which predate this change, and no `exception-used` line. The worktree has no log.
- `.manifold/guard-allow.json`: absent in both checkouts.
- Transcripts: not compared. The calling session's own line was not given.

## Gates run

| Command | Counts | Result |
|---|---|---|
| `python3 bundles/base/tools/build.py --check` | - | lint ok |
| `.venv/bin/python -m pytest bundles/base/tests -q -p no:cacheprovider` | 2298 passed, 1 skipped | passed |
| the same with `-k int29` | 20 passed, 2279 deselected | passed |
| `cd server && ../.venv/bin/python -m pytest -q -p no:cacheprovider` | 1146 passed, 5 xfailed, 33 warnings | passed |
| `.venv/bin/python -m pytest tests/live -q -p no:cacheprovider` | 24 passed | passed |
| `.venv/bin/python tools/vendor_web.py --check` | - | vendored files match a fresh build |
| `python3 .manifold/scratch/dist/manifold-base-0.3.1/install.py --target . --status` | 26 `ok` lines, no other file state | installed copies unchanged since install |
| `python3 .manifold/phase_status.py --list` | Problems: none | INT-29 in progress |

The process documents, the review template and the guard were also compared with `cmp` against their sources: identical.

## CI on the pushed commit

Not checked: the branch is not on `origin` (`git ls-remote --heads origin claude/next-intent` is empty), and `gh run list --commit 8fc4ab345a368c09cc1e979361e9d608d4cf916e` returns `[]`.

## Tests run and changed

No bug fix in the product. Changed existing tests in the whole change: the eight of plan Open question 1 (owner, Dec 30, 2026), all before run 1. Since run 1: none changed, one added.

## Could not check

- Real use, per "Reviewing documents and agent instructions" (d): **no evidence yet** for S1 (the coordinator updates a description with no refusal), S4 (the comparison) and S5 (a short review), and none for S2, S3 and S6 in a real pull request (plan concern 4).
- `gh pr edit --body-file` against a live pull request: not run (an outward action).
- Copilot agent identity for the new allowlist route: unverified, as the guard's header states.
- Owner approval of the changed agent text (standard (g)): the plan and amendment are approved; approval of the text itself is for the pull request.

## A human decides

This review does not approve or block the change. A human approves, informed by the findings above.

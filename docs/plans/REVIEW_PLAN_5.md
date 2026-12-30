# REVIEW_PLAN_5.md

**Phase:** [PHASE_5_PLAN.md](PHASE_5_PLAN.md), whole plan (checkpoints CP1 to CP5)
**Intent:** INT-30, `intent/INT-30-artifact-lifecycle.md`
**Commit reviewed:** `fd0b78b5af413d799287b46a7035fe3616dc348d`, branch `claude/v040-intents`, base `641202e`
**Plan version:** `fd0b78b`; **Approved by:** Michael Hay on Dec 29, 2026
**Policy used:** `REVIEW.md`. The `Review process` approval rule for a second approver does not apply (solo repository).
**Revision:** 1, 2026-12-29 19:30

The review file keeps the older name because the plan does. `docs/process/ARTIFACT_LIFECYCLE.md` gives `REVIEW_PLAN_<N>.md` as the valid form for a `PHASE_<N>_PLAN.md`.

The draft intents INT-31 to INT-38 and `docs/plans/design/V0.4.0_INTENT_SET.md` were not reviewed.

## Revision log

| Revision | Timestamp | Commit reviewed | What this revision did |
|---|---|---|---|
| 1 | 2026-12-29 19:30 | `fd0b78b` | First review |

## Counts by severity

| Severity | Open | Repaired |
|---|---|---|
| Important | 3 | 0 |
| Nit | 5 reported, 2 more not listed | 0 |

Deferred and rejected findings are a human's decision and are counted in the pull request, not here.

## Findings

### Bugs

**F6 (Nit): the intent list shows `implemented` with no flag when one of its plans is `implemented` but has open tasks**
- **Location:** `bundles/base/scripts/phase_status.py:429`, `:461`
- **Evidence:** an implemented plan with open tasks is flagged on the plan line only. The intent loop flags plans that are `draft`, `accepted`, `in progress`, or not recorded with open tasks, so the intent row reads plain `implemented`.
- **Direction:** name the intent in that problem too.
- **State:** `open`

**F8 (Nit): a paragraph splits the numbered steps of the coordinator's closing work**
- **Location:** `bundles/base/agents/coordinator.agent.md:58`
- **Evidence:** the "already has a Delivered by line" sentence sits between steps 3 and 4.
- **Direction:** put it after step 5, or inside step 3.
- **State:** `open`

### Security

**F3 (Important): the "delivered by" value the guard lets the coordinator write into an intent's frontmatter is not validated**
- **Location:** `bundles/base/hooks/guard.py:1064`; `bundles/base/process/ARTIFACT_LIFECYCLE.md:34`
- **Evidence:** `delivery_edit` was called read-only on `intent/INT-30-artifact-lifecycle.md`. It returned true for `delivered_by: "#1`, `delivered_by: [` and `delivered_by: |`. With the first, `yaml.safe_load` of the resulting frontmatter raises `ScannerError`, so no field can be read, `accepted_by` included. Separately, `delivered_by: #45` reads as empty in YAML, because `#` starts a comment. The lifecycle document and the intent template say to quote only a value that contains a colon, so an agent following them can write exactly that. `REVIEW.md` says a caller-supplied value written into frontmatter must be validated or encoded. The guard's docstring lists the unclosed quote as a residual gap, but the plan records no owner acceptance of it. `phase_status.py` reads lines and is not affected.
- **Direction:** in frontmatter, accept only a safely quoted value (or a narrow character set), add refused cases to the tests, and say in the lifecycle text to quote the delivery value always. Or the owner accepts the gap in writing.
- **State:** `open`

### Compliance

**F1 (Important): Phase 4 is marked `implemented`, but a task the owner dropped is still `[ ]`, and the list command cannot see it**
- **Location:** `docs/plans/PHASE_4_PLAN.md:4`, `:1428` to `:1432`, `:1492`; `bundles/base/scripts/phase_status.py:32`
- **Evidence:** the round 10 amendment lists Tasks 32, 33 sub-step 3, 36, 37 and 77 as abandoned. Task 77 (the guide pointers and wording nits) has no `[-]` mark: its line is still `- **Todo:** [ ]`. The Phase 5 note for Task 23 lists the dropped tasks as 22, 32, 35, 36, 37 and 55, without 77. The round 9 Task 33 sub-steps (`:1426`) and round 10 Task 38 sub-step 3 (`:1492`) also still read `[ ]`, although the original tasks above are now marked done or dropped. The script reads only `**Todo:**` lines that are not list items, so `--list` shows Phase 4 `implemented` with `Problems: none` (run here). The plan's "Out of scope" names that limit but not that it hides an open task in this repository. This goes against Task 23 ("including the Phase 4 round 10 abandoned tasks") and the intent's "Never show work as done while its acceptance lines are unmet and undeclared". A coder reading Task 77 sees an open task.
- **Direction:** with the owner's yes, mark Task 77 dropped and settle the other list-form lines. Decide whether the script should read list-form and multi-box `**Todo:**` lines.
- **State:** `open`

**F2 (Important): the closing step can mark an intent `implemented` when its plans covered only part of it**
- **Location:** `bundles/base/agents/coordinator.agent.md:56`; `bundles/base/process/ARTIFACT_LIFECYCLE.md:67`
- **Evidence:** the only condition is that the plans are finished. Nothing asks whether they cover the intent. This repository has such cases: Phase 1 plans only "the local part of INT-6", and Phase 4 pulls in INT-7 "as a thin slice only", part of which was then dropped. An intent whose second plan is not written yet passes the same way. This goes against the intent's "Never show work as done while its acceptance lines are unmet and undeclared". The owner's merge is the only control. (INT-6 and INT-7 are `accepted` today, so the guard would refuse the edit until a `coder` moves them to `in progress`.)
- **Direction:** before marking an intent, require the coordinator to check each plan's stated coverage of it (partial scope, out-of-scope lines, dropped tasks) and to ask the owner when anything is left.
- **State:** `open`

**F4 (Nit): stopping an intent without stopping its plan is not handled outside the coder**
- **Location:** `bundles/base/agents/test-coder.agent.md:34`; `bundles/base/agents/test-planner.agent.md:39`; `bundles/base/process/ARTIFACT_LIFECYCLE.md:72`; `bundles/base/agents/coder.agent.md:40`
- **Evidence:** the `coder` reads both the plan's status and the intent's. The test agents read only the plan's. The ending steps do not say that abandoning an intent sets its plans' status, and `--list` flags nothing when an abandoned or superseded intent has a plan still `draft`, `accepted` or `in progress`. For a plan with several intents, "its intent" does not say which. No such case exists in this repository today.
- **Direction:** say what happens to plans when an intent stops, and what "its intent" means for a plan with several; consider a `--list` problem for the mismatch.
- **State:** `open`

**F5 (Nit): the plan's approval line does not cover the 18 tasks added after it**
- **Location:** `docs/plans/PHASE_5_PLAN.md:3`, `:78`
- **Evidence:** Tasks 25 to 42 were added after the signature, each citing a quoted chat answer (open questions 8 to 13). The **Approved by** line was not extended, unlike earlier plans here. Line 78 still says "All seven are answered" above thirteen answers.
- **Direction:** the owner extends the line, or accepts the chat answers as approval in the pull request. An agent does not edit the line.
- **State:** `open`

**F7 (Nit): the state table the owner confirmed is not recorded**
- **Location:** `docs/plans/PHASE_5_PLAN.md:684` (Task 22 note), `:696` (Task 23 note)
- **Evidence:** the table was shown in chat; the plan holds only "I can confirm this" and a summary of what was written. The written states agree with that summary (5 plans: 2 `in progress`, 3 `implemented`; intents INT-20 to 23 and 25 to 27 `implemented`, INT-30 `in progress`), and no human field changed. Whether each state matches what the owner saw cannot be checked, except as in F1.
- **Direction:** record the confirmed table, or the owner checks the `--list` output and says so in the pull request.
- **State:** `open`

Not listed (2 nits): a sentence in `REVIEW_CYCLE.md` sends the reader to a section of that same file by path; and the how-to's numbered steps never say that the coordinator marks work `implemented`.

### Tests

No finding. See "Tests run and changed".

### Context files

No finding. `AGENTS.md` changed only inside the installer's block; `REVIEW.md` and `CLAUDE.md` are not made out of date.

## The guard changes

- **Reviewer names:** the pattern allows exactly the three review forms in the name table plus the older numbered form. No plan or test plan name matches it.
- **Coordinator edit:** reached only for Claude Code, the `Edit` tool, a write-allowlist refusal (not a protected file), and an intent or plan path. Only `in progress` to `implemented` passes, with at most one added "delivered by" line, and none when the header has one. A change to `abandoned` and an added `status_by` were refused in the read-only probe.
- **Allowed by the plan's wording:** the status change alone, with no "delivered by" line, when the header has none (`--list` then flags it). The guard does not check open tasks or delivery, as its docstring says.
- **Installed copy:** `.manifold/hooks/guard.py` is identical to the bundle source. The guard in force during this work is the main checkout's older one.
- The one gap found is F3.

## Intent "Must never" lines

| Seed | Line | Result |
|---|---|---|
| S1 | Show work as done while acceptance lines are unmet and undeclared | Not held in two places: F1 and F2 |
| S2 | Let an agent start a task of an abandoned plan | Held by agent text only (a concern the plan states); gap for a stopped intent, F4 |
| S3 | Leave two live documents that contradict | Links are checked by `--list`; contradiction is left to review, as the plan states |
| S4 | Require renaming another person's file | Held; the two-branch merge test passes |

No agent text was found that lets an agent accept or approve. Abandoned, superseded and `[-]` are written only after the owner's explicit yes. Only the coordinator marks `implemented`, and the text says it counts at the owner's merge.

## Rule exceptions compared

- **Compared with the commit log and diff:** nothing contradicts the summary. No test was weakened, no human field was changed by the implementation commits, and commit trailers are present.
- **`.venv` exception:** the plan shows the prerequisite ticked with the owner's approval; the order of events was not compared.
- **The two output redirects (`2>/dev/null`, `> /dev/null`):** not compared; they leave no trace in files or commits.
- **Guard log:** the main checkout's `.manifold/guard-log.jsonl` holds one line, dated Nov 11, 2026, so no refusal is recorded for this work. This worktree has no guard log.
- **Agent transcripts and "none reported" for later runs:** not compared.

## Gates run

All run here at `fd0b78b`; the tree was clean afterwards.

| Command | Counts | Result |
|---|---|---|
| `python3 bundles/base/tools/build.py --check` | | `lint ok` |
| `.venv/bin/python -m pytest bundles/base/tests -q -p no:cacheprovider` | 2244 passed, 1 skipped | pass |
| `cd server && ../.venv/bin/python -m pytest -q -p no:cacheprovider` | 1146 passed, 5 xfailed, 33 warnings | pass |
| `.venv/bin/python -m pytest tests/live -q -p no:cacheprovider` | 24 passed | pass |
| `.venv/bin/python tools/vendor_web.py --check` | | match |
| `python3 .manifold/phase_status.py --list --root .` | 38 intents, 5 plans, `Problems: none` | exit 0 |
| SHA-256 of installed files against `.manifold/manifest.json` | 26 files, 0 differ | pass |
| `install.py --status` | | not run: needs a bundle build, which writes files |
| Type-check | | none exists |

These counts match the plan's completion summary.

## CI on the pushed commit

Not checked: per the coordinator's brief, origin stands at `48e2adc`, so hosted CI has not run on this head. Draft pull request 45.

## Tests run and changed

- **Existing tests changed:** only `bundles/base/tests/test_bundle.py`, 7 removed lines, all expected file-name strings, approved in open question 5. `test_guard.py` and `test_phase_status.py` have added lines only.
- **Failing-first evidence:** the Task 28 note records 5 failed then all passed. Not reproduced, since it needs the older guard checked out.
- No test plan exists for this phase.

## Could not check

- GitHub Copilot behavior (not tested by the plan either).
- Whether the agents behave as the new text says: no real use yet, since Claude Code loads agents from the main checkout until the merge. Scenario evidence: no evidence yet.
- `install.py --status`, hosted CI, and the items marked "not compared" above.

## A human decides

This review does not approve or block the change. A human approves, informed by the findings above.

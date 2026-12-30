# REVIEW_PLAN_5.md

**Phase:** [PHASE_5_PLAN.md](PHASE_5_PLAN.md), whole plan (checkpoints CP1 to CP6)
**Intent:** INT-30, `intent/INT-30-artifact-lifecycle.md`
**Commit reviewed:** `9e68a79b6652dfbe46a6ea5be974638179708be3`, branch `claude/v040-intents`, base `641202e`
**Plan version:** `9e68a79`; **Approved by:** Michael Hay on Dec 29, 2026; **Amendment approved by:** Michael Hay on Dec 29, 2026
**Policy used:** `REVIEW.md`. The `Review process` approval rule for a second approver does not apply (solo repository).
**Revision:** 2, 2026-12-29 20:15

The review file keeps the older name because the plan does. `docs/process/ARTIFACT_LIFECYCLE.md` gives `REVIEW_PLAN_<N>.md` as the valid form for a `PHASE_<N>_PLAN.md`.

The draft intents INT-31 to INT-38 and `docs/plans/design/V0.4.0_INTENT_SET.md` were not reviewed.

## Revision log

| Revision | Timestamp | Commit reviewed | What this revision did |
|---|---|---|---|
| 1 | 2026-12-29 19:30 | `fd0b78b` | First review |
| 2 | 2026-12-29 20:15 | `9e68a79` | Re-review of the round 1 repairs (round 2 of at most 3): F1, F2, F3, F5 to F8 and the 2 unlisted nits repaired; F4 still open; one new nit, F9 |

## Counts by severity

| Severity | Open | Repaired |
|---|---|---|
| Important | 0 | 3 |
| Nit | 2 (F4, F9) | 6 (F5 to F8 and the 2 unlisted) |

Deferred and rejected findings are a human's decision and are counted in the pull request, not here.

## Findings

### Bugs

**F6 (Nit): the intent list shows `implemented` with no flag when one of its plans is `implemented` but has open tasks**
- **Location:** `bundles/base/scripts/phase_status.py:429`, `:461` (at `fd0b78b`)
- **Evidence:** an implemented plan with open tasks was flagged on the plan line only, so the intent row read plain `implemented`.
- **Direction:** name the intent in that problem too.
- **State:** `repaired` (Tasks 51, 52). The intent loop now has the branch; `test_an_implemented_intent_is_flagged_for_an_implemented_plan_with_open_tasks` passes in the bundle tests.

**F8 (Nit): a paragraph splits the numbered steps of the coordinator's closing work**
- **Location:** `bundles/base/agents/coordinator.agent.md:58` (at `fd0b78b`)
- **Evidence:** the "already has a Delivered by line" sentence sat between steps 3 and 4.
- **Direction:** put it after step 5, or inside step 3.
- **State:** `repaired` (Task 50). The paragraph now follows step 5 (diff `d59f675..f892a8d`).

### Security

**F3 (Important): the "delivered by" value the guard lets the coordinator write into an intent's frontmatter is not validated**
- **Location:** `bundles/base/hooks/guard.py:1064` (at `fd0b78b`); `bundles/base/process/ARTIFACT_LIFECYCLE.md:34`
- **Evidence:** `delivery_edit` accepted `"#1`, `[` and `|`, which break the YAML frontmatter, and `#45` reads as empty.
- **Direction:** accept only a safely quoted value or a narrow character set, add refused cases, say to quote the value always.
- **State:** `repaired` (Tasks 46 to 48). `reads_back` (`guard.py:1021`) is now one of the conditions on the added line (`guard.py:1088`). The 16 refused and 5 allowed cases pass. Checked here: 9,774 generated values that `reads_back` allows for an intent (exhaustive over short strings, no randomness) all loaded with `yaml.safe_load` as one string, the same as `phase_status.field_value` reads, with the next key intact; 0 mismatches. The lifecycle document, intent template and coordinator text now say to quote the value. Installed guard identical to the source. Failing-first: the Task 46 note records 16 failed, 1782 passed against the old guard. Not reproduced (see "Rule exceptions compared"); by reading, each of the 16 values meets every condition the old code had.

### Compliance

**F1 (Important): Phase 4 is marked `implemented`, but a task the owner dropped is still `[ ]`, and the list command cannot see it**
- **Location:** `docs/plans/PHASE_4_PLAN.md` (round 9 and round 10 task lists); `bundles/base/scripts/phase_status.py:32`
- **Evidence:** Task 77 and several list-form lines still read `[ ]` while `--list` showed Phase 4 `implemented` with no problem.
- **Direction:** settle the markers with the owner's yes; decide about the script.
- **State:** `repaired` for the markers (Tasks 43 to 45). `grep -c 'Todo:\*\* \[-\] dropped'` prints `2`; the grep for unticked list items of Tasks 32, 33, 36 to 38, 77 and 78 prints nothing; the guide shows `deferred to INT-7` twice and `Not run: dropped` nowhere; `intent/INT-7-github-app.md` lists the deferred tasks. The script part (list-form `**Todo:**` lines) is not changed: the amendment lists it as deferred by the owner, to be recorded in the pull request.

**F2 (Important): the closing step can mark an intent `implemented` when its plans covered only part of it**
- **Location:** `bundles/base/agents/coordinator.agent.md:56`; `bundles/base/process/ARTIFACT_LIFECYCLE.md:67`
- **Evidence:** the only condition was that the plans are finished.
- **Direction:** require a coverage check and ask the owner.
- **State:** `repaired` (Task 49). Step 3 in both texts now requires comparing the plans' coverage with the intent, telling the owner, asking, and marking only after a yes. `test_int30_intent_coverage_is_checked_and_the_owner_asked` passes. Agent text only; no real use yet.

**F4 (Nit): stopping an intent without stopping its plan is not handled outside the coder**
- **Location:** `bundles/base/agents/test-coder.agent.md:34`; `bundles/base/agents/test-planner.agent.md:39`; `bundles/base/process/ARTIFACT_LIFECYCLE.md:72`; `bundles/base/agents/coder.agent.md:40`
- **Evidence:** the test agents read only the plan's status; the ending steps do not say what happens to the plans of a stopped intent; `--list` flags no mismatch.
- **Direction:** say what happens to plans when an intent stops; consider a `--list` problem.
- **State:** `open`. The amendment lists it as deferred by the owner; record that in the pull request.

**F5 (Nit): the plan's approval line does not cover the 18 tasks added after it**
- **Location:** `docs/plans/PHASE_5_PLAN.md:3`, `:78`
- **Evidence:** Tasks 25 to 42 were added after the signature.
- **Direction:** the owner extends or accepts the approval.
- **State:** `repaired`. The amendment says the signature also accepts Tasks 25 to 42 and is signed; the Task 54 note records that thirteen questions are answered.

**F7 (Nit): the state table the owner confirmed is not recorded**
- **Location:** `docs/plans/PHASE_5_PLAN.md`, Tasks 22 and 23 notes
- **Evidence:** the table was shown in chat only.
- **Direction:** record it.
- **State:** `repaired` (Task 54). The 13 rows of the table match `git show 49bc467`; the note says it records what was written, not the chat table.

**F9 (Nit, new in revision 2): the Phase 4 plan uses a task mark the lifecycle document does not define**
- **Location:** `bundles/base/process/ARTIFACT_LIFECYCLE.md:45`; `docs/plans/PHASE_4_PLAN.md` (`[-] deferred to INT-7:`)
- **Evidence:** the lifecycle document defines only `[-] dropped: <why> (<who>, <date>)`. The repair added a `deferred to INT-7` form. Agents do not start a `[-]` task either way.
- **Direction:** add the "deferred to INT-n" sentence. The coordinator reports this is already a later task; I did not find where it is recorded.
- **State:** `open`

The 2 nits not listed in revision 1 (the self-referring path in `REVIEW_CYCLE.md`; the how-to step not saying who marks work `implemented`) are repaired (Task 53).

### Tests

No finding. See "Tests run and changed".

### Context files

No finding. `REVIEW.md`, `CLAUDE.md` and `AGENTS.md` are not made out of date; the repairs did not change `AGENTS.md`.

## The guard changes

- The new check only adds a condition on the added "delivered by" line; the earlier conditions stand.
- It is stricter than before on purpose: an unquoted URL or a value starting with a digit is refused in an intent, and the coordinator text says to quote.
- `.manifold/hooks/guard.py` is identical to the bundle source. No new defect found.

## Intent "Must never" lines

| Seed | Line | Result |
|---|---|---|
| S1 | Show work as done while acceptance lines are unmet and undeclared | F1 and F2 repaired; the `--list` limit on list-form lines remains, deferred by the owner |
| S2 | Let an agent start a task of an abandoned plan | Held by agent text only; gap for a stopped intent, F4 |
| S3 | Leave two live documents that contradict | No contradiction found in the changed documents; F9 is a missing form |
| S4 | Require renaming another person's file | Held; unchanged |

## Rule exceptions compared

- **Repair coder's redirect:** matches. The guard log holds a `no-heredocs` refusal for `coder` at 2026-12-30T03:59:23Z (UTC) with the command, the plan's CP6 result reports it, and `docs/agents/claude-desktop-failures.md` F32 records it. No such file is in the commits.
- **Planner's `2>/dev/null`:** not compared; it leaves no trace.
- **Diff and commit log against "none" for other runs:** nothing contradicts it. The three test files have added lines only (78 added, 0 removed). Commit trailers are present.
- **This review:** one inline Python command of mine was refused by the guard (`no-heredocs`: Python that runs a command; it loaded the old guard from `git show` to reproduce the F3 failing-first count). Nothing was written. It is the third line of the guard log (2026-12-30T04:11:43Z). The reproduction was not retried another way.
- **Agent transcripts:** not compared.

## Gates run

All run here at `9e68a79`; the tree was clean before this file was revised.

| Command | Counts | Result |
|---|---|---|
| `python3 bundles/base/tools/build.py --check` | | `lint ok` |
| `.venv/bin/python -m pytest bundles/base/tests -q -p no:cacheprovider` | 2268 passed, 1 skipped | pass |
| `cd server && ../.venv/bin/python -m pytest -q -p no:cacheprovider` | 1146 passed, 5 xfailed, 33 warnings | pass |
| `.venv/bin/python -m pytest tests/live -q -p no:cacheprovider` | 24 passed | pass |
| `.venv/bin/python tools/vendor_web.py --check` | | match |
| `python3 .manifold/phase_status.py --list --root .` | 5 plans, `Problems: none` | pass |
| SHA-256 of installed files against `.manifold/manifest.json` | 26 files, 0 differ | pass |
| `install.py --status` | | not run: needs a bundle build, which writes files |
| Type-check | | none exists |

These counts match the plan's CP6 result.

## CI on the pushed commit

Not checked: per the coordinator's brief, nothing after `48e2adc` is pushed, so hosted CI has not run on this head. Draft pull request 45 also still says "no review yet" and does not yet record the deferrals (F4, the script part of F1).

## Tests run and changed

- **Existing tests changed by the repairs:** none; added lines only. The earlier change to `test_bundle.py` (expected file names) was approved in open question 5.
- **Failing-first evidence:** recorded in the Task 46 (16 failed) and Task 52 (1 failed) notes. Not reproduced; both are consistent with the old code as read.
- No test plan exists for this phase.

## Could not check

- GitHub Copilot behavior.
- Whether the agents behave as the new text says: no evidence yet (Claude Code loads agents from the main checkout until the merge).
- `install.py --status`, hosted CI, the failing-first runs and the items marked "not compared" above.

## A human decides

This review does not approve or block the change. A human approves, informed by the findings above.

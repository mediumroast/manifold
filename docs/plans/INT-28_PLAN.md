# INT-28_PLAN.md

**Approved by:** Michael Hay on Dec 29, 2026
**Instructions:** read the whole plan, then replace the whole slug above, brackets included, with your name and the date. An agent leaves it as it is; the coder will not start while it holds a slug.
**Status:** implemented
**Delivered by:** #46
**Source intent:** INT-28, `intent/INT-28-lighter-process.md`

## Objective

The installed process asks the owner for less. Only an Important finding (or a Nit that changes more than text or a comment) needs a signed amendment. A checkpoint is one deliverable of about 4 to 8 tasks in one pull request, reviewed at its end and accepted with one tick. Owner-only steps for one purpose are one task.

## Scope

**In scope:** the process documents, templates and four agent definitions (`planner`, `coder`, `reviewer`, `coordinator`) under `bundles/base/`, tests that pin the new text, and this repository's own install of them.

The signature-free Nit repair is for a solo repository only, because the intent rules out any weakening for a team repository.

**Constraints:** those of the intent (`intent/INT-28-lighter-process.md`, "Constraints") apply in full. In short: a human keeps every signature, tick and approval; every Important finding gets a human decision; ready still means a review of the final commit and CI confirmed by a human; team repositories are not weakened; plan approval, independent review, held-out scenarios and secret rules are unchanged.

**Out of scope:**

- The Phase 4 plan and its review file.
- The reviewer's passes and severity definitions; the light path for text fixes.
- The GitHub ruleset, required review count and CI workflows; any script that merges or ticks.
- Merging, releasing, choosing a version (`bundles/base/VERSION` stays).
- INT-7 (GitHub App) and INT-38 (shorter agent definitions).

**Needs from other repositories:** None.

**Provides to other repositories:** None.

## Concerns flagged

Two questions changed what gets built. The owner answered both, and the tasks already follow the answers.

1. **A Nit fixed after the review leaves the final commit unreviewed.** The owner's answer fixes such Nits inside the pull request, but the ready check needs a review of the final commit, and the intent expects one review revision when nothing Important was repaired. Both cannot hold.
   - Recommendation and default: keep the ready check as it is. The reviewer adds one short closing revision naming the new commit; no amendment and no signature. It counts toward the three runs.
   - Alternative: add a ready-check exception for Nit-only text or comment changes made since the reviewed commit. That saves a run, but part of the final commit is merged unreviewed.
   - **Answer:** "Short closing review", the recommendation (the owner, in chat in the coordinating session, Dec 29, 2026).
2. **Do the per-file checkboxes stay beside the one acceptance tick?**
   - Recommendation and default: no. Each changed file keeps its "what to check" line without a box, under the one box "I accept all tasks of this pull request". The CI and findings boxes stay. This applies to team repositories too; the second approver is unchanged.
   - Alternative: keep the per-file boxes and add the new one, so the owner ticks about as much as today.
   - **Answer:** "One box only", the recommendation (the owner, in chat in the coordinating session, Dec 29, 2026).

## Prerequisites

- [x] INT-28 accepted; its open questions answered.
- [x] INT-30 on the branch (`b54c91b`).
- [x] Owner answers the two questions under Concerns flagged.
- [x] `.venv` installed as under "Project commands" in `AGENTS.md`.

## File inventory

| Path                                                                                | Action | Reason                                    |
| ----------------------------------------------------------------------------------- | ------ | ----------------------------------------- |
| `bundles/base/process/REVIEW_CYCLE.md`                                              | MODIFY | the rules                                 |
| `bundles/base/HOWTO.md`                                                             | MODIFY | the guide                                 |
| `bundles/base/templates/PHASE_PLAN_TEMPLATE.md`                                     | MODIFY | sizing, cleanup task, repairs             |
| `bundles/base/templates/PULL_REQUEST_TEMPLATE.md`                                   | MODIFY | one tick, Nit record                      |
| `bundles/base/templates/REVIEW_PLAN_TEMPLATE.md`                                    | MODIFY | one revision per pull request             |
| `bundles/base/agents/{planner,coder,reviewer,coordinator}.agent.md`                 | MODIFY | behavior                                  |
| `bundles/base/tests/test_bundle.py`                                                 | MODIFY | pin the new text                          |
| `docs/process/*`, `docs/templates/*`, `.claude/agents/*`, `.manifold/manifest.json` | MODIFY | installed copies, written by `install.py` |

## Tasks

> **Instructions for the coder:**
> Work one checkpoint at a time, tasks in the order listed. For each task: read
> the named files first, implement the described change, run the verify command
> and the task's acceptance check, then update the todo marker `[ ]` → `[x]` and
> add a one-line completion note directly beneath the task header: what changed,
> the command run, the result. At the end of a checkpoint run its Verification,
> report the gates with command and real counts, and stop until told to
> continue. If a task is blocked, mark it `[~]` with a note and surface it
> immediately; do not skip ahead. A task marked `[-]` is dropped: do not start
> it. When all tasks are complete, fill in the completion summary under the
> Completion checklist.
>
> Every test below goes in `bundles/base/tests/test_bundle.py`, named `test_int28_*`, asserts the phrases its task quotes (both flavors for agents, as `test_agents_follow_the_artifact_lifecycle` does), and fails before the change. Do not edit an existing test; if one breaks, stop and ask. Run tests with `.venv/bin/python -m pytest bundles/base/tests -q -k <name>`.

### CP1 — Lighter process, in one pull request

### Task 1 — Write the lighter rules in the review cycle and the guide

Note: added `## Nits and small repairs` and aligned the cycle and guide steps; `batched` is worded as counting as deferred, so the unchanged ready-check line still holds. `pytest bundles/base/tests -q -k "int28_cycle or review_cycle or howto or int30_review or light_path or ci_confirmation or deferred_text"`: 28 passed (failed before the change); `build.py --check`: lint ok.

**Files:** `bundles/base/process/REVIEW_CYCLE.md`, `bundles/base/HOWTO.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** In `REVIEW_CYCLE.md` add a section `## Nits and small repairs` stating:

- a Nit is only what the reviewer marked `Nit`;
- in a solo repository, a "small repair" is a Nit repair that changes only text or a comment, never code, rules, agent permissions, hooks or tests; it needs no amendment and no signature;
- the `coder` makes it in the same pull request when the pull request already changes that file; otherwise it is "batched" into the plan's cleanup task;
- any other Nit to be repaired, and every Nit in a team repository, takes the signed amendment; an unrepaired Nit is deferred or rejected;
- each Nit's end is recorded once, in the pull request;
- after a small repair the reviewer adds one closing revision (Concern 1).

In the same file make these agree: the one-line sequence's surroundings and the table (an amendment happens only when a finding needs it; repairs go under `Repairs to CP<m>` while the pull request is open, a numbered repair checkpoint only after merge); "How findings become plan tasks"; "How cycles end" (one review per pull request, at its end; the three runs are counted per pull request). Keep every existing heading, step name, ready-check line and the light path.

In `HOWTO.md` make steps 2, 4, 5, 6, 7 and 10 say the same, linking to the new section, and add: a checkpoint is one pull request; the owner accepts it with one tick.
**Acceptance:** `test_int28_cycle_and_howto` passes, asserting `## Nits and small repairs`, `no signature`, `solo`, `closing revision`, `per pull request` in the cycle and `one tick` in the guide.
**Todo:** [x]

---

### Task 2 — Add sizing, the cleanup task and repair placement to the plan template

Note: added the sizing, owner-step and cleanup-task comments, the no-tick line and `### Repairs to CP<m>`. `pytest bundles/base/tests -q -k "int28_plan or plan_template or templates_carry or phase_status or checkpoint"`: 114 passed, 1 failed (`test_int28_planner`, Task 4, not yet done); `build.py --check`: lint ok.

**Files:** `bundles/base/templates/PHASE_PLAN_TEMPLATE.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** In the checkpoint comment add: a checkpoint is a coherent deliverable of `about 4 to 8 tasks` and `one pull request`; this guides, and the plan says in one sentence why a checkpoint falls outside it. Add a comment on the task block: owner-only steps for one purpose are one task with numbered sub-steps and one confirmation. Add a comment before the last **Verification**: the last task of the last checkpoint is `Fix the batched Nits`, closed with "none" when there are none. In the coder instructions say the owner does not tick tasks; the notes are the coder's evidence. In the amendment block replace the heading `### CP<n> — Repairs from review round <n>` with `### Repairs to CP<m>` and a comment: a numbered `### CP<n>` only when CP<m>'s pull request is merged.
**Acceptance:** `test_int28_plan_template` passes, asserting `about 4 to 8 tasks`, `one pull request`, `numbered sub-steps`, `Fix the batched Nits`, `### Repairs to CP<m>`.
**Todo:** [x]

---

### Task 3 — Replace per-file ticks with one acceptance tick in the pull request template

Note: one `I accept all tasks of this pull request` box, per-file plain bullets, step 1 rewritten, one line per Nit. `pytest bundles/base/tests -q -k "int28_pr or pr_template or pull_request or ci_confirmation or approve_review or int30_review or slug or remaining"`: 41 passed, existing tests unchanged; `build.py --check`: lint ok.

**Files:** `bundles/base/templates/PULL_REQUEST_TEMPLATE.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Under "What remains for you": step 1 of **Instructions** says to read each listed file's diff, and that the tick accepts all tasks and files listed; if not accepted, leave it unticked and say why in a comment. Add `- [ ] I accept all tasks of this pull request`, followed by the per-file lines as plain bullets. Keep the CI step as step 2, and the CI box, findings box and Approve-review step. In "Review state and findings" add one line per Nit: id and `repaired`, `batched`, `deferred` (reason) or `rejected` (reason). Keep the four ready-check lines and both slugs.
**Acceptance:** `test_int28_pr_template` passes, asserting the exact box text, no `- [ ] ` line starting with a backtick path, and `batched`; the existing `pr_template` and `ci_confirmation` tests pass unchanged.
**Todo:** [x]

---

### Task 4 — Give the planner the sizing and amendment rules

Note: added size, owner-step and cleanup rules to Checkpoints; no amendment without a signature, repairs under `Repairs to CP<m>`. `pytest bundles/base/tests -q -k "planner or checkpoint or lifecycle"`: 277 passed; `build.py --check`: lint ok.

**Files:** `bundles/base/agents/planner.agent.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** In "Checkpoints" add the sizing guide and one pull request per checkpoint; split a larger one by deliverable, not by review round; never cut one change into several tasks; owner-only steps for one purpose are one task with numbered sub-steps, never asking the owner to confirm what the repository shows; end every plan with the `Fix the batched Nits` task. In "Amending a plan from a review": add no amendment when nothing needs a signature (link to `## Nits and small repairs`); one task per Important finding, and per Nit that needs a signed repair; repairs go under `### Repairs to CP<m>` while that pull request is open.
**Acceptance:** `test_int28_planner` passes, asserting `about 4 to 8 tasks`, `by deliverable`, `numbered sub-steps`, `Fix the batched Nits`, `Repairs to CP<m>`.
**Todo:** [x]

---

### Task 5 — Let the coder make small repairs

Note: added the small-repair and cleanup-task rules and `Repairs to CP<m>` in item 5. `pytest bundles/base/tests -q -k "coder or approval or lifecycle or slug"`: 604 passed, existing tests unchanged; `build.py --check`: lint ok.

**Files:** `bundles/base/agents/coder.agent.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** In "Checkpoints" add: after the review, in a solo repository, repair each `Nit` that is a small repair in a file the pull request already changes, without an amendment, and list the finding ids in the report; never change a finding's severity; never mark an owner's sub-step done. State that the cleanup task repairs only the ids the pull requests list as `batched`, under the same small-repair limit. In item 5 say a repair group sits under `## Review amendment (round <n>)` as `Repairs to CP<m>` or `CP<n>`, and still needs **Amendment approved by**.
**Acceptance:** `test_int28_coder` passes, asserting `small repair`, `without an amendment`, `solo`, `batched`, `Repairs to CP<m>`; existing coder approval tests pass unchanged.
**Todo:** [x]

---

### Task 6 — Make the reviewer review once per pull request

Note: added the one-review and closing-revision rule to the agent and the template header; passes and severity unchanged. `pytest bundles/base/tests -q -k "reviewer or review_plan or lifecycle or review_cycle"`: 205 passed; `build.py --check`: lint ok.

**Files:** `bundles/base/agents/reviewer.agent.md`, `bundles/base/templates/REVIEW_PLAN_TEMPLATE.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** In "Where you fit in the review cycle" say: one review per pull request, of its final commit, at its end; a new revision only after a repair (Important, signed Nit, or the closing revision for small repairs); a closing revision checks only the changes since the reviewed commit. In the template header comment say the same. Passes and severity text stay unchanged.
**Acceptance:** `test_int28_reviewer` passes, asserting `one review per pull request` and `closing revision` in both files.
**Todo:** [x]

---

### Task 7 — Make the coordinator stop only where a human must decide

Note: review at checkpoint end, steps 2 and 3 only for a signed amendment, rounds and one ready check per pull request. `pytest bundles/base/tests -q -k "coordinator or lifecycle or int30 or int28 or ci_confirmation or reviewer_and"`: 326 passed, existing tests unchanged; `build.py --check`: lint ok.

**Files:** `bundles/base/agents/coordinator.agent.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** In "The loop": start the review when the pull request's checkpoint is finished; run steps 2 and 3 only when a finding needs a signed amendment; otherwise, in a solo repository, start the `coder` on the small repairs, then the `reviewer` for the closing revision; count the three runs per pull request. In "Ready check": one ready check per pull request, with one line per Nit and the single acceptance box, which the coordinator never ticks. Keep the sequence line.
**Acceptance:** `test_int28_coordinator` passes, asserting `only when a finding needs a signed amendment`, `per pull request`, `closing revision`; the existing coordinator tests pass unchanged.
**Todo:** [x]

---

### Task 8 — Install the built bundle over this repository

Note: built to the session scratchpad, dry run (9 UPDATE, no conflict), then `install.py --apply` without `--force`. `install.py --status`: 26 ok, no `MODIFIED` or `MISSING`; `cmp` of the two `REVIEW_CYCLE.md` files prints nothing.

**Files:** `docs/process/*`, `docs/templates/*`, `.claude/agents/*`, `.manifold/manifest.json` (all written by the installer)
**Action:** MODIFY
**Change:** Run `python3 bundles/base/tools/build.py --out <scratchpad>/dist`, unzip, run `install.py --target <this repository>` as a dry run, then with `--apply` and without `--force`. Do not hand-edit installed files. Stage explicit paths.
**Acceptance:** `install.py --status` reports no `MODIFIED` or `MISSING` file, and `cmp bundles/base/process/REVIEW_CYCLE.md docs/process/REVIEW_CYCLE.md` prints nothing.
**Todo:** [x]

**Verification:** `python3 bundles/base/tools/build.py --check` prints `lint ok`, and `.venv/bin/python -m pytest bundles/base/tests -q` passes with 0 failures.

## Completion checklist

- [x] All tasks marked [x] by the coder
- [x] `python3 bundles/base/tools/build.py --check` passes clean
- [x] `.venv/bin/python -m pytest bundles/base/tests -q` passes clean (no regressions)
- [x] No [~] blocked items outstanding
- [ ] Level aimed at: mergeable (see "Definition of done" in `docs/process/REVIEW_CYCLE.md`)
- [x] Summary note added by the coder below this line

**Coder summary (CP1, not committed).**

- **Files changed:** the file inventory, plus this plan and the intent's `status` (`in progress`).
- **Deviations:** none. `batched` is worded as counting as deferred, so the unchanged ready-check line still holds.
- **Verification:** `build.py --check`: lint ok. Bundle tests: 2275 passed, 1 skipped. The seven `test_int28_*` tests failed before the change and pass after. No existing test was edited.
- **Other gates:** server tests 1146 passed, 5 xfailed; `pytest tests/live`: 24 passed; `tools/vendor_web.py --check`: vendored files match.
- **Rule exceptions:** Task 8's build and unzip output went to the session scratchpad, which is under `/private/tmp`, as the plan's `<scratchpad>` and the task direct.
- **Follow-ups:** (1) a Nit batched by the last checkpoint's review has no later cleanup task; (2) "repair checkpoint" wording remains in HOWTO step 8 and coordinator step 4; (3) the light path and small repairs overlap and are not reconciled.

**Traceability** (intent "We will know when" to file and section, under `bundles/base/`):

| Scenario                                 | File and section                                                                                                                                                 |
| ---------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| S1 no signature for Nits                 | `process/REVIEW_CYCLE.md`, "Nits and small repairs"; `agents/coordinator.agent.md`, "The loop"                                                                   |
| S2 Important findings decided and signed | the same section; "Where each fact is recorded"; "Light path for text fixes" allows an Important text fix without an amendment, only in a text-only pull request |
| S3 checkpoint size, repairs in place     | `templates/PHASE_PLAN_TEMPLATE.md`, checkpoint and amendment comments; `agents/planner.agent.md`, "Checkpoints"                                                  |
| S4 owner steps are one task              | the same two places                                                                                                                                              |
| S5 one review                            | `process/REVIEW_CYCLE.md`, "How cycles end"; `agents/reviewer.agent.md`, "Where you fit"                                                                         |
| S6 one tick                              | `templates/PULL_REQUEST_TEMPLATE.md`, "What remains for you"                                                                                                     |
| S7 protections unchanged                 | unchanged: coder approval check, held-out rule, "Human fields and slugs"                                                                                         |

## Review amendment (round 1)

**Source:** `docs/plans/INT-28_REVIEW.md`, revision 1 (commit `f22e91d`)
**Amendment approved by:** Michael Hay on Dec 29, 2026
**Instructions:** read this amendment, then replace the whole slug above, brackets included, with your name and the date. The planner and every other agent leave it as it is; the coder will not run these repairs while it holds a slug.

**Owner's decision** (the owner, in chat, Dec 29, 2026): asked "Should I drop `batched` and have every pull request fix its own small nits?", the answer was "yes, drop batched".

- There is no `batched` status and no `Fix the batched Nits` task.
- In a solo repository every pull request makes its own small Nit repairs, even in files it had not otherwise changed.
- A Nit ends repaired, deferred or rejected. Other Nit repairs, and all in a team repository, still take the signed amendment.
- This replaces the owner's answer on the intent to "Where do batched nits go?", and the batching and cleanup wording in Tasks 1 to 5 above.
- It answers `F1` (`batched` missing from the lists of ends) and `F2` (no cleanup task left after the last review).

### Repairs to CP1

Each task changes the tests first and shows them failing. Apart from the assertions Task 9 names, do not edit an existing test.

### Task 9 — Remove `batched` and the cleanup task

Note: owner's decision (in chat, Dec 29, 2026, "yes, drop batched"): removed `batched` and the cleanup task from the bundle, every pull request makes its own small repairs, added the route sentence (`F7`) and the intent's line. Tests changed as this task names (five `test_int28_*` tests now assert the old text is gone, plus `had not otherwise changed`); shown failing before (5 failed, 2 passed), passing after. `git grep -n batched -- bundles/base ':!bundles/base/tests'`: nothing; `pytest bundles/base/tests -q -k int28`: 9 passed. The `batched` wording in Task 1's note and the CP1 coder summary no longer applies. Recorded here (`F8`): the earlier follow-up wording fix for `batched` (made by the coordinating session, inside `093dc9d`), with its test line, rebuild and reinstall, and its rule exception (build output under `/private/tmp`, in the session scratchpad).

**Source:** `INT-28_REVIEW.md F1`, `INT-28_REVIEW.md F2`
**Files:** under `bundles/base/`: `process/REVIEW_CYCLE.md`, `agents/planner.agent.md`, `agents/coder.agent.md`, `agents/coordinator.agent.md`, `templates/PHASE_PLAN_TEMPLATE.md`, `templates/PULL_REQUEST_TEMPLATE.md`, `tests/test_bundle.py`; and `intent/INT-28-lighter-process.md`
**Action:** MODIFY
**Change:**

- Remove every mention of `batched` and of the `Fix the batched Nits` task from the bundle files above, including coder item 9 and the planner's "Cleanup" bullet. The guide has none.
- In "Where it is made" and coder item 8: every pull request makes its own small repairs, also in files it had not otherwise changed or that the file inventory does not list; the coder names those files in its report.
- In the intent, add under the answer to "Where do batched nits go?", leaving its text as it is: "Changed Dec 29, 2026 (the owner, in chat): no batching and no cleanup task; every pull request makes its own small Nit repairs, also in files it had not otherwise changed."
- Tests: the owner changed the design, so these assertions, written in this same change, are changed to assert the text is gone. In `test_int28_cycle_and_howto`: `` `batched` is not a deferral `` and `counts as decided, not deferred`. In `test_int28_plan_template` and `test_int28_planner`: `Fix the batched Nits`. In `test_int28_pr_template` and `test_int28_coder`: `batched`. Add `had not otherwise changed` for the cycle and the coder.
- Proposed with `F7` below: add the route sentence to "Nits and small repairs".
- In the completion note, record the test changes and the owner's decision. Also record that the `batched` wording in Task 1's note and the coder summary no longer applies, and the follow-up wording fix with its test line, reinstall and rule exception (`F8`). Leave those notes as they are.

**Acceptance:** `git grep -n batched -- bundles/base ':!bundles/base/tests'` prints nothing, and `.venv/bin/python -m pytest bundles/base/tests -q -k int28` passes.
**Todo:** [x]

---

### Task 10 — Start the small repairs whether or not there is an amendment

Note: coordinator's loop paragraph moved above the list (`F5`) and starts small repairs with or without an amendment, records their ends with the owner's go-ahead; step 4 reworded; coder item 8 reports `repaired`. `test_int28_small_repairs_with_an_amendment` failed before, passes after (`pytest bundles/base/tests -q -k int28`: 9 passed).

**Source:** `INT-28_REVIEW.md F3`
**Files:** `bundles/base/agents/coordinator.agent.md`, `bundles/base/agents/coder.agent.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:**

- Coordinator, "The loop": in a solo repository start the `coder` on the small repairs after a review with such Nits, whether or not there is an amendment. With an amendment, the re-review covers them; without one, the closing revision does. Keep `only when a finding needs a signed amendment` for steps 2 and 3.
- Step 4: replace "on the repair checkpoint only" with "on the approved repairs, and any small repairs not yet made".
- Proposed with `F5` below: move the paragraph about steps 2 and 3 above the numbered list.
- Coder item 8: report each such Nit as `repaired`.
- Coordinator: record those ends in the pull request, with the owner's go-ahead (the owner does it where there is no coordinator).

**Acceptance:** `test_int28_small_repairs_with_an_amendment` passes, asserting `whether or not there is an amendment` in both flavors of the coordinator.
**Todo:** [x]

---

### Task 11 — Correct what the guide says about Nit tasks

Note: replaced the step 6 wording. `test_int28_howto_nit_tasks` failed before, passes after. Small repairs from the Nit table (`F6`): HOWTO agent table and step 8, README lines 30, 31 and 151, the cycle's closing lessons, the plan template's amendment comments; `F9`: table added under the Completion checklist. Verification: `build.py --check`: lint ok; `pytest bundles/base/tests -q`: 2277 passed, 1 skipped; reinstalled with `install.py --apply` (no `--force`), `--status`: no `MODIFIED` or `MISSING`; `cmp` of `REVIEW_CYCLE.md` prints nothing.

**Source:** `INT-28_REVIEW.md F4`
**Files:** `bundles/base/HOWTO.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** In step 6, "What the agents will not do", replace ", or turn Nits into tasks unless you ask." with ". Which findings become tasks is set under "How findings become plan tasks" in `docs/process/REVIEW_CYCLE.md`."
**Acceptance:** `test_int28_howto_nit_tasks` passes, asserting that `turn Nits into tasks unless you ask` is gone and `How findings become plan tasks` is in the guide.
**Todo:** [x]

**Verification:** `python3 bundles/base/tools/build.py --check` prints `lint ok`, and `.venv/bin/python -m pytest bundles/base/tests -q` passes with 0 failures. Then reinstall as in Task 8 (never hand-edit installed files): `install.py --status` reports no `MODIFIED` or `MISSING` file.

**Findings not repaired:** none proposed. No Nit is deferred or rejected.

**Nits (proposals; you accept them by signing).** None gets its own task.

| Finding                                                | Proposed end | How, and why                                                                                                                                                                                                                                                                     |
| ------------------------------------------------------ | ------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `F5`: new coordinator sentence renders inside step 1   | repaired     | Fold into Task 10: move it above the numbered list. Same lines.                                                                                                                                                                                                                  |
| `F6`: old "repair checkpoint" and always-amend wording | repaired     | Small repair in this pull request: the HOWTO agent table and step 8, `README.md` lines 30, 31 and 151, the closing lessons of the cycle, the template's amendment comments. Text only. The one-line sequence stays, as existing tests pin its step names.                        |
| `F7`: light path and small repairs overlap             | repaired     | Fold into Task 9, one sentence: in a pull request that changes code, a Nit follows "Nits and small repairs" and an Important finding takes the amendment; the light path is only for a pull request that changes nothing but text. It states a rule, so it needs your signature. |
| `F8`: plan notes keep the old `batched` wording        | repaired     | Fold into Task 9: its completion note records that the wording no longer applies, and the unrecorded follow-up fix.                                                                                                                                                              |
| `F9`: no traceability table                            | repaired     | Small repair: add the review's S1 to S7 table under the Completion checklist. The review standard asks for it.                                                                                                                                                                   |

**Open questions:** None.

## Review amendment (round 2)

**Source:** `docs/plans/INT-28_REVIEW.md`, revision 2 (commit `f1b8016`)
**Amendment approved by:** Michael Hay on Dec 30, 2026
**Instructions:** read this amendment, then replace the whole slug above, brackets included, with your name and the date. The planner and every other agent leave it as it is; the coder will not run these repairs while it holds a slug.

**Owner's decision** (the owner, in chat, Dec 30, 2026): asked "Should the planner write a second amendment to fix these?", the answer was "Yes, write it".

- Signing approves one added sentence in the reviewer's compliance pass, although "Out of scope" above leaves the reviewer's passes alone. No other pass or severity definition changes.
- Recorded here (`F11`): the step 4 exception in `HOWTO.md` ("except a small Nit repair ...") was added by the orchestrating session at the owner's request in chat, then built and reinstalled. Rule exception: build output under `/private/tmp`, in the session scratchpad.

### Repairs to CP1

### Task 12 — Fix the five open findings of review revision 2

Note: added the reviewer sentence (`F10`), the closing-revision wording (`F13`), "the repairs" wording (`F6`) and the two intent pointers (`F12`); `F11` is recorded in the amendment text above. `test_int28_review_round2` failed before the change (`pytest bundles/base/tests -q -k int28_review_round2`: 1 failed) and passes after (`-k int28`: 10 passed); no existing test edited. `grep -c` on the intent: 2. `build.py --check`: lint ok; `pytest bundles/base/tests -q`: 2278 passed, 1 skipped. Reinstalled with `install.py --apply` (no `--force`), `--status`: 26 ok, no `MODIFIED` or `MISSING`. Rule exception: build and unzip output in the session scratchpad, which is under `/private/tmp`.

**Source:** `INT-28_REVIEW.md F10`, `F6`, `F11`, `F12`, `F13`
**Files:** under `bundles/base/`: `agents/reviewer.agent.md`, `agents/planner.agent.md`, `process/REVIEW_CYCLE.md`, `HOWTO.md`, `tests/test_bundle.py`; `intent/INT-28-lighter-process.md`; and the installed copies, written by `install.py`
**Action:** MODIFY
**Change:** First add `test_int28_review_round2` and show it failing. Do not edit an existing test. Then:

- `F10`, reviewer, compliance pass: after "Report unplanned changes and unexplained gaps." add "A small Nit repair named in the coder's report is not an unplanned change, even outside the file inventory (see "Nits and small repairs" in `docs/process/REVIEW_CYCLE.md`)."
- `F13`, "Closing revision" in the cycle and step 10 of the guide: say that with an amendment the re-review covers the small repairs and is the closing revision; a separate closing revision is added only when there is no amendment.
- `F6`: in the cycle's light path, "the repair checkpoint" becomes "the repairs"; in the planner, "does not run the repair checkpoint" becomes "does not run the repairs"; in the guide, "runs the approved repairs only" becomes "runs the approved repairs, and any small repairs not yet made".
- `F12`, intent: leave its text as it is and add, after "Proposed outcome" item 1 and after the "Agents" line of "Affected users and systems": "(Changed Dec 29, 2026: no batching and no cleanup task; see Open questions.)"
- Reinstall as in Task 8. Do not hand-edit installed files.

**Acceptance:** `test_int28_review_round2` asserts `is not an unplanned change` (both reviewer flavors) and `is the closing revision` (cycle and guide), and that `and the repair checkpoint` (cycle), `does not run the repair checkpoint` (both planner flavors) and `approved repairs only` (guide) are gone. `grep -c "Changed Dec 29, 2026: no batching" intent/INT-28-lighter-process.md` prints `2`.
**Todo:** [x]

**Verification:** `python3 bundles/base/tools/build.py --check` prints `lint ok`, `.venv/bin/python -m pytest bundles/base/tests -q` passes with 0 failures, and after the reinstall `install.py --status` reports no `MODIFIED` or `MISSING` file.

**Findings not repaired:** none. Signing accepts the repair of the four Nits (`F6`, `F11`, `F12`, `F13`).

**Open questions:** None.

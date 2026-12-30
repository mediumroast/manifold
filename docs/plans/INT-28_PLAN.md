# INT-28_PLAN.md

**Approved by:** Michael Hay on Dec 29, 2026
**Instructions:** read the whole plan, then replace the whole slug above, brackets included, with your name and the date. An agent leaves it as it is; the coder will not start while it holds a slug.
**Status:** in progress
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

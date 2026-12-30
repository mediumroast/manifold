# INT-28_REVIEW.md

**Phase:** `docs/plans/INT-28_PLAN.md`, checkpoint CP1 (the whole plan) with review amendments (rounds 1 and 2)
**Intent:** INT-28, `intent/INT-28-lighter-process.md`
**Commit reviewed:** `d977d8a`, branch `claude/int-28-lighter-process-10177e`; whole change from `b54c91b`, repairs from `f1b8016`
**Plan version:** plan last changed in `34ad7d4`; **Approved by:** Michael Hay on Dec 29, 2026; **Amendment approved by:** Michael Hay on Dec 29, 2026 (round 1) and on Dec 30, 2026 (round 2)
**Policy used:** `REVIEW.md`, with the prose standard in `docs/process/REVIEW_CYCLE.md`. The `Review process` approval rule does not apply (solo repository, no second approver)
**Revision:** 3, 2026-12-30 06:43 (run 3 of 3, the last under the limit)

## Revision log

| Revision | Timestamp | Commit reviewed | What this revision did |
|---|---|---|---|
| 1 | 2026-12-29 21:10 | `f22e91d` | First review (run 1 of 3) |
| 2 | 2026-12-29 21:39 | `f1b8016` | Re-review (run 2 of 3): F1 to F5 and F7 to F9 repaired; F6 open, narrowed; new F10 to F13 |
| 3 | 2026-12-30 06:43 | `d977d8a` | Re-review (run 3 of 3): F6 and F10 to F13 repaired; new Nits F14 and F15 |

## Counts by severity

| Severity | Open | Repaired |
|---|---|---|
| Important | 0 | 5 |
| Nit | 2 | 8 |

Deferred and rejected findings are a human's decision and are counted in the pull request, not here.

## Findings

Line numbers are in the `bundles/base/` sources unless a path says otherwise. The installed copies carry the same text. In F1 to F9, **Location** and **Evidence** describe `f22e91d`; the **Revision 2** line describes `f1b8016`. In F10 to F13 they describe `f1b8016`; the **Revision 3** line, and F14 and F15, describe `d977d8a`.

The owner changed the design in the amendment: there is no `batched` status and no cleanup task, and every pull request makes its own small Nit repairs.

### Bugs

**F1 (Important): `batched` is allowed by one section and excluded by every other list of how a finding ends**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:41`, against lines 22, 31 and 79 of the same file
- **Evidence:** Line 41 says a batched Nit is still to be repaired, is not a deferral, and counts as decided on line 2 of the ready check. But:
  - line 22: every finding ends repaired, deferred or rejected;
  - line 31: a pull request is not ready, and not merged, until each finding is repaired or has a decision "(deferred or rejected)";
  - line 79 (ready check line 2) lists "repaired, deferred or rejected".

  A batched Nit is none of these, so an agent reading line 31 or 79 refuses "ready" or asks the owner to defer it. The same three-item list is in `agents/coordinator.agent.md:81` (two lines below line 79, which says batched counts as decided) and `HOWTO.md:77`. `agents/planner.agent.md:91` and the plan template's "Findings not repaired" table offer only `deferred` or `rejected`, so a planner listing a batched Nit would call it deferred. The counts table of `PULL_REQUEST_TEMPLATE.md` has no place for it. The wording "counts as deferred" itself is gone: `PULL_REQUEST_TEMPLATE.md:33`, `coordinator.agent.md:79` and the section agree.
- **Direction:** name `batched` as a fourth recorded end wherever the ends are listed, or have each list point to the section; give the amendment table and the counts table a place for it.
- **State:** `repaired`
- **Revision 2:** `batched` is gone. `git grep -n batched -- bundles/base docs/process docs/templates .claude` matches only the `assert ... not in` lines of `test_bundle.py`. `REVIEW_CYCLE.md:22`, `:31`, `:42` and `:80` list the same three ends, as do `coordinator.agent.md:81` and `PULL_REQUEST_TEMPLATE.md:33`.

**F2 (Important): a Nit batched by the last checkpoint's review has no cleanup task left, so it is dropped** (the coder's follow-up 1)
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:39` and `:41`; `agents/planner.agent.md:72`; `templates/PHASE_PLAN_TEMPLATE.md:119`
- **Evidence:** the cleanup task is the last task of the last checkpoint, and a checkpoint is reviewed at its end. The task is therefore finished before the last review exists. In a one-checkpoint plan every batched Nit is affected. Such a Nit counts as decided with no signature, passes the ready check and is never repaired. This contradicts line 41 ("still to be repaired, by the cleanup task") and the intent's "batched into one cleanup task at the end of the phase". INT-28's own plan has one checkpoint and no cleanup task, so a Nit of this review in a file the change does not touch (F6, `README.md`) has nowhere to go.
- **Direction:** say where a Nit goes when no cleanup task remains (for example a named follow-up, or an owner decision to defer). This needs the owner's choice.
- **State:** `repaired`
- **Revision 2:** the owner chose to drop batching. `REVIEW_CYCLE.md:39` makes every pull request repair its own small Nits, including in other files; the cleanup task is gone from the plan template, the planner and the coder (diff `f22e91d..f1b8016`). Nothing waits for a later task.

**F3 (Important): with both an Important finding and small Nit repairs, the coordinator never starts the small repairs**
- **Location:** `bundles/base/agents/coordinator.agent.md:36` and `:40`
- **Evidence:** line 36 runs steps 2 and 3 when a finding needs a signed amendment, and only "Otherwise" starts the `coder` on the small repairs. Step 4 starts the `coder` "on the repair checkpoint only". The planner makes no tasks for small repairs (`REVIEW_CYCLE.md:30`). The mixed case, the usual one, therefore leaves them undone, against `REVIEW_CYCLE.md:39`. `coder.agent.md:38` covers them only if the coder is asked. It also says nothing about Nits in files the pull request does not change: no agent is told to mark them `batched`.
- **Direction:** make the small repairs independent of whether an amendment exists, and say who records `batched`.
- **State:** `repaired`
- **Revision 2:** `coordinator.agent.md:35` starts the `coder` on small repairs "whether or not there is an amendment" and says who records the ends; step 4 (`:40`) includes them; `coder.agent.md:38` reports each as `repaired`. Pinned by `test_int28_small_repairs_with_an_amendment`.

**F4 (Important): HOWTO step 6 still says Nits become tasks only if the owner asks**
- **Location:** `bundles/base/HOWTO.md:54`; plan Task 1 (steps 2, 4, 5, 6, 7 and 10 "say the same")
- **Evidence:** the line reads "What the agents will not do. Fill in **Amendment approved by**, or turn Nits into tasks unless you ask." `REVIEW_CYCLE.md:30` and `planner.agent.md:90` now make a task for every Nit that needs a signed repair (in a team repository, every Nit to be repaired), with no request from the owner. A reader of the guide expects the opposite of what the planner does.
- **Direction:** align the line with the cycle's "How findings become plan tasks".
- **State:** `repaired`
- **Revision 2:** `HOWTO.md:54` now points to "How findings become plan tasks". Pinned by `test_int28_howto_nit_tasks`.

**F5 (Nit): the new coordinator sentence renders as part of step 1**
- **Location:** `bundles/base/agents/coordinator.agent.md:36`
- **Evidence:** "Run steps 2 and 3 only when ..." is unindented directly under list item 1, so Markdown joins it to that item.
- **Direction:** separate it from the list item, or place it in step 2.
- **State:** `repaired`
- **Revision 2:** the paragraph is at `coordinator.agent.md:35`, above the list, with a blank line on each side.

**F10 (Important, new in revision 2): small repairs outside the file inventory are what the reviewer is told to report as unplanned** (pass: Bugs, consistency)
- **Location:** `bundles/base/agents/reviewer.agent.md:49`, against `process/REVIEW_CYCLE.md:39` and `agents/coder.agent.md:38`
- **Evidence:** the amendment lets the `coder` repair Nits in files "that the plan's file inventory does not list". The reviewer's compliance pass still says "Every changed file is in the plan's file inventory ... Report unplanned changes and unexplained gaps", with no exception, and its "Where you fit" text (`reviewer.agent.md:25`) says nothing about one. The closing revision checks exactly these changes. A reviewer following its definition reports a permitted repair as a departure from the plan, which the severity rules make Important ("contradict the plan"), so it then needs an owner decision and a signed amendment: the load this intent removes. `HOWTO.md:44` was given the exception; the reviewer was not.
- **Direction:** say, in the reviewer's compliance pass or in "Nits and small repairs", that a small repair named in the coder's report is not an unplanned change. The plan puts the reviewer's passes out of scope, so the owner chooses where it goes.
- **State:** `repaired`
- **Revision 3:** `reviewer.agent.md:49` now says "A small Nit repair named in the coder's report is not an unplanned change, even outside the file inventory" and points to "Nits and small repairs". It is in the installed `.claude/agents/reviewer.md`, and `test_int28_review_round2` asserts it in both flavors. The signed round 2 amendment covers the change to the reviewer's pass. What the orchestrator passes to the reviewer is F15.

**F13 (Nit, new in revision 2): the closing revision is stated as unconditional, but the coordinator skips it after an amendment** (pass: Bugs, consistency)
- **Location:** `process/REVIEW_CYCLE.md:43` and `HOWTO.md:72`, against `agents/coordinator.agent.md:35`
- **Evidence:** the cycle and the guide say that after small repairs the `reviewer` adds a closing revision. The coordinator says that with an amendment the re-review covers them. A person working without a coordinator could run one extra revision against the limit of three.
- **Direction:** say in the cycle that a re-review that already covers the small repairs is the closing revision.
- **State:** `repaired`
- **Revision 3:** `REVIEW_CYCLE.md:43` and `HOWTO.md:72` say that with an amendment the re-review is the closing revision, and a separate one is added only without an amendment. This agrees with `coordinator.agent.md:35`.

**F15 (Nit, new in revision 3): the reviewer's exception depends on a report that no step hands to it** (pass: Bugs, consistency)
- **Location:** `bundles/base/agents/reviewer.agent.md:49`, against `agents/coordinator.agent.md:37` and `:41` and `process/REVIEW_CYCLE.md:15` and `:19`
- **Evidence:** the exception covers a small repair "named in the coder's report". The reviewer runs in a new session. The coordinator's inputs are the writer's "Rule exceptions" line (first review) and "the same review file and the new commit" (re-review); neither names the coder's list of small repairs and the files. Graded Nit, a judgement call: each small repair answers a Nit already listed in the review file, so a reviewer can match the changed file to its finding without the report.
- **Direction:** add the coder's list of small repairs to the reviewer's inputs for the re-review and closing revision.
- **State:** `open`

### Security

None found. The repairs are prose, template and test changes. Small repairs still exclude code, rules, agent permissions, hooks and tests, and stay limited to a solo repository (`REVIEW_CYCLE.md:38`, `coder.agent.md:38`). The new right to edit files outside the inventory is bounded by that same list.

### Compliance

Revision 1: changed files matched the plan's file inventory, plus the plan itself and the intent's `status`. All 8 tasks were `[x]` with a command and result.

Revision 2: Tasks 9 to 11 are `[x]` with a command and result. The signed amendment covers the changes outside the inventory that revision 2 found (`README.md`, the intent's dated note), except F11. The plan is `in progress`, not `implemented`. The reviewer agent file and its severity text, `VERSION`, workflows and the Phase 4 files are unchanged by the repairs.

**F6 (Nit): "repair checkpoint" and always-amend wording remains** (the coder's follow-up 2 and the "What earlier cycles taught" follow-up)
- **Location:** `HOWTO.md:11`, `:24`, `:62`; `agents/coordinator.agent.md:33`, `:40`; `agents/reviewer.agent.md:23`; `process/REVIEW_CYCLE.md:7`, `:104`, `:108`; `templates/PHASE_PLAN_TEMPLATE.md` (amendment Instructions and **Verification** comment); `bundles/base/README.md:30`, `:31`, `:151` (not in the plan's inventory)
- **Evidence:** `grep -n "repair checkpoint"`. While the pull request is open, repairs now sit under `Repairs to CP<m>`, not in a checkpoint, and an amendment may not exist. README line 151 tells the user to sign an amendment after every review. Line 108 says the amendment lists how every finding ends; with no amendment the record is the pull request. Line 9 qualifies the one-line sequence, which the plan told Task 7 to keep.
- **Direction:** say "repairs" where no new checkpoint is meant, and mark the amendment as conditional.
- **State:** `repaired`
- **Revision 2:** mostly repaired: the HOWTO agent table, the README (lines 30, 31, 151), coordinator step 4, the cycle's closing lessons and both template comments. The one-line sequences (`HOWTO.md:24`, `coordinator.agent.md:33`, `reviewer.agent.md:23`, `REVIEW_CYCLE.md:7`) stay on purpose, as existing tests pin their step names, and `REVIEW_CYCLE.md:9` qualifies them. Left over:
  - `REVIEW_CYCLE.md:105`, light path: "What it skips: the planner amendment and the repair checkpoint";
  - `agents/planner.agent.md:93`: "The coder does not run the repair checkpoint before then";
  - `HOWTO.md:62`: "The `coder` runs the approved repairs only", while `coordinator.agent.md:40` also gives it the small repairs not yet made.
- **Revision 3:** `repaired`. The three left over are reworded: the light path says "the repairs" (see F14), `planner.agent.md` says "does not run the repairs before then", and `HOWTO.md:62` includes "any small repairs not yet made". `test_int28_review_round2` asserts the three old phrases are gone. The one-line sequences stay on purpose.

**F7 (Nit): the light path and small repairs overlap without saying which applies** (the coder's follow-up 3)
- **Location:** `process/REVIEW_CYCLE.md:34-42` and `:95-104`
- **Evidence:** both are solo-only routes for text that skip the amendment. The light path also covers an Important text fix, requires "changes no behavior", a diff ticked by the human, and a human who judges "text only". A small repair covers only Nits and states none of those three. The intent's answer keeps the light path for text-only pull requests, but line 100 says "the change is only text", not "the pull request". The light path itself was out of scope for this plan. The small-repair wording matches the intent's answer.
- **Direction:** one sentence saying which route applies to a repair inside a code pull request.
- **State:** `repaired`
- **Revision 2:** `REVIEW_CYCLE.md:40` ("Which route") says it.

**F8 (Nit): the plan's notes still give the superseded `batched` wording**
- **Location:** `docs/plans/INT-28_PLAN.md:85` and `:202`
- **Evidence:** both say `batched` "counts as deferred". The delivered text (`REVIEW_CYCLE.md:41`) says it is not a deferral. The follow-up wording fix, its test assertion, the reinstall and its rule exception are not recorded in the plan.
- **Direction:** record the correction in a later note; do not edit the completed task's note.
- **State:** `repaired`
- **Revision 2:** the Task 9 note says the old wording no longer applies and records the follow-up fix and its rule exception. The earlier notes are unchanged.

**F9 (Nit): the plan has no traceability table**
- **Location:** `docs/plans/INT-28_PLAN.md`, Completion checklist; `REVIEW_CYCLE.md`, "Reviewing documents and agent instructions", item (a)
- **Evidence:** no table maps the intent's "We will know when" lines to a file and section. The reviewer's mapping:

| Scenario | File and section |
|---|---|
| S1 no signature for Nits | `REVIEW_CYCLE.md`, "Nits and small repairs" (see F2, F3) |
| S2 Important findings decided and signed | same section; "Where each fact is recorded"; "Light path" allows an Important text fix without an amendment, as before |
| S3 checkpoint size, repairs in place | `PHASE_PLAN_TEMPLATE.md` checkpoint and amendment comments; `planner.agent.md`, "Checkpoints" |
| S4 owner steps are one task | the same two places |
| S5 one review | `REVIEW_CYCLE.md`, "How cycles end"; `reviewer.agent.md`, "Where you fit" |
| S6 one tick | `PULL_REQUEST_TEMPLATE.md`, "What remains for you" |
| S7 protections unchanged | unchanged: coder approval check, held-out rule, "Human fields and slugs" |

- **Direction:** add the table to the plan.
- **State:** `repaired`
- **Revision 2:** the plan now has a **Traceability** table for S1 to S7 under the Completion checklist; the named files and sections exist.

**F11 (Nit, new in revision 2): one change to the guide is in no task or note** (pass: Compliance)
- **Location:** `HOWTO.md:44` (step 4, "What the agents will not do"); `docs/plans/INT-28_PLAN.md`, Tasks 9 to 11
- **Evidence:** the added "(except a small Nit repair ...)" is not in any task's change or note, nor in the messages of `f02222d` or `f1b8016`. The review request says the orchestrating session added it at the owner's request in chat, built it under the scratchpad and reinstalled. The wording itself agrees with `REVIEW_CYCLE.md:39`.
- **Direction:** record the change, who asked for it and its rule exception in the plan or the pull request.
- **State:** `repaired`
- **Revision 3:** the round 2 amendment (`INT-28_PLAN.md:315`) records the change, that the orchestrating session added it at the owner's request in chat, and its rule exception.

**F12 (Nit, new in revision 2): the intent's outcome still describes batching and a cleanup task** (pass: Compliance; known leftover)
- **Location:** `intent/INT-28-lighter-process.md:31` (Proposed outcome, item 1) and `:41` (Affected users, "one cleanup task")
- **Evidence:** `grep -n -i -E "batch|cleanup" intent/INT-28-lighter-process.md`. The dated note at line 129 records the owner's change, but someone reading only the outcome, such as a `test-planner` deriving cases, gets the old design. No scenario seed mentions batching or a cleanup task; S1 ("fixed or listed in one place") still holds.
- **Direction:** the owner decides whether to add a dated pointer at line 31 or leave the accepted text as history.
- **State:** `repaired`
- **Revision 3:** both lines now end "(Changed Dec 29, 2026: no batching and no cleanup task; see Open questions.)". `grep -c` for that text prints 2; the original wording is kept. The signed round 2 amendment covers it.

**F14 (Nit, new in revision 3): the light path now says it skips "the repairs"** (pass: Bugs, consistency)
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:105`
- **Evidence:** "What it skips: the planner amendment and the repairs." The light path is itself a route for text fixes, and it keeps a shown diff and a human tick, so the fixes are still made. The sentence came from the F6 repair, worded as the amendment prescribed. No agent is likely to act differently, hence Nit.
- **Direction:** name what is skipped, such as the amendment's repair tasks.
- **State:** `open`

Revision 3: Task 12 is `[x]` with commands and results, and its changes stay within its file list and the installed copies. The round 2 amendment is signed. `34ad7d4` also re-pads the plan's Traceability table with no change of content. The plan is still `in progress`. No new security finding.

### Tests

Revision 3: one test added (`test_int28_review_round2`); over `b54c91b..d977d8a` the test file has 78 lines added and none removed, so no earlier test was edited. F15 and F14 are not covered by any test.

No finding. `git diff --numstat b54c91b..f1b8016 -- bundles/base/tests` shows 66 lines added and none removed, so no test that existed before this change was edited. In `f02222d`, assertions of five `test_int28_*` tests (written in this same change) were turned round to assert the old text is gone; the signed amendment's Task 9 names those assertions and records why.

The tests check that phrases are present or absent, not that documents agree, which is why F10 passes the gates.

Real-use evidence (item (d)): **no evidence yet** for scenarios S1 to S7. This re-review is part of this change's own cycle and is not counted as that evidence. Owner approval of the behavior-changing text (item (g)): the amendment is signed; acceptance of the pull request is still pending.

The change includes no test plan.

### Context files

`AGENTS.md`, `CLAUDE.md` and `REVIEW.md` are not made out of date. `REVIEW.md`'s compliance pass names the file inventory, so F10 touches it too. `bundles/base/README.md` was brought up to date (F6).

## Rule exceptions compared

- **Coder:** build and unzip output written under the session scratchpad in `/private/tmp` (`int28r/`, `int28s/`). The plan records the first build (Task 8 and the summary). It is consistent with the diff: installed copies and manifest updated. The writes themselves cannot be seen in git.
- **Orchestrating session:** the earlier `batched` follow-up fix is now recorded in the Task 9 note. The later `HOWTO.md` step 4 exception, built under `scratchpad/guide-build/` and reinstalled, is given in the review request but is in no plan note or commit message (F11).
- Commits `f22e91d..f1b8016` (two) and the diff suggest no other exception. `.manifold/guard-log.jsonl` and `.manifold/guard-allow.json` do not exist in this worktree. Transcripts: not compared.

Revision 3:

- **Writer (Task 12):** build and unzip output under the session scratchpad in `/private/tmp` (`task12/`), no others. It matches the plan note and the diff (installed copies and manifest updated); the writes cannot be seen in git.
- Commits `34ad7d4` and `d977d8a` and the diff suggest no other exception. `.manifold/guard-log.jsonl` does not exist. Transcripts: not compared.

## Gates run

Revision 3, at `d977d8a` with a clean work tree before this edit:

| Command | Counts | Result |
|---|---|---|
| `python3 bundles/base/tools/build.py --check` | | `lint ok` |
| `.venv/bin/python -m pytest bundles/base/tests -q -p no:cacheprovider` | 2278 passed, 1 skipped | passed |
| `cd server && ../.venv/bin/python -m pytest -q -p no:cacheprovider` | 1146 passed, 5 xfailed, 33 warnings | passed |
| `.venv/bin/python -m pytest tests/live -q -p no:cacheprovider` | 24 passed | passed |
| `.venv/bin/python tools/vendor_web.py --check` | | vendored files match |
| SHA-256 of every file listed in `.manifold/manifest.json` | 26 of 26 match | passed |
| `cmp` of `REVIEW_CYCLE.md`, `HOWTO.md` and the eight templates installed under `docs/` | 10 of 10 identical | passed |
| `install.py --status` | | not run: it needs a built distribution, which would be written outside the one file the reviewer may write |

CI on `d977d8a`: not checked, no remote branch contains it.

Revision 2 follows.

Run at `f1b8016` with a clean work tree.

| Command | Counts | Result |
|---|---|---|
| `python3 bundles/base/tools/build.py --check` | | `lint ok` |
| `.venv/bin/python -m pytest bundles/base/tests -q -p no:cacheprovider` | 2277 passed, 1 skipped | passed |
| `cd server && ../.venv/bin/python -m pytest -q -p no:cacheprovider` | 1146 passed, 5 xfailed, 33 warnings | passed |
| `.venv/bin/python -m pytest tests/live -q -p no:cacheprovider` | 24 passed | passed |
| `.venv/bin/python tools/vendor_web.py --check` | | vendored files match |
| SHA-256 of every file listed in `.manifold/manifest.json` | 26 of 26 match | passed |
| `cmp` of `REVIEW_CYCLE.md`, `HOWTO.md` and three templates against `docs/` | 5 of 5 identical | passed |
| `install.py --status` (Task 8 and amendment acceptance) | | not run: it needs a built distribution, which would be written outside the one file the reviewer may write |

## CI on the pushed commit

Not checked: no remote branch contains `f1b8016` (`git branch -r --contains`), so it is not pushed.

## Tests run and changed

Revision 2: two tests added (`test_int28_small_repairs_with_an_amendment`, `test_int28_howto_nit_tasks`) and five changed as under Tests above. The failing runs recorded in the notes of Tasks 9 to 11 were not reproduced.

## Could not check

- `install.py --status`, CI, and the writers' transcripts (see above).
- That the amendment's approval line was written by the owner: it holds a name and date and no slug.
- The Copilot format beyond what the bundle tests render.

## Where the cycle stands

This is the third run. No Important finding is open, so the cycle can end here (`REVIEW_CYCLE.md`, "How cycles end"). The two open Nits (F14, F15) need the owner's decision, recorded in the pull request: defer them, or repair them. A repair would be a change after the reviewed commit, and reviewing it would be a fourth run, which only the owner can allow. Real-use evidence for S1 to S7 is still "no evidence yet".

## A human decides

This review does not approve or block the change. A human approves, informed by the findings above.

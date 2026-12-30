# INT-28_REVIEW.md

**Phase:** `docs/plans/INT-28_PLAN.md`, checkpoint CP1 (the whole plan)
**Intent:** INT-28, `intent/INT-28-lighter-process.md`
**Commit reviewed:** `f22e91d4296424b6fd0f24064f014e7be27ad24d`, branch `claude/int-28-lighter-process-10177e`, diff from `b54c91b`
**Plan version:** plan last changed in `093dc9d`; **Approved by:** Michael Hay on Dec 29, 2026; no amendment
**Policy used:** `REVIEW.md`, with the prose standard in `docs/process/REVIEW_CYCLE.md`. The `Review process` approval rule does not apply (solo repository, no second approver)
**Revision:** 1, 2026-12-29 21:10

## Revision log

| Revision | Timestamp | Commit reviewed | What this revision did |
|---|---|---|---|
| 1 | 2026-12-29 21:10 | `f22e91d` | First review (run 1 of 3) |

## Counts by severity

| Severity | Open | Repaired |
|---|---|---|
| Important | 4 | 0 |
| Nit | 5 | 0 |

Deferred and rejected findings are a human's decision and are counted in the pull request, not here.

## Findings

Line numbers are in the `bundles/base/` sources. The installed copies carry the same text.

### Bugs

**F1 (Important): `batched` is allowed by one section and excluded by every other list of how a finding ends**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:41`, against lines 22, 31 and 79 of the same file
- **Evidence:** Line 41 says a batched Nit is still to be repaired, is not a deferral, and counts as decided on line 2 of the ready check. But:
  - line 22: every finding ends repaired, deferred or rejected;
  - line 31: a pull request is not ready, and not merged, until each finding is repaired or has a decision "(deferred or rejected)";
  - line 79 (ready check line 2) lists "repaired, deferred or rejected".

  A batched Nit is none of these, so an agent reading line 31 or 79 refuses "ready" or asks the owner to defer it. The same three-item list is in `agents/coordinator.agent.md:81` (two lines below line 79, which says batched counts as decided) and `HOWTO.md:77`. `agents/planner.agent.md:91` and the plan template's "Findings not repaired" table offer only `deferred` or `rejected`, so a planner listing a batched Nit would call it deferred. The counts table of `PULL_REQUEST_TEMPLATE.md` has no place for it. The wording "counts as deferred" itself is gone: `PULL_REQUEST_TEMPLATE.md:33`, `coordinator.agent.md:79` and the section agree.
- **Direction:** name `batched` as a fourth recorded end wherever the ends are listed, or have each list point to the section; give the amendment table and the counts table a place for it.
- **State:** `open`

**F2 (Important): a Nit batched by the last checkpoint's review has no cleanup task left, so it is dropped** (the coder's follow-up 1)
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:39` and `:41`; `agents/planner.agent.md:72`; `templates/PHASE_PLAN_TEMPLATE.md:119`
- **Evidence:** the cleanup task is the last task of the last checkpoint, and a checkpoint is reviewed at its end. The task is therefore finished before the last review exists. In a one-checkpoint plan every batched Nit is affected. Such a Nit counts as decided with no signature, passes the ready check and is never repaired. This contradicts line 41 ("still to be repaired, by the cleanup task") and the intent's "batched into one cleanup task at the end of the phase". INT-28's own plan has one checkpoint and no cleanup task, so a Nit of this review in a file the change does not touch (F6, `README.md`) has nowhere to go.
- **Direction:** say where a Nit goes when no cleanup task remains (for example a named follow-up, or an owner decision to defer). This needs the owner's choice.
- **State:** `open`

**F3 (Important): with both an Important finding and small Nit repairs, the coordinator never starts the small repairs**
- **Location:** `bundles/base/agents/coordinator.agent.md:36` and `:40`
- **Evidence:** line 36 runs steps 2 and 3 when a finding needs a signed amendment, and only "Otherwise" starts the `coder` on the small repairs. Step 4 starts the `coder` "on the repair checkpoint only". The planner makes no tasks for small repairs (`REVIEW_CYCLE.md:30`). The mixed case, the usual one, therefore leaves them undone, against `REVIEW_CYCLE.md:39`. `coder.agent.md:38` covers them only if the coder is asked. It also says nothing about Nits in files the pull request does not change: no agent is told to mark them `batched`.
- **Direction:** make the small repairs independent of whether an amendment exists, and say who records `batched`.
- **State:** `open`

**F4 (Important): HOWTO step 6 still says Nits become tasks only if the owner asks**
- **Location:** `bundles/base/HOWTO.md:54`; plan Task 1 (steps 2, 4, 5, 6, 7 and 10 "say the same")
- **Evidence:** the line reads "What the agents will not do. Fill in **Amendment approved by**, or turn Nits into tasks unless you ask." `REVIEW_CYCLE.md:30` and `planner.agent.md:90` now make a task for every Nit that needs a signed repair (in a team repository, every Nit to be repaired), with no request from the owner. A reader of the guide expects the opposite of what the planner does.
- **Direction:** align the line with the cycle's "How findings become plan tasks".
- **State:** `open`

**F5 (Nit): the new coordinator sentence renders as part of step 1**
- **Location:** `bundles/base/agents/coordinator.agent.md:36`
- **Evidence:** "Run steps 2 and 3 only when ..." is unindented directly under list item 1, so Markdown joins it to that item.
- **Direction:** separate it from the list item, or place it in step 2.
- **State:** `open`

### Security

None found. The change is prose, templates and tests; no secrets or personal data appear in the diff. One permission-relevant point was checked: a small repair excludes code, rules, agent permissions, hooks and tests, and is limited to a solo repository (`REVIEW_CYCLE.md:38`, `coder.agent.md:38`).

### Compliance

Changed files match the plan's file inventory, plus the plan itself and the intent's `status`, as the completion summary says. All 8 tasks are `[x]` with a command and result. The plan is `in progress`, not `implemented`. Reviewer passes and severity text, `VERSION`, workflows and the Phase 4 files are unchanged.

**F6 (Nit): "repair checkpoint" and always-amend wording remains** (the coder's follow-up 2 and the "What earlier cycles taught" follow-up)
- **Location:** `HOWTO.md:11`, `:24`, `:62`; `agents/coordinator.agent.md:33`, `:40`; `agents/reviewer.agent.md:23`; `process/REVIEW_CYCLE.md:7`, `:104`, `:108`; `templates/PHASE_PLAN_TEMPLATE.md` (amendment Instructions and **Verification** comment); `bundles/base/README.md:30`, `:31`, `:151` (not in the plan's inventory)
- **Evidence:** `grep -n "repair checkpoint"`. While the pull request is open, repairs now sit under `Repairs to CP<m>`, not in a checkpoint, and an amendment may not exist. README line 151 tells the user to sign an amendment after every review. Line 108 says the amendment lists how every finding ends; with no amendment the record is the pull request. Line 9 qualifies the one-line sequence, which the plan told Task 7 to keep.
- **Direction:** say "repairs" where no new checkpoint is meant, and mark the amendment as conditional.
- **State:** `open`

**F7 (Nit): the light path and small repairs overlap without saying which applies** (the coder's follow-up 3)
- **Location:** `process/REVIEW_CYCLE.md:34-42` and `:95-104`
- **Evidence:** both are solo-only routes for text that skip the amendment. The light path also covers an Important text fix, requires "changes no behavior", a diff ticked by the human, and a human who judges "text only". A small repair covers only Nits and states none of those three. The intent's answer keeps the light path for text-only pull requests, but line 100 says "the change is only text", not "the pull request". The light path itself was out of scope for this plan. The small-repair wording matches the intent's answer.
- **Direction:** one sentence saying which route applies to a repair inside a code pull request.
- **State:** `open`

**F8 (Nit): the plan's notes still give the superseded `batched` wording**
- **Location:** `docs/plans/INT-28_PLAN.md:85` and `:202`
- **Evidence:** both say `batched` "counts as deferred". The delivered text (`REVIEW_CYCLE.md:41`) says it is not a deferral. The follow-up wording fix, its test assertion, the reinstall and its rule exception are not recorded in the plan.
- **Direction:** record the correction in a later note; do not edit the completed task's note.
- **State:** `open`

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
- **State:** `open`

### Tests

No finding. No existing test was edited: the `test_bundle.py` diff only appends seven `test_int28_*` tests. They check that phrases are present, not that documents agree, which is why F1 to F4 pass the gates.

Real-use evidence (item (d)): **no evidence yet** for scenarios S1 to S7. Owner approval of the behavior-changing text (item (g)) is still pending: it is the acceptance tick on the pull request.

The change includes no test plan.

### Context files

`AGENTS.md`, `CLAUDE.md` and `REVIEW.md` are not made out of date. `bundles/base/README.md` is (F6).

## Rule exceptions compared

- **Coder:** build and unzip output written under `/private/tmp` (session scratchpad). Recorded in the plan's summary. It is consistent with the diff (installed copies and manifest updated); the writes themselves cannot be seen in git.
- **Orchestrating session:** a follow-up wording fix for `batched`, a test assertion, a rebuild into the scratchpad the same way and a reinstall. Given to the reviewer in the request; not in the plan or any commit message (F8). The fix is inside `093dc9d`.
- Three commits in `b54c91b..f22e91d`; nothing in them suggests another exception. `.manifold/guard-log.jsonl` and `.manifold/guard-allow.json` do not exist in this worktree. Transcripts: not compared.

## Gates run

| Command | Counts | Result |
|---|---|---|
| `python3 bundles/base/tools/build.py --check` | | `lint ok` |
| `.venv/bin/python -m pytest bundles/base/tests -q` | 2275 passed, 1 skipped | passed |
| `cd server && ../.venv/bin/python -m pytest -q` | 1146 passed, 5 xfailed, 33 warnings | passed |
| `.venv/bin/python -m pytest tests/live -q` | 24 passed | passed |
| `.venv/bin/python tools/vendor_web.py --check` | | vendored files match |
| `shasum -a 256` of the 9 changed installed files against `.manifold/manifest.json` | 9 of 9 match | passed |
| `cmp` of the process and template sources against `docs/` | 5 of 5 identical | passed |
| `install.py --status` (Task 8 acceptance) | | not run: it needs a built distribution, which would be written outside the one file the reviewer may write |

## CI on the pushed commit

Not checked: no remote branch contains `f22e91d` (`git branch -r --contains`), so it is not pushed.

## Tests run and changed

None changed. Each new test asserts at least one phrase that `git grep` finds nowhere in `bundles/base` (tests excluded) at `b54c91b`, so each would fail there; the tests were not run against the old tree. No failing run is recorded for the assertion added by the follow-up `batched` fix.

## Could not check

- `install.py --status`, CI, and the writers' transcripts (see above).
- The Copilot format beyond what the bundle tests render.

## A human decides

This review does not approve or block the change. A human approves, informed by the findings above.

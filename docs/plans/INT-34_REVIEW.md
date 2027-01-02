# INT-34_REVIEW.md

**Phase:** `INT-34_PLAN.md`, whole plan (CP1, CP2 and review amendment rounds 1 and 2)
**Intent:** INT-34, `intent/INT-34-asking-the-owner.md`
**Commit reviewed:** `5ffb10a` on `claude/int-34-asking-the-owner` (this revision: `3a916d0..5ffb10a`; whole change: `9426e31..5ffb10a`; no pull request is open)
**Plan version:** **Approved by:** Michael Hay on Jan 1, 2027; **Amendment approved by:** Michael Hay on Jan 1, 2027 (rounds 1 and 2)
**Policy used:** `REVIEW.md`, with the prose standard of `docs/process/REVIEW_CYCLE.md`. The second-approver rule in `AGENTS.md` "Review process" does not apply (solo repository).
**Revision:** 3, 2027-01-01 19:22

## Revision log

| Revision | Timestamp | Commit reviewed | What this revision did |
|---|---|---|---|
| 1 | 2027-01-01 17:59 | `c934c87` | First review (run 1) |
| 2 | 2027-01-01 18:43 | `3a916d0` | Re-review (run 2): F1 to F8 repaired; new F9 (Important) and F10 (Nit) |
| 3 | 2027-01-01 19:22 | `5ffb10a` | Re-review (run 3, the last): F9 repaired; F10 still open; new F11 (Nit) |

## Counts by severity

| Severity | Open | Repaired |
|---|---|---|
| Important | 0 | 7 |
| Nit | 2 | 2 |

Deferred and rejected findings are a human's decision and are counted in the pull request, not here.

## Findings

Line numbers are in `bundles/base` unless a path says otherwise. The installed copies carry the same text, so each finding in `bundles/base` applies to them too. The "Location", "Evidence" and "Direction" of F1 to F8 are as written in revision 1, against `c934c87`.

### Bugs

**F1 (Important): an amendment approval can never go stale**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:82` (with line 78).
- **Evidence:** line 78 applies the check to **Amendment approved by**. Line 82 lets "review amendment sections, which have their own signature" differ, with no limit to which signature is being checked. So the text an amendment signature covers can be rewritten afterwards and the check still passes. The plan's first open question gave that reason for the plan's own **Approved by** only. This breaks scenario S2 and "any change to the wording does not" leave a signature valid (plan, Scope).
- **Direction:** say that amendment sections are left out only when checking an approval that does not cover them, and say what may differ inside the amendment being checked.
- **State:** `repaired`. Line 82 now leaves amendment sections out "only when you check an **Approved by** line" and limits what may differ in the section an amendment signature covers (Task 9; `test_int34_repair_amendment_sections_are_limited` passes).

**F2 (Important): a test plan approval goes stale when testing starts, or the reader has to guess**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:78` and `:82`.
- **Evidence:** the procedure covers test plans, but the list of allowed changes is written in plan terms. A test plan changes in other places after approval: the **Todo** line of each case, its one-line note, each manual **Result** line, the quality gate ticks and the summaries. None of these is named.
- **Direction:** name the test plan's progress marks in the list, or take test plans out of the procedure until the owner decides.
- **State:** `repaired`. Line 82 names each of these. Compared with `templates/PHASE_TEST_PLAN_TEMPLATE.md` and the progress writes in `agents/test-coder.agent.md`: all are covered (Task 10; test passes).

**F3 (Important): the coordinator is told to write the version line and is not allowed to**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:80-81`; `bundles/base/agents/coordinator.agent.md:16`.
- **Evidence:** an agent without a shell was sent to "the session that has one to write the version line", often the `coordinator`, which may not edit a plan or an intent.
- **Direction:** decide who writes the line, and say so in one place.
- **State:** `repaired`. Line 81: the agent that may edit the document writes the line, the helping session writes nothing, and the `coordinator` only passes the id (Task 11; test passes).

**F4 (Important): the signed version is normally never committed, so the check stops working after cleanup or on another copy**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:80` and `:82-83`.
- **Evidence:** the id was taken of text that was never committed, so git could delete it and another copy never had it.
- **Direction:** keep the signed text reachable, or tell the owner plainly that the check is short-lived and local.
- **State:** `repaired`. Line 80 commits the finished file first and states the limits when the owner says no (Task 12; test passes). The order works: the id is of the committed text, and the version line added afterwards is an allowed difference. Until that commit is pushed, another copy still cannot read it; line 83 then says to report it cannot be checked.

**F9 (Important): for an author without a shell, the text does not say who makes the new commit, and seems to tell the helper not to**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:80-81`.
- **Evidence (revision 2, against `3a916d0`):** line 80 says to commit the finished file before taking the id. Line 81 sent an agent without a shell to a session for the id only and said "that session writes nothing", which can be read as "does not commit".
- **Direction:** say that the session asked for the id first asks for and makes the commit, and limit "writes nothing" to the document's text.
- **State:** `repaired`. Line 81 now adds: '"Writes nothing" means no change to the document's text: before it takes the id, that session does the commit step of "Before handing over".' The commit step named (line 80) asks for the commit unless a standing permission covers it, so the helper gains no new permission. `git grep` over `bundles/base` found no other text on this hand-over that says otherwise. The installed copy is identical to the source (Tasks 17 and 18; `test_int34_repair_version_commit_is_made_by_the_helping_session` passes).

### Security

**F6 (Important): a withdrawal given in chat may never reach the only record later sessions read**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:101` (with line 100).
- **Evidence:** the text did not say who writes the withdrawal, nor that the withdrawal covers that write. The line could go on reading "allowed".
- **Direction:** say that the withdrawal covers writing the line, who writes it, and what the owner is told if it could not be written.
- **State:** `repaired`. Line 101 says all three (Task 13; test passes).

No new security finding in `3a916d0..5ffb10a`.

### Compliance

**F5 (Important): the coordinator's definition now says two things about committing**
- **Location:** `bundles/base/agents/coordinator.agent.md:16` and `:17`.
- **Evidence:** both sentences stated a limit without the standing permission.
- **Direction:** name the standing permission where each sentence states its limit.
- **State:** `repaired`. Both lines name it, in the source and the installed copy (Task 14; `test_int34_repair_coordinator_limits_name_the_standing_permission` passes). Part (1) differs from the signed **Change** text: it keeps "you do not commit unless asked (the owner may ask)" and adds "or the pull request records the standing permission", because `test_t33_coordinator_carries_every_intent_duty_and_the_owner_decisions` pins the old phrase. The task note records the owner's answer "Yes, keep the phrase" (as relayed to the coder), and the summary lists the deviation. The meaning matches the signed wording, and the signed **Change** line was not rewritten. Not a finding.

**F7 (Nit): the three commit messages do not say which check passed**
- **Location:** commits `697d3a2`, `b7043b0`, `c934c87`.
- **Evidence:** subject lines and attribution only.
- **Direction:** record it in the pull request, or follow the rule on the repair commits.
- **State:** `repaired`, by the second direction, as the signed amendment says. The repair commits `d5bef2a`, `3a916d0`, `90b2c96` and `5ffb10a` name their checks; `ac89829` and `7fe63cb` say documents only, no check run. The three earlier commits are not rewritten; the amendment says the pull request records that.

**F10 (Nit): a line of the signed plan was reworded after both signatures**
- **Location:** `docs/plans/INT-34_PLAN.md:199`, completion checklist.
- **Evidence:** `git diff ac89829..3a916d0 -- docs/plans/INT-34_PLAN.md` shows "(Task 8 step 2 is the owner's run, ...)" changed to "(step 2 of Tasks 8 and 16 is the owner's run, ...)". The line is outside the amendment section and this is not a tick. Under the new procedure (`REVIEW_CYCLE.md:82`) it would make the plan's approval stale. The plan has no version line, so nothing compares it, and the meaning is only widened to Task 16.
- **Direction:** restore the line and say it in a completion note, or have the owner accept it.
- **State:** `open`. The signed round 2 amendment proposes `rejected` ("Findings not repaired"). That is a proposal: the owner decides in the pull request. The line was not changed again (`3a916d0..5ffb10a` removes no line of the plan).

**F11 (Nit): table spacing in the round 2 amendment changed along with its signature, and the new check has no allowance for spacing**
- **Location:** `docs/plans/INT-34_PLAN.md:404-405`; `bundles/base/process/REVIEW_CYCLE.md:82`.
- **Evidence:** `git diff 7fe63cb 90b2c96 -- docs/plans/INT-34_PLAN.md` shows the header and separator lines of the "Findings not repaired" table re-spaced, in the same commit that holds the signature. No word changed. Neither commit nor any note says who or what re-spaced them. Line 82 lists what may differ and spacing is not in it, while the plan's Scope says "any change to the wording does not" leave a signature valid. Had a version id been taken at `7fe63cb`, this check would have called the approval stale. It fails on the cautious side (the agent stops and asks).
- **Direction:** the owner decides whether spacing-only changes leave a signature valid, and the text says so either way. If the editor used for signing re-spaces tables on save (unverified), this would recur.
- **State:** `open`

### Tests

**F8 (Nit): one existing test's description is now out of date**
- **Location:** `test_coordinator_ci_write_is_the_one_standing_exception` in `bundles/base/tests/test_bundle.py`.
- **Evidence:** the name and docstring called the CI line the one standing exception.
- **Direction:** change the wording with the owner's yes, or leave it and say so.
- **State:** `repaired`. Renamed to `test_coordinator_pull_request_write_statements_agree` with a new docstring; no assertion changed (Task 15).

The seven `test_int34_repair_*` tests check that wording is present, not how an agent behaves. No test plan is part of this change.

### Context files

No finding. This revision changes no rule, so `AGENTS.md` needs no change.

## Traceability and real-use evidence

| "We will know when" | Where | Real use |
|---|---|---|
| S1: each answer appears beside its question and the owner saw the change | `bundles/base/rules/core/ask-on-ambiguity.md`, "Instead" | no evidence yet |
| S2: a later change makes the agent say the approval is stale | `REVIEW_CYCLE.md`, "The version signed"; `rules/core/signature-matches-text.md` | no evidence yet |

Both amendments were signed with no **Version to sign** line, including round 2, which was handed over after the round 1 reinstall put the procedure in this copy. So the check has not been exercised. It is not counted as a finding: I could not tell which definitions the sessions involved had loaded.

## Rule exceptions compared

| Line | Compared with | Result |
|---|---|---|
| `coder` (round 2 summary): `build.py --out` and `unzip -d` wrote into `.manifold/scratch/dist/`; nothing refused; otherwise none | diff, `.manifold/scratch/dist/`, guard log | Matches: `int34-r2` is there and nothing from it is committed. The diff removes no existing test line. |
| Main session: none (given in the review brief) | commit log (`7fe63cb`, `90b2c96`, `5ffb10a`), guard log, plan notes | No mismatch found. |
| `planner` (round 2 amendment), and any `coordinator` run | not compared | No line was given to this review and the plan holds none. The `planner` line of round 1 and the author of the F10 edit are still not compared. |

The `coder` round 1 line and the main session's round 1 line were compared in revision 2.

- **Guard log:** 6 lines, the same as at revisions 1 and 2; nothing new.
- **`.manifold/guard-allow.json`:** does not exist.

## Gates run

| Command | Counts | Result |
|---|---|---|
| `python3 bundles/base/tools/build.py --check` | | `lint ok` |
| `.venv/bin/python -m pytest bundles/base/tests -q -p no:cacheprovider` | 2712 passed, 1 skipped | matches the plan's summary |
| `cd server && ../.venv/bin/python -m pytest -q -p no:cacheprovider` | 1146 passed, 5 xfailed, 33 warnings | matches |
| `.venv/bin/python -m pytest tests/live -q -p no:cacheprovider` | 24 passed | matches |
| `.venv/bin/python tools/vendor_web.py --check` | | "vendored files match a fresh build" |
| `install.py --target . --status` (from `.manifold/scratch/dist/int34-r2/manifold-base-0.3.1/`) | 0 lines with `MODIFIED` or `MISSING` | no problem seen |
| `cmp bundles/base/process/REVIEW_CYCLE.md docs/process/REVIEW_CYCLE.md` | | identical |
| Type-check | | not run: none exists |

## CI on the pushed commit

Not checked: no pull request is open and this review did not look for a pushed run.

## Tests run and changed

One test was added in this round, `test_int34_repair_version_commit_is_made_by_the_helping_session`. The plan note records it failing before the change and passing after. I did not rerun it against the old text; the diff shows that the sentence it asserts was added in this range. No existing test changed in `3a916d0..5ffb10a`.

## Could not check

- The owner's own words in chat: "Repair it", the signature and the install confirmation. No output of the owner's install run is recorded for round 2; the `--status` result above is mine.
- Whether each commit was asked for.
- Behavior in real use (both rows above).
- Revision 1's other open points (who typed the intent's `accepted_by`) are unchanged.

## A human decides

This review does not approve or block the change. A human approves, informed by the findings above. This was run 3, the last of the three-run limit. The two open Nits (F10, F11) need the owner's decision in the pull request.

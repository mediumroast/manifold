# INT-34_REVIEW.md

**Phase:** `INT-34_PLAN.md`, whole plan (CP1 and CP2)
**Intent:** INT-34, `intent/INT-34-asking-the-owner.md`
**Commit reviewed:** `c934c871f09f64489986e6aa732142856d83cf36` on `claude/int-34-asking-the-owner` (range `9426e31..c934c87`; no pull request is open)
**Plan version:** **Approved by:** Michael Hay on Jan 1, 2027; no amendment
**Policy used:** `REVIEW.md`, with the prose standard of `docs/process/REVIEW_CYCLE.md`. The second-approver rule in `AGENTS.md` "Review process" does not apply (solo repository).
**Revision:** 1, 2027-01-01 17:59

## Revision log

| Revision | Timestamp | Commit reviewed | What this revision did |
|---|---|---|---|
| 1 | 2027-01-01 17:59 | `c934c87` | First review (run 1) |

## Counts by severity

| Severity | Open | Repaired |
|---|---|---|
| Important | 6 | 0 |
| Nit | 2 | 0 |

Deferred and rejected findings are a human's decision and are counted in the pull request, not here.

## Findings

Line numbers are in `bundles/base`. The installed copies carry the same text, so each finding applies to them too.

### Bugs

**F1 (Important): an amendment approval can never go stale**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:82` (with line 78).
- **Evidence:** line 78 applies the check to **Amendment approved by**. Line 82 lets "review amendment sections, which have their own signature" differ, with no limit to which signature is being checked. So the text an amendment signature covers can be rewritten afterwards and the check still passes. The plan's first open question gave that reason for the plan's own **Approved by** only. This breaks scenario S2 and "any change to the wording does not" leave a signature valid (plan, Scope).
- **Direction:** say that amendment sections are left out only when checking an approval that does not cover them, and say what may differ inside the amendment being checked.
- **State:** `open`

**F2 (Important): a test plan approval goes stale when testing starts, or the reader has to guess**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:78` and `:82`.
- **Evidence:** the procedure covers test plans, but the list of allowed changes is written in plan terms ("task todo markers", "completion checklist ticks"). A test plan changes in other places after approval: the **Todo** line of each case (`templates/PHASE_TEST_PLAN_TEMPLATE.md:110`), its one-line note (`agents/test-coder.agent.md:48`), each manual **Result** line (template line 88), the quality gate ticks and the tester's summary (template lines 128-134). None of these is named. Read strictly, the first tick makes the approval stale, which is what the owner answered should not happen for plans.
- **Direction:** name the test plan's progress marks in the list, or take test plans out of the procedure until the owner decides.
- **State:** `open`

**F3 (Important): the coordinator is told to write the version line and is not allowed to**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:80-81`; `bundles/base/agents/coordinator.agent.md:16`.
- **Evidence:** line 81 sends an agent without a shell (the `planner`) to "the session that has one to write the version line". In the cycle that is often the `coordinator`. Its definition limits its edit tool to four things and says "never edit a plan"; `.manifold/hooks/guard.py` (the `coordinator` branch of `classify_write`, lines 1330-1341) refuses a plan write or an edit of an existing intent other than the delivered status. The version line is none of these.
- **Direction:** decide who writes the line (for example, the shell session only computes the id and the document's author writes it), and say so in one place.
- **State:** `open`

**F4 (Important): the signed version is normally never committed, so the check stops working after cleanup or on another copy**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:80` and `:82-83`.
- **Evidence:** the id is taken first and the version line is added to the file afterwards. The text with that id is therefore not the text that gets committed, unless the same text happened to be committed before the line was added. The stored object is unreachable: git can delete it after about two weeks, and a clone or another machine never has it. The agent then cannot name changed lines or say the approval is stale, only "cannot be checked" (line 83). The owner accepted the plan's second open question on the wording "an id that was never committed", as if that were the unusual case. It is the usual one.
- **Direction:** keep the signed text reachable (for example, commit it before asking, or record something that a committed file can be compared with), or tell the owner plainly that the check is short-lived and local and ask again.
- **State:** `open`

### Security

**F6 (Important): a withdrawal given in chat may never reach the only record later sessions read**
- **Location:** `bundles/base/process/REVIEW_CYCLE.md:101` (with line 100).
- **Evidence:** the grant says "the same yes covers writing that line". For a withdrawal it says only that the line "then reads" withdrawn: not who writes it, nor that the withdrawal covers that write. Line 100 says every other pull request write is asked. If the write is not made (no description go-ahead, or a session without `gh`), the line still reads "allowed", and a later session reads it and pushes.
- **Direction:** say that the withdrawal covers writing the line, who writes it, and what the owner is told if it could not be written.
- **State:** `open`

### Compliance

**F5 (Important): the coordinator's definition now says two things about committing**
- **Location:** `bundles/base/agents/coordinator.agent.md:16` and `:17`.
- **Evidence:** line 16 still reads "you do not commit unless asked (the owner may ask)". Line 17 reads "pushing ... [is] asked for each time" and "Nothing is exempt except the one exception: the CI result line", then ends by exempting commits and pushes under the standing permission. The plan kept the words "the one exception" (Task 5), but the surrounding sentences were not adjusted. An agent could go either way.
- **Direction:** name the standing permission where each of those sentences states its limit.
- **State:** `open`

**F7 (Nit): the three commit messages do not say which check passed**
- **Location:** commits `697d3a2`, `b7043b0`, `c934c87`.
- **Evidence:** `git log --format=%B 9426e31..c934c87` shows subject lines and attribution only. The "Commit structure" rule in `AGENTS.md` asks each message to say which check passed.
- **Direction:** record it in the pull request, or follow the rule on the repair commits.
- **State:** `open`

### Tests

**F8 (Nit): one existing test's description is now out of date**
- **Location:** `test_coordinator_ci_write_is_the_one_standing_exception` in `bundles/base/tests/test_bundle.py`.
- **Evidence:** the plan records this under "Concerns flagged": the name and docstring call the CI line the one standing exception, and there are now two. Its assertions pass.
- **Direction:** change the wording with the owner's yes, or leave it and say so.
- **State:** `open`

The seven new `test_int34_*` tests check that wording is present. They cannot catch F1 to F6. No test plan is part of this change.

### Context files

No finding. `AGENTS.md` carries the new rules and main-session line in its managed block.

## Traceability and real-use evidence

| "We will know when" | Where | Real use |
|---|---|---|
| S1: each answer appears beside its question and the owner saw the change | `bundles/base/rules/core/ask-on-ambiguity.md`, "Instead" | no evidence yet |
| S2: a later change makes the agent say the approval is stale | `REVIEW_CYCLE.md`, "The version signed"; `rules/core/signature-matches-text.md` (see F1, F2, F4) | no evidence yet |

S1's "Must never" (an answer the owner did not give) and S2's (a line to sign during a revision) both have matching sentences.

## Rule exceptions compared

| Line | Compared with | Result |
|---|---|---|
| `coder` (plan summary): `build.py --out` and `unzip -d` wrote into `.manifold/scratch/dist/`; nothing refused; otherwise none | diff, `.manifold/scratch/`, guard log | Matches: the folder holds the `int34` build and nothing from it is committed. The coder's other scratch file, `int34_lines.py`, only reads and prints. |
| Main session: none (given in the review brief) | diff, commit log, guard log, plan notes | No mismatch found. The plan records that it edited two test lines and two guide lines after the owner's yes, as relayed. |
| `planner`, and any `coordinator` run | not compared | No line was given to this review and the plan holds none. |

- **Guard log:** 6 lines. The last two (2027-01-01 20:08Z, main session, this worktree) are refusals: a redirect into a scratchpad file and a `cat` of a probe `.env` file. They are earlier than the base commit (00:28Z on Jan 2) and look like probes from INT-32 work, so I did not count them against INT-34. I could not confirm which task that session was on.
- **`.manifold/guard-allow.json`:** does not exist.

## Gates run

| Command | Counts | Result |
|---|---|---|
| `python3 bundles/base/tools/build.py --check` | | `lint ok` |
| `.venv/bin/python -m pytest bundles/base/tests -q` | 2705 passed, 1 skipped | matches the plan's summary |
| `cd server && ../.venv/bin/python -m pytest -q` | 1146 passed, 5 xfailed, 33 warnings | matches |
| `.venv/bin/python -m pytest tests/live -q` | 24 passed | matches |
| `.venv/bin/python tools/vendor_web.py --check` | | "vendored files match a fresh build" |
| `install.py --status --target .` (from `.manifold/scratch/dist/int34/`) | 28 ok, 0 MODIFIED or MISSING | Task 8 acceptance holds |
| `cmp` of the five changed guide, process and template files with their `docs/` copies | 5 identical | |
| Type-check | | not run: none exists |

## CI on the pushed commit

Not checked: no pull request is open and this review did not look for a pushed run.

## Tests run and changed

No bug fix, so no failing-first evidence is due. Two existing lines in `bundles/base/tests/test_bundle.py` changed:

- `test_ask_rule_requires_self_contained_asks_for_coordinator`: `"coordinator" in rule["applies_to"]` became `rule["applies_to"] == ["all"]`. Needed by Task 1; the new assertion is stricter.
- `test_rendered_instructions_name_the_review_cycle_and_the_pull_request_template_where_they_ship`: the review-loop line is now picked by how it starts, not by being the only line naming `REVIEW_CYCLE.md`. Needed because Tasks 3 and 5 add such lines; the later assertions on that line are unchanged.

The approval is recorded in the Task 1 note: the owner was asked "May I make both one-line test edits here myself?" and answered "Yes, edit both", as relayed to the coder.

## Could not check

- The owner's own words in chat: the approvals for the test edits, the guide lines and the install, and the answers recorded in the intent and plan.
- Who typed the intent's `accepted_by`. It is filled without the quotes its instruction says to keep; it still reads as a plain string.
- Whether each of the three commits was asked for.
- Behavior in real use (both rows above).

## A human decides

This review does not approve or block the change. A human approves, informed by the findings above.

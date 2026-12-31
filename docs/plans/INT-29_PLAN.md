# INT-29_PLAN.md

**Approved by:** Michael Hay on Dec 30, 2026
**Instructions:** read the whole plan, then replace the whole slug above, brackets included, with your name and the date. An agent leaves it as it is; the coder will not start while it holds a slug.
**Status:** implemented
**Delivered by:** #47
**Source intent:** INT-29, `intent/INT-29-process-friction.md`

## Objective

The coordinator can write the pull request description it is told to write. The description is shorter and holds commit facts for the final commit only, a human confirms CI with one tick, the guard log is compared once per pull request, re-reviews and plans are shorter, and the light path covers any solo-repository change the owner judges alters no behavior.

## Scope

**In scope:** what INT-28 (`#46`) did not already change, in the guard, process documents, templates, agents and rules under `bundles/base/`, their tests, this repository's `REVIEW.md`, and this repository's own install. Ships in bundle 0.4.0.

Already done by INT-28 and not planned again: signatures by severity (so a Nit-only pull request needs no **Amendment approved by**), checkpoint size, one review and one acceptance tick per pull request, small repairs and the closing revision.

**Constraints:** A human keeps the final say: no agent signs, ticks, approves, moves a pull request out of draft or merges. Independent review stays: the reviewer is never the writer or the repairer and never approves. Held-out scenarios stay with the quality side. Secrets, commit hooks and the staging rule stay. Plan approval stays: the coder does not start a plan whose **Approved by** is a slug. Every Important finding still gets a human decision, and CI of the exact head commit is still confirmed by a human. The guard and the breach record stay: lighter means a smaller ritual, not less enforcement; any widening of what the coordinator may write is the owner's choice and recorded in `.manifold/guard-allow.json` or the guard itself. Team repositories keep their second approver. Builds on INT-21, INT-22, INT-26, INT-27 and INT-28; adjusts INT-22, INT-26 and INT-27, contradicts none unless the owner says so. Both flavors from one source, deterministic build, standard library only for any script; shipped text generic and concise. No outward action without the owner: editing a live pull request, the ruleset or the workflow needs the owner's go-ahead.

**Out of scope:**

- The reviewer's passes and severity definitions; the ruleset, required review count and CI workflows.
- Version bump, release, merging; Phase 4's plan and pull requests.
- INT-31, INT-32, INT-34, INT-38.
- A guard rule that limits which `gh pr edit` flags an agent may use (today it limits none).
- `tests/live/` protocol text that names the file inventory (follow-up for the next live run).

**Needs from other repositories:** None.

**Provides to other repositories:** None.

## Concerns flagged

1. **Existing tests pin the old behavior.** The owner must allow the edits listed under Open question 1 before the coder makes them.
2. **The new guard route widens the scratch gap.** The coordinator gets one `.md` file name in scratch. A shell could run that file (`bash <file>`), which the guard does not read. The task records this in the guard's list of residual gaps. Every other agent can already write any scratch file.
3. **Readings of the intent, to correct at approval if wrong.** "One confirmation per pull request" is the existing **Human confirmation** line, so only **Confirmed by** goes. The standing permission to write the CI result line stays; it is itself a go-ahead of the owner's.
4. **No real-use evidence in this pull request.** The guard and agents that run are the installed copies of the project directory, so the new route is first used after merge. Until then report S1 and S4 as "no evidence yet"; this pull request's description follows the old process.

## Prerequisites

- [x] INT-29 accepted; its six questions answered (Dec 30, 2026).
- [x] INT-28 merged (`d3eb342`).
- [x] The owner answers the open questions below (Dec 30, 2026).

## File inventory

| Path                                                                                                                         | Action | Reason                                                           |
| ---------------------------------------------------------------------------------------------------------------------------- | ------ | ---------------------------------------------------------------- |
| `bundles/base/hooks/guard.py`                                                                                                | MODIFY | the description route                                            |
| `bundles/base/process/REVIEW_CYCLE.md`, `bundles/base/process/BREACH_PROCEDURE.md`, `bundles/base/HOWTO.md`                  | MODIFY | the rules and the guide                                          |
| `bundles/base/templates/PULL_REQUEST_TEMPLATE.md`, `REVIEW_PLAN_TEMPLATE.md`, `PHASE_PLAN_TEMPLATE.md`, `REVIEW_TEMPLATE.md` | MODIFY | shorter documents                                                |
| `bundles/base/agents/{coordinator,reviewer,planner,coder,test-planner}.agent.md`                                             | MODIFY | behavior                                                         |
| `bundles/base/rules/core/rule-exceptions-line.md`, `stay-in-scope.md`, `REVIEW.md`                                           | MODIFY | keep the text consistent                                         |
| `bundles/base/tests/test_guard.py`, `test_bundle.py`                                                                         | MODIFY | pin the new behavior                                             |
| `.manifold/hooks/guard.py`, `.claude/agents/*`, `docs/process/*`, `docs/templates/*`, `AGENTS.md`, `.manifold/manifest.json` | MODIFY | installed copies, written only by `install.py`, run by the owner |

## Tasks

> **Instructions for the coder:**
> Work the checkpoint's tasks in order. For each: read the named files, make the change, run the acceptance check, mark `[x]` and add a one-line note (what changed, command, result). Block with `[~]`. Stop at the end of the checkpoint with the gates and real counts.
>
> New tests are named `test_int29_*`, assert the phrases their task quotes (both flavors for agents, as `test_int28_coder` does) and fail before the change. Run with `.venv/bin/python -m pytest bundles/base/tests -q -k int29`. Edit an existing test only if Open question 1 names it and is answered yes; if any other test breaks, stop and ask.

### CP1 — Less friction, in one pull request

### Task 1 — Allow the coordinator to write the description body file

**Files:** `bundles/base/hooks/guard.py`, `bundles/base/tests/test_guard.py`
**Action:** MODIFY
**Change:**

1. Add `PR_BODY_RE`, matching exactly `^\.manifold/scratch/pr-body-[0-9]+\.md\Z` against the checkout-relative path.
2. In `judge_write`, let the `coordinator` write a path that matches it (Write or Edit). Change nothing for any other agent or path.
3. Name `.manifold/scratch/pr-body-<pr number>.md` in the coordinator's `allowlist_message`, keeping the words `failures` and `INT-`.
4. In the module docstring, state the allowance under rule 2 and add the run-it-as-a-script gap under "Residual gaps".

Make no shell-rule change: `gh pr edit <n> --body-file <file>` already passes `classify_bash`.
**Acceptance:** tests `test_int29_*` show: allowed for the coordinator, `pr-body-7.md`, new or existing, also in a linked worktree; refused for `pr-body-7.py`, `pr-body-x.md`, `scratch/sub/pr-body-7.md`, `docs/pr-body-7.md`, a `pr-body-7.md` symlink to a source file, and the reviewer writing `pr-body-7.md`; `classify_bash("gh pr edit 7 --body-file .manifold/scratch/pr-body-7.md")` is allowed, and `gh pr view 7 --json body > f` stays refused. `.venv/bin/python -m pytest bundles/base/tests/test_guard.py -q` has 0 failures.
**Todo:** [x]
Note: `guard.py` has `PR_BODY_RE`, the coordinator route, the message and the docstring (rule 2 and the run-as-script gap); `test_int29_*` added (10 of 13 failed before the change); `.venv/bin/python -m pytest bundles/base/tests/test_guard.py -q`: 1811 passed.

---

### Task 2 — Write the lighter rules in the process documents and the guide

**Files:** `bundles/base/process/REVIEW_CYCLE.md`, `bundles/base/process/BREACH_PROCEDURE.md`, `bundles/base/rules/core/rule-exceptions-line.md`, `bundles/base/HOWTO.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:**

1. **The ready check:** three numbered lines: review of the final commit; each finding has a decision; CI of that exact commit read and ticked. Approval "follows the `Review process` section of `AGENTS.md`" becomes a sentence under them, with the Approve-review sentence. Keep the delivered-status exception.
2. **CI:** the tick is the only CI confirmation and names the full hash; remove **Confirmed by** from "Where each fact is recorded", "Human fields and slugs" and the ready check. CI is read for the final commit, not for every push. A later push voids the tick: the line is rewritten with the new hash, unticked. A run for an older commit is not the result.
3. **Description route:** the coordinator writes the body to `.manifold/scratch/pr-body-<n>.md` and runs `gh pr edit <n> --body-file` on it. It asks the owner once per pull request and records `**Description updates:** allowed by the owner, in chat, <date>` in the description (Open question 2). The go-ahead covers the body only.
4. **Exceptions check:** once per pull request the `reviewer` compares all its agents' "Rule exceptions" lines; the `coordinator` compares only where the guard log shows a refusal, or where there is no review. In `BREACH_PROCEDURE.md` change "Who and when" to match, keeping after-the-run for work with no pull request; entries stay append-only, one per rule per run. Make the same change in the rule's `## Instead`.
5. **Re-review:** it covers the open findings and the diff since the last reviewed commit. A pull request with no Important finding may have a short review file that fits on a page; it names the final commit and deletes no finding.
6. **Light path:** rename the section "Light path for changes that alter no behavior". Solo repository only; any change that the human who ticks judges alters no behavior (drop "only text" and the "never code, rules, agent permissions, hooks or tests" bullet); keep the diff, the review, the three lines, CI and the tick; an Important finding takes the full route. Make "Which route" match. Leave the small-repair definition as it is.
7. **Guide:** make `HOWTO.md` say the same in its agent table, step 11, step 12, the human gates and "A rule broken that nothing refused".

**Acceptance:** `test_int29_cycle` and `test_int29_howto` pass, asserting: `Light path for changes that alter no behavior`, `once per pull request`, `gh pr edit`, `.manifold/scratch/pr-body-`, `short review`; three numbered ready-check lines; no `Confirmed by` in `REVIEW_CYCLE.md` or `HOWTO.md`.
**Todo:** [x]
CP1 gates (Tasks 1 to 7 done, Task 8 open): `build.py --check` lint ok; bundle tests 2297 passed, 1 skipped; server tests 1146 passed, 5 xfailed; `tests/live` 24 passed; `vendor_web.py --check` matches. `test_int29_cycle`, `test_int29_howto` and `test_int29_pr_template` were not run before their change; `git show HEAD:` shows the old text lacks what they assert.
Note: rules written in `REVIEW_CYCLE.md` (new section "The pull request description"), `BREACH_PROCEDURE.md`, the rule's `## Instead` and `HOWTO.md`; the line "Confirmed by the owner (Michael Hay), 2026-11-03." reworded so the acceptance holds. `-k "int29 and (cycle or howto)"`: passes; full bundle run at that point 2292 passed, 1 skipped, 1 failed (`test_ci_confirmation_is_the_line_and_the_tick_in_every_place`, updated in Tasks 3 and 4). Edited with the owner's yes (Open question 1): `test_review_cycle_defines_slug_rule_and_approve_review` (three lines), `test_review_cycle_names_homes_levels_and_light_path` (new heading, "alters no behavior" for "never code"), `test_review_cycle_round2_repairs` (heading, docstring), `test_int30_review_exception_is_narrow_wherever_it_is_stated` (heading).

---

### Task 3 — Cut the pull request template to five sections

**Files:** `bundles/base/templates/PULL_REQUEST_TEMPLATE.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Replace the sections with these five, in order, keeping "Delete these comments" and the draft rule in the top comment:

1. `## What and why`: the reason, plan and intent lines, and the **Description updates** line.
2. `## Final commit`: written once, when the final commit is known: full hash; review file, revision and counts in one line; gates table; numbered CI runs for that hash; "Rule exceptions" in one line pointing to the review file; could not check and follow-ups.
3. `## What remains for you`: the only **Instructions** block (changed files, CI: open each run and tick only if all are `completed` and `success`, findings, then step `4. GitHub's Approve review` as now); the box `I accept all tasks of this pull request`; one "what to check" line per changed file; `- [ ] CI of commit <full hash> is green`; `- [ ] Findings: decisions below`.
4. `## Decisions for you`: the one table; findings are not repeated elsewhere.
5. `## Ready check`: one sentence saying each State cell is `met` (with evidence) or `missing` and a human edits none; three rows; the approval sentence; the delivered-status exception sentence; the **Human confirmation** slug, "only a human".

Remove the **Confirmed by** line, the severity table, "Checkpoints done" and the other **Instructions** blocks. Keep the comment that points to "Where each fact is recorded" and the words "accept all".
**Acceptance:** `test_int29_pr_template` passes: the `## ` headings are exactly those five, `**Instructions:**` appears once, exactly one `<Insert` slug, three ready-check rows.
**Todo:** [x]
Note: template rewritten with the five sections; `test_int29_pr_template` added and passes (`-k "pr_template or pull_request or templates_carry"`: 18 passed). Edited with the owner's yes: `test_pull_request_template_has_every_section_in_the_order_of_the_intent` (five headings, no severity table or **Confirmed by**), `test_pr_template_has_visible_instructions_and_one_slug_shape` (one slug, one block), `test_ci_confirmation_is_the_line_and_the_tick_in_every_place` and `_ci_confirmation_places` (the tick is the one act; its coordinator part passes after Task 4).

---

### Task 4 — Give the coordinator the description route and the once-per-pull-request check

**Files:** `bundles/base/agents/coordinator.agent.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:**

1. "Operating rules": add the body file to the things `edit` is for; say a description update is covered by the once-per-pull-request go-ahead, while push, open, comment and issue are still asked each time.
2. Add `## The pull request description`: read the body with `gh pr view <n> --json body,headRefOid`; ask for the go-ahead if the **Description updates** line is absent, and record it; Write `.manifold/scratch/pr-body-<n>.md`; run `gh pr edit <n> --body-file .manifold/scratch/pr-body-<n>.md` with no other flag. Keep every human tick and human field exactly as read; never add one. Without a yes, show the text and write nothing.
3. "CI of the exact commit" and "Ready check": use the new sections and three lines; read CI for the final commit; drop **Confirmed by**; after a later push rewrite the CI box with the new hash, unticked. Keep the standing permission for that line.
4. "Watching the guardrails": pass every "Rule exceptions" line to the reviewer; compare yourself only where the guard log shows a refusal, or where no review happens (for example the `quality` profile); still record every breach the review finds and your own.

**Acceptance:** `test_int29_coordinator` passes in both flavors, asserting: `--body-file`, `once per pull request`, `**Description updates:**`, `only where the guard log shows a refusal`, and no `Confirmed by`.
**Todo:** [x]
Note: operating rules, new "## The pull request description", CI section, ready check (three lines) and guardrails rewritten; `gh pr view --help` and `gh pr edit --help` checked (gh 2.86.0); `test_int29_coordinator` added (failed before, passes); full bundle run: 2295 passed, 1 skipped. Edited with the owner's yes: `test_coordinator_never_fills_a_slug_and_treats_one_as_missing` (CI section now asserts the numbered sub-lines, `unticked` and `completed` instead of **Instructions** and a slug).

---

### Task 5 — Make the reviewer compare exceptions once and re-review briefly

**Files:** `bundles/base/agents/reviewer.agent.md`, `bundles/base/templates/REVIEW_PLAN_TEMPLATE.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:**

1. In the reviewer's "Inputs" and "Report": take every "Rule exceptions" line of the pull request's agents and compare them once with the diff, commit log, `.manifold/guard-log.jsonl` (including `exception-used` lines) and `.manifold/guard-allow.json` entries with their `granted_by`.
2. Add the re-review scope (open findings and `git diff <last reviewed commit>..HEAD`) and the short review file, to the agent and to the template comment. The short form omits only sections that would be empty; it keeps the header, counts, findings, gates, "Rule exceptions compared" and "A human decides".
3. In the compliance pass, replace "in the plan's file inventory" with "named on a task's **Files** line (an older plan's file inventory also counts)".

**Acceptance:** `test_int29_reviewer` passes in both flavors, asserting: `short review`, `since the last reviewed commit`, `exception-used`, `Files** line`.
**Todo:** [x]
Note: reviewer compares all "Rule exceptions" lines once (Inputs item 5, Report), re-review scope and short review added to the agent and the template comment, compliance pass names the **Files** lines; `test_int29_reviewer` added (failed before, passes); `-k "int29_reviewer or int28 or reviewer or review_plan"`: 197 passed.

---

### Task 6 — Lean the plan template and keep one record per task

**Files:** `bundles/base/templates/PHASE_PLAN_TEMPLATE.md`, `bundles/base/templates/REVIEW_TEMPLATE.md`, `REVIEW.md`, `bundles/base/rules/core/stay-in-scope.md`, `bundles/base/agents/{planner,coder,test-planner}.agent.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:**

1. Plan template: delete `## File inventory`; in the comments of the Needs, Provides and `## Prerequisites` sections say to delete each when there is nothing outstanding; remove "Files changed" and "Verification evidence" from the completion summary.
2. Planner: drop "File inventory" from the section list; omit empty Needs, Provides and Prerequisites.
3. Coder: startup step 1 and the small-repair step 8 name the tasks' **Files** lines instead of the file inventory; the task report names the task and points to its note without copying it; the completion summary matches the template.
4. Test planner: the test surface is the tasks' **Files** lines.
5. `REVIEW_TEMPLATE.md`, `REVIEW.md`, the rule's `## Enforce`, the plan template and the `REVIEW_CYCLE.md` and `HOWTO.md` mentions: replace "file inventory" the same way.

**Acceptance:** `test_int29_lean_plan` passes (no `## File inventory` in the template; `delete` for the three optional parts; coder asserts `points to its note`), and `grep -rniE "file inventory" bundles/base --include="*.md"` shows only the reviewer's "older plan" clause and `MODELS.md`.
**Todo:** [x]
Note: plan template, planner, coder, test-planner, `REVIEW_TEMPLATE.md`, `REVIEW.md`, the rule's `## Enforce`, `REVIEW_CYCLE.md` and `HOWTO.md` changed; `test_int29_lean_plan` added (failed before, passes); full bundle run 2297 passed, 1 skipped; the grep shows only the reviewer's "older plan" clause and `MODELS.md`.

---

### Task 7 — Build the bundle and dry-run the install

**Files:** `.manifold/scratch/dist/` (git-ignored)
**Action:** CREATE
**Change:** Run `python3 bundles/base/tools/build.py --out .manifold/scratch/dist`, `unzip -o -d .manifold/scratch/dist .manifold/scratch/dist/manifold-base-0.3.1.zip` (use the version the build prints), then `python3 .manifold/scratch/dist/manifold-base-<version>/install.py --target .` without `--apply`. Do not apply: it replaces the guard and agent definitions that constrain the agent. Commit the sources when the owner asks, before Task 8.
**Acceptance:** the dry run lists UPDATE for `.manifold/hooks/guard.py` and each changed agent, template and process document, and no conflict.
**Todo:** [x]
Note: `python3 bundles/base/tools/build.py --out .manifold/scratch/dist` (lint ok, version 0.3.1), unzip, `install.py --target .` without `--apply`: UPDATE for `.manifold/hooks/guard.py`, 7 agents, 4 templates, 3 process documents and the `AGENTS.md` block; no conflict; "nothing was written".

---

### Task 8 — Owner: install the new guard and agents here

**Files:** the installed copies in the File inventory
**Action:** MODIFY
**Change:** One owner task. The coder gives the full paths in chat.

1. Read `git diff origin/main -- bundles/base/hooks/guard.py`.
2. In a terminal at this worktree's root, run the Task 7 install command with `--apply` and without `--force`.
3. Tell the coder it ran.

The coder then verifies and, when asked, commits the installed copies separately from the sources.
**Acceptance:** `python3 .manifold/scratch/dist/manifold-base-<version>/install.py --target . --status` shows no `MODIFIED` or `MISSING`; `cmp bundles/base/hooks/guard.py .manifold/hooks/guard.py` prints nothing.
**Rollback:** `git checkout -- .manifold/hooks/guard.py .manifold/manifest.json .claude/agents docs/process docs/templates AGENTS.md` before the commit (the owner runs it); after it, revert the commit.
**Todo:** [x]
Note: the owner ran the install with `--apply`; the coder did not. Verified after it: `install.py --target . --status` (manifold 0.3.1, profile build) shows every file `ok`, none `MODIFIED` or `MISSING`; `cmp bundles/base/hooks/guard.py .manifold/hooks/guard.py` prints nothing. Sources are committed as `60c41f5`; the installed copies are not committed yet.

---

**Verification:** `python3 bundles/base/tools/build.py --check` prints `lint ok`; `.venv/bin/python -m pytest bundles/base/tests -q` has 0 failures; Task 8's two checks hold.

## Completion checklist

- [x] All tasks marked [x] by the coder
- [x] `python3 bundles/base/tools/build.py --check` passes clean
- [x] `.venv/bin/python -m pytest bundles/base/tests -q` passes clean
- [x] No [~] blocked items outstanding
- [ ] Level aimed at: mergeable
- [x] Summary note added by the coder below this line

**Coder summary (CP1).**

- **Deviations from the plan:** (1) `REVIEW_CYCLE.md`'s closing line "Confirmed by the owner (Michael Hay), 2026-11-03." was reworded to "The owner (Michael Hay) confirmed this on 2026-11-03.", so Task 2's acceptance holds. (2) `test_int29_cycle`, `test_int29_howto` and `test_int29_pr_template` were not run before their change; `git show HEAD:` showed that the old text lacked what they assert. The other new tests failed before their change. (3) The only existing tests edited are those of Open question 1, listed in the task notes.
- **Gates run** (after the install, sources at `60c41f5`): `build.py --check`: lint ok. Bundle tests: 2297 passed, 1 skipped. Server tests: 1146 passed, 5 xfailed, 33 warnings. `pytest tests/live -q`: 24 passed. `tools/vendor_web.py --check`: vendored files match a fresh build.
- **Rule exceptions:** none.
- **Deferred and follow-ups:** There is no real-use evidence for the description route or the single exceptions check yet (concern 4). `tests/live/` text that names the file inventory is for the next live run (out of scope).
- **Not done here:** review, pull request, and committing the installed copies.

**Coder summary (review amendment, round 1).** This is newer than the CP1 summary above.

- **Done:** Task 9 (`F1`, `F5`, `F6`), the `F3` small repair in `bundles/base/README.md` and `bundles/base/INSTALL.md`, and Task 10 (installed by the owner). `F2` rejected, `F4` and the unlisted Nit deferred, as in the amendment's table. Deviations: none.
- **Gates run** (after the second install, on the uncommitted tree): `build.py --check`: lint ok. Bundle tests: 2298 passed, 1 skipped. Server tests: 1146 passed, 5 xfailed, 33 warnings. `pytest tests/live -q`: 24 passed. `tools/vendor_web.py --check`: vendored files match a fresh build.
- **Rule exceptions:** none.
- **Not done here:** commit, re-review and pull request.

| Seed                     | Where it is met                                                                     |
| ------------------------ | ----------------------------------------------------------------------------------- |
| S1 coordinator can do it | Tasks 1 and 4; `guard.py` `judge_write`, coordinator "The pull request description" |
| S2 no stale facts        | Task 2 items 2 and 3; template "Final commit"                                       |
| S3 shorter description   | Task 3                                                                              |
| S4 one exceptions check  | Tasks 2, 4 and 5; `BREACH_PROCEDURE.md` "Who and when"                              |
| S5 short review          | Tasks 2 and 5                                                                       |
| S6 fewer fields          | Tasks 2 and 3                                                                       |

## Open questions

1. **May the coder edit these existing tests in `bundles/base/tests/test_bundle.py`?** Why: each asserts behavior your answers change, and the rules forbid editing a test without your yes. Consequence: without it the plan cannot pass. Recommendation and default: yes, only these, each recorded in the task note; no edit until you answer. **Answer:** yes, those eight only (owner, Dec 30, 2026, in chat).

| Test                                                                                                      | What it asserts now that becomes wrong           |
| --------------------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| `test_pull_request_template_has_every_section_in_the_order_of_the_intent`                                 | ten sections, a severity table, **Confirmed by** |
| `test_pr_template_has_visible_instructions_and_one_slug_shape`                                            | two slugs, four **Instructions** blocks          |
| `test_ci_confirmation_is_the_line_and_the_tick_in_every_place` (and its helper `_ci_confirmation_places`) | CI confirmation is the line and the tick         |
| `test_coordinator_never_fills_a_slug_and_treats_one_as_missing`                                           | the CI section holds **Instructions** and a slug |
| `test_review_cycle_defines_slug_rule_and_approve_review`                                                  | four numbered ready-check lines                  |
| `test_review_cycle_names_homes_levels_and_light_path`                                                     | the old light-path heading and "never code"      |
| `test_review_cycle_round2_repairs`                                                                        | the old light-path heading                       |
| `test_int30_review_exception_is_narrow_wherever_it_is_stated`                                             | splits on the old light-path heading             |

2. **May a later coordinator session rely on the recorded go-ahead line?** Why: you chose one go-ahead per pull request, and a new session cannot see the earlier chat. Consequence: relying on it means anyone who can edit the description could add the line; not relying means one ask per session. Recommendation and default: rely on it, for body updates only. **Answer:** rely on it, for body updates only (owner, Dec 30, 2026, in chat).
3. **Does the once-per-pull-request go-ahead also apply in a team repository?** Why: the intent rules out any weakening for a team, and today every write is asked each time. Consequence: limiting it to solo keeps team repositories unchanged and adds one condition to Tasks 2 and 4. Recommendation and default: apply to both, since no signature, tick or approval is removed. **Answer:** apply to both (owner, Dec 30, 2026, in chat).

## Review amendment (round 1)

**Source:** `docs/plans/INT-29_REVIEW.md`, revision 1 (commit `a8b6ba9`)
**Amendment approved by:** Michael Hay on Dec 30, 2026
**Instructions:** read this amendment, then replace the whole slug above, brackets included, with your name and the date. The planner and every other agent leave it as it is; the coder will not run the repairs while it holds a slug.

### Repairs to CP1

The owner asked for at most two tasks, so one task answers `F1`, `F5` and `F6`. `F3` is a small repair with no task: the coder also makes `bundles/base/README.md` line 86 and `bundles/base/INSTALL.md` line 91 say that the `reviewer` compares the lines and the `coordinator` only on a guard-log refusal or without a review, and names both files in its report.

### Task 9 — Close the three gaps in the lighter process

**Source:** `INT-29_REVIEW.md F1`, `F5`, `F6`
**Files:** `bundles/base/process/REVIEW_CYCLE.md`, `bundles/base/process/BREACH_PROCEDURE.md`, `bundles/base/rules/core/rule-exceptions-line.md`, `bundles/base/HOWTO.md`, `bundles/base/agents/{reviewer,coordinator}.agent.md`, `bundles/base/templates/REVIEW_PLAN_TEMPLATE.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:**

1. `F1`, in every file above that states the exceptions check: each line is still compared once per pull request, and every review revision covers the lines of all runs not yet compared (the last revision is the check "at the end"). Say that when there is no coordinator, the `reviewer` takes the `coder` and `bug-coder` lines from the plan's notes and completion summary and the other lines from the reports the owner gives it, and lists a line it cannot get as "not compared".
2. `F5`, in the coordinator's "The pull request description": just before `gh pr edit`, read the description again with the step 1 command and check that no human tick or field changed since the first read; if one did, rewrite the body file from the new text and check again.
3. `F6`, in "Light path for changes that alter no behavior" in `REVIEW_CYCLE.md`: a code Nit in a light-path change is deferred or rejected, or the change takes the full route.

**Acceptance:** new `test_int29_review_repairs` fails before the change and passes after, asserting `not yet compared` (cycle, breach procedure, rule, guide, template, reviewer and coordinator in both flavors), `when there is no coordinator` (cycle, reviewer), `read the description again` and `no human tick or field` (coordinator), and `deferred or rejected, or the change takes the full route` (light path section). No existing test is edited. `python3 bundles/base/tools/build.py --check` prints `lint ok`; `.venv/bin/python -m pytest bundles/base/tests -q` has 0 failures.
**Todo:** [x]
Note: `F1`, `F5` and `F6` repaired in the files named above; `F3` small repair in `bundles/base/README.md` (line 86) and `bundles/base/INSTALL.md` (line 91). `test_int29_review_repairs` added: before the change `-k int29_review_repairs` gave 1 failed, after it 1 passed. `build.py --check`: lint ok; bundle tests: 2298 passed, 1 skipped; server tests: 1146 passed, 5 xfailed, 33 warnings; `tests/live`: 24 passed; `vendor_web.py --check`: matches. No existing test edited; guard unchanged.

---

### Task 10 — Owner: install the repaired text here

**Source:** `INT-29_REVIEW.md F1`, `F5`
**Files:** installed copies under `.claude/agents/`, `docs/process/`, `docs/templates/`, `AGENTS.md`, `.manifold/manifest.json`
**Action:** MODIFY
**Change:** One owner task, because the install replaces agent definitions (as in Task 8; the guard is unchanged).

1. The coder builds and dry-runs as in Task 7 and gives the full `--apply` command in chat.
2. The owner runs it at this worktree's root, without `--force`, and tells the coder.

**Acceptance:** `install.py --target . --status`, run from the new build, shows no `MODIFIED` or `MISSING`.
**Rollback:** as in Task 8.
**Todo:** [x]
Note: the owner ran the install with `--apply`; the coder did not. Verified after it: `install.py --target . --status` from the new build (manifold 0.3.1, profile build) shows every file `ok`, none `MODIFIED` or `MISSING`; `cmp bundles/base/hooks/guard.py .manifold/hooks/guard.py` prints nothing. The installed copies are not committed yet. Before the run, the coder's part: build and unzip into `.manifold/scratch/dist` (0.3.1), `install.py --target .` without `--apply`: UPDATE for 7 agents, `REVIEW_PLAN_TEMPLATE.md`, `REVIEW_CYCLE.md`, `BREACH_PROCEDURE.md`, `HOWTO.md` and the `AGENTS.md` block; `guard.py` already up to date; no conflict; "nothing was written".

**Verification:** Task 9's two gates and Task 10's status check hold.

**Findings not repaired:**

| Finding              | End      | Reason                                                                                                                                                              |
| -------------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `F2`                 | rejected | The owner chose to rely on the recorded go-ahead line, for body updates only (Open question 2; owner, Dec 30, 2026, in chat). Write the reason in the pull request. |
| `F4`                 | deferred | Owner, Dec 30, 2026, in chat; the guard is not changed in this pull request.                                                                                        |
| Unlisted counted Nit | deferred | Owner, Dec 30, 2026, in chat.                                                                                                                                       |

**Open questions:** None.

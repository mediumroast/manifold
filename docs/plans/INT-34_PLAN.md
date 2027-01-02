# INT-34_PLAN.md

**Approved by:** Michael Hay on Jan 1, 2027
**Instructions:** read the whole plan, then replace the whole slug above, brackets included, with your name and the date. An agent leaves it as it is; the coder will not start while it holds a slug.
**Status:** implemented
**Delivered by:** #51
**Source intent:** INT-34, `intent/INT-34-asking-the-owner.md`

## Objective

Agents ask open questions in chat, one at a time, and record the answers in the document. A signature is asked for with the file, the line and the version of the text, and an agent says when the text has changed since. The owner can let agents commit and push on one named pull request.

## Scope

**In scope:** rule, agent, process, template and guide text in `bundles/base`, its tests, and this repository's installed copies. One pull request.

Constraints: "The document stays the record; chat is only where the answer is given." "An agent records an answer in the person's words and never writes an approval." "Works in clients with and without question buttons." "A standing permission is narrow (one named pull request) and can be withdrawn."

The owner's answers in the intent bind the text:

- One at a time, with "accept all", applies to questions asked in chat. The pull request's "Decisions for you" table stays.
- The standing permission covers commits and pushes on the branch of one named pull request, is recorded in it, can be withdrawn at any time, and never covers ticking, signing or merging.
- Status, "delivered by" and signature lines leave a signature valid; any change to the wording does not.

**Out of scope:**

- Approving in a web page (INT-24); the pull request description's layout (INT-29); lean agent context (INT-38).
- Version, release, merging.
- Guard or script changes: checking a signature's version and the standing permission are instructions only.

## Concerns flagged

- **Instructions only.** Nothing blocks an agent that skips the version check or pushes without the permission.
- **The permission line can be forged** by anyone who can edit the pull request description, as the "Description updates" line already can. Agents write it only after the owner's yes in chat.
- **The planner has no shell,** so it cannot compute a version. The session that hands the line to the owner does (Task 3).
- **One existing test's docstring goes out of date.** `test_coordinator_ci_write_is_the_one_standing_exception` calls the CI line "the one standing exception". Its assertions still hold (the CI line stays the one pull request write made without asking), so it is not edited.

## Open questions

All three are answered; the tasks follow the answers.

1. **After you approve a plan, the coder ticks its tasks and adds notes, and a later amendment adds a section. Do those leave your approval valid?** Your answer named status, "delivered by" and signature lines only, so read strictly the first tick makes the approval stale. Recommendation and default: yes; task markers, completion notes and summary, completion checklist ticks, and amendment sections (which have their own signature) do not count. Who: the owner. Answer: Yes, it stays valid (Jan 1, 2027, in chat).
2. **What identifies the version you sign?** Recommendation and default: git's content id of the file (`git hash-object -w <file>`), which needs no commit. Git may delete an id that was never committed after about two weeks; the agent then says it cannot check and asks you. The alternative, a commit hash, needs a commit before every signature. Who: the owner. Answer: Yes, content id (Jan 1, 2027, in chat).
3. **Does your yes to the standing permission also cover writing its one line into the pull request description, if you have not allowed description updates?** Recommendation and default: yes, that line only. Who: the owner. Answer: Yes, that line (Jan 1, 2027, in chat).

## Prerequisites

- [ ] The plan is approved.
- [ ] `.venv` exists (`AGENTS.md`, "Install").

## Tasks

> **Instructions for the coder:**
> Work one checkpoint at a time, tasks in the order listed. For each task: read the named files first, implement the described change, run the verify command and the task's acceptance check, then update the todo marker `[ ]` → `[x]` and add a one-line completion note directly beneath the task header: what changed, the command run, the result. At the end of a checkpoint run its Verification, report the gates with command and real counts, and stop until told to continue. If a task is blocked, mark it `[~]` with a note and surface it immediately. A task marked `[-]` is dropped. When all tasks are complete, fill in the completion summary.
>
> Both checkpoints go into one pull request; they are stops. CP2 is a single owner task. Edit only under `bundles/base` until Task 8. Edit no existing test without the owner's yes: if one fails, stop and name it. Keep the added text short: it is read by every agent.

"Bundle tests pass" means `.venv/bin/python -m pytest bundles/base/tests -q` passes. New tests go in `bundles/base/tests/test_bundle.py` and are named `test_int34_*`.

### CP1 — Rules, agents, templates and guide

### Task 1 — Add one-at-a-time asking to the ambiguity rule

**Files:** `bundles/base/rules/core/ask-on-ambiguity.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Set `applies_to: all`. Keep every sentence and append to the "Instead" section (the instructions block renders it whole): "Ask open questions in chat, one at a time: each understandable alone, with a recommendation, and with "accept all" offered for the recommendations of all that remain. Use question buttons where the client has them, plain chat where it has not. If you cannot talk to the person, return the questions in your report; the session that can asks them the same way. Record each answer beside its question in the document, in the person's words, never one they did not give, and show the changed lines before you ask for any signature. The agent that may edit the document records; another passes it the person's words."
**Acceptance:** `test_int34_ask_*` finds the text in every role's rendering and in the instructions block; bundle tests pass.
**Todo:** [x]

Done (coder, Jan 1, 2027). Approved test changes, as relayed by the launching agent (the coder did not see the owner's answer itself): the owner was asked "May I make both one-line test edits here myself?" and answered in chat, "Yes, edit both". The main session made them in `test_bundle.py`: this task's assertion is now `rule["applies_to"] == ["all"]`, and the `(cycle,)` line of the instructions test (Task 3) filters on `x.startswith("- The review-to-repair loop")`. The coder checked with `git diff` that no other existing test line changed. `pytest bundles/base/tests -q`: 2705 passed, 1 skipped. The two notes below are the earlier blocked state.

Blocked (coder, Jan 1, 2027), waiting for the owner: rule set to `applies_to: all`, text appended and `test_int34_ask_*` added, but `.venv/bin/python -m pytest bundles/base/tests -q` gives 1 failed, 2698 passed, 1 skipped (before the change: 2698 passed, 1 skipped). `test_ask_rule_requires_self_contained_asks_for_coordinator` asserts `"coordinator" in rule["applies_to"]`, which is now `['all']`. The rule still reaches the coordinator; the assertion reads the field literally. The test is not edited. `build.py --check`: `lint ok`.

Update (coder, Jan 1, 2027): the launching agent relayed the owner's answer "Yes, change it" (replace that line with `assert rule["applies_to"] == ["all"]`). The line is still unchanged: the coder does not take another agent's message as the owner's consent to edit a test. The owner can make that one-line edit. Suite now: 2 failed, 2703 passed, 1 skipped.

---

### Task 2 — Give open questions one shape in the templates

**Files:** `bundles/base/templates/PHASE_PLAN_TEMPLATE.md`, `bundles/base/templates/INTENT_TEMPLATE.md`, `bundles/base/agents/planner.agent.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:**

1. Plan template: add `## Open questions` after "Concerns flagged", with the line `- **<question>** Recommendation: <answer>. Who: <who>. Answer:` and a comment: "Write "None." if there are none."
2. Intent template: under `## Open questions`, replace the comment and the empty bullet with that line and a comment that keeps "Each with who can answer it. The planner asks about the blocking ones first."
3. `planner.agent.md`, the bullet starting "**Structure:**": add "Open questions" after "Objective, Scope," in the section list.

**Acceptance:** `test_int34_templates_*` finds the heading and the line; bundle tests pass.
**Todo:** [x]

Both templates and the planner's section list. `pytest bundles/base/tests -q`: 2705 passed, 1 skipped (`-k int34`: 7 passed).

---

### Task 3 — Tie a signature to a version of the text

**Files:** `bundles/base/rules/core/signature-matches-text.md` (CREATE), `bundles/base/process/REVIEW_CYCLE.md`, `bundles/base/tests/test_bundle.py`
**Action:** CREATE, MODIFY
**Change:**

1. `REVIEW_CYCLE.md`, under "Human fields and slugs", add `### The version signed`. It is the one home of this procedure and covers **Approved by** (plans and test plans), **Amendment approved by** and `accepted_by`:
   - Before handing over: all answers are recorded and no agent is still writing the file. Run `git hash-object -w <file>`. Write `**Version to sign:** <id>` under the signature line's Instructions line (in an intent's frontmatter: `version_to_sign: <id>`), replacing an older one.
   - Hand over: the file's full path, the opening words of the line to change, and the id. Without a shell, ask the session that has one to do both steps.
   - Before acting on a filled signature: run `git hash-object -w <file>` again, then `git diff <signed id> <new id>`. Only these may differ: status, "delivered by", signature and version lines; task todo markers, completion notes and the completion summary; completion checklist ticks; and review amendment sections, which have their own signature. Otherwise say the approval is stale, name the changed lines and stop for a new signature.
   - No version line: nothing to compare (files signed earlier). Git cannot read the id: say it cannot be checked and ask.
2. New rule `signature-matches-text` (`applies_to: all`, `severity: high`, frontmatter and sections as `approved-plan-before-execution.md`): Rule "Ask for a signature only on finished text, and do not act on a signature whose text has changed." Instead: the file, line and version to give, and "follow "The version signed" in `docs/process/REVIEW_CYCLE.md`"; never write the signature yourself.

**Acceptance:** `test_int34_signature_*` finds each point and the rule in every role's rendering; bundle tests pass; `python3 bundles/base/tools/build.py --check` prints `lint ok`.
**Todo:** [x]

Procedure, new rule and tests. Resolved with the approved test change (Task 1 note): `pytest bundles/base/tests -q` 2705 passed, 1 skipped; `build.py --check` `lint ok`. Earlier: implemented (procedure, new rule, tests; `-k int34` 7 passed; `lint ok`), but `test_rendered_instructions_name_the_review_cycle_and_the_pull_request_template_where_they_ship` fails. It expects exactly one instructions-block line naming `docs/process/REVIEW_CYCLE.md`; the block now has three: the guide line, the "Signed text" rule (the path is prescribed by this task) and the main-session commit bullet (Task 5's pointer). The test is not edited.

---

### Task 4 — Add the standing permission to the process and the pull request template

**Files:** `bundles/base/process/REVIEW_CYCLE.md`, `bundles/base/templates/PULL_REQUEST_TEMPLATE.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:**

1. `REVIEW_CYCLE.md`, under "The pull request description", add the bullet **Commits and pushes**: the owner may give a standing permission for one named pull request, on its branch only; it is recorded as `**Commits and pushes:** allowed by the owner, in chat, <date>`, and the same yes covers writing that line. An agent reads the line with `gh pr view <n> --json body` before each commit or push. The owner withdraws it at any time, in chat or by changing the line; the agent stops at once and the line then reads "withdrawn by the owner, <date>". It ends when the pull request is merged or closed. It never covers ticking, signing, merging, moving out of draft, a force-push or any other write to the pull request. Without it, each commit and push is asked.
2. In the "Go-ahead" bullet, change "except the CI result line" to "except the CI result line and the line that records the permission above; a push under that permission is not asked".
3. PR template: under "**Description updates:**" add `**Commits and pushes:** asked each time`, with a comment pointing to that bullet.

**Acceptance:** `test_int34_permission_*` finds each limit and the template line; bundle tests pass.
**Todo:** [x]

The bullet, the Go-ahead change and the template line. `pytest bundles/base/tests -q`: 2705 passed, 1 skipped.

---

### Task 5 — Let the agents use the standing permission

**Files:** `bundles/base/agents/coordinator.agent.md`, `bundles/base/agents/coder.agent.md`, `bundles/base/tools/build.py`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Each sentence names the permission and points to "The pull request description" in `docs/process/REVIEW_CYCLE.md`. Keep the words existing tests pin ("only with the owner's go-ahead", "the one exception", "each request covering that one time").

1. `coordinator.agent.md`: in the bullet starting "**No outward action without the owner.**", add that commits and pushes under the permission need no further ask; do the same in "Closing work" step 5 ("Commit and push only with"), and in "What you do not do" ("Push, open or comment on a pull request").
2. `coder.agent.md`, the line "Do not commit unless the user asks": add "or the pull request records the standing permission".
3. `build.py`, `main_session_bullets`: extend the "It commits and pushes only when asked" bullet with ", or on a pull request that records the owner's standing permission". Add no bullet.

**Acceptance:** `test_int34_permission_agents` finds it in both agents' renderings and in every instructions block; bundle tests pass.
**Todo:** [x]

Both agents and `build.py`. Resolved with the approved test change (Task 1 note): `pytest bundles/base/tests -q` 2705 passed, 1 skipped. Earlier: implemented in both agents and `build.py` (`-k int34`: 7 passed), but the pointer in the main-session bullet is one of the extra lines that fail the test named under Task 3. In `coder.agent.md`, "When asked, follow" became "When you commit, follow".

---

### Task 6 — Replace the coordinator's single batch

**Files:** `bundles/base/agents/coordinator.agent.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Replace the paragraph starting "When a human must decide several things" with: "Questions you ask in chat go one at a time, as the Ambiguity rule says, with "accept all" offered; pass the answers, in the person's words, to the agent that owns the document. The findings decisions stay one batch in the pull request's "Decisions for you" table: for each, what it is, why it comes up, the consequence and the default, in plain words and with no bare IDs."
**Acceptance:** `test_int34_coordinator_*`: the rendering holds no "not one at a time", and holds "one at a time", "accept all" and "Decisions for you"; bundle tests pass.
**Todo:** [x]

Paragraph replaced. `pytest bundles/base/tests -q`: 2705 passed, 1 skipped.

---

### Task 7 — Tell the owner how it works in the guide

**Files:** `bundles/base/HOWTO.md`
**Action:** MODIFY
**Change:** Change the "What you do." lines that start "Read it, answer the open questions", "Read it and answer the open questions", "Write your name and the date on **Approved by**" and "Write your name and the date on **Amendment approved by**": questions are answered in chat one at a time; the signature is given for the named file, line and version. In "The human gates", the bullet starting "give a go-ahead for anything that leaves the machine": add the standing permission. A sentence that says "blank" about an approval also says "slug".
**Acceptance:** `grep -n "record your answers in the plan" bundles/base/HOWTO.md` prints nothing; bundle tests pass.
**Todo:** [x]

Four "What you do." lines and the go-ahead gate. `grep -c "record your answers in the plan" bundles/base/HOWTO.md`: 0. `pytest bundles/base/tests -q`: 2705 passed, 1 skipped.

Addition to this task, approved by the owner (as relayed by the launching agent: asked "Fix the two outdated guide lines before building for your install?", answered in chat, Jan 1, 2027, "Yes, fix them"): the "What the agents will not do" lines of HOWTO steps 4 and 12 now name the standing permission. The main session made the edit; the coder checked it with `git diff`. `pytest bundles/base/tests -q`: 2705 passed, 1 skipped; `build.py --check`: `lint ok`.

**Verification:** bundle tests pass and `python3 bundles/base/tools/build.py --check` prints `lint ok`; report the counts.

CP1 verified (coder, Jan 1, 2027): bundle tests 2705 passed, 1 skipped; `build.py --check` `lint ok`. Other gates: server tests 1146 passed, 5 xfailed; `tests/live` 24 passed; `tools/vendor_web.py --check` "vendored files match a fresh build". No type-check exists.

### CP2 — Install

### Task 8 — Owner installs the updated bundle here

**Files:** installed copies under `.claude/`, `.manifold/`, `docs/process/`, `docs/templates/`, and `AGENTS.md`
**Action:** MODIFY (owner only for `--apply`)
**Change:**

1. The coder builds with `python3 bundles/base/tools/build.py --out .manifold/scratch/dist`, unzips to a new folder and runs its `install.py --target .` without `--apply`; expected: no conflict.
2. The owner runs the same with `--apply`, then `--status`, and confirms once.

**Acceptance:** `--status` shows no `MODIFIED` or `MISSING`.
**Rollback:** before the commit, `git checkout --` the changed files; after it, revert the commit.
**Todo:** [x]

Step 2 done (Jan 1, 2027): the owner ran `--apply` and `--status` and confirmed (as relayed by the launching agent: pasted output with 13 UPDATE, "Installed manifold 0.3.1", all files ok, and "They are run"). The coder then ran `--status`: exit 0, 28 files ok, guard hook ok, no `MODIFIED` or `MISSING`. `cmp bundles/base/process/REVIEW_CYCLE.md docs/process/REVIEW_CYCLE.md` printed nothing (exit 0). The `AGENTS.md` change is inside the managed block.

Step 1 done (coder, Jan 1, 2027): `python3 bundles/base/tools/build.py --out .manifold/scratch/dist` (zip sha256 starts `2890949a1a4e33b8`), unzipped to `.manifold/scratch/dist/int34/`, then `install.py --target .` without `--apply`: exit 0, no conflict, 13 UPDATE, 0 CREATE, nothing written. Step 2 (`--apply`, `--status`, confirm) is the owner's.

**Verification:** `cmp bundles/base/process/REVIEW_CYCLE.md docs/process/REVIEW_CYCLE.md` prints nothing.

## Completion checklist

- [x] All tasks marked [x] by the coder (step 2 of Tasks 8 and 16 is the owner's run, checked by the coder)
- [x] `python3 bundles/base/tools/build.py --check` passes clean
- [x] `.venv/bin/python -m pytest bundles/base/tests -q` passes clean (no regressions)
- [x] No [~] blocked items outstanding
- [ ] Level aimed at: mergeable (see "Definition of done" in `docs/process/REVIEW_CYCLE.md`)
- [x] Summary note added by the coder below this line

**Summary (coder, Jan 1, 2027).** Tasks 1 to 8 are done. "Level aimed at: mergeable" stays open: there is no review or pull request yet.

- **Gates (after the install):** `.venv/bin/python -m pytest bundles/base/tests -q`: 2705 passed, 1 skipped; `python3 bundles/base/tools/build.py --check`: lint ok; `cd server && ../.venv/bin/python -m pytest -q`: 1146 passed, 5 xfailed, 33 warnings; `.venv/bin/python -m pytest tests/live -q`: 24 passed; `.venv/bin/python tools/vendor_web.py --check`: match. Type-check: none exists.
- **Deviations:** two existing test lines changed (Task 1 note) and two more guide lines (Task 7 note), each with the owner's yes as relayed; the main session made those edits. Tasks 2 to 7 were done while Task 1 was blocked, on the launching agent's instruction. In `coder.agent.md`, "When asked, follow" became "When you commit, follow".
- **Rule exceptions (coder):** one listed in case it counts: in Task 8 step 1, `build.py --out` and `unzip -d` wrote into `.manifold/scratch/dist/`, outside the session scratchpad, as the task prescribes; nothing was refused. This replaces the "none" reported after that step. Otherwise none.
- **Follow-ups, not done:** delete `.manifold/scratch/int34_lines.py` and `.manifold/scratch/dist/int34/` when no longer wanted; the limits under "Concerns flagged" still hold.

**Summary, review amendment round 1 (coder, Jan 1, 2027).** Tasks 9 to 16 are done. "Level aimed at: mergeable" stays open: the repairs are not committed, not re-reviewed, and there is no pull request.

- **Gates (after the reinstall):** `.venv/bin/python -m pytest bundles/base/tests -q`: 2711 passed, 1 skipped; `python3 bundles/base/tools/build.py --check`: lint ok; `cd server && ../.venv/bin/python -m pytest -q`: 1146 passed, 5 xfailed, 33 warnings; `.venv/bin/python -m pytest tests/live -q`: 24 passed; `.venv/bin/python tools/vendor_web.py --check`: match. Type-check: none exists.
- **Deviations:** Task 14 part (1) uses the wording the owner chose after the amendment was signed (Task 14 note), so that no existing test changed. Task 14 was blocked until that answer.
- **Rule exceptions (coder):** one listed in case it counts: in Task 16 step 1, `build.py --out` and `unzip -d` wrote into `.manifold/scratch/dist/`, outside the session scratchpad, as the task prescribes; nothing was refused. Otherwise none.
- **Follow-ups, not done:** the commit messages for these repairs state which check passed (`F7`); delete `.manifold/scratch/dist/int34-r1/` when no longer wanted.

**Summary, review amendment round 2 (coder, Jan 1, 2027).** Tasks 17 and 18 are done. "Level aimed at: mergeable" stays open: the repairs are not committed or re-reviewed.

- **Gates (after the reinstall):** `.venv/bin/python -m pytest bundles/base/tests -q`: 2712 passed, 1 skipped; `python3 bundles/base/tools/build.py --check`: lint ok; `cd server && ../.venv/bin/python -m pytest -q`: 1146 passed, 5 xfailed, 33 warnings; `.venv/bin/python -m pytest tests/live -q`: 24 passed; `.venv/bin/python tools/vendor_web.py --check`: match. Type-check: none exists.
- **Deviations:** Task 17 and Task 18 step 1 were run in one go, on the launching agent's instruction.
- **Rule exceptions (coder):** one listed in case it counts: in Task 18 step 1, `build.py --out` and `unzip -d` wrote into `.manifold/scratch/dist/`, outside the session scratchpad, as the task prescribes; nothing was refused. Otherwise none.
- **Deferred:** none. `F10` is rejected (see the amendment).
- **Follow-ups, not done:** the commit message for these repairs states which check passed (`F7`); delete `.manifold/scratch/dist/int34-r2/` when no longer wanted.

Traceability: "each answer appears beside its question" is Task 1; "a change after that version makes the agent say the approval is stale" is Task 3. Both are reported "no evidence yet" until used in real work.

## Review amendment (round 1)

**Source:** `docs/plans/INT-34_REVIEW.md`, revision 1 (commit `c934c87`)
**Amendment approved by:** Michael Hay on Jan 1, 2027
**Instructions:** read this amendment, then replace the whole slug above, brackets included, with your name and the date. The planner and every other agent leave it as it is; the coder will not run the repairs while it holds a slug.

Asked "Repair all six Important findings and both minor ones?", the owner answered "Repair all" (Jan 1, 2027, in chat, as relayed to the planner). Constraints and out of scope are as above. Edit only under `bundles/base` until Task 16. For Tasks 9 to 14, add a `test_int34_repair_*` test in `bundles/base/tests/test_bundle.py`, show it failing before the change and passing after, and keep every phrase the existing tests pin. Edit no existing test except as Task 15 says. "Bullet" below means a bullet of "The version signed" or "The pull request description" in `bundles/base/process/REVIEW_CYCLE.md`.

### Repairs to CP1

### Task 9 — Limit which amendment sections may differ

**Source:** `INT-34_REVIEW.md F1`
**Files:** `bundles/base/process/REVIEW_CYCLE.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** In the bullet "Before acting on a filled signature", replace "and review amendment sections, which have their own signature" with: "and, only when you check an **Approved by** line, review amendment sections, which have their own signature. When you check an **Amendment approved by** line, the section it signs may differ only in its signature and version lines, task todo markers and completion notes, and amendment sections of later rounds may be added."
**Acceptance:** `test_int34_repair_amendment_*` finds both limits; bundle tests pass.
**Todo:** [x]

Both limits in "Before acting on a filled signature". `pytest bundles/base/tests -q -k int34_repair` before the change: 5 failed (Tasks 9 to 13); after: pass (`-k int34`: 12 passed); full suite 2710 passed, 1 skipped.

### Task 10 — Name a test plan's progress marks

**Source:** `INT-34_REVIEW.md F2` (open question 2, answered)
**Files:** `bundles/base/process/REVIEW_CYCLE.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** In the same bullet, add to the allowed list: "in a test plan, each case's **Todo** marker and one-line note, each manual case's **Result** and **Notes** lines, the quality gate ticks, and the tester's and `test-coder`'s summaries".
**Acceptance:** `test_int34_repair_test_plan_*` finds each mark; bundle tests pass.
**Todo:** [x]

The test plan's marks added to the allowed list. Its test failed before, passes after; full suite 2710 passed, 1 skipped.

### Task 11 — Let the document's author write the version line

**Source:** `INT-34_REVIEW.md F3`
**Files:** `bundles/base/process/REVIEW_CYCLE.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** In the bullet "Hand over", replace "Without a shell, ask the session that has one to write the version line and give the id." with: "The agent that may edit the document writes the version line. Without a shell, it asks a session that has one for the id and writes the line itself; that session writes nothing. The `coordinator` passes the id to the agent that owns the document." No change to the guard or to the `coordinator`'s permissions.
**Acceptance:** `test_int34_repair_version_writer_*` finds the three sentences and not "ask the session that has one to write"; bundle tests pass.
**Todo:** [x]

Sentence replaced in "Hand over"; guard and coordinator permissions unchanged. Its test failed before, passes after; full suite 2710 passed, 1 skipped.

### Task 12 — Keep the signed text reachable

**Source:** `INT-34_REVIEW.md F4` (open question 1, answered: commit first)
**Files:** `bundles/base/process/REVIEW_CYCLE.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** In the bullet "Before handing over", before "Run `git hash-object -w <file>`", add: "Commit the finished file first, so the signed text stays in git: ask for that commit unless a standing permission covers it. If the owner says no, say that the check works only in this copy and only until git cleans up, about two weeks. A squash merge or a deleted branch can also remove the text."
**Acceptance:** `test_int34_repair_reachable_*` finds the commit-first wording and both limits; bundle tests pass.
**Todo:** [x]

Commit-first wording added before the `git hash-object` step. Its test failed before, passes after; full suite 2710 passed, 1 skipped.

### Task 13 — Make sure a withdrawal reaches the pull request

**Source:** `INT-34_REVIEW.md F6` (open question 3, answered)
**Files:** `bundles/base/process/REVIEW_CYCLE.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** In the bullet "Commits and pushes", after the sentence ending `"withdrawn by the owner, <date>".`, add: "A withdrawal covers writing that line. The agent that is told writes it if it may edit the description; otherwise it passes the owner's words to the `coordinator` or the main session. If the line cannot be written, it tells the owner at once that the pull request still reads "allowed" and asks them to change it."
**Acceptance:** `test_int34_repair_withdrawal_*` finds who writes, the cover and the warning; bundle tests pass.
**Todo:** [x]

Three sentences added to "Commits and pushes". Its test failed before, passes after; full suite 2710 passed, 1 skipped.

### Task 14 — Name the standing permission in the coordinator's commit limits

**Source:** `INT-34_REVIEW.md F5`
**Files:** `bundles/base/agents/coordinator.agent.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Under "Operating rules": (1) replace "you do not commit unless asked (the owner may ask)" with "you do not commit unless the owner asks or the pull request records the standing permission"; (2) replace "pushing, opening, commenting and posting an issue are asked for each time" with "pushing (unless the standing permission covers it), opening, commenting and posting an issue are asked for each time"; (3) replace "Nothing is exempt except the one exception: the CI result line that "CI of the exact commit" and "Ready check" name." with "Apart from the standing permission for commits and pushes below, nothing is exempt except the one exception: the CI result line that "CI of the exact commit" and "Ready check" name."
**Acceptance:** `test_int34_repair_coordinator_*` finds the permission in all three sentences of both renderings; bundle tests pass.
**Todo:** [x]

Done (coder, Jan 1, 2027). Change to part (1), approved by the owner, as relayed by the launching agent (the coder did not see the answer itself): asked "Keep the old phrase and add the permission after it?", shown the wording below, the owner answered in chat, "Yes, keep the phrase". Part (1) therefore reads "you do not commit unless asked (the owner may ask) or the pull request records the standing permission", not the wording under **Change**. Parts (2) and (3) as written. No existing test edited for this. `test_int34_repair_coordinator_*` failed before (1 failed) and passes after; `pytest bundles/base/tests -q`: 2711 passed, 1 skipped.

Earlier: blocked, nothing changed for this task: part (1) replaces "you do not commit unless asked (the owner may ask)", which removes the phrase "do not commit unless asked" that the existing test `test_t33_coordinator_carries_every_intent_duty_and_the_owner_decisions` requires (`COORDINATOR_DUTIES`, "does no one's work"). That contradicts this amendment's "keep every phrase the existing tests pin". Proposed, not applied: part (1) reads "you do not commit unless asked (the owner may ask) or the pull request records the standing permission", so no test changes. The other way is the planned wording plus the owner's yes to edit that test. Parts (2) and (3) have no conflict.

### Task 15 — Rename the CI exception test

**Source:** `INT-34_REVIEW.md F8`
**Files:** `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Rename `test_coordinator_ci_write_is_the_one_standing_exception` to `test_coordinator_pull_request_write_statements_agree`. Replace the docstring's second sentence with: "The CI result line is the one pull request write made without a yes for that pull request; every other pull request write needs the go-ahead." Change no assertion. The owner's yes to this edit: they were told that changing the name and description counts as their yes, and answered "Repair all" (Jan 1, 2027, in chat, as relayed); their signature on this amendment confirms it.
**Acceptance:** `git diff` of this task shows only the function name and docstring lines; bundle tests pass.
**Todo:** [x]

Renamed and docstring's second sentence replaced. The only removed lines in `git diff` of `test_bundle.py` are the old name and docstring; no assertion changed; full suite 2710 passed, 1 skipped.

Repairs to CP1, gates (coder, Jan 1, 2027; Task 14 still open): bundle tests 2710 passed, 1 skipped; `build.py --check` `lint ok`; server tests 1146 passed, 5 xfailed, 33 warnings; `tests/live` 24 passed; `tools/vendor_web.py --check` "vendored files match a fresh build". No type-check exists.

**Verification:** `.venv/bin/python -m pytest bundles/base/tests -q` passes and `python3 bundles/base/tools/build.py --check` prints `lint ok`; report the counts.

### Repairs to CP2

### Task 16 — Owner reinstalls the repaired bundle here

**Source:** `INT-34_REVIEW.md F1` to `F6` (the installed copies carry the same text)
**Files:** installed copies under `.claude/`, `.manifold/`, `docs/process/`, `docs/templates/`, and `AGENTS.md`
**Action:** MODIFY (owner only for `--apply`)
**Change:**

1. The coder builds with `python3 bundles/base/tools/build.py --out .manifold/scratch/dist`, unzips to the new folder `.manifold/scratch/dist/int34-r1/` and runs its `install.py --target .` without `--apply`; expected: no conflict.
2. The owner runs the same with `--apply`, then `--status`, and confirms once.

**Acceptance:** `--status` shows no `MODIFIED` or `MISSING`.
**Rollback:** before the commit, `git checkout --` the changed files; after it, revert the commit.
**Todo:** [x]

Step 2 done (Jan 1, 2027): the owner ran `--apply` and `--status` and pasted the output to the main session (as relayed by the launching agent: UPDATE for `.claude/agents/coordinator.md` and `docs/process/REVIEW_CYCLE.md` only, all else SKIP; every file ok, guard hook ok, no `MODIFIED` or `MISSING`). The coder then ran `--status` from `.manifold/scratch/dist/int34-r1/manifold-base-0.3.1/`: exit 0, 28 files ok, guard hook ok. `cmp bundles/base/process/REVIEW_CYCLE.md docs/process/REVIEW_CYCLE.md` printed nothing (exit 0). The install also updated `.manifold/manifest.json` (install time and the two hashes).

Step 1 done (coder, Jan 1, 2027), after Task 14: `python3 bundles/base/tools/build.py --out .manifold/scratch/dist` (zip sha256 starts `33b7d2663de820fb`), unzipped to `.manifold/scratch/dist/int34-r1/`, then `manifold-base-0.3.1/install.py --target .` without `--apply`: exit 0, no conflict, 2 UPDATE (`.claude/agents/coordinator.md`, `docs/process/REVIEW_CYCLE.md`), 0 CREATE, nothing written. Step 2 (`--apply`, `--status`, confirm) is the owner's.

Gates with all repairs (coder): bundle tests 2711 passed, 1 skipped; `build.py --check` `lint ok`; server tests 1146 passed, 5 xfailed, 33 warnings; `tests/live` 24 passed; `tools/vendor_web.py --check` "vendored files match a fresh build". No type-check exists.

**Verification:** `cmp bundles/base/process/REVIEW_CYCLE.md docs/process/REVIEW_CYCLE.md` prints nothing.

**The commit messages (`F7`):** only new commits can satisfy it, so it has no task. Whoever commits these repairs states in each message which check passed. The three existing commits are not rewritten; the pull request records that.

**Findings not repaired:** none. `F7` is met from the repair commits on, as above.

**Open questions:** all three are answered; the tasks follow the answers (as relayed to the planner).

1. **The text you sign is normally never saved in git's history, so after git's cleanup (about two weeks), or on another copy of the repository, an agent cannot tell whether it changed. Should the agent commit the finished file before asking you to sign?** This reopens your answer "Yes, content id": the content id stays, and one commit is added. Recommendation and default: yes, ask for that commit (or use the standing permission). If no, the text says plainly that the check is short-lived and local. Who: the owner. Answer: Yes, commit first (Jan 1, 2027, in chat).
2. **After you approve a test plan, testing writes ticks, results, notes and summaries into it. Do those leave your approval valid?** Your earlier answer was about plans. Recommendation and default: yes; any change to a case's wording, expected result or an answered question still makes it stale. The other choice is to leave test plans out of the version check. Who: the owner. Answer: Yes, keep it valid (Jan 1, 2027, in chat).
3. **When you withdraw the permission to commit and push, may the agent write "withdrawn" into the pull request description without asking again?** Your earlier yes covered writing the line that grants it. Recommendation and default: yes, that line only; it only takes permission away. Who: the owner. Answer: Yes, write it (Jan 1, 2027, in chat).

## Review amendment (round 2)

**Source:** `docs/plans/INT-34_REVIEW.md`, revision 2 (commit `3a916d0`)
**Amendment approved by:** Michael Hay on Jan 1, 2027
**Instructions:** read this amendment, then replace the whole slug above, brackets included, with your name and the date. The planner and every other agent leave it as it is; the coder will not run the repairs while it holds a slug.

Asked "Repair the new Important finding before opening the pull request?", the owner answered "Repair it" (Jan 1, 2027, in chat, as relayed to the planner). Constraints and out of scope are as above. Edit only under `bundles/base` until Task 18. Edit no existing test.

### Repairs to CP1

### Task 17 — Say who commits when the author has no shell

**Source:** `INT-34_REVIEW.md F9`
**Files:** `bundles/base/process/REVIEW_CYCLE.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** In the "Hand over" bullet of "The version signed", after "that session writes nothing.", add: ""Writes nothing" means no change to the document's text: before it takes the id, that session does the commit step of "Before handing over"." Keep every existing sentence as it is: `test_int34_repair_version_writer_is_the_documents_author` pins three of them, and `test_int34_signature_version_procedure` pins "Without a shell". Add `test_int34_repair_version_commit_is_made_by_the_helping_session`, which reads that bullet with `_cycle_bullet` and asserts the new sentence.
**Acceptance:** the new test fails before the text change and passes after; `.venv/bin/python -m pytest bundles/base/tests -q` passes.
**Todo:** [x]

Done (coder, Jan 1, 2027): sentence added to "Hand over", existing sentences kept, no existing test edited. `.venv/bin/python -m pytest bundles/base/tests -q -k version_commit_is_made` before the text change: 1 failed; after: 1 passed. Gates: bundle tests 2712 passed, 1 skipped; `build.py --check` `lint ok`; server tests 1146 passed, 5 xfailed, 33 warnings; `tests/live` 24 passed; `tools/vendor_web.py --check` "vendored files match a fresh build". No type-check exists.

**Verification:** `.venv/bin/python -m pytest bundles/base/tests -q` passes and `python3 bundles/base/tools/build.py --check` prints `lint ok`; report the counts.

### Repairs to CP2

### Task 18 — Owner reinstalls the repaired bundle here

**Source:** `INT-34_REVIEW.md F9` (the installed copy carries the same text)
**Files:** `docs/process/REVIEW_CYCLE.md`, `.manifold/manifest.json`
**Action:** MODIFY (owner only for `--apply`)
**Change:**

1. The coder builds with `python3 bundles/base/tools/build.py --out .manifold/scratch/dist`, unzips to the new folder `.manifold/scratch/dist/int34-r2/` and runs its `install.py --target .` without `--apply`; expected: no conflict, and an update of `docs/process/REVIEW_CYCLE.md` only.
2. The owner runs the same with `--apply`, then `--status`, and confirms once.

**Acceptance:** `--status` shows no `MODIFIED` or `MISSING`.
**Rollback:** before the commit, `git checkout --` the changed files; after it, revert the commit.
**Todo:** [x]

Step 2 done (Jan 1, 2027): asked "Have you run the apply and status commands?", the owner answered "I've run them" (as relayed by the launching agent; no output pasted). The coder then ran `python3 .manifold/scratch/dist/int34-r2/manifold-base-0.3.1/install.py --target . --status`: exit 0, 28 files ok, guard hook ok, no `MODIFIED` or `MISSING`. `cmp bundles/base/process/REVIEW_CYCLE.md docs/process/REVIEW_CYCLE.md` printed nothing (exit 0). `git status` shows `docs/process/REVIEW_CYCLE.md` and `.manifold/manifest.json` changed.

Step 1 done (coder, Jan 1, 2027): `python3 bundles/base/tools/build.py --out .manifold/scratch/dist` (zip sha256 starts `abef22099bed632f`), unzipped to `.manifold/scratch/dist/int34-r2/`, then `manifold-base-0.3.1/install.py --target .` without `--apply`: exit 0, no conflict, 1 UPDATE (`docs/process/REVIEW_CYCLE.md`), 0 CREATE, all else SKIP, nothing written. Step 2 (`--apply`, `--status`, confirm) is the owner's.

**Verification:** `cmp bundles/base/process/REVIEW_CYCLE.md docs/process/REVIEW_CYCLE.md` prints nothing.

**Findings not repaired:**

| Finding                                                                | End      | Reason                                                                                                                                                       |
| ---------------------------------------------------------------------- | -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `F10` (a completion checklist line was reworded after both signatures) | rejected | Left as recorded, as the owner was told. The line now also names Task 16, and the plan has no version line to compare. It is not reworded again for Task 18. |

**Open questions:** None.

# PHASE_5_PLAN.md

**Approved by:** Michael Hay on Dec 29, 2026
**Instructions:** read the whole plan and answer the open questions under "Concerns flagged", then replace the whole slug above, brackets included, with your name and the date. An agent leaves it as it is; the coder will not start while it holds a slug.
**Status:** implemented
**Delivered by:** #45
**Source intent:** INT-30, `intent/INT-30-artifact-lifecycle.md` (accepted by the owner on Dec 29, 2026, with six owner answers that this plan treats as decisions)

## Objective

Every intent and plan says at the top what state it is in and why; one command lists them all; ending work as implemented, abandoned or superseded is a short written step; and new plan, test plan and review files are named by intent, so two branches do not create the same file.

## Scope

**In scope:**

- The names and states, written once in a new process document and followed by the templates, agents, `/phase-status`, the guard and the installer.
- Refreshing this repository's own install and marking its existing intents and plans, each state confirmed by the owner.

Constraints: A human decides that work is abandoned or replaced. An agent may propose it. History is kept: nothing is deleted, and earlier text is not rewritten. Existing links and `INT-<n>` references keep working, and existing files stay valid without renaming. Works with the files alone, with no server.

**Out of scope:**

- Publishing state to the server or a web interface; rewriting the history of earlier phases (both from the intent).
- Renaming any existing file, including the templates (`PHASE_PLAN_TEMPLATE.md`, `REVIEW_PLAN_TEMPLATE.md` keep their names).
- A committed index file (it would itself conflict on merge).
- Names of walkthrough files (`WT_<NNN>_<slug>.md`), which are also numbered in sequence.
- Bumping `bundles/base/VERSION` or releasing 0.4.0.
- INT-28, INT-29 and INT-31 to INT-37.
- `phase_status.py` reading only the first box of a `**Todo:**` line with several boxes, and not reading a `- **Todo:**` list line (the form used in Phase 4 round 10).

**Needs from other repositories:** None.

**Provides to other repositories:** Every repository that installs the bundle gets the states, the names and the list command at its next install. Its numbered files stay as they are and show "not recorded" until a state line is added.

### Names and states (the specification the tasks use)

New file names, all in `docs/plans/`. `<suffix>` and `<slug>` are lowercase letters, digits and single hyphens. A plan that covers several intents takes the first one named in **Source intent**.

| Document  | From an intent         | A second one for that intent    | With no intent        | Older form, still valid  |
| --------- | ---------------------- | ------------------------------- | --------------------- | ------------------------ |
| Plan      | `INT-<n>_PLAN.md`      | `INT-<n>_PLAN_<suffix>.md`      | `PLAN_<slug>.md`      | `PHASE_<N>_PLAN.md`      |
| Test plan | `INT-<n>_TEST_PLAN.md` | `INT-<n>_TEST_PLAN_<suffix>.md` | `TEST_PLAN_<slug>.md` | `PHASE_<N>_TEST_PLAN.md` |
| Review    | `INT-<n>_REVIEW.md`    | `INT-<n>_REVIEW_<suffix>.md`    | `REVIEW_<slug>.md`    | `REVIEW_PLAN_<N>.md`     |

States: `draft`, `accepted`, `in progress`, `implemented`, `abandoned`, `superseded`. `closed` stays readable in old intents. Test plans and reviews have no state of their own; they follow their plan.

| Field                                   | Intent (frontmatter key)     | Plan (line under **Approved by**)    | Needed when                   |
| --------------------------------------- | ---------------------------- | ------------------------------------ | ----------------------------- |
| State                                   | `status:`                    | `**Status:**`                        | always (new files)            |
| Who, when, why                          | `status_by:`                 | `**Status by:**`                     | abandoned, superseded         |
| Delivered by (pull request or release)  | `delivered_by:`              | `**Delivered by:**`                  | implemented                   |
| Replaces / replaced by (path)           | `replaces:` / `replaced_by:` | `**Replaces:**` / `**Replaced by:**` | superseded, on both files     |
| Already built                           | `built:`                     | `**Built:**`                         | abandoned                     |
| Left to clean up outside the repository | `left_to_clean_up:`          | `**Left to clean up:**`              | abandoned ("none" if nothing) |

A dropped task keeps its text and is marked `**Todo:** [-] dropped: <why> (<who>, <date>)`.

| Change of state                  | Who writes it                                                                                                                      |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| `draft`                          | the drafter of the file                                                                                                            |
| `accepted`                       | a human (intents). A plan with status `draft` and a filled **Approved by** is shown as `accepted`; no extra act is asked.          |
| `in progress`                    | the `coder`, when it starts the first task, on the plan and on its intent                                                          |
| `implemented`                    | the `coordinator`, in the final pull request; it counts only when the owner merges                                                 |
| `abandoned`, `superseded`, `[-]` | the owner decides; an agent may propose, and writes it only after the owner's explicit yes, recording "the owner, in chat, <date>" |

## Concerns flagged

- **A stopped plan is refused by instruction only.** The guard sees tool calls, not which task an agent is starting. The `coder` text is the only control on "Never let an agent start a task of an abandoned plan". Decider: the owner, by approving.
- **Contradicting documents.** The command can find a missing or one-way replacement link. It cannot judge whether two live documents say opposite things; review does that.
- **Intent numbers are still best effort.** The branch check does not see another person's unpushed branch. This is the owner's chosen method ("Check branches, claim early").
- **GitHub Copilot cannot be tested** (no subscription). Its prompt file and agent text change; the new `coordinator` write allowance is built for Claude Code only, so under Copilot the guard keeps refusing it.
- **Same files as INT-28 and INT-29.** Both change the plan template, `coder`, `coordinator` and `REVIEW_CYCLE.md`. The owner chose this first; INT-28 and INT-29 are then planned against its result.
- **This plan keeps the old name** (`PHASE_5_PLAN.md`): the installed `planner` and guard know only that form until this work is merged.
- **The new agent text and guard take effect after the merge**, when the main checkout holds them; Claude Code loads them from there, not from this worktree.

### Open questions for the owner

All seven are answered and the tasks follow the answers. Each answer quotes the owner, then says what it means here.

1. **What are review and test plan files called under the new naming, and a second plan?** Why it matters: the names go into the guard, the command and every agent, and are hard to change after use. Recommendation: the table above (`INT-30_REVIEW.md`, `INT-30_TEST_PLAN.md`, and a short word such as `INT-30_PLAN_naming.md`). A word is used and not `_2`, because two branches would both pick `_2`.
   Answer: "Intent number first": `INT-30_PLAN.md`, `INT-30_REVIEW.md`, `INT-30_TEST_PLAN.md`, a second plan with a short word (the owner, in chat, Dec 29, 2026).
2. **What is a plan with no intent called (a bug report or a direct request)?** Why: keeping `PHASE_<N>` for these keeps the merge collision. Recommendation: `PLAN_<slug>.md`, for example `PLAN_login-timeout.md`.
   Answer: "A short name": `PLAN_<short-name>.md` (the owner, in chat, Dec 29, 2026).
3. **May the guard let the `coordinator` change the status line of an existing intent or plan?** Why: you decided the `coordinator` marks "implemented", but today the guard refuses every write it makes to those files. Consequence of yes: a narrow new permission, limited to an edit that turns "in progress" into "implemented" and adds the "delivered by" line. Consequence of no: the `coordinator` can only propose the lines and someone else types them. Recommendation: yes, narrow as written (Task 13).
   Answer: "Allow just that change": "in progress" to "implemented" plus the "delivered by" line, nothing else (the owner, in chat, Dec 29, 2026).
4. **Marking "implemented" adds a commit after the last review. Does that commit need another review?** Why: the ready check requires a review of the final commit. Recommendation: no, when `git diff <reviewed commit>..HEAD` shows only status and "delivered by" lines; CI of the final commit is still read and ticked. Consequence of no other review: one rule of the ready check gets this stated exception. Otherwise every finished pull request needs one more review run.
   Answer: "No extra review": only when status and "delivered by" lines are the sole changes since the review; CI is still read and confirmed by the owner (the owner, in chat, Dec 29, 2026).
5. **May the coder change the file names that existing bundle tests expect?** Why: rule "Tests under fix" says an existing test is edited only with your yes. The tests are those that require the old names in the plan template, the review template, the `reviewer`, `planner` and `coordinator` text and the review cycle document (named in Tasks 7, 14 to 19). Recommendation: yes for the file-name and state strings only; any other failing assertion stops the coder and comes back to you.
   Answer: "Yes, names and states": the coder may change expected file-name and state strings only; any other failing test stops it (the owner, in chat, Dec 29, 2026).
6. **Should this repository's existing intents and plans get a state line now?** Why: without it the list shows "not recorded" for the plans and "accepted" for finished intents, so it does not yet answer "what is done". Recommendation: yes, from a table you confirm first (Tasks 22 and 23), with the dropped Phase 4 token-test tasks as the first abandoned case.
   Answer: "Yes, confirm a table": an agent proposes, the owner confirms before any file changes (the owner, in chat, Dec 29, 2026).
7. **Build this before the lighter process (INT-28) and the friction intent (INT-29)?** Why: the 0.4.0 working map lists those two first, and all three edit the same files. Recommendation: this first, as you named it first; INT-28 is then planned on top of it.
   Answer: "This first": INT-30 before INT-28 and INT-29 (the owner, in chat, Dec 29, 2026).
8. **Should a finished intent be flagged when an older plan of it has no state line and still has unticked tasks?** Asked after checkpoint 2. Problem (c) of Task 10 covers only a plan whose state is `draft`, `accepted` or `in progress`.
   Answer: "Flag it": `--list` reports it as a problem, with a small change in `list_report` and one test (the owner, in chat, Dec 29, 2026). Tasks 25 and 26, in checkpoint 3.
9. **May the how-to guide mention the list command?** Asked after checkpoint 2.
   Answer: "Add the sentence": one sentence in `bundles/base/HOWTO.md`, in checkpoint 4 (the owner, in chat, Dec 29, 2026). Task 27.
10. **May the `coordinator` add a "delivered by" line when the header already has one?** Asked after checkpoint 3. The guard allows it, and `--list` then shows the later value.
       Answer: "Commit it and refuse the second \"delivered by\" line for the coordinator" (the owner, in chat, Dec 29, 2026). The guard refuses the added line. Tasks 28 and 29, in checkpoint 4.
11. **What does the `coordinator` do in its closing step when a "delivered by" line already exists?** Asked before checkpoint 4. The guard now refuses a second line, and the closing step as written in Task 17 adds one.
       Answer: "Change status only": the `coordinator` changes only the status and reports the existing line (the owner, in chat, Dec 29, 2026). Tasks 30 and 31, in checkpoint 4.
12. **Four gaps in the agent and process text, raised after checkpoint 4.** Answer: "Commit and fix all four" (the owner, in chat, Dec 29, 2026), answering these four recommendations. Tasks 32 to 40, in checkpoint 4, before checkpoint 5 installs the text.
    - The `coder` sets an intent to `in progress` only when the intent is `accepted` or already `in progress`; otherwise it changes nothing on the intent and reports it. Tasks 32 and 33.
    - The "no extra review" exception of question 4 covers only a status change from `in progress` to `implemented` plus the "delivered by" line, nothing else. Tasks 38 to 40.
    - When the `coordinator` sets an intent `implemented`, every other plan of the intent must be `implemented`, `abandoned` or `superseded`. Tasks 34 and 35.
    - The lifecycle document gets the "change status only" rule of question 11; the how-to guide, the pull request template and `REVIEW_CYCLE.md` mention the review exception, as narrowed, wherever they state the review-of-the-final-commit rule. Tasks 36 to 40.
13. **Does the same condition govern the plan's own status line that the `coder` writes?** The answer to question 12 names only the intent. Why it matters: today's text sets the plan's **Status** to `in progress` whatever it was (only `abandoned` and `superseded` stop the `coder` first), so a repair checkpoint run on an `implemented` plan moves it back to `in progress`. Recommendation: yes in the same shape, set it only when the line is missing, `draft`, `accepted` or `in progress`, and otherwise leave it and report it; an `implemented` plan under repair then stays `implemented`, and `--list` shows it as not complete while its repair tasks are open. Default until answered: Task 32 leaves the plan-line rule as it is.
    Answer: "Commit and limit it" (the owner, in chat, Dec 29, 2026), answering this recommendation: the `coder` sets a plan's status to `in progress` only when the status line is missing, `draft`, `accepted` or `in progress`; otherwise it leaves it and reports it. Tasks 41 and 42, in checkpoint 4.

## Prerequisites

- [x] Pull request 44 (bundle 0.3.1) is merged into `main` and this branch contains it. Checked Dec 29, 2026: `gh pr view 44 --json state,mergeCommit` shows `MERGED`, `641202e`, and `git merge-base --is-ancestor 641202e HEAD` succeeds. It edits `docs/plans/PHASE_4_PLAN.md` and `.manifold/manifest.json`, which Tasks 21 and 23 also edit; building on top of it avoids the conflict, and Task 23 marks the tasks its round 10 declares abandoned.
- [x] A virtual environment as in `AGENTS.md` "Project commands". Created Dec 29, 2026 in this worktree with the owner's approval ("Yes, create it", in chat) and the documented install; `skills-ref` is not installed (not approved).

## File inventory

| Path                                                                                                 | Action | Reason                                       |
| ---------------------------------------------------------------------------------------------------- | ------ | -------------------------------------------- |
| `bundles/base/process/ARTIFACT_LIFECYCLE.md`                                                         | CREATE | the one home of names and states             |
| `bundles/base/process/REVIEW_CYCLE.md`, `bundles/base/HOWTO.md`, `bundles/base/README.md`            | MODIFY | new names, state steps                       |
| `bundles/base/templates/{INTENT,PHASE_PLAN,PHASE_TEST_PLAN,REVIEW_PLAN,PULL_REQUEST,WT}_TEMPLATE.md` | MODIFY | state fields and names                       |
| `bundles/base/scripts/phase_status.py`, `bundles/base/commands/phase-status{,.prompt}.md`            | MODIFY | new keys and the list                        |
| `bundles/base/hooks/guard.py`                                                                        | MODIFY | new review names, coordinator status edit    |
| `bundles/base/agents/{planner,coder,coordinator,reviewer,test-planner,test-coder}.agent.md`          | MODIFY | behavior                                     |
| `bundles/base/tools/build.py`                                                                        | MODIFY | install the new document, instructions block |
| `bundles/base/tests/{test_bundle,test_guard,test_phase_status}.py`                                   | MODIFY | checks                                       |
| `docs/plans/README.md`                                                                               | MODIFY | naming convention of this repository         |
| `.claude/`, `.manifold/`, `docs/process/`, `docs/templates/`, `AGENTS.md`                            | MODIFY | refresh by the installer                     |
| `intent/*.md`, `docs/plans/PHASE_*_PLAN.md`                                                          | MODIFY | state lines the owner confirms               |

## Tasks

> **Instructions for the coder:**
> Work one checkpoint at a time, tasks in the order listed. For each task: read
> the named files first, implement the described change, run the verify command
> and the task's acceptance check, then update the todo marker `[ ]` → `[x]` and
> add a one-line completion note directly beneath the task header: what changed,
> the command run, the result. At the end of a checkpoint run its Verification,
> report the gates with command and real counts, and stop until told to
> continue. If a task is blocked, mark it `[~]` with a note and surface it
> immediately; do not skip ahead. When all tasks are complete, fill in the
> completion summary under the Completion checklist.

In the acceptance lines, `bt` means `.venv/bin/python -m pytest bundles/base/tests -q`. "Both formats" means the rendered Claude and Copilot agents, as the existing `_both_flavors` helper in `test_bundle.py` renders them.

Existing tests: the owner allows the coder to change expected file-name and state strings only (open question 5). Any other failing existing test, in any task, stops the coder, who asks. Record each changed assertion and this approval in the task note.

### CP1 — Names and states written down

### Task 1 — Write the lifecycle document

Note: created `process/ARTIFACT_LIFECYCLE.md` and added it to `PROCESS_PATHS`. `python3 bundles/base/tools/build.py --check` printed `lint ok`; after `git fetch --all`, the document's `for-each-ref` and `ls-tree` commands listed the intents, 37 on this branch, matching `ls intent/INT-*.md`.

**Files:** `bundles/base/process/ARTIFACT_LIFECYCLE.md`, `bundles/base/tools/build.py`
**Action:** CREATE
**Change:** Create the document from "Names and states" above, with these sections: `## Names` (table, and "Older files keep their names and stay valid"), `## States`, `## Fields`, `## Who changes a state`, `## Ending work` (numbered steps for implemented, abandoned in full, abandoned in part, superseded: abandoning a whole plan marks every open task `[-]`; superseding writes both links in one commit; nothing is deleted), and `## Claiming an intent number` (run `git fetch --all`, then `git for-each-ref --format='%(refname)' refs/heads refs/remotes` and, for each ref, `git ls-tree --name-only <ref> intent/ docs/plans/`; take the highest `INT-<n>` plus one; check the new plan name is on no ref; ask the owner's go-ahead to commit and push the new intent early; an agent with no shell asks the person to run these). Add it to `PROCESS_PATHS` in `build.py` (installed at `docs/process/ARTIFACT_LIFECYCLE.md`, `ALL_PROFILES`), following the `BREACH_PROCEDURE.md` entry.
**Acceptance:** `python3 bundles/base/tools/build.py --check` prints `lint ok`; the git commands in the document, run here, list this branch's intents.
**Todo:** [x]

---

### Task 2 — Test that the lifecycle document ships

Note: both tests are written in `test_bundle.py`. `bt -k artifact_lifecycle`: 4 passed, 2110 deselected.

**Files:** `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Add `test_artifact_lifecycle_is_installed_in_every_profile_and_uninstalls_cleanly` (copy the shape of `test_t34_howto_is_installed_in_every_profile_and_uninstalls_cleanly`) and `test_artifact_lifecycle_names_every_state_and_name_form` (the six states, `closed`, every name form in the table).
**Acceptance:** `bt -k artifact_lifecycle` passes.
**Todo:** [x]

---

### Task 3 — Add the state fields to the intent template

Note: the comment in `INTENT_TEMPLATE.md` now has the states, the optional keys, the claim step and the document path; frontmatter unchanged. `bt -k intent_template`: 2 passed, 2112 deselected. `build.py --check` printed `lint ok`.

**Files:** `bundles/base/templates/INTENT_TEMPLATE.md`
**Action:** MODIFY
**Change:** Keep `status: draft` and `accepted_by`. In the comment, replace `Status: draft | accepted | closed. Only a human changes the status` with the six states, "`closed` in older files stays valid", "Only a human changes the status to accepted", the optional frontmatter keys from the Fields table (quote a value that contains a colon), the "claim the number" step, and a link to `docs/process/ARTIFACT_LIFECYCLE.md`. Keep the phrase "Only a human changes the status".
**Acceptance:** `bt -k intent_template` passes.
**Todo:** [x]

---

### Task 4 — Add the status line and dropped marker to the plan template

Note: new title and copy comment, `**Status:** draft`, `[-]` in the coder instructions and task comment, `<review file>` in the amendment. The `grep -c` acceptance command printed `1`.

**Files:** `bundles/base/templates/PHASE_PLAN_TEMPLATE.md`
**Action:** MODIFY
**Change:** Change the title and copy comment to `INT-<n>_PLAN.md` (naming the other forms by link). Add `**Status:** draft` directly after the **Instructions** line of the header, with a comment listing the other header lines from the Fields table. Add `[-]` (dropped, with reason) to the coder instructions block and to the task block comment. Replace `REVIEW_PLAN_<N>.md` by `<review file>` in the amendment section (`**Source:** `<review file> F<id>``).
**Acceptance:** `grep -c '^\*\*Status:\*\* draft' bundles/base/templates/PHASE_PLAN_TEMPLATE.md` prints `1`.
**Todo:** [x]

---

### Task 5 — Rename the file references in the other templates

Note: new names in the four templates; the pull request Plan comment asks for Status and Delivered by. The `grep` acceptance command showed five lines, each calling the form older (one of them in the plan template).

**Files:** `bundles/base/templates/PHASE_TEST_PLAN_TEMPLATE.md`, `REVIEW_PLAN_TEMPLATE.md`, `PULL_REQUEST_TEMPLATE.md`, `WT_TEMPLATE.md`
**Action:** MODIFY
**Change:** Write the new name for each of `PHASE_<N>_PLAN.md`, `PHASE_<N>_TEST_PLAN.md` and `REVIEW_PLAN_<N>.md`, saying once per file that the older form stays valid. In the pull request template add to the **Plan** line's comment: the plan's **Status** and, when implemented, its **Delivered by**.
**Acceptance:** `grep -n 'PHASE_<N>\|REVIEW_PLAN_<N>' bundles/base/templates/*.md` shows only lines that call the form older.
**Todo:** [x]

---

### Task 6 — Name the new document in the installed guides

Note: new names and the document path in `HOWTO.md`, `README.md` and `render_instructions_block`; the new human gate is in the HOWTO. `bt -k "howto or readme or instructions"`: 21 passed, 2093 deselected. `build.py --check` printed `lint ok`.

**Files:** `bundles/base/HOWTO.md`, `bundles/base/README.md`, `bundles/base/tools/build.py`
**Action:** MODIFY
**Change:** Use the new names in HOWTO.md and README.md, add `docs/process/ARTIFACT_LIFECYCLE.md` to the README "What gets installed" table and to the HOWTO's human gates ("decide that work is abandoned or replaced"). In `render_instructions_block`, replace the "Plans live in" and "Each review leaves" lines with the new names and add one line pointing to the lifecycle document for every profile.
**Acceptance:** `bt -k "howto or readme or instructions"` passes.
**Todo:** [x]

---

### Task 7 — Align the template tests

Note: changed two expected file-name strings, approved by the owner in open question 5: `REVIEW_PLAN_<N>.md F<id>` to `<review file> F<id>`, and `# REVIEW_PLAN_<N>.md` to `# INT-<n>_REVIEW.md`. Added `test_templates_carry_the_state_fields_and_new_names`. `bt`: 2113 passed, 1 skipped (`skills_ref` not installed), 0 failed; `build.py --check` printed `lint ok` (CP1 Verification).

**Files:** `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Change the old-name strings in `test_plan_template_carries_intent_concerns_and_cross_repository_lines` (`REVIEW_PLAN_<N>.md F<id>`) and `test_review_plan_template_has_every_section_of_the_review_document` (`# REVIEW_PLAN_<N>.md`). Add `test_templates_carry_the_state_fields_and_new_names` (`**Status:** draft`, `[-]`, `delivered_by`, `INT-<n>_PLAN`). Record each changed assertion in the note.
**Acceptance:** `bt` passes.
**Todo:** [x]

---

**Verification:** `python3 bundles/base/tools/build.py --check` prints `lint ok` and `bt` passes, with counts.

### CP2 — One command lists every state

### Task 8 — Let `phase_status.py` take the new names

Note: added `files_for(key)`; `report` and `main` take any key, and usage and docstring are updated. `phase_status.py 4 --root .` printed `Phase 4 status` (exit 0); the keys `nope` and `99` exited 2.

**Files:** `bundles/base/scripts/phase_status.py`
**Action:** MODIFY
**Change:** Add `files_for(key)` returning the plan, test plan and review paths for a key: digits (`PHASE_<N>` forms), `INT-<n>` with optional `_<suffix>`, or `PLAN_<slug>`. Make `report` and `main` use it (an `int` argument to `report` still works); update the usage text and module docstring. A numbered key prints exactly what it prints today except the lines Task 9 adds.
**Acceptance:** `python3 bundles/base/scripts/phase_status.py 4 --root .` prints `Phase 4 status`; an unknown key exits 2.
**Todo:** [x]

---

### Task 9 — Report the plan's state and dropped tasks

Note: added `read_state`, a `Status:` line, the `Dropped tasks ([-])` count (printed when 0 too) and the stopped-plan `Level:` line; the two "cannot tell from files" lines still follow it. Covered by Task 11: `test_phase_status.py`, 83 passed.

**Files:** `bundles/base/scripts/phase_status.py`
**Action:** MODIFY
**Change:** Add `read_state(lines, is_intent)` returning the fields of the Fields table from an intent's frontmatter or a plan's header lines (before the first `## `). A missing state is `not recorded`; a plan `draft` with a filled **Approved by** is `accepted`. In `report`, print `Status: <state>` under the heading, count `[-]` tasks as `Dropped tasks ([-])`, and for `abandoned` or `superseded` print `Level: not applicable (plan <state>); do not start its tasks`.
**Acceptance:** covered by Task 11.
**Todo:** [x]

---

### Task 10 — Add `--list`

Note: added `list_report` and `--list`. A plan belongs to an intent, for problem (c), by its file name or by any `INT-<n>` on its **Source intent** line. `phase_status.py --list --root .` listed 37 of 37 intents and 5 of 5 plans, `Problems: none`, exit 0.

**Files:** `bundles/base/scripts/phase_status.py`
**Action:** MODIFY
**Change:** Add `list_report(root)` and the `--list` flag: a section `Intents` (every `intent/INT-*.md`, in number order), a section `Plans` (every plan file of any form), each line `<key> <state> <path>` plus `delivered by ...` or `replaced by ...`, then a section `Problems` (or `Problems: none`): (a) `implemented` with a task `[ ]` or `[~]`, shown in its own line as `implemented, NOT COMPLETE (<n> open)`; (b) `implemented` without delivered by; (c) an intent `implemented` while one of its plans is `draft`, `accepted` or `in progress`; (d) `superseded` without replaced by; (e) a replaced-by or replaces link with no matching link back, or to a missing file; (f) `abandoned` without status by, built or left to clean up; (g) an unknown state. Read only; standard library only.
**Acceptance:** `python3 bundles/base/scripts/phase_status.py --list --root .` lists every file in `intent/` and every plan in `docs/plans/`, exit 0.
**Todo:** [x]

---

### Task 11 — Test the keys, states and list

Note: added 43 cases on temporary repositories; no existing case changed. `.venv/bin/python -m pytest bundles/base/tests/test_phase_status.py -q`: 83 passed.

**Files:** `bundles/base/tests/test_phase_status.py`
**Action:** MODIFY
**Change:** Add cases on temporary repositories: each name form resolves to its three files; `INT-30_PLAN_naming` is separate from `INT-30_PLAN`; status `not recorded`, derived `accepted`, `closed`; an abandoned plan shows the dropped count and the "do not start" line; one case for each problem (a) to (g); a consistent superseded pair reports no problem; the script writes nothing (reuse the existing read-only check's approach). Existing cases stay unchanged.
**Acceptance:** `.venv/bin/python -m pytest bundles/base/tests/test_phase_status.py -q` passes.
**Todo:** [x]

---

### Task 12 — Describe the list in the command files

Note: new usage in both files; "does not read intent files" is now said of the key forms only, and `--list` of the current branch. `build.py --check` printed `lint ok`; `bt -k phase_status`: 96 passed, 2061 deselected. CP2 Verification: `--list` showed 37 intents and 5 plans with a state; `bt`: 2156 passed, 1 skipped (`skills_ref` not installed), 0 failed.

**Files:** `bundles/base/commands/phase-status.md`, `phase-status.prompt.md`
**Action:** MODIFY
**Change:** Set the usage in `description` and `argument-hint` to `<phase number | INT-<n> | PLAN_<slug> | --list> [--pr-body <file>]`; say that `--list` reads intents and plans on the current branch only. Keep the `allowed-tools` line and the inline run form that `lint` requires.
**Acceptance:** `python3 bundles/base/tools/build.py --check` prints `lint ok`; `bt -k phase_status` passes.
**Todo:** [x]

---

**Verification:** `python3 bundles/base/scripts/phase_status.py --list --root .` shows every intent and plan of this repository with a state, and `bt` passes, with counts.

### CP3 — The guard allows what the roles must write

### Task 13 — Let the reviewer and the coordinator write what the new rules ask

Note: widened `REVIEW_FILE_RE` and added `delivery_edit`. It takes a third argument, the repository path the allowlists judge (so worktrees and symlinks are judged as before). It is narrower than the Change line in three ways: both lines must be in the frontmatter or plan header; the "delivered by" value may not hold a line break or an HTML comment mark; in frontmatter the added line must be followed by a key, a comment or `---`. `build.py --check` printed `lint ok`; the installed guard was not touched (Task 21).

**Files:** `bundles/base/hooks/guard.py`
**Action:** MODIFY
**Change:** (1) Widen `REVIEW_FILE_RE` to the three review forms of the name table. (2) Add `delivery_edit(args, full)` and call it in `run` when a `coordinator` write is refused by the allowlist rule, for Claude's `Edit` only. It returns true when all hold: `replace_all` is not true; the path is `intent/INT-*.md` or a plan file; `old_string` covers whole lines and occurs exactly once in the file; exactly one line is removed, `status: in progress` or `**Status:** in progress`; exactly one matching `status: implemented` or `**Status:** implemented` line is added, with at most one `delivered_by:` / `**Delivered by:**` line and nothing else. Protected-file and definition refusals are unchanged. Update the header docstring and the allowlist message.
**Acceptance:** covered by Task 14.
**Todo:** [x]

---

### Task 14 — Test the two allowances

Note: added 70 `test_int30_*` cases; no existing case changed. `.venv/bin/python -m pytest bundles/base/tests/test_guard.py -q`: 1769 passed. CP3 Verification: `bt` 2227 passed, 1 skipped (`skills_ref` not installed), 0 failed.

**Files:** `bundles/base/tests/test_guard.py`
**Action:** MODIFY
**Change:** Allowed for `reviewer`: `INT-30_REVIEW.md`, `INT-30_REVIEW_naming.md`, `REVIEW_login-timeout.md`, the existing numbered ones. Refused: `INT-30_PLAN.md`, `INT-30_review.md`. Allowed for `coordinator`: the status edit on an intent and on a plan. Refused: `draft` to `implemented`, `accepted_by` or **Approved by** in the same edit, a changed task line, `replace_all`, `Write` of an existing plan, `abandoned` as the new value, a "delivered by" line added with no status change. Existing cases stay unchanged.
**Acceptance:** `.venv/bin/python -m pytest bundles/base/tests/test_guard.py -q` passes.
**Todo:** [x]

---

### Task 25 — Flag an implemented intent whose plan has no state line and open tasks

Note: `plans_of` now keeps each plan's open-task count and `list_report` adds the problem. `phase_status.py --list --root .`: 38 intents, 5 plans, `Problems: none`, exit 0.

Added after CP2 from open question 8: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/scripts/phase_status.py`
**Action:** MODIFY
**Change:** In `list_report`, keep each plan's open-task count (`still_open`) with its path and state in `plans_of`. In the loop over implemented intents, when a plan's state is `NOT_RECORDED` and its count is above 0, add a problem on the intent: `implemented, but its plan <path> has no state line and <n> task(s) still [ ] or [~]`. A plan with no state line and no open task is not a problem. Problem (c) for `draft`, `accepted` and `in progress` plans stays as it is, and a `closed` intent is not checked.
**Acceptance:** covered by Task 26.
**Todo:** [x]

---

### Task 26 — Test the flag for a plan with no state line

Note: added the named test; `test_phase_status.py`: 84 passed (the new test: 1 passed).

Added after CP2 from open question 8: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/tests/test_phase_status.py`
**Action:** MODIFY
**Change:** Add one test, `test_an_implemented_intent_with_a_plan_that_has_no_state_line_and_open_tasks`: an `implemented` intent with "delivered by", one plan naming it on its **Source intent** line with no **Status** line and one `[ ]` task, and a second such plan with all tasks `[x]`. `--list` reports exactly one problem, for the first plan. Existing cases stay unchanged.
**Acceptance:** `.venv/bin/python -m pytest bundles/base/tests/test_phase_status.py -q` passes; `python3 bundles/base/scripts/phase_status.py --list --root .` exits 0.
**Todo:** [x]

---

**Verification:** `bt` passes, with counts, and the coder reports the new refused cases by name.

**Verification of Tasks 25 and 26:** the coder reports the new test by name with its result.

### CP4 — The agents follow the rules

### Task 28 — Refuse a second "delivered by" line in the coordinator's edit

Note: added the header check to `delivery_edit` and the two docstring sentences. Failing first, with the Task 29 tests and the unchanged guard, `.venv/bin/python -m pytest bundles/base/tests/test_guard.py -q`: 5 failed, 1772 passed; after the change: 1777 passed. `build.py --check`: `lint ok`. Installed guard not touched.

Added after CP3 from open question 10: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/hooks/guard.py`
**Action:** MODIFY
**Change:** In `delivery_edit`, after the status-only return (`after == expected`) and before the loop that accepts an added line, return `False` when a header line of the file as it is now (`before[:header_end(before, is_intent)]`) starts with `delivered_by:` (intent) or `**Delivered by:**` (plan), with no trailing space required. An empty or placeholder value counts as a line. The status-only edit stays allowed on such a file, and a line of that form below the header does not count. Say this in the `delivery_edit` docstring and in the module docstring's sentence on the delivery edit. Change nothing else: no other allowance, no refusal message. The existing path exception route is unchanged.
**Acceptance:** covered by Task 29.
**Todo:** [x]

---

### Task 29 — Test the refusal of a second "delivered by" line

Note: added the five refused cases and the two named tests (14 selected delivery tests pass); no existing case changed. `.venv/bin/python -m pytest bundles/base/tests/test_guard.py -q`: 1777 passed. Verification of Tasks 28 and 29: `bt` 2235 passed, 1 skipped (`skills_ref` not installed), 0 failed.

Added after CP3 from open question 10: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/tests/test_guard.py`
**Action:** MODIFY
**Change:** Add to `REFUSED_DELIVERY`, each with a `content` whose header already has the line and an edit that changes the status and adds another: "a second delivered by line in a plan", "a second delivered by line in an intent", "a delivered by line beside an empty one in a plan" (`**Delivered by:**`), "a delivered by line beside an empty one in an intent" (`delivered_by:`) and "a delivered by line beside a placeholder" (`delivered_by: "<pull request>"`). Add `test_int30_an_existing_delivered_by_line_does_not_stop_the_status_edit`: for a plan and an intent that have the line, the status-only edit exits 0. Add `test_int30_a_delivered_by_line_below_the_header_does_not_count`: a plan with the line after `## Tasks` still takes one added header line. Existing cases stay unchanged.
**Acceptance:** `.venv/bin/python -m pytest bundles/base/tests/test_guard.py -q` passes.
**Todo:** [x]

---

### Task 15 — Teach the planner the names, numbers and states

Note: new names in the description, "Writing the plan" (with `**Status:** draft` and the branch check) and the amendment section, `<review file> F<id>`, and a new `## Stopped and replaced work` section. `bt -k planner` after Task 19: 265 passed.

**Files:** `bundles/base/agents/planner.agent.md`
**Action:** MODIFY
**Change:** In `description`, `## Writing the plan` and `## Amending a plan from a review`, use the new names (amend the older file under its own name). Replace "scanning for `PHASE_*_PLAN.md` and incrementing" by: name by intent, check every ref as the lifecycle document says, add a suffix when the name is taken. Add: write `**Status:** draft`; claim an intent number before writing a new intent; before planning, say so if the intent or an existing plan is `abandoned` or `superseded` and do not plan it without the owner's yes; propose abandonment or replacement, and write it (with both links and the `[-]` marks) only after the owner's explicit yes. Change `REVIEW_PLAN_<N>.md F<id>` to `<review file> F<id>`.
**Acceptance:** `bt -k planner` passes after Task 19.
**Todo:** [x]

---

### Task 16 — Make the coder mark the start and refuse stopped work

Note: added the status check before the **Approved by** check (startup steps renumbered), `[-]` in the marker list and a `### States` section. `bt -k coder`: 557 passed.

**Files:** `bundles/base/agents/coder.agent.md`
**Action:** MODIFY
**Change:** In `### On startup`, before the **Approved by** check: read **Status** and the intent's `status`; if either is `abandoned` or `superseded`, start no task, say which and why, and point to the replacement; an approval or an instruction to execute does not override this. Never start a task marked `[-]`. When it starts the first task, set the plan's status and its intent's `status` to `in progress` (add the plan line if an older plan has none). It never sets `implemented`, `abandoned` or `superseded` on its own.
**Acceptance:** `bt -k coder` passes.
**Todo:** [x]

---

### Task 17 — Give the coordinator the closing step

Note: added `## Closing work`, the number claim in `## Process gaps`, the new names and the ready-check exception in both files; `REVIEW_CYCLE.md` links the lifecycle document for the state steps. Beyond the Change line, so the agent does not contradict itself: the `edit` tool rule and the "do not edit plans" line under "What you do not do" now name "Closing work" as the one exception. `bt -k "coordinator or review_cycle"` after Task 19: 258 passed.

**Files:** `bundles/base/agents/coordinator.agent.md`, `bundles/base/process/REVIEW_CYCLE.md`
**Action:** MODIFY
**Change:** Coordinator: a `## Closing work` section: when the cycle has ended and every task is `[x]` or `[-]`, set the plan to `implemented` with **Delivered by** (the pull request read with `gh pr view`); set the intent only when none of its plans is still open; run `python3 .manifold/phase_status.py --list` and report its Problems; with an open task, do not mark, say which; commit and push only with the owner's go-ahead; the owner's merge confirms. Add the number check to `## Process gaps`. Use the new review names. In `REVIEW_CYCLE.md` use the new names, add the state steps to the sequence by linking the lifecycle document, and add to ready-check line 1, in both files, this exception: no further review is needed when the only changes since the reviewed commit are status and "delivered by" lines (`git diff <reviewed commit>..HEAD` shows no other line); CI of the final commit is still read and confirmed by the owner.
**Acceptance:** `bt -k "coordinator or review_cycle"` passes after Task 19.
**Todo:** [x]

Added after CP3 from open question 11: Task 30 qualifies the **Delivered by** step above.

---

### Task 30 — Keep an existing "delivered by" line in the coordinator's closing step

Note: added the sentence, on one line, after the two marking steps. The `grep -c` acceptance command printed `1`; Task 31 passes.

Added after CP3 from open question 11: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/agents/coordinator.agent.md`
**Action:** MODIFY
**Change:** In the `## Closing work` section that Task 17 creates, add this sentence, on one line, after the steps that set the plan and the intent to `implemented`: "When the header of a plan or intent already has a \"Delivered by\" line, even an empty or placeholder one, change only its status and report the existing line." It applies to both files (`**Delivered by:**` and `delivered_by:`). Do not add, replace or remove a "delivered by" line in that case. Change nothing else.
**Acceptance:** `grep -c 'report the existing line' bundles/base/agents/coordinator.agent.md` prints `1`; Task 31 passes.
**Todo:** [x]

---

### Task 18 — Give the reviewer and the test agents the new names

Note: new names in the three agents (review file takes the plan's key); the test agents stop on an `abandoned` or `superseded` plan and skip `[-]` tasks; the reviewer's Compliance pass reports the three state problems. `bt -k "reviewer or test_planner or int25"` after Task 19: 194 passed.

**Files:** `bundles/base/agents/reviewer.agent.md`, `test-planner.agent.md`, `test-coder.agent.md`
**Action:** MODIFY
**Change:** Use the new names, the review file taking the plan's key. `test-planner` and `test-coder` stop on an `abandoned` or `superseded` plan and skip `[-]` tasks. `reviewer`: report under **Compliance** a plan or intent marked `implemented` with an open task, a state changed to `abandoned` or `superseded` with no recorded owner decision, and, when a change departs from a live document, a contradiction between two live ones.
**Acceptance:** `bt -k "reviewer or test_planner or int25"` passes after Task 19.
**Todo:** [x]

---

### Task 19 — Test the agent behavior text

Note: added `test_agents_follow_the_artifact_lifecycle`. Before the test edits: 4 failed, 2231 passed, 1 skipped (the old names). Changed expected strings, approved by the owner in open question 5: "You edit only `docs/plans/REVIEW_PLAN_<N>.md`" to `INT-<n>_REVIEW.md`; "`REVIEW_PLAN_<N>.md F<id>`" to "`<review file> F<id>`"; `COORDINATOR_DUTIES` sequence "`docs/plans/REVIEW_PLAN_<N>.md`" to "`docs/plans/INT-<n>_REVIEW.md`"; `CYCLE_STEPS` `REVIEW_PLAN_<N>.md` to `INT-<n>_REVIEW.md`; int25 `PHASE_<N>_TEST_PLAN.md` to `INT-<n>_TEST_PLAN.md`. `bt`: 2238 passed, 1 skipped (`skills_ref` not installed), 0 failed.

**Files:** `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Change the old-name strings in: `test_reviewer_is_read_only_and_never_approves`, `test_planner_groups_tasks_into_checkpoints_and_amends_a_plan_from_a_review`, `COORDINATOR_DUTIES["runs the loop in the written order"]`, `CYCLE_STEPS` and `test_int25_reviewer_checks_a_test_plan_for_reflection_inside_the_tests_pass_and_never_approves_it`. Add `test_agents_follow_the_artifact_lifecycle` over both formats: the planner's ref check and owner-only abandon; the coder's stop on `abandoned` and `superseded` and its `in progress`; the coordinator's `implemented` and "Delivered by"; the test agents' stop. Record each changed assertion in the note; stop and ask for any other failure.
**Acceptance:** `bt` passes.
**Todo:** [x]

---

### Task 31 — Test that the coordinator keeps an existing "delivered by" line

Note: added the named test. The acceptance command reports 2 passed.

Added after CP3 from open question 11: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Add `test_int30_coordinator_leaves_an_existing_delivered_by_line`, parametrized over `claude` and `copilot` and reading the agent with `_coordinator(fmt)`, as `test_t33_coordinator_carries_every_intent_duty_and_the_owner_decisions` does. Assert that the text carries `already has a "Delivered by" line`, `even an empty or placeholder one` and `change only its status and report the existing line`. Existing cases stay unchanged by this task.
**Acceptance:** `.venv/bin/python -m pytest bundles/base/tests/test_bundle.py -q -k coordinator_leaves_an_existing_delivered_by_line` reports 2 passed.
**Todo:** [x]

---

### Task 27 — Name the list command in the how-to guide

Note: added the sentence at the end of item 6. The `grep -c` acceptance command printed `1`; `bt -k howto`: 11 passed. CP4 Verification: `build.py --check` printed `lint ok`; `bt` 2238 passed, 1 skipped (`skills_ref` not installed), 0 failed. Server tests: 1146 passed, 5 xfailed; live checker tests: 24 passed; vendored web check: match.

Added after CP2 from open question 9: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/HOWTO.md`
**Action:** MODIFY
**Change:** At the end of item 6 under `## How to start`, add this one sentence: "To see the state of every intent and plan on the current branch, run `/phase-status --list`, or ask the agent to run `python3 .manifold/phase_status.py --list`." Change nothing else; `docs/process/HOWTO.md` is refreshed by Task 21.
**Acceptance:** `grep -c 'phase_status.py --list' bundles/base/HOWTO.md` prints `1`; `bt -k howto` passes.
**Todo:** [x]

---

### Task 32 — Set an intent to `in progress` only from `accepted`

Note: replaced the first clause of the coder's `### States` section and added the condition to the lifecycle row `in progress`; the plan-line rule is unchanged (open question 13, default). Task 33 passes; `build.py --check`: `lint ok`.

Added after CP4 from open question 12: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/agents/coder.agent.md`, `bundles/base/process/ARTIFACT_LIFECYCLE.md`
**Action:** MODIFY
**Change:** In the coder's `### States` section, replace the first clause with: "When you start the first task, set the plan's **Status** and its intent's `status` to `in progress`, the intent's only when it is `accepted` or already `in progress`: with any other status, or none, change nothing on the intent and report it." Keep the rest of the section, including the rule for the plan line (open question 13). In the lifecycle document, `## Who changes a state`, row `in progress`, add: "on the intent only when it is `accepted` or already `in progress`".
**Acceptance:** covered by Task 33.
**Todo:** [x]

---

### Task 33 — Test the condition on the intent

Note: added `test_int30_coder_moves_an_intent_to_in_progress_only_from_accepted` and the helper `_lifecycle_section`. `.venv/bin/python -m pytest bundles/base/tests/test_bundle.py -q -k "only_from_accepted or lifecycle"`: 6 passed.

Added after CP4 from open question 12: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Add `test_int30_coder_moves_an_intent_to_in_progress_only_from_accepted`: in both formats (`_both_flavors("coder")`) the text carries `only when it is `accepted` or already `in progress`` and `change nothing on the intent and report it`; the `## Who changes a state` section of `process/ARTIFACT_LIFECYCLE.md` carries the first phrase. Existing cases stay unchanged.
**Acceptance:** `.venv/bin/python -m pytest bundles/base/tests/test_bundle.py -q -k "only_from_accepted or lifecycle"` passes.
**Todo:** [x]

---

### Task 34 — Require every other plan to be finished before an intent is `implemented`

Note: replaced the clause in the coordinator's Closing work step 3 and in the lifecycle document's `### Implemented` step 3. Task 35 passes; `build.py --check`: `lint ok`.

Added after CP4 from open question 12: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/agents/coordinator.agent.md`, `bundles/base/process/ARTIFACT_LIFECYCLE.md`
**Action:** MODIFY
**Change:** In the coordinator's `## Closing work`, step 3, replace "only when none of its plans is still open." with: "only when none of its plans is still open: every other plan of the intent is `implemented`, `abandoned` or `superseded`. A plan of the intent is one named for it or naming it on its **Source intent** line; one with no **Status** line counts as open. Otherwise leave the intent and say which plan is open and its state." In the lifecycle document, `### Implemented`, step 3, replace "only when none of its plans is still open." with "only when every other plan of the intent is `implemented`, `abandoned` or `superseded`."
**Acceptance:** covered by Task 35.
**Todo:** [x]

---

### Task 35 — Test the condition on the other plans

Note: added `test_int30_intent_is_implemented_only_when_every_other_plan_is_finished`. `.venv/bin/python -m pytest bundles/base/tests/test_bundle.py -q -k "every_other_plan or lifecycle"`: 6 passed.

Added after CP4 from open question 12: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Add `test_int30_intent_is_implemented_only_when_every_other_plan_is_finished`: ``every other plan of the intent is `implemented`, `abandoned` or `superseded` `` is in `_coordinator("claude")`, `_coordinator("copilot")` and the `### Implemented` section of the lifecycle document; the coordinator text also carries `counts as open`. Existing cases stay unchanged (`none of its plans is still open` stays in the coordinator text).
**Acceptance:** `.venv/bin/python -m pytest bundles/base/tests/test_bundle.py -q -k "every_other_plan or lifecycle"` passes.
**Todo:** [x]

---

### Task 36 — Put the "change status only" rule in the lifecycle document

Note: added the sentence after the numbered list of `### Implemented`. Task 37 passes; `build.py --check`: `lint ok`.

Added after CP4 from open question 12: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/process/ARTIFACT_LIFECYCLE.md`
**Action:** MODIFY
**Change:** In `### Implemented`, after the numbered list, add: "When the header of a plan or intent already has a \"Delivered by\" line, even an empty or placeholder one, change only its status and report the existing line."
**Acceptance:** covered by Task 37.
**Todo:** [x]

---

### Task 37 — Test the rule in the lifecycle document

Note: added `test_int30_lifecycle_keeps_an_existing_delivered_by_line`. `.venv/bin/python -m pytest bundles/base/tests/test_bundle.py -q -k lifecycle_keeps_an_existing`: 1 passed.

Added after CP4 from open question 12: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Add `test_int30_lifecycle_keeps_an_existing_delivered_by_line`: the `### Implemented` section of the lifecycle document carries `already has a "Delivered by" line`, `even an empty or placeholder one` and `change only its status and report the existing line`.
**Acceptance:** `.venv/bin/python -m pytest bundles/base/tests/test_bundle.py -q -k lifecycle_keeps_an_existing` passes.
**Todo:** [x]

---

### Task 38 — Narrow the review exception where it is defined

Note: replaced the sentence in ready-check line 1 of `REVIEW_CYCLE.md` and put the same words in the coordinator's `## Ready check` parentheses. Task 40 passes; `build.py --check`: `lint ok`.

Added after CP4 from open question 12: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/process/REVIEW_CYCLE.md`, `bundles/base/agents/coordinator.agent.md`
**Action:** MODIFY
**Change:** In line 1 of `## The ready check`, replace the sentence that starts "No further review is needed" with: "No further review is needed when the only changes since the reviewed commit are, in the headers of intents and plans, a status changed from `in progress` to `implemented` and the \"delivered by\" line added with it, and nothing else (check with `git diff <reviewed commit>..HEAD`); any other changed line needs a review. CI of the final commit is still read and confirmed by the owner." In the coordinator's `## Ready check`, put the same words inside the existing parentheses after "a review of the final commit exists".
**Acceptance:** covered by Task 40.
**Todo:** [x]

---

### Task 39 — Mention the exception where the review rule is stated

Note: added the one sentence in the how-to step 11, the pull request template (item 4 of the Ready check instructions, table unchanged) and two places in `REVIEW_CYCLE.md`; installed copies not touched. Task 40 passes; `build.py --check`: `lint ok`.

Added after CP4 from open question 12: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/HOWTO.md`, `bundles/base/templates/PULL_REQUEST_TEMPLATE.md`, `bundles/base/process/REVIEW_CYCLE.md`
**Action:** MODIFY
**Change:** Add this mention, as one sentence: "One exception needs no further review: since the reviewed commit, only a status changed from `in progress` to `implemented` and the \"delivered by\" line added with it, nothing else (see \"The ready check\" in `docs/process/REVIEW_CYCLE.md`)." Places: (1) `HOWTO.md`, `### 11. The ready check`, at the end of "What usually happens"; (2) the pull request template, `## Ready check`, as item 4 of the first **Instructions** list, outside any HTML comment, table unchanged; (3) `REVIEW_CYCLE.md`, at the end of the bullet "What stops a pull request from being marked ready", and after "What it keeps: a review of the final commit ..." in `## Light path for text fixes`. `docs/process/` and `docs/templates/` copies are refreshed by Task 21.
**Acceptance:** covered by Task 40.
**Todo:** [x]

---

### Task 40 — Test that the narrowed exception is stated everywhere

Note: added `test_int30_review_exception_is_narrow_wherever_it_is_stated`. The acceptance command reports 62 passed, 320 deselected. Verification of Tasks 32 to 40 and of CP4: `build.py --check` printed `lint ok`; `bt` 2242 passed, 1 skipped (`skills_ref` not installed), 0 failed; the four new tests each passed. Server tests: 1146 passed, 5 xfailed; live checker tests: 24 passed; vendored web check: match.

Added after CP4 from open question 12: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Add `test_int30_review_exception_is_narrow_wherever_it_is_stated`: each of ``from `in progress` to `implemented` ``, `"delivered by" line` and `nothing else` is in the `## The ready check` section of `REVIEW_CYCLE.md`, the `## Ready check` section of `_coordinator` in both formats, step 11 of `_howto()`, the visible `## Ready check` section of `_pr_template()` (HTML comments removed), the "What stops a pull request" bullet and the `## Light path for text fixes` section. Assert that `are status and "delivered by" lines` is in none of those texts. Existing cases stay unchanged.
**Acceptance:** `.venv/bin/python -m pytest bundles/base/tests/test_bundle.py -q -k "review_exception or review_cycle or howto or pr_template or pull_request or coordinator"` passes.
**Todo:** [x]

---

### Task 41 — Set a plan to `in progress` only from an unfinished status

Note: added the sentence to the coder's `### States` section and the condition to the lifecycle row `in progress`; installed copies not touched. Task 42 passes; `build.py --check`: `lint ok`.

Added after CP4 from open question 13: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/agents/coder.agent.md`, `bundles/base/process/ARTIFACT_LIFECYCLE.md`
**Action:** MODIFY
**Change:** In the coder's `### States` section, after the first sentence (it ends "change nothing on the intent and report it."), add: "Set the plan's only when its status line is missing, `draft`, `accepted` or `in progress`: with any other status, leave the line and report it." Keep the first sentence and the rest of the section as they are. In the lifecycle document, `## Who changes a state`, row `in progress`, add before "on the intent only when": "on the plan only when its status line is missing, `draft`, `accepted` or `in progress`;" (that row now says the `coder` sets the plan's line whatever it was).
**Acceptance:** covered by Task 42.
**Todo:** [x]

---

### Task 42 — Test the condition on the plan

Note: added `test_int30_coder_sets_a_plan_to_in_progress_only_from_an_unfinished_status`; no existing case changed. The acceptance command reports 8 passed, 375 deselected. Verification of Tasks 41 and 42 and of CP4: `build.py --check` printed `lint ok`; `bt` 2243 passed, 1 skipped, 0 failed; the new test passed. Server tests: 1146 passed, 5 xfailed; live checker tests: 24 passed; vendored web check: match.

Added after CP4 from open question 13: the owner, in chat, Dec 29, 2026.

**Files:** `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Add `test_int30_coder_sets_a_plan_to_in_progress_only_from_an_unfinished_status`: in both formats (`_both_flavors("coder")`) the text carries ``only when its status line is missing, `draft`, `accepted` or `in progress` `` and `leave the line and report it`; `_lifecycle_section("## Who changes a state")` carries the first phrase. Existing cases stay unchanged.
**Acceptance:** `.venv/bin/python -m pytest bundles/base/tests/test_bundle.py -q -k "unfinished_status or only_from_accepted or lifecycle"` passes.
**Todo:** [x]

---

**Verification:** `python3 bundles/base/tools/build.py --check` prints `lint ok` and `bt` passes, with counts.

**Verification of Tasks 32 to 40** (run before checkpoint 5 starts): `python3 bundles/base/tools/build.py --check` prints `lint ok`, `bt` passes with counts, and the coder reports the four new tests by name with their results.

**Verification of Tasks 41 and 42** (run before checkpoint 5 starts): `python3 bundles/base/tools/build.py --check` prints `lint ok`, `bt` passes with counts, and the coder reports the new test by name with its result.

**Verification of Tasks 28 and 29:** the coder reports the new refused cases and tests by name with their results.

**Verification of Tasks 30 and 31:** the coder reports the new test by name with its result.

### CP5 — This repository uses it

### Task 20 — Write this repository's naming convention

Note: replaced the bullet and the outdated sentence in `docs/plans/README.md`. `cd server && ../.venv/bin/python -m pytest -q`: 1146 passed, 5 xfailed; `test -f docs/plans/../process/ARTIFACT_LIFECYCLE.md` succeeded after Task 21 installed the file.

**Files:** `docs/plans/README.md`
**Action:** MODIFY
**Change:** Replace the `PHASE_<N>_PLAN.md` bullet with the new plan name, one sentence that the numbered files keep their names, and a link to `../process/ARTIFACT_LIFECYCLE.md`. Replace the outdated sentence "The first ones will appear when this repository starts to use its own agents."
**Acceptance:** `cd server && ../.venv/bin/python -m pytest -q` passes (its link checks included); the new link resolves.
**Todo:** [x]

---

### Task 21 — Refresh this repository's own install

Note: built into `.manifold/scratch/dist` (0.3.1); dry run showed no file modified by a person and no settings file; `--apply` without `--force` exited 0 (18 files updated, 1 created, manifest rewritten). `install.py --status` lists 26 files, all `ok`; `git diff` of `AGENTS.md` lies inside the managed block; frontmatter changes are description and argument-hint text only. Not committed.

**Files:** `.claude/`, `.manifold/`, `docs/process/`, `docs/templates/`, `AGENTS.md` (all written by the installer)
**Action:** MODIFY
**Change:** Build with `python3 bundles/base/tools/build.py --out .manifold/scratch/dist`, unzip there, run that folder's `install.py --target <this worktree>` as a dry run, then with `--apply` and without `--force`. A file reported as modified by a person stops the task: show the diff and ask. Commit apart from the source changes.
**Acceptance:** `install.py --status` reports no modified file; `git diff --stat` lists only installer-managed files; `AGENTS.md` changes only inside the managed block.
**Todo:** [x]

---

### Task 22 — Propose a state for every existing intent and plan

Note: no file changed by this task. The table was shown in chat and the owner answered "I can confirm this" (Dec 29, 2026, relayed by the coordinator), with Phase 1's three unobserved checks to "Keep them open".

**Files:** none
**Action:** none (a table in chat)
**Change:** Change no file in this task. Give one table: file, proposed state, evidence (merged pull request or release from `git log`, ticked tasks), open tasks with the proposed `[-]` reason. Propose `implemented` only with that evidence; intents and plans with partial delivery stay `accepted` or `in progress`. Stop for the owner's answer.
**Acceptance:** the owner answers the table in chat.
**Todo:** [x]

---

### Task 23 — Write the confirmed states

Note: wrote status and "delivered by" lines in the five plans and INT-20 to 23, 25 to 27 and 30, and the Phase 4 markers (Tasks 33, 34, 38 to 40 done; 22, 32, 35, 36, 37, 55 dropped). No human field changed. `python3 .manifold/phase_status.py --list`: intents 24 draft, 6 accepted, 1 in progress, 7 implemented; plans 2 in progress, 3 implemented; `Problems: none`.

**Files:** `intent/*.md`, `docs/plans/PHASE_*_PLAN.md`
**Action:** MODIFY
**Change:** Add exactly the confirmed state fields, and `[-]` marks on the confirmed tasks, including the Phase 4 round 10 abandoned tasks. Change no other text and no human field.
**Acceptance:** `git diff` shows only state fields, `status:` values and `**Todo:**` markers; `python3 .manifold/phase_status.py --list` shows the confirmed states and `Problems: none`, or each problem is one the owner accepted in chat.
**Rollback:** `git revert` of this task's commit.
**Todo:** [x]

---

### Task 24 — Show that two branches merge cleanly

Note: added the named test (and the `os` and `shutil` imports); no existing case changed. `.venv/bin/python -m pytest bundles/base/tests/test_phase_status.py -q -k merge`: 2 passed, 83 deselected. CP5 Verification: `--list` showed the confirmed states, `Problems: none`; `bt`: 2244 passed, 1 skipped, 0 failed. `build.py --check`: `lint ok`; server tests: 1146 passed, 5 xfailed; live checker tests: 24 passed; vendored web check: match.

**Files:** `bundles/base/tests/test_phase_status.py`
**Action:** MODIFY
**Change:** Add `test_two_branches_with_their_own_plan_and_review_merge_without_conflict`: in a temporary git repository (local identity set in that repository only, signing off there), create `INT-1_PLAN.md` with `INT-1_REVIEW.md` on one branch and `INT-2_PLAN.md` with `INT-2_REVIEW.md` on another; merging both succeeds and `--list` shows two plans. Skip if `git` is absent.
**Acceptance:** `.venv/bin/python -m pytest bundles/base/tests/test_phase_status.py -q -k merge` passes.
**Todo:** [x]

---

**Verification:** `python3 .manifold/phase_status.py --list` prints every intent and plan with the state the owner confirmed, and `bt` passes, with counts.

## Completion checklist

- [x] All tasks marked [x] by the coder
- [x] `python3 bundles/base/tools/build.py --check` passes clean
- [x] `.venv/bin/python -m pytest bundles/base/tests -q` and `cd server && ../.venv/bin/python -m pytest -q` pass clean (no regressions)
- [x] No [~] blocked items outstanding
- [ ] Level aimed at: mergeable (see "Definition of done" in `docs/process/REVIEW_CYCLE.md`). Open: not reached. No review has been run, hosted CI has not run on the final commit (it is not pushed), and the human tick in the pull request is not there.
- [x] Summary note added by the coder below this line

### Completion summary (Dec 29, 2026, at head `d8a06ed`)

**Result.** Tasks 1 to 42 are `[x]` in checkpoints CP1 to CP5. The plan stays `in progress`.

**Files changed** (`git diff --stat 641202e..HEAD`, 67 files before this summary; the range also holds the planning commits of this branch):

- Bundle: the new `bundles/base/process/ARTIFACT_LIFECYCLE.md`; six agents, the two `phase-status` command files, `hooks/guard.py`, `scripts/phase_status.py`, `tools/build.py`, six templates, `HOWTO.md`, `README.md`, `process/REVIEW_CYCLE.md` and the three test files.
- This repository: the installer refresh of `.claude/`, `.manifold/`, `docs/process/`, `docs/templates/` and `AGENTS.md`; `docs/plans/README.md`; state lines in the Phase 1 to 4 plans and in the intents the owner confirmed.
- Planning: this plan, `docs/plans/design/V0.4.0_INTENT_SET.md` and the intents INT-30 to INT-38.

**Deviations from the plan**

- Tasks 25 to 42 were added after checkpoints, from the owner's answers to open questions 8 to 13.
- Task 13: the coordinator's allowance is narrower than its Change line in three ways (see its note).
- Task 17: the coordinator's `edit` tool rule and its "What you do not do" line also name "Closing work".
- Tasks 7 and 19: expected file-name strings in `test_bundle.py` were changed, as the owner allowed in open question 5. No existing case in `test_guard.py` or `test_phase_status.py` lost a line.

**Gates run at `d8a06ed`** (locally, in this worktree)

- `python3 bundles/base/tools/build.py --check`: `lint ok`.
- `.venv/bin/python -m pytest bundles/base/tests -q`: 2244 passed, 1 skipped (`skills_ref` is not installed; not approved).
- `cd server && ../.venv/bin/python -m pytest -q`: 1146 passed, 5 xfailed, 33 warnings.
- `.venv/bin/python -m pytest tests/live -q`: 24 passed.
- `.venv/bin/python tools/vendor_web.py --check`: `vendored files match a fresh build`.
- `install.py --status` (from `.manifold/scratch/dist/manifold-base-0.3.1`): all 26 installed files `ok`.
- `python3 .manifold/phase_status.py --list`: 38 intents (24 draft, 6 accepted, 1 in progress, 7 implemented), 5 plans (2 in progress, 3 implemented), `Problems: none`.
- Type-check: none exists. Hosted CI: not run on this head; draft pull request 45 is open, and the branch on origin stands at `48e2adc`, before CP1.

**Rule exceptions** (source: the coordinator's copy of the reports each run returned to it):

- Coder, first CP1 run: went past the unmet `.venv` prerequisite without the owner being asked, on the coordinator's brief, and continued past blocked tasks to later CP1 tasks. No shell writes, installs or commits.
- Coder, CP2 run: `phase_status.py --list --root . > /dev/null` to read the exit code; no file written.
- Planner, first run (writing the plan), and the coordinator once: read-only commands discarded error output with `2>/dev/null`; no file written.
- All later planner and coder runs, including the one that wrote this summary: none reported.
- The coordinator recorded none of these as a breach. The guard log in the main checkout has no new line; the agents' transcripts were not compared.

**Deferred items and follow-ups**

- Not yet done: the review of this change, the push, hosted CI and the human tick. No test plan exists (`PHASE_5_TEST_PLAN.md`).
- Claude Code loads the new agent text and guard from the main checkout, so they take effect after the merge (see "Concerns flagged").
- GitHub Copilot was not tested; its guard does not get the new `coordinator` allowance.
- Out of scope, still open: `phase_status.py` reads only the first box of a `**Todo:**` line with several boxes, and not a `- **Todo:**` list line; walkthrough files are still numbered in sequence.
- `bundles/base/VERSION` is not bumped and 0.4.0 is not released.
- Phase 1 stays `in progress`: the owner chose to keep its three unobserved checks open.

## Review amendment (round 1)

**Source:** `docs/plans/REVIEW_PLAN_5.md`, revision 1 (reviewed commit `fd0b78b`), and the owner's decisions in chat on Dec 29, 2026.
**Amendment approved by:** Michael Hay on Dec 29, 2026
**Instructions:** read this amendment, then replace the whole slug above, brackets included, with your name and the date. The planner and every other agent leave it as it is; the coder will not run the repair checkpoint while it holds a slug.

**What your signature also accepts:** Tasks 25 to 42, added after the **Approved by** signature from your answers to open questions 8 to 13.

The rules under "Existing tests" above apply: an existing test that fails stops the coder, who asks.

### CP6 — Repairs from review round 1

### Task 43 — Mark the deferred GitHub App work in the Phase 4 plan

**Source:** `REVIEW_PLAN_5.md F1`; the owner: the GitHub App work is deferred, to be resumed under INT-7 (accepted), not part of 0.4.0, and not dropped.
**Files:** `docs/plans/PHASE_4_PLAN.md`
**Action:** MODIFY
**Change:** Change only markers, plus the one note below. A deferred `**Todo:**` line reads `[-] deferred to INT-7: <its present reason, if any> (the owner, in chat, Dec 29, 2026)`.

- Original Tasks 32, 35 (restated as "Task 33, sub-step 3"), 36 and 37: replace `[-] dropped:` by `[-] deferred to INT-7:`. In Task 36's reason keep that secret rules are covered by INT-32.
- Round 9 (CP12) list items: for Tasks 32, 36 and 37, which have no Todo line, change `- [ ]` to `- [-]` and add ` [-] deferred to INT-7 (the owner, in chat, Dec 29, 2026)` at the end of the item. Task 77: box `[-]`, Todo line deferred (its nits F34 to F36 and F38 to F41 of `REVIEW_PLAN_4.md` go with it). Task 33: box `[-]`, Todo `[x] sub-step 1, [x] sub-step 2 (done on the owner's report, not checked), [-] sub-step 3 deferred to INT-7`.
- Task 38, round 9 and round 10 list items: box `[x]`, sub-steps 1 to 3 `[x]`; on sub-step 3 write "tag and release checked, see the Task 40 line". Task 78: box `[x]`.
- Under the round 10 "Abandoned" table add: "Correction (Dec 29, 2026, the owner, in chat): Tasks 32, 33 sub-step 3, 36, 37 and 77 are deferred to INT-7, not dropped. The text above stays as history."
- Leave Task 22 (conformance run in CI) and Task 55 (slug code span) dropped: they are not GitHub App work.
  **Acceptance:** `grep -c 'Todo:\*\* \[-\] dropped' docs/plans/PHASE_4_PLAN.md` prints `2` (Tasks 22 and 55); `grep -nE '^- \[ \] \*\*Task (32|33|36|37|38|77|78)' docs/plans/PHASE_4_PLAN.md` prints nothing; `python3 .manifold/phase_status.py --list` prints `Problems: none`.
  **Todo:** [x]
  Note: markers and the one correction note in `PHASE_4_PLAN.md` (18 lines added, 16 removed); Task 35's own line took the new prefix like Tasks 32, 36 and 37, and the round 9 Task 33 line keeps its closing parenthetical. The first `grep -c` printed `2`, the second printed nothing, `--list` printed `Problems: none`.

### Task 44 — Say "deferred" in the setup guide

**Source:** `REVIEW_PLAN_5.md F1`
**Files:** `docs/megaroast-setup.md`, `docs/plans/PHASE_4_PLAN.md`
**Action:** MODIFY
**Change:** Under Step 8, replace "Not run: dropped on Dec 29, 2026 (Phase 4 plan, round 10)." by "Not run: deferred to INT-7 on Dec 29, 2026 (Phase 4 plan, round 10)." Under Step 5 (reading GitHub's App documentation), add the same second sentence as one indented line of its own, directly below the list item, as under Step 8. Do not edit the Phase 4 Task 78 acceptance line, which greps the old wording; add to its note: "Wording changed to deferred on Dec 29, 2026; the grep in the acceptance line now matches `Not run: deferred to INT-7`, under Step 5 and Step 8."
**Acceptance:** `grep -c 'Not run: deferred to INT-7 on Dec 29, 2026' docs/megaroast-setup.md` prints `2`; `grep -A1 -E '\*\*Step (5|8)\.\*\*' docs/megaroast-setup.md` shows that line directly under each of the two steps; `grep -c 'Not run: dropped' docs/megaroast-setup.md` prints `0`; `cd server && ../.venv/bin/python -m pytest tests/test_docs_links.py -q` passes.
**Todo:** [x]
Note: the two guide lines and the Task 78 note addition are in. The three `grep` commands gave `2`, the line directly under Step 5 and Step 8, and `0`; `tests/test_docs_links.py`: 12 passed.

### Task 45 — Point INT-7 to the deferred tasks

**Source:** `REVIEW_PLAN_5.md F1`
**Files:** `intent/INT-7-github-app.md`
**Action:** MODIFY
**Change:** Add at the end a section `## Deferred from Phase 4`: "Deferred on Dec 29, 2026 (the owner, in chat), to be resumed under this intent, not part of 0.4.0: `docs/plans/PHASE_4_PLAN.md` Task 32, Task 33 sub-step 3, Tasks 36, 37 and 77. INT-32 covers secret rules (Task 36). Task 33 sub-steps 1 and 2 are done on the owner's report, not checked." Change no frontmatter, acceptance line or existing text.
**Acceptance:** `git diff --numstat intent/INT-7-github-app.md` shows only added lines.
**Todo:** [x]
Note: added the `## Deferred from Phase 4` section at the end; `git diff --numstat` shows `4 0`.

### Task 46 — Refuse a "delivered by" value that would not read back

**Source:** `REVIEW_PLAN_5.md F3`
**Files:** `bundles/base/hooks/guard.py`
**Action:** MODIFY
**Change:** In `delivery_edit`, add conditions on the added line only; every present condition stays. Let `v` be the text after the key, stripped of spaces.

- Intent (frontmatter): `v.isprintable()` is true and `v` fully matches one of: (a) `"[^"\\]*"`; (b) `'[^']*'`; (c) `[A-Za-z][A-Za-z0-9 ._,/()#+-]*` that does not contain ` #` and is not, in any case, `true`, `false`, `yes`, `no`, `on`, `off` or `null`.
- Intent and plan: after removing one pair of matching quotes and stripping, the value is not empty, is not `<...>` without `://`, and holds no `<Insert ...>` slug (the values `phase_status.field_value` reads as empty).
  Say the intent rule in the docstring, and remove the unclosed quote as a residual gap from the module docstring.
  **Acceptance:** covered by Task 47.
  **Todo:** [x]
  Note: added `reads_back` (with its patterns) to `hooks/guard.py` and one condition on the added line; the earlier conditions stand; both docstrings updated. With the Task 47 tests: `test_guard.py` 16 failed, 1782 passed before; 1798 passed after. `build.py --check`: `lint ok`. Installed guard not touched here (Task 55).

### Task 47 — Test each refused and allowed value

**Source:** `REVIEW_PLAN_5.md F3`
**Files:** `bundles/base/tests/test_guard.py`
**Action:** MODIFY
**Change:** Add one parametrized refused case per intent value: `"#1`, `[`, `|`, `#45`, `pull request #45`, `see: x`, `45`, `true`, `null`, `""`, `"<pull request>"`, `"a" b`, a value holding a tab; and per plan value: `<pull request>`, an `<Insert ...>` slug, `""`. Add allowed intent cases `pull request 45`, `v0.3.1`, `"#35 to #40"`, `'#45'`, `"https://example.com/pull/45"`, each asserting with `yaml.safe_load` that the resulting frontmatter gives back the value and `accepted_by` (`pytest.importorskip("yaml")`).
**Acceptance:** `.venv/bin/python -m pytest bundles/base/tests/test_guard.py -q` passes; the note gives the failing count against the unchanged guard.
**Todo:** [x]
Note: added `test_int30_a_delivered_by_value_that_would_not_read_back_is_refused` (16 cases) and `test_int30_an_allowed_delivered_by_value_reads_back_from_the_frontmatter` (5 cases); no existing case changed. Against the unchanged guard: 16 failed (all the refused cases), 1782 passed. After Task 46: 1798 passed.

### Task 48 — Say to always quote the delivery value

**Source:** `REVIEW_PLAN_5.md F3`
**Files:** `bundles/base/process/ARTIFACT_LIFECYCLE.md`, `bundles/base/templates/INTENT_TEMPLATE.md`, `bundles/base/agents/coordinator.agent.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Add "Always put the `delivered_by` value in double quotes." to `## Fields` of the lifecycle document and to the template comment, and write `delivered_by: "<value>"` in Closing work step 3. Add `test_int30_delivery_value_is_always_quoted` over the three texts (the agent in both formats).
**Acceptance:** `.venv/bin/python -m pytest bundles/base/tests/test_bundle.py -q -k "always_quoted or intent_template or lifecycle or coordinator"` passes.
**Todo:** [x]
Note: the sentence is in the lifecycle `## Fields` and the template comment; Closing work step 3 writes `delivered_by: "<value>"`; added `test_int30_delivery_value_is_always_quoted` (failed before the text change). The acceptance command: 38 passed, 347 deselected.

### Task 49 — Make the coordinator check coverage and ask before marking an intent

**Source:** `REVIEW_PLAN_5.md F2`
**Files:** `bundles/base/agents/coordinator.agent.md`, `bundles/base/process/ARTIFACT_LIFECYCLE.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Add to Closing work step 3 and to `### Implemented` step 3: "Before you mark the intent, compare what its plans cover (in scope, out of scope, partial scope, and tasks marked `[-]`, dropped or deferred) with the intent, tell the owner what is left uncovered or that you found nothing, and ask. Mark it only after the owner's yes." Add `test_int30_intent_coverage_is_checked_and_the_owner_asked` over both texts (the agent in both formats).
**Acceptance:** `.venv/bin/python -m pytest bundles/base/tests/test_bundle.py -q -k "coverage_is_checked or every_other_plan or lifecycle or coordinator"` passes.
**Todo:** [x]
Note: the quoted sentences are at the end of step 3 in both texts; added `test_int30_intent_coverage_is_checked_and_the_owner_asked` (failed before the text change). The acceptance command: 37 passed, 348 deselected; `build.py --check`: `lint ok`.

### Task 50 — Keep the closing steps in one numbered list

**Source:** `REVIEW_PLAN_5.md F8`
**Files:** `bundles/base/agents/coordinator.agent.md`
**Action:** MODIFY
**Change:** Move the paragraph that starts "When the header of a plan or intent already has" to after step 5, unchanged.
**Acceptance:** steps 1 to 5 are consecutive lines; `.venv/bin/python -m pytest bundles/base/tests/test_bundle.py -q -k "existing_delivered_by or coordinator"` passes.
**Todo:** [x]
Note: moved the paragraph below step 5, unchanged; the steps are on consecutive lines 54 to 58 of the source; the acceptance command: 30 passed, 355 deselected.

### Task 51 — Flag the intent of an implemented plan that has open tasks

**Source:** `REVIEW_PLAN_5.md F6`
**Files:** `bundles/base/scripts/phase_status.py`
**Action:** MODIFY
**Change:** In `list_report`'s loop over implemented intents, when a plan's state is `implemented` and its open count is above 0, add on the intent: `implemented, but its plan <path> has <n> task(s) still [ ] or [~]`.
**Acceptance:** covered by Task 52.
**Todo:** [x]
Note: added the `elif` for an `implemented` plan with open tasks in `list_report`. `test_phase_status.py`: 86 passed; `--list --root .`: `Problems: none`.

### Task 52 — Test the flag on the intent

**Source:** `REVIEW_PLAN_5.md F6`
**Files:** `bundles/base/tests/test_phase_status.py`
**Action:** MODIFY
**Change:** Add `test_an_implemented_intent_is_flagged_for_an_implemented_plan_with_open_tasks`: the problem appears on the intent beside the one on the plan, and not when every task is `[x]` or `[-]`.
**Acceptance:** `.venv/bin/python -m pytest bundles/base/tests/test_phase_status.py -q` passes.
**Todo:** [x]
Note: added `test_an_implemented_intent_is_flagged_for_an_implemented_plan_with_open_tasks`; with the unchanged script: 1 failed, 85 passed; after Task 51: 86 passed.

### Task 53 — Fix the two unnumbered nits

**Source:** `REVIEW_PLAN_5.md`, "Not listed (2 nits)"
**Files:** `bundles/base/process/REVIEW_CYCLE.md`, `bundles/base/HOWTO.md`
**Action:** MODIFY
**Change:** In `REVIEW_CYCLE.md`, in both sentences that say `(see "The ready check" in `docs/process/REVIEW_CYCLE.md`)`, drop ` in `docs/process/REVIEW_CYCLE.md``. In `HOWTO.md`, `### 10. Close`, add to "What usually happens": "In the final pull request the `coordinator` marks the finished plan, and the intent when the owner agrees it is covered, `implemented`; it counts when you merge."
**Acceptance:** `grep -c 'see "The ready check" in' bundles/base/process/REVIEW_CYCLE.md` prints `0`; `.venv/bin/python -m pytest bundles/base/tests/test_bundle.py -q -k "howto or review_exception or review_cycle"` passes.
**Todo:** [x]
Note: both sentences in `REVIEW_CYCLE.md` shortened and the sentence added under step 10 "What usually happens" in `HOWTO.md`. The `grep -c` printed `0`; the acceptance command: 23 passed, 362 deselected.

### Task 54 — Record the written states and the answer count

**Source:** `REVIEW_PLAN_5.md F5`, `F7`
**Files:** `docs/plans/PHASE_5_PLAN.md`
**Action:** MODIFY
**Change:** In this task's note, add a table of file and state for every plan and intent whose state commit `49bc467` wrote, read with `git show 49bc467`, and say that it records what was written, not a copy of the chat table. Note also that thirteen open questions are answered, not seven (that sentence stays as history).
**Acceptance:** each row of the table matches `git show 49bc467`; no earlier line of the plan changes.
**Todo:** [x]
Note: read with `git show 49bc467`. This table records what that commit wrote; it is not a copy of the table shown in chat. Thirteen open questions are answered, not seven (the sentence "All seven are answered" stays as history).

| File | State written | Delivered by written |
|---|---|---|
| `docs/plans/PHASE_1_PLAN.md` | in progress | none |
| `docs/plans/PHASE_2_PLAN.md` | implemented | #28 (v0.2.0) |
| `docs/plans/PHASE_3_PLAN.md` | implemented | #31 (v0.3.0) |
| `docs/plans/PHASE_4_PLAN.md` | implemented | #35 to #40 and #44 (v0.3.1) |
| `docs/plans/PHASE_5_PLAN.md` | in progress | none |
| `intent/INT-20-agent-guardrails-hold.md` | implemented | "#28 (v0.2.0)" |
| `intent/INT-21-review-to-repair-loop.md` | implemented | "#28 (v0.2.0)" |
| `intent/INT-22-coordinator-agent.md` | implemented | "#28 (v0.2.0)" |
| `intent/INT-23-review-policy.md` | implemented | "#28 (v0.2.0)" |
| `intent/INT-25-skeptical-test-planner.md` | implemented | "#28 (v0.2.0)" |
| `intent/INT-26-finishing-a-phase-clear-and-light.md` | implemented | "#31 (v0.3.0)" |
| `intent/INT-27-clear-human-instructions-in-the-pr.md` | implemented | "#35 and #44 (v0.3.1)" |
| `intent/INT-30-artifact-lifecycle.md` | in progress | none |

### Task 55 — Refresh this repository's own install

**Source:** `REVIEW_PLAN_5.md F3`, `F2`, `F6`, `F8` (the installed copies)
**Files:** `.claude/`, `.manifold/`, `docs/process/`, `docs/templates/`, `AGENTS.md` (written by the installer)
**Action:** MODIFY
**Change:** As Task 21. Commit apart from the source changes.
**Acceptance:** `install.py --status` reports no modified file; `git diff --stat` lists only installer-managed files.
**Todo:** [x]
Note: built to `.manifold/scratch/dist` (0.3.1), unzipped to `.manifold/scratch/r1`; the dry run showed 8 updates, no file modified by a person, no settings or hook registration change, `AGENTS.md` skipped; `--apply` without `--force` exited 0. `--status` lists 26 files, all `ok`. The installer changed `.claude/agents/coordinator.md`, `.manifold/hooks/guard.py`, `.manifold/manifest.json`, `.manifold/phase_status.py`, `docs/process/{ARTIFACT_LIFECYCLE,HOWTO,REVIEW_CYCLE}.md` and `docs/templates/INTENT_TEMPLATE.md`; the other changed files in `git diff --stat` are this checkpoint's uncommitted source edits. Not committed (the coder was not asked to commit), so the separate commit of the Change line is still to be made.

**Verification:** `python3 bundles/base/tools/build.py --check` prints `lint ok`; the bundle tests, `cd server && ../.venv/bin/python -m pytest -q`, `.venv/bin/python -m pytest tests/live -q` and `.venv/bin/python tools/vendor_web.py --check` pass, with counts; `python3 .manifold/phase_status.py --list` prints `Problems: none`.

**CP6 result** (Dec 29, 2026, on head `d59f675` with the checkpoint's changes uncommitted): `build.py --check`: `lint ok`; bundle tests: 2268 passed, 1 skipped; server tests: 1146 passed, 5 xfailed, 33 warnings; live checker tests: 24 passed; `vendor_web.py --check`: match; `phase_status.py --list`: `Problems: none`; type-check: none exists; hosted CI: not run. No review of these repairs has been run. Rule exception: one Bash call held a `>` redirect into `.manifold/scratch/`; the guard refused the whole call, nothing was written, and it was not retried.

**Findings not repaired:**

| Finding                                                                                                              | End      | Reason                                                    |
| -------------------------------------------------------------------------------------------------------------------- | -------- | --------------------------------------------------------- |
| `F4` (stopping an intent without stopping its plan: test agents and `--list`)                                        | deferred | the owner: "As proposed"                                  |
| `F1`, the script part only (reading `- **Todo:**` list lines; several boxes on one line stays out of scope as above) | deferred | the owner's decision; the markers are repaired by Task 43 |

Rejected: none.

**Open questions:** None.

Answered: should Step 5 of the setup guide (reading GitHub's App documentation, now deferred) also say "Not run: deferred to INT-7"? The owner, in chat, Dec 29, 2026: "Yes, add it". Task 44 includes it.

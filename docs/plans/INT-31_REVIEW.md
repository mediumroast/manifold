# INT-31_REVIEW.md

**Phase:** INT-31_PLAN.md, whole plan (CP1)
**Intent:** INT-31, `intent/INT-31-main-session.md`
**Commit reviewed:** `7debbcee33251e567bdd676c06e4d09191e8020a`, branch `claude/exciting-shirley-e140f4` (diff `208b589..HEAD`, three commits)
**Plan version:** `79fe938`; Approved by "Michael Hay on Dec 30, 2026"; no amendment
**Policy used:** `REVIEW.md`. The `Review process` second-approver rule does not apply (solo repository).
**Revision:** 1, 2026-12-31 06:56

## Revision log

| Revision | Timestamp | Commit reviewed | What this revision did |
|---|---|---|---|
| 1 | 2026-12-31 06:56 | `7debbce` | First review |

## Counts by severity

| Severity | Open | Repaired |
|---|---|---|
| Important | 2 | 0 |
| Nit | 5 | 0 |

Deferred and rejected findings are a human's decision and are counted in the pull request, not here.

## Findings

### Bugs

**F1 (Important): the "Without Python" steps add a hook that needs Python and then blocks every tool call**
- **Location:** `bundles/base/INSTALL.md:139` (the new bullet under "Without Python", line 130)
- **Evidence:** the JSON to add by hand runs `command -v python3 ... || { ... exit 2; }`, with matcher `Bash|Edit|Write|MultiEdit|NotebookEdit` (read in the block and in `.claude/settings.json`). A reader of that section who has no `python3` and follows it loses those tools in every session in the project, the main session included. Before this change only the agents were blocked. The message then says the guard script is missing, which is the wrong cause, and suggests running `install.py`, which needs Python. The `python3` warning at line 83 is in another section.
- **Direction:** say at the bullet that the hook needs `python3`, and that without it the hook should not be added (the main session is then instruction only). The wrong "script is missing" text for a missing `python3` predates this change (`GUARD_COMMAND`); it now also reaches the main session, so consider it as a follow-up.
- **State:** `open`

**F2 (Important, rare case): `--uninstall` can leave its own hook in `settings.json` and say nothing**
- **Location:** `bundles/base/install.py:617` (`if GUARD_SCRIPT_REL in recorded:`), against plan Task 5, item 2
- **Evidence:** read, not run. Install does not record a file it skipped as a conflict (`install.py:537-539`). If a different `.manifold/hooks/guard.py` already existed at first install (for example an older copy placed by hand), the hook is still added and recorded under `guard_hook`. Uninstall then skips the whole removal because `guard.py` is not in `files`, deletes the manifest and prints "Uninstalled". The plan says to remove the recorded handler, and `INSTALL.md` says uninstall removes its own hook. No test covers this.
- **Direction:** decide the removal from the recorded hook, not from whether the script is recorded; keep the script-retention logic separate; add a test with a pre-existing `guard.py`.
- **State:** `open`

**F3 (Nit): a failed settings write leaves a half-recorded install**
- **Location:** `bundles/base/install.py:557-563`
- **Evidence:** read, not run. `path.write_bytes(content)` runs after the payload files and before the instructions block and manifest. `main()` catches only `InstallError`, so a read-only `.claude/settings.json` would end in a traceback with no manifest written.
- **Direction:** report it as a CONFLICT row and finish the install.
- **State:** `open`

### Security

**F4 (Nit): the `--force` copy of `settings.json` is not git-ignored**
- **Location:** `bundles/base/install.py:558-561`; `.manifold/.gitignore` (its only entry is `guard-log.jsonl`)
- **Evidence:** the file is copied to `.manifold/archive/<stamp>/.claude/settings.json`. Claude Code settings can hold environment values (unverified here: confirm with the settings documentation). `INSTALL.md`'s commit step stages `.manifold`. A user who ignores their own `settings.json` would still commit the copy.
- **Direction:** ignore `.manifold/archive/`, or tell the user to check the copy before staging.
- **State:** `open`

### Compliance

No unplanned file: every changed file is named on a task's **Files** line or is an installed copy (Task 8) or the intent and plan themselves. The recorded deviations (Tasks 4, 6, 7) match the diff. `guard.py` changes in its docstring only. All three client settings constraints are met in the code read: the change is shown first, unreadable files are left alone, and other clients are stated as instruction only or unverified.

**F5 (Nit): the guide's statement of live evidence is now out of date**
- **Location:** `bundles/base/HOWTO.md:123` and its installed copy `docs/process/HOWTO.md:123`, against `docs/agents/harness-capabilities.md` ("Observed in a plain main session")
- **Evidence:** the guide says it is limited to what that record holds and that "the only live evidence recorded is one refusal in a Claude Code subagent". This change adds main-session refusals to the record. It errs on the side of claiming less, and plan Concern 2 chose to ship no main-session observation.
- **Direction:** reword so the sentence is true without claiming more for users' installs.
- **State:** `open`

**F6 (Nit): the bad-brief rule names a narrower set of valid permissions in its last sentence than in its first**
- **Location:** `bundles/base/agents/coordinator.agent.md:19`, `bundles/base/agents/reviewer.agent.md:15`
- **Evidence:** the first sentence counts a repository document and a recorded line a rule names as human sources; "Still valid:" lists only this definition and the person's quoted words. The text matches Task 3, but an agent could read the second list as complete and stop on a permission `AGENTS.md` or a recorded go-ahead gives.
- **Direction:** make the two lists agree, or mark the second as examples.
- **State:** `open`

**F7 (Nit): the double-hook counting rule covers refusals only**
- **Location:** `bundles/base/process/BREACH_PROCEDURE.md` "How to record", item 5
- **Evidence:** `guard.py` `run()` also logs `exception-used` for each allowed exception, so a subagent under both hooks would log each use twice. `INSTALL.md` says the coordinator lists every use. Allow entries are not single-use (`excepted`, `path_exception`), so no grant is consumed twice.
- **Direction:** say that the same applies to `exception-used` lines.
- **State:** `open`

### Tests

No finding. The test diff only appends after the previous last line of `bundles/base/tests/test_bundle.py`; no existing test was edited. This is not a bug fix, so no failing-first test is required; the plan's "failed before" notes were not reproduced.

Scenario seeds (documents and agent instructions):

| Seed | Where met | Behavior |
|---|---|---|
| S1 plan work goes to the agent | `AGENTS.md` "The main session" | no evidence yet |
| S2 same guard applies | `.claude/settings.json`, `install.py` | main-session refusals in the worktree guard log (owner's terminal run, 2.1.358); other clients and the desktop app: no evidence yet |
| S3 bad brief stopped | `coordinator.md`, `reviewer.md` | no evidence yet |

### Context files

No finding. `AGENTS.md` carries the new section and rule sentence; the installed process documents, template and `guard.py` compare equal to their sources.

## Rule exceptions compared

| Line | Compared with | Result |
|---|---|---|
| planner: one refused `python3 -c` on `settings.local.json` (`protected-file`), not retried; an earlier allowed `head -c 600` | main checkout guard log, 2026-12-31T03:41:13Z, `planner`, `protected-file` | Refusal matches, no retry logged. The allowed `head` leaves no log line: not verifiable. |
| coder, Tasks 1 to 7: one refused `python3 -B -c` (`no-heredocs`) | main checkout guard log, 04:07:23Z, `coder`; plan summary | Matches. |
| coder, Task 8 record and README: none | guard log, diff | No later `coder` line. Matches. |
| main session: none | guard logs, commit log | No contrary line. Weak check: a desktop-app main session loads `.claude/` from the main checkout, which has no `settings.json`, so its refusals would not be logged. Whether each commit was asked for was not compared (no transcript read). |

The worktree log's four lines (14:45:11Z to 14:46:15Z) are the owner's deliberate Task 8 test and match the capability record word for word. The main checkout's lines of 2026-11-11 and 2026-12-30 (03:59:23Z, 04:11:43Z) predate this worktree's work and are not this change's (inference from their times). No `.manifold/guard-allow.json` exists in either checkout and there is no `exception-used` line. No diff file was found that a logged refusal had tried to write.

## Gates run

All with the system `python3` 3.11.3 (no `.venv`), bytecode and pytest cache off.

| Command | Counts | Result |
|---|---|---|
| `python3 bundles/base/tools/build.py --check` | | `lint ok` |
| `python3 -m pytest bundles/base/tests -q` | 2323 passed, 1 skipped | pass |
| `python3 -m pytest bundles/base/tests -q -k int31` | 25 passed, 2299 deselected | pass |
| `cd server && python3 -m pytest -q` | 770 passed, 76 skipped | pass |
| `python3 -m pytest tests/live -q` | 24 passed | pass |
| `python3 tools/vendor_web.py --check` | | vendored files match a fresh build |
| `python3 .manifold/scratch/dist/manifold-base-0.3.1/install.py --target . --status` | 26 files `ok` | `guard hook ok` |

The bundle used for `--status` was built before the last `README.md` edit; that file is not installed.

## CI on the pushed commit

Not checked: there is no pull request, and `gh run list --commit 7debbce...` returned no runs.

## Tests run and changed

No existing test changed. New tests: the `test_int31_*` cases (25 run).

## Could not check

- F2 and F3 were read from the code, not reproduced: the reviewer writes only this file.
- Vendor statements (settings hooks in subagents, trust dialog, mid-session reload, `${CLAUDE_PROJECT_DIR}`): the pages were not re-read.
- Whether a user setting that disables hooks would leave `--status` saying `guard hook ok` (it reads only the hook entry): unverified, confirm with the Claude Code hooks page.
- The guard in the desktop app, other clients and plugin agents.
- The dry-run output of Task 7 as it stood before the install.
- The planner's allowed `head` read.

## A human decides

This review does not approve or block the change. A human approves, informed by the findings above. The new text that changes agent behavior (the main-session section, the bad-brief rule, the exceptions sentences) needs the owner's approval; the plan approval covers the plan, and no approval of the final wording is recorded yet.

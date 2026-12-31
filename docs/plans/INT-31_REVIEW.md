# INT-31_REVIEW.md

**Phase:** INT-31_PLAN.md, whole plan (CP1 and review amendment round 1)
**Intent:** INT-31, `intent/INT-31-main-session.md`
**Commit reviewed:** `f39b538b1dc57bdb17d6ecc6842814f2725ff5f1`, branch `claude/exciting-shirley-e140f4` (this revision: `git diff 7debbce..HEAD`, four commits)
**Plan version:** as of `97c4b9c`; Approved by "Michael Hay on Dec 30, 2026"; amendment approved by "Michael Hay on Dec 31, 2026"
**Policy used:** `REVIEW.md`. The `Review process` second-approver rule does not apply (solo repository).
**Revision:** 2, 2026-12-31 07:23

## Revision log

| Revision | Timestamp | Commit reviewed | What this revision did |
|---|---|---|---|
| 1 | 2026-12-31 06:56 | `7debbce` | First review |
| 2 | 2026-12-31 07:23 | `f39b538` | Checked the round 1 repairs: F1 to F7 repaired; added F8 (Nit) |

## Counts by severity

| Severity | Open | Repaired |
|---|---|---|
| Important | 0 | 2 |
| Nit | 1 | 5 |

Deferred and rejected findings are a human's decision and are counted in the pull request, not here.

## Findings

### Bugs

**F1 (Important): the "Without Python" steps add a hook that needs Python and then blocks every tool call**
- **Location:** `bundles/base/INSTALL.md:139`
- **Evidence (revision 1):** the hand-added JSON blocks `Bash`, `Edit` and `Write` calls in every session when `python3` is missing, and the bullet did not say so.
- **State:** `repaired` in `e0acc79`. Line 139 now says the hook needs `python3`, not to add it without, and that the main session is then instruction only. `test_int31_repair_without_python` passes. The "script is missing" message for a missing `python3` is unchanged; the plan records it as a follow-up.

**F2 (Important, rare case): `--uninstall` can leave its own hook in `settings.json` and say nothing**
- **Location:** `bundles/base/install.py:622-627`
- **Evidence (revision 1):** removal was skipped when `guard.py` had never been recorded.
- **State:** `repaired` in `e0acc79`. Removal now runs when `guard_hook` is recorded, and an unreadable settings file gets a `KEEP` row and exit 2 on `--apply`. Both `test_int31_repair_uninstall_foreign_script*` tests pass. A hook the user has since edited is still left without a row in this case; that follows Task 5 item 2 (remove only the equal handler), and the script it names is not the bundle's and stays.

**F3 (Nit): a failed settings write leaves a half-recorded install**
- **Location:** `bundles/base/install.py:557-570`
- **State:** `repaired` in `e0acc79`. `OSError` is caught (line 565), a `CONFLICT` row is printed, the manifest is still written and the exit is 2. `test_int31_repair_unwritable_settings` passes (not skipped).

### Security

**F4 (Nit): the `--force` copy of `settings.json` is not git-ignored**
- **Location:** `bundles/base/config/manifold.gitignore`, `.manifold/.gitignore`
- **State:** `repaired` in `e0acc79` (bundle) and `f39b538` (installed copy, equal to its source). `archive/` is ignored; `test_int31_repair_archive_ignored` passes. The case after uninstall is F8.

**F8 (Nit): after `--uninstall` the archived copies are no longer git-ignored**
- **Location:** `bundles/base/install.py:640-652` (uninstall removes every recorded, unmodified file); `.manifold/manifest.json:21` records `.manifold/.gitignore`; statements at `bundles/base/README.md:131` and `:139`, `bundles/base/INSTALL.md:85`
- **Evidence:** read, not run. Uninstall removes `.manifold/.gitignore` and leaves `.manifold/archive/`, so an archived `.claude/settings.json` becomes an ordinary untracked file that `git add .manifold` would stage. It needs a `--force` replacement first, then an uninstall.
- **Direction:** keep that `.gitignore` while an archive exists, or say at uninstall (and in `INSTALL.md`) that the copies are no longer ignored.
- **State:** `open`

### Compliance

No unplanned file: every file changed since `7debbce` is named on a task's **Files** line (Tasks 9 to 15), is one of the two files of the amendment's F5 small repair, or is the plan or this review. Tasks 9 to 15 each carry a note with a command and result. The signed amendment's texts for F1, F5, F6 and F7 match the diff.

**F5 (Nit): the guide's statement of live evidence is now out of date**
- **Location:** `bundles/base/HOWTO.md:123`, `docs/process/HOWTO.md:123`, `bundles/base/INSTALL.md:106`
- **State:** `repaired` in `e0acc79` and `f39b538`. All three carry the amendment's replacement sentences; a search of the bundle, `docs/process` and `docs/agents` found no remaining "only a subagent" statement. "Documented, not seen" stays by the owner's answer to the amendment's second open question.

**F6 (Nit): the bad-brief rule names a narrower set of valid permissions in its last sentence than in its first**
- **Location:** `bundles/base/agents/coordinator.agent.md:19`, `bundles/base/agents/reviewer.agent.md:15`
- **State:** `repaired` in `e0acc79`; installed in `f39b538` (`.claude/agents/coordinator.md:24`, `reviewer.md:20`). Both lists now agree. `test_int31_repair_bad_brief` and `test_int31_bad_brief` pass.

**F7 (Nit): the double-hook counting rule covers refusals only**
- **Location:** `bundles/base/process/BREACH_PROCEDURE.md:21`
- **State:** `repaired` in `e0acc79`; installed copy equal to its source. `test_int31_repair_exception_lines` passes.

### Tests

No finding. The test diff since `7debbce` adds `import os` and appends seven `test_int31_repair_*` tests; no existing test was edited. The plan records that all seven failed before their repairs. That was not reproduced by running them against the old code; from reading `7debbce`, each asserts something that code or text did not have.

Scenario seeds (documents and agent instructions), unchanged by this round:

| Seed | Where met | Behavior |
|---|---|---|
| S1 plan work goes to the agent | `AGENTS.md` "The main session" | no evidence yet |
| S2 same guard applies | `.claude/settings.json`, `install.py` | main-session refusals in the worktree guard log (owner's terminal run, 2.1.358); other clients and the desktop app: no evidence yet |
| S3 bad brief stopped | `coordinator.md`, `reviewer.md` | no evidence yet |

### Context files

No finding. The repairs leave `AGENTS.md`, `CLAUDE.md` and `REVIEW.md` current.

## Rule exceptions compared

| Line | Compared with | Result |
|---|---|---|
| planner (first plan): one refused `python3 -c` on `settings.local.json` (`protected-file`), not retried; an earlier allowed `head -c 600` (revision 1) | main checkout guard log, 03:41:13Z | Refusal matches, no retry logged. The allowed `head` is not verifiable. |
| coder, Tasks 1 to 7: one refused `python3 -B -c` (`no-heredocs`) (revision 1) | main checkout guard log, 04:07:23Z; plan summary | Matches. |
| coder, Task 8 record and README: none (revision 1) | guard log, diff | Matches. |
| main session: none (revision 1) | guard logs, commit log | No contrary line; weak check. |
| planner (amendment): none | main checkout guard log, commit `a1b52a0` | No later `planner` line; matches. |
| coder (repairs): none; four edits held once by the auto mode classifier for a re-check, reissued unchanged | main checkout guard log, commit `e0acc79` | No `coder` line after 04:07:23Z. The four holds are the client's, not the guard's: not verifiable from the logs or the diff, and no transcript was read. Whether a hold for re-check counts under "A refusal is final" is for the owner; as reported, the same call was repeated and no other route was used. |
| coder (Task 15 note): none | guard log, commit `97c4b9c` | No contrary line. |
| reviewer (run 1): none | guard logs | No `reviewer` line from that run; matches. |
| main session: none | guard logs, commits `a1b52a0`, `e0acc79`, `97c4b9c`, `f39b538` | No contrary line. Whether each commit was asked for: not compared (no transcript read). |

The main checkout's log has five lines, the last at 2026-12-31T04:07:23Z. The worktree's log holds the owner's four Task 8 lines only. No `.manifold/guard-allow.json` exists in either checkout and there is no `exception-used` line.

## Gates run

On `f39b538`, system `python3` 3.11.3 (no `.venv`), bytecode and pytest cache off.

| Command | Counts | Result |
|---|---|---|
| `python3 bundles/base/tools/build.py --check` | | `lint ok` |
| `python3 -m pytest bundles/base/tests -q` | 2330 passed, 1 skipped | pass |
| `python3 -m pytest bundles/base/tests -q -k int31` | 32 passed, 2299 deselected | pass |
| `python3 -m pytest bundles/base/tests -q -k int31_repair` | 7 passed, 2324 deselected | pass |
| `cd server && python3 -m pytest -q` | 770 passed, 76 skipped | pass |
| `python3 -m pytest tests/live -q` | 24 passed | pass |
| `python3 tools/vendor_web.py --check` | | vendored files match a fresh build |
| `python3 .manifold/scratch/dist/manifold-base-0.3.1/install.py --target . --status` | 26 files `ok` | `guard hook ok` |

## CI on the pushed commit

Not checked: `f39b538` is on no remote branch and there is no pull request.

## Tests run and changed

No existing test changed. New since revision 1: seven `test_int31_repair_*` cases.

## Could not check

- F8 was read from the code, not reproduced: the reviewer writes only this file.
- The failing-first results of the seven repair tests.
- The coder's four held edits, and whether each commit was asked for.
- The owner's Task 15 `--apply` output (the status check above was rerun).
- Vendor statements (settings hooks in subagents, trust dialog, mid-session reload, `${CLAUDE_PROJECT_DIR}`): the pages were not re-read.
- Whether a user setting that disables hooks would leave `--status` saying `guard hook ok`: unverified, confirm with the Claude Code hooks page.
- The guard in the desktop app, other clients and plugin agents.

## A human decides

This review does not approve or block the change. A human approves, informed by the findings above. The text that changes agent behavior (the main-session section, the bad-brief rule, the exceptions sentences) needs the owner's approval. The plan and amendment approvals cover the planned and quoted wording; no separate approval of the final wording is recorded.

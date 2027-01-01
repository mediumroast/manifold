# INT-32_REVIEW.md

**Phase:** `INT-32_PLAN.md`, whole plan (CP1 to CP3) and "Review amendment (round 1)"
**Intent:** INT-32, `intent/INT-32-guard-and-record.md`
**Commit reviewed:** `a3ed08ca256995a8a43d513c96d68449ca64247b` on `claude/int-32-guard-and-record` (this revision: `8ed3949..HEAD`; no pull request yet)
**Plan version:** last changed in `116ea2a`; **Approved by:** Michael Hay on Dec 31, 2026; **Amendment approved by:** Michael Hay on Jan 7, 2027
**Policy used:** `REVIEW.md`. The `Review process` approval rule does not apply: the repository is solo and needs no second approver.
**Revision:** 2, 2027-01-01 13:35

## Revision log

| Revision | Timestamp | Commit reviewed | What this revision did |
|---|---|---|---|
| 1 | 2027-01-01 12:30 | `8ed3949` | First review |
| 2 | 2027-01-01 13:35 | `a3ed08c` | Re-review of the round 1 repairs: F1 to F6 repaired; F7 to F9 (Nit) added; revision 1's Nit count corrected |

## Counts by severity

| Severity | Open | Repaired |
|---|---|---|
| Important | 0 | 2 |
| Nit | 3 | 4 |

**Correction to revision 1:** it gave 6 Nits, "5 listed, 1 counted", and said one further Nit was counted and not listed. Four are listed (F3 to F6), which is under the cap of 5, and the file holds no description of another. The count for revision 1 is corrected to 4 Nits. No finding is removed. This answers the amendment's open question 1.

## Findings

F1, F2 and F3 are now confirmed by tests. F7 and F9 were found by reading the code; F8 partly by running the shell (see its evidence).

### Security

**F1 (Important): the `reason` field writes command words to the log unmasked**
- **Location:** `bundles/base/hooks/guard.py`, `run` and `env_read`. It contradicted the intent's constraint "records no secret in its log" and S1 "Must never: Write a secret into the log".
- **Evidence:** revision 1, traced; the Task 13 note records the new cases failing before the fix.
- **Direction:** log a reason with no command word in it.
- **State:** `repaired` (Task 13). `ProtectedHit`, `EnvRead` and `TmpRedirect` carry a fixed `logged` text, and `run` logs it. I searched the other reasons `scan` can return: they quote only a program name or git sub-command from a fixed set. `test_int32_review_f1_*` pass in the bundle run below.

**F2 (Important): `safe_summary` keeps a secret as if it were a program name**
- **Location:** `bundles/base/hooks/guard.py`, `safe_summary`.
- **Evidence:** revision 1, traced; the Task 14 note records five cases failing before the fix.
- **Direction:** treat `+=` and indexed assignments as assignments; end the redirect state at an operator.
- **State:** `repaired` (Task 14). `SUMMARY_ASSIGN_RE` is used and a separator clears `redirect`. `test_int32_review_f2_*` pass. The third point of the original evidence (a short plain word in the program position is kept) is how the summary is designed and was not tasked.

**F7 (Nit): the value of a wrapper flag that is not listed is logged as a program name**
- **Location:** `bundles/base/hooks/guard.py`, `safe_summary`, the `position and program in WRAPPERS` branch (`re.match(r"^-[^-]\Z", text)`). It is what the amendment's Task 15 prescribes for "a two-character short flag".
- **Evidence:** by reading; also stated in the Task 15 note. For `sudo -R <dir> tee f`, `-R` keeps the command position, `<dir>` is not a listed value, so its last path part is logged as the program and `tee` is masked. No unlisted flag I know of for the listed wrappers takes a secret, which is why this is a Nit; the word kept is still not a program name, and the real program is lost (S1 "enough of the command").
- **Direction:** list the value-taking flags that are missing, or end the command position at a flag not known to take no value.
- **State:** `open`

### Bugs

**F3 (Nit): the log masks the program that follows a wrapper's flag or duration**
- **Location:** `bundles/base/hooks/guard.py`, `safe_summary`.
- **Evidence:** revision 1, traced.
- **Direction:** follow the wrapper logic.
- **State:** `repaired` (Task 15). `test_int32_review_f3_*` pass: `cp`, `sed`, `tee` and `sed` are kept, and listed flag values are masked. What is left is F7, and a cluster such as `sudo -Eu root tee f` still masks `tee` (conservative, no leak).

**F4 (Nit): the stated env-file glob gap is narrower than the real one**
- **Location:** `bundles/base/hooks/guard.py`, module docstring.
- **Evidence:** revision 1, by reading.
- **Direction:** state the gap as any glob that does not start `.env`.
- **State:** `repaired` (Task 16). The docstring now says so, with `.e*`, `.en?` and `.*`; the installed copy is identical.

**F8 (Nit): a subscript with spaces hides the command after it from the shell-write rule**
- **Location:** `bundles/base/hooks/guard.py`, `command_starts` with `SUMMARY_ASSIGN_RE`.
- **Evidence:** `bash -c 'x[1 + 1]=1 printf ok'` prints `ok`, exit 0 (GNU bash 3.2.57), so the shell runs the command. By reading, `tokenize` splits the assignment into `x[1`, `+`, `1]=1`, so only `x[1` is taken as the command start and a following `tee f` or `sed -i` is not judged. The guard itself was not run on it. Redirects, protected files and `.env` names are still judged. It is not new: the code at `8ed3949` missed `x[0]=1` too. Not in the docstring's residual gaps.
- **Direction:** read a subscript as one word in assignment position, or add it to the stated gaps.
- **State:** `open`

**F9 (Nit): `x+=.env cat f` is now refused, while `x=.env cat f` is allowed**
- **Location:** `bundles/base/hooks/guard.py`, `env_read` (`not ASSIGN_RE.match(word)`) against `command_starts` (`SUMMARY_ASSIGN_RE`).
- **Evidence:** by reading. Task 14a made `command_starts` skip `x+=.env`, so it now lies before the first command start, where `env_read` exempts only `ASSIGN_RE` words. `is_env_file` takes the text after `=` and matches. `x[0]=.env cat f` is the same. A false refusal, introduced by this repair; no read gets through.
- **Direction:** use the same assignment pattern for the exemption as for the skip.
- **State:** `open`

### Compliance

**F5 (Nit): an `exception-used` line can no longer be checked against its entry**
- **Location:** `bundles/base/process/BREACH_PROCEDURE.md`, "Exceptions"; `guard.py` docstring.
- **Evidence:** revision 1.
- **Direction:** say that the comparison uses the transcript, found by `tool_use_id`.
- **State:** `repaired` (Task 17). The sentence, including "not compared", is in the procedure, the docstring and `docs/process/BREACH_PROCEDURE.md` (`cmp` identical).

**F6 (Nit): `INSTALL.md` still says `scratchpad_dir` was not seen**
- **Location:** `bundles/base/INSTALL.md:83`.
- **Evidence:** revision 1.
- **Direction:** say where it was observed and where it was not.
- **State:** `repaired` (small repair). The line now says observed in a Claude Code terminal session and not in the desktop app, which matches the Task 12 note.

### Compliance checks with no finding

- Every file changed in `8ed3949..HEAD` is on a Files line of Tasks 13 to 18, is the F6 line, is the plan or this file, or is `.manifold/manifest.json`, whose rewrite by the installer the Task 18 note records.
- `install.py --target . --status` from the `int32r1` build: every listed file `ok`, `guard hook ok`. `cmp` of the guard and of the procedure against the installed copies prints nothing.
- Task 14a is not from a finding; the plan records the owner's yes. Its failing-first result shows the bypass was real, and it is closed for the four forms tested.
- The amendment signature is dated Jan 7, 2027, while the commits are dated Jan 1, 2027. The owner has been told (from the brief); it is a human field and I changed nothing.

### Tests

No finding. `test_guard.py` has 70 added lines and none removed (`git diff --numstat`), so no existing test was edited. The plan records failing-first results for Tasks 13, 14, 14a and 15; I did not reproduce the failing runs, only the passing ones.

### Context files

No finding.

**Repeated breaches:** `docs/agents/claude-desktop-failures.md` still has no decision item (`## D<n>`), and the shell-write rule is past 3 breaches there with none. The plan leaves adding the items to a later `coordinator` run.

## Rule exceptions compared

Sources: the diff, the commit log, both `.manifold/guard-log.jsonl` files. No `.manifold/guard-allow.json` was found in either checkout, and neither log holds an `exception-used` line. No transcript was read.

| Line | Compared with | Result |
|---|---|---|
| planner: one refused `python3 -B -c` probe (`protected-file`); read-only reads outside the worktree (revision 1) | main log, 16:56:53Z | Refusal matches. The reads cannot be verified; none is a write. |
| coder runs: "none" (revision 1) | logs, diff | No `coder` line after 04:07:23Z. Matches. |
| coder: `INSTALL.md` holds, and one `/dev/null` redirect (revision 1) | plan's CP2 gates note | Partly in the plan; client holds and `/dev/null` leave no log line: otherwise not verifiable. |
| main session: "none", three commits (revision 1) | `git log` | Matches. |
| owner's terminal session: two deliberate refusals (revision 1) | worktree log, 20:08:10Z and 20:08:14Z | Matches. |
| planner (amendment): "none" | both logs | No `planner` line after 2026-12-31T16:56:53Z. Matches. |
| planner (Task 14a): "none" | both logs, diff | Matches. |
| coder (repairs): one `INSTALL.md` edit held and reissued, no refusals | F6 note in the plan, diff, logs | The hold is recorded in the plan and the edit is one line. No `coder` log line. Matches; the hold itself is not verifiable. |
| coder (Task 18): "none" | logs, diff | Matches. |
| reviewer, revision 1: one refused `python -B -c` probe (`no-heredocs`) | main log, 20:22:55Z | Matches (two lines, one refusal). |
| main session: "none", six commits in two batches, nothing pushed | `git log`, `git branch -r --contains HEAD` | Six commits in two batches of three; no remote branch holds `HEAD`. The owner's words were not checked against a transcript. |

**This review (reviewer, revision 2):** none. The refused guard probe of revision 1 was not retried by any route. The `bash -c` in F8 runs only `printf` in the shell and does not load or call the guard.

## Gates run

At `a3ed08c`.

| Command | Counts | Result |
|---|---|---|
| `.venv/bin/python -m pytest bundles/base/tests -q -p no:cacheprovider` | 2698 passed, 1 skipped | pass |
| `python3 bundles/base/tools/build.py --check` | | `lint ok` |
| `cd server && ../.venv/bin/python -m pytest -q -p no:cacheprovider` | 1146 passed, 5 xfailed, 33 warnings | pass |
| `.venv/bin/python -m pytest tests/live -q -p no:cacheprovider` | 24 passed | pass |
| `.venv/bin/python tools/vendor_web.py --check` | | match |
| type-check | | none exists |

## CI on the pushed commit

Not checked: the branch is not pushed.

## Tests run and changed

- Changed: none in this round. In round 0, `test_claude_refusal_exits_2_and_logs_the_refusal`, approved by the owner (plan, open question 1).
- New in this round: `test_int32_review_f1_*`, `test_int32_review_f2_*`, `test_int32_review_f3_*` and `test_int32_assign_prefix_*` in `bundles/base/tests/test_guard.py`.

## Could not check

- The guard's behaviour on the F7, F8 and F9 commands: by reading only. The guard refused my probe in revision 1, and I may not write a scratch script.
- The repaired guard in a live client session: not observed (no task asks for it).
- The failing-first runs, and that the amendment was signed before the repairs: the three commits share one timestamp, so git does not show the order.
- The held-and-reissue behaviour of the client: unverified, as the plan states.
- Real-use evidence for the new rule texts (allowed list, secrets in output, decision items): no evidence yet, apart from the guard cases in Task 12.

## A human decides

This review does not approve or block the change. F7, F8 and F9 are open Nits: each needs an end (repaired by signed amendment, since they change code, or deferred or rejected with a reason), recorded in the pull request. A human approves, informed by the findings above.

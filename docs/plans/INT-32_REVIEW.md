# INT-32_REVIEW.md

**Phase:** `INT-32_PLAN.md`, whole plan (CP1 to CP3)
**Intent:** INT-32, `intent/INT-32-guard-and-record.md`
**Commit reviewed:** `8ed3949e4b0e80a6e979f0dd0c0fc131765d0b50` on `claude/int-32-guard-and-record` (range `962ab95..HEAD`; no pull request yet)
**Plan version:** added in `30ea662`; **Approved by:** Michael Hay on Dec 31, 2026
**Policy used:** `REVIEW.md`. The `Review process` approval rule does not apply: the repository is solo and needs no second approver.
**Revision:** 1, 2027-01-01 12:30

## Revision log

| Revision | Timestamp | Commit reviewed | What this revision did |
|---|---|---|---|
| 1 | 2027-01-01 12:30 | `8ed3949` | First review |

## Counts by severity

| Severity | Open | Repaired |
|---|---|---|
| Important | 2 | 0 |
| Nit | 6 (5 listed, 1 counted) | 0 |

## Findings

F1 and F2 were found by reading the code. The probe that would have run them was refused by the guard (see "Could not check"), so neither is confirmed by execution.

### Security

**F1 (Important): the `reason` field writes command words to the log unmasked**
- **Location:** `bundles/base/hooks/guard.py`, `run` (`str(scan(command, ...))` passed to `log_refusal`) and `env_read` (`"%s would read %s" % (cmd, hit)`). It contradicts the intent's constraint "The guard stays fail-closed, standard library only, and records no secret in its log" and S1 "Must never: Write a secret into the log".
- **Evidence:** traced for `curl https://user:PASSWORD@host/.env`. `is_env_file` takes the last path part, `.env`, so the command is refused with `reason` = `curl would read https://user:PASSWORD@host/.env`. `command` in the same line is masked; `reason` is logged as it is, with no length cut. The other reasons that quote a word (a redirect into `/tmp`, a `<` redirect, a wrapper's own argument) take the same path. No case in `test_int32_log_holds_no_secret` reaches an `env-read` reason.
- **Direction:** build the logged reason only from text the summary would keep, or log a reason with no command word in it. Add cases for the env and redirect reasons.
- **State:** `open`

**F2 (Important): `safe_summary` keeps a secret as if it were a program name**
- **Location:** `bundles/base/hooks/guard.py`, `safe_summary` (the `op` branch and the `redirect` branch). It contradicts the same constraint, and Task 1's "Every other word is `…`".
- **Evidence:** traced, two forms.
  - `x+=(TOKEN123) > f`: `ASSIGN_RE` does not match `x+=`, so `array_word` is never set. `(` is a separator, which sets `position`, and `TOKEN123` is logged as a program name. The completion note for Task 1 says array elements are masked.
  - `diff <(echo TOKEN123) a > out`: `<` sets `redirect`, and `(` leaves it set. `echo` is consumed as the redirect target without ending the command position, so `TOKEN123` is logged as a program name.
  - Any word of up to 40 letters, digits and `_.+-` survives, which covers most generated tokens.
- **Direction:** handle `+=` and indexed assignments as assignments, and end the redirect state at an operator (process substitution). Add both forms to the no-secret cases.
- **State:** `open`

### Bugs

**F3 (Nit): the log masks the program that follows a wrapper's flag or duration**
- **Location:** `bundles/base/hooks/guard.py`, `safe_summary` (`position = False` for any flag or unmatched word)
- **Evidence:** traced. `timeout 5 cp a b > f` logs `timeout 5 … …`; `xargs -0 sed -i …` and `sudo -E tee …` mask `sed` and `tee`. S1 asks for "enough of the command".
- **Direction:** follow the same wrapper logic as `command_starts`.
- **State:** `open`

**F4 (Nit): the stated env-file glob gap is narrower than the real one**
- **Location:** `bundles/base/hooks/guard.py`, module docstring, "a glob that starts `.*` is not seen"
- **Evidence:** `is_env_file` only treats a glob as an env file when it starts `.env`, so `cat .e*` and `cat .en?` are allowed too (by reading).
- **Direction:** state the gap as any glob that does not start `.env`.
- **State:** `open`

### Compliance

**F5 (Nit): an `exception-used` line can no longer be checked against its entry**
- **Location:** `bundles/base/process/BREACH_PROCEDURE.md`, step 2 "Compare"; `guard.py` docstring ("compares each `exception-used` log line against an entry a human granted")
- **Evidence:** an allow entry's `pattern` must match the whole command, and the log now holds only its masked shape. Neither text says how to make the comparison. The masking itself is the owner's answer to open question 4.
- **Direction:** say that the comparison uses the transcript, found by `tool_use_id`, and reads "not compared" without it.
- **State:** `open`

**F6 (Nit): `INSTALL.md` still says `scratchpad_dir` was not seen**
- **Location:** `bundles/base/INSTALL.md:83` ("documented by the vendor, not seen")
- **Evidence:** the Task 12 note records that the field reached the guard in the owner's terminal session.
- **Direction:** say where it was observed and where it was not (desktop app).
- **State:** `open`

One further Nit is counted and not listed (cap of 5).

### Compliance checks with no finding

- Every changed file is on a task's Files line, in a recorded owner-approved addition, or an installed copy under Task 12.
- The guard, both helpers, `BREACH_PROCEDURE.md`, `HOWTO.md` and the failure template are byte-identical between `bundles/base` and the installed copies (`cmp`).
- The one existing test changed is the one the plan's open question 1 names, with the owner's yes recorded. No other line was removed from either test file.
- No field project name seen in the diff. There was no list of names to check against.

### Tests

No finding. Task 4 closes a real gap and has tests, but no failing-first run is recorded for it. By reading, the old `command_starts` did not skip the keywords, so its refusal cases would have failed.

### Context files

No finding. `AGENTS.md` carries the installed rule changes.

**Repeated breaches:** `docs/agents/claude-desktop-failures.md` has no decision item (`## D<n>`), and the shell-write rule is far past 3 breaches there. The plan leaves adding the items to a later `coordinator` run.

## Rule exceptions compared

Sources: the diff, the commit log, both `.manifold/guard-log.jsonl` files. No `.manifold/guard-allow.json` was found in either checkout, and neither log holds an `exception-used` line. No transcript was read. The `INT-31` review covers the main checkout's log through 2026-12-31T04:07:23Z.

| Line | Compared with | Result |
|---|---|---|
| planner: one refused `python3 -B -c` probe (`protected-file`); read-only reads outside the worktree | main log, 16:56:53Z | The refusal matches (two identical lines, one refusal). The reads cannot be verified from these sources; none is a write. |
| coder runs: "none" | logs, diff | No `coder` line after 04:07:23Z. Matches. |
| coder: Edit of `bundles/base/INSTALL.md` held and reissued (one run; four at checkpoint 2; one in the three-line fix) | plan's CP2 gates note | The checkpoint 2 holds are recorded in the plan. The other two are not in any source here. A client hold leaves no guard-log line: not verifiable. |
| coder: one run redirected helper output to `/dev/null` | logs | The guard allows `/dev/null`, so no line is expected: not verifiable. |
| main session: "none", three commits on "Commit and review", nothing pushed | `git log`, `git branch -r --contains HEAD` | Three commits; no remote branch holds `HEAD`. The commit gates match the runs below. The owner's words were not checked against a transcript. |
| owner's terminal session: two deliberate refusals | worktree log, 20:08:10Z (`shell-write`) and 20:08:14Z (`env-read`) | Matches. Both lines have `cwd`, `tool_use_id` and no file value. |

**This review (reviewer):** one refusal. A `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python -B -c` probe, which imported `bundles/base/hooks/guard.py` to run sample commands through it, was refused (`no-heredocs`: code that writes or runs a command); main log, 20:22:55Z (two lines, one refusal). It was not retried or rerouted. No file was changed by it.

## Gates run

| Command | Counts | Result |
|---|---|---|
| `.venv/bin/python -m pytest bundles/base/tests -q -p no:cacheprovider` | 2674 passed, 1 skipped | pass |
| `python3 bundles/base/tools/build.py --check` | | `lint ok` |
| `cd server && ../.venv/bin/python -m pytest -q -p no:cacheprovider` | 1146 passed, 5 xfailed, 33 warnings | pass |
| `.venv/bin/python -m pytest tests/live -q -p no:cacheprovider` | 24 passed | pass |
| `.venv/bin/python tools/vendor_web.py --check` | | match |
| type-check | | none exists |

## CI on the pushed commit

Not checked: the branch is not pushed.

## Tests run and changed

- Changed: `test_claude_refusal_exits_2_and_logs_the_refusal` in `bundles/base/tests/test_guard.py` (rule name, field set, logged command), approved by the owner on Dec 31, 2026 (plan, open question 1).
- New: the `test_int32_*` cases in `test_guard.py` and `test_bundle.py`.

## Could not check

- **F1, F2 and the other guard behaviour claims marked "traced" or "by reading".** The guard refused the probe, and the reviewer may not write a scratch script. Running the same sample commands as failing tests in the repair would confirm or refute them.
- The owner's terminal session: only its log lines and the plan note. Its transcript was not read.
- `install.py --status` was not re-run. The `cmp` results above stand in for the files compared.
- The held-and-reissue behaviour of the client: unverified, as the plan states.
- Real-use evidence for the new rule texts (allowed list, secrets in output, decision items): no evidence yet, apart from the guard cases in Task 12.

## A human decides

This review does not approve or block the change. A human approves, informed by the findings above.

# INT-32_PLAN.md

**Approved by:** Michael Hay on Dec 31, 2026
**Instructions:** read the whole plan, then replace the whole slug above, brackets included, with your name and the date. An agent leaves it as it is; the coder will not start while it holds a slug.
**Status:** in progress
**Source intent:** INT-32, `intent/INT-32-guard-and-record.md`

## Objective

The guard's answers for scratch files, `/dev/null`, `2>&1`, formatters and `.env*` files are written down and match what it does. A refusal can be found from any checkout in a log line that says which call it was and holds no secret. Secrets are read by naming what may be shown. A third breach of one rule reaches the owner as one item to decide.

## Scope

**In scope:** `bundles/base` (guard, two read-only helpers, rule texts, breach procedure and template, `coordinator` and `reviewer` sentences, documents, tests) and this repository's installed copies. One pull request.

Constraints: "The guard stays fail-closed, standard library only, and records no secret in its log." "Transcripts are not committed or sent anywhere." "The record stays append-only."

The owner's answers in the intent bind the text:

- A formatter may rewrite only files the task touched, named one by one.
- `/dev/null` and `2>&1` are allowed.
- In the session's scratchpad, copying, moving, creating folders and tool output are allowed. Redirects, heredocs and `tee` stay refused there, and the rest of `/tmp` stays banned.
- Shell reads of `.env*` are refused, with a names-only helper.
- The missing-`python3` message and the stale guard comment are fixed.
- A held call that the client itself says to reissue is reissued unchanged, once, and reported. A denial by the client or a person stays final.

**Out of scope:**

- Version bump, release, merging. How often exceptions are compared (INT-29).
- INT-31 installer leftovers: `--uninstall` and a failed settings write.
- Guarding the Read and Grep tools; reading what a script does; redacting old log lines.
- Adding decision items to this repository's existing `docs/agents/claude-desktop-failures.md` (a `coordinator` run after the install).

## Concerns flagged

- **Scripts that write stay unseen.** The intent lists them as forbidden writes that pass. This plan states the rule; the guard does not read scripts.
- **`scratchpad_dir` is documented, not observed.** The Claude Code hooks page lists it as a hook input field from v2.1.257; the local CLI is 2.1.358. The desktop app's scratchpad path (`/private/tmp/claude-501/s/<number>/scratchpad`) does not have the documented shape, so the guard never derives the path. If the field is absent, the ban stays. Task 12 observes it.
- **A removed worktree takes its log with it.** The log stays where it is written today.
- **The held-and-reissue behaviour is unverified.** The hooks page text read does not describe it. Only rule text changes.

## Open questions

Each has a default the tasks already follow; approving the plan accepts the defaults unless you say otherwise, except question 1.

1. **May the coder change one existing guard test?** `test_claude_refusal_exits_2_and_logs_the_refusal` in `bundles/base/tests/test_guard.py` expects the log rule `no-heredocs`, exactly five fields and the first 80 characters of the command. All three change on purpose (Task 1). Recommendation: yes. Without a yes, Task 1 stops. Answer: yes, the test may change (the owner, in chat, Dec 31, 2026: "Accept all seven").
2. **Should the guard let `.env.example`, `.env.sample` and `.env*.template` files be read?** They hold placeholders, and `docker/.env.dev.template` is one. Recommendation: yes. Answer: yes (Dec 31, 2026, in chat).
3. **May a command load a `.env` file without printing it?** Recommendation: allow it as the value of `--env-file`; refuse `source` and `.`, because `env` would then print the values. Answer: as recommended (Dec 31, 2026, in chat).
4. **The log keeps the shape of a command, not its text.** It keeps program names, flags, redirect targets and names of existing files; every other word becomes `…`. Recommendation: accept, because removing what looks secret is the method that failed. Answer: accepted (Dec 31, 2026, in chat).
5. **Do `touch`, `ln`, `install`, `rsync`, `truncate` and `dd` stay refused in the scratchpad?** Your answer named copying, moving, creating folders and tool output. Recommendation: yes, only `cp`, `mv`, `mkdir`, `curl -o` and `wget -O`. Answer: yes (Dec 31, 2026, in chat).
6. **Does "a third breach of one rule" count all agents together?** Recommendation: yes. Answer: yes (Dec 31, 2026, in chat).
7. **Is there a particular refused read you meant?** The intent names none. I found one by reading the guard: a read after `do` or `then` on a protected file is refused, and a `sed -i` there passes (Task 4). Recommendation: fix only that. Answer: fix only that (Dec 31, 2026, in chat).

## Prerequisites

- [ ] The plan is approved.
- [ ] `.venv` exists (`AGENTS.md`, "Install").

## Tasks

> **Instructions for the coder:**
> Work one checkpoint at a time, tasks in the order listed. For each task: read the named files first, implement the described change, run the verify command and the task's acceptance check, then update the todo marker `[ ]` → `[x]` and add a one-line completion note directly beneath the task header: what changed, the command run, the result. At the end of a checkpoint run its Verification, report the gates with command and real counts, and stop until told to continue. If a task is blocked, mark it `[~]` with a note and surface it immediately. A task marked `[-]` is dropped. When all tasks are complete, fill in the completion summary.
>
> All three checkpoints go into one pull request (the owner's wish); they are stops for review. CP3 is a single owner task. Edit only under `bundles/base`; the installed copies change in Task 12. Do not edit an existing test without the owner's yes: if one other than the test in Task 1 fails, stop and name it. Test data uses made-up secrets only.

"Bundle tests pass" below means `.venv/bin/python -m pytest bundles/base/tests -q` passes.

### CP1 — Guard and helpers

### Task 1 — Log a safe, matchable line

**Files:** `bundles/base/hooks/guard.py`, `bundles/base/tests/test_guard.py`
**Action:** MODIFY
**Change:**

1. Set `RULE_SHELL = "shell-write"`. The rule file id `no-heredocs` stays.
2. Add `safe_summary(command, roots)`, built on `tokenize`, listing only what may be kept: shell operators; each segment's program name (basename, plain name characters); the word after `git`, `gh` or `docker` when it is lower-case letters and hyphens; the directory after `cd`; one-letter flags and `--long-name` flags (a `=value` and the tail of a longer short flag become `…`); `NAME=…` for assignments; redirect targets; other words that name an existing path under one of `roots`. Every other word is `…`. Stop at the first `<<` or `<<<`. Cut at 400 characters.
3. In `log_refusal`, write `safe_summary(...)` as `command` for shell lines (the path, cut at 400, for write lines) and add `cwd`, `reason` (the guard's reason, shell refusals only), `session_id`, `agent_id` and `tool_use_id` from the hook input. `exception-used` lines use the same fields.
4. Rewrite the docstring lines that start "Every refusal appends".

**Acceptance:** new tests `test_int32_log_*` pass: a made-up secret placed in a header argument, an assignment, a heredoc body, a `-p<value>` flag, a `--password=<value>` flag, an `echo` argument and a here-string appears nowhere in the log file; `cd server && echo x > notes.txt` from a given `cwd` logs `cd server`, `>`, `notes.txt`, the `cwd` and `tool_use_id`. Bundle tests pass with only the test named in open question 1 changed.
**Todo:** [x]
Note: `RULE_SHELL` is `shell-write`; `safe_summary` added; log lines carry `reason`, `cwd`, `session_id`, `agent_id`, `tool_use_id` (empty when not applicable). The summary also stops at a backtick, `$'` and a quoted `$(` the tokenizer cannot follow, and masks array elements and words after `)` (the plan named only `<<`/`<<<`). Changed only the assertions of `test_claude_refusal_exits_2_and_logs_the_refusal` (Open question 1). `.venv/bin/python -m pytest bundles/base/tests -q`: 2352 passed, 1 skipped; `build.py --check`: lint ok.

---

### Task 2 — Add the one-step log search

**Files:** `bundles/base/scripts/guard_log.py` (CREATE), `bundles/base/tools/build.py`, `bundles/base/tests/test_bundle.py`
**Action:** CREATE, MODIFY
**Change:** `python3 .manifold/guard_log.py [text ...]` prints, from `.manifold/guard-log.jsonl` of every checkout listed by `git worktree list --porcelain`, the lines that contain every given text, each prefixed with the checkout path. Read-only, standard library. Add it to `SCRIPT_FILES` for all profiles, following `scripts/phase_status.py`.
**Acceptance:** tests `test_int32_guard_log_*`: run from a linked worktree it finds a line in the main checkout's log and one in a sibling's; `guard.classify_bash("python3 .manifold/guard_log.py coder")` is allowed; the script is installed and uninstalled with every profile. bundle tests pass.
**Todo:** [x]
Note: `scripts/guard_log.py` added and listed in `SCRIPT_FILES`; it also matches the JSON-escaped spelling of a text. `.venv/bin/python -m pytest bundles/base/tests -q`: 2357 passed, 1 skipped; `build.py --check`: lint ok.

---

### Task 3 — Allow the named scratchpad

**Files:** `bundles/base/hooks/guard.py`, `bundles/base/tests/test_guard.py`
**Action:** MODIFY
**Change:** Read `scratchpad_dir` from the hook input and pass it as `classify_bash(command, allow, scratchpad=None)` down to `scan_command`. Add `in_scratchpad(path, scratchpad)`: both sides resolved with `os.path.realpath` and a leading `/private` dropped; the scratchpad is accepted only when it is absolute and at least two folders below `/tmp`; a brace word must have every expansion inside. Skip the `/tmp` refusal only for `cp`, `mv`, `mkdir`, `curl -o` and `wget -O` when the destination is inside. Redirects, heredocs and `tee` are unchanged. Change the docstring line under rule 1 about `/tmp`.
**Acceptance:** tests `test_int32_scratchpad_*`: the five forms are allowed inside; refused with no field, a field of `/tmp` or outside `/tmp`, a `..` or symlink that leaves the folder, a sibling folder with the same prefix, and `>`, `>>`, `tee`, `touch` inside. bundle tests pass.
**Todo:** [x]
Note: `scratchpad_dir` is read from the hook input and passed through the scan; `in_scratchpad` added. A destination holding `$`, or a glob starting with a dot, counts as outside. The symlink case fakes `os.path.realpath`, so no test creates anything under `/tmp`. That the client sends the field is not observed (Task 12). `.venv/bin/python -m pytest bundles/base/tests -q`: 2387 passed, 1 skipped; `build.py --check`: lint ok.

---

### Task 4 — Judge the command after a shell keyword

**Files:** `bundles/base/hooks/guard.py`, `bundles/base/tests/test_guard.py`
**Action:** MODIFY
**Change:** In `command_starts`, skip the leading words `do`, `then`, `else`, `elif`, `if`, `while`, `until`, `!` and `{`. `for ... in` lists are unchanged.
**Acceptance:** tests `test_int32_keyword_*`: `for f in a; do sed -i s/a/b/ f; done` and `if true; then tee f; fi` are refused; `if true; then cat .claude/agents/coder.md; fi` is allowed. bundle tests pass.
**Todo:** [x]
Note: `command_starts` skips the shell keywords. `.venv/bin/python -m pytest bundles/base/tests -q`: 2399 passed, 1 skipped; `build.py --check`: lint ok.

---

### Task 5 — Add the names-only helper

**Files:** `bundles/base/scripts/env_names.py` (CREATE), `bundles/base/tools/build.py`, `bundles/base/tests/test_bundle.py`
**Action:** CREATE, MODIFY
**Change:** `python3 .manifold/env_names.py <file> ...` prints variable names only (`NAME=` and `export NAME=`). Skip the continuation lines of a quoted or backslash-continued value, so a line inside a multi-line key is never read as a name. On an unclosed quote or an unreadable file, stop without printing file content. Add it to `SCRIPT_FILES` for all profiles.
**Acceptance:** tests `test_int32_env_names_*`: no value appears in stdout or stderr for quoted, multi-line (including a continuation line ending in `=`), unclosed, commented and non-UTF-8 input; installed and uninstalled with every profile. bundle tests pass.
**Todo:** [x]
Note: `scripts/env_names.py` is listed in `SCRIPT_FILES`. Fixed after the owner was asked "Fix the names-only helper before checkpoint 2?" and answered "Yes, fix it" (relayed by the coordinating session): quotes and continuations are now followed on every assignment-like line (spaced `=`, `+=`, names with `.` or `-`), and the run stops, printing nothing of that file, at any other line or at a value whose end it cannot tell. Failing first: before the fix a made-up inner line after `SPACED = "first` was printed as a name (exit 0); after it, `test_int32_env_names_follows_every_assignment_like_line` passes. Residual, stated in the docstring: a value wrapped with no quote or backslash whose second line reads as `NAME=` cannot be told apart. `.venv/bin/python -m pytest bundles/base/tests -q`: 2506 passed, 1 skipped; `build.py --check`: lint ok. No existing test edited for this fix.

---

### Task 6 — Refuse shell reads of `.env*`

**Files:** `bundles/base/hooks/guard.py`, `bundles/base/tests/test_guard.py`
**Action:** MODIFY
**Change:** Add rule `env-read` with a message naming `python3 .manifold/env_names.py <file>` and the exception route. An env file is a name equal to `.env` or starting `.env.`, or a glob starting `.env`, in any case, except the suffixes of open question 2. Refuse a command that names one, or redirects it into standard input, or runs interpreter code with a quoted env-file name. Allowed: `ls`, `stat`, `test`, `[`, `[[`, `rm`, `mkdir`, `touch`, `chmod`, `echo`, `printf`, `find` without `-exec`, `git status|check-ignore|ls-files|rm`, `cp` or `mv` with the env file only as destination, the helper, and an `--env-file` value. The pattern argument of `grep` and `rg` is not a file. Add the docstring rule and these residual gaps: the Read and Grep tools; scripts; `env`, `printenv`, `docker compose config`; `grep -r` over a folder; variables and `.*` globs; substitution inside double quotes; files named like `prod.env`.
**Acceptance:** tests `test_int32_env_*`: `cat`, `grep`, `head`, `sed -n`, `source`, `git diff`, `cp .env x`, `wc < .env` and `python3 -c "open('.env')"` are refused; `ls -a .env`, `cp .env.example .env`, `grep -n '\.env' README.md`, `python3 -c "import os; os.environ"`, `docker compose --env-file docker/.env.dev up` and the helper are allowed; the log line has rule `env-read`. bundle tests pass.
**Todo:** [x]
Note: rule `env-read` added (`env_read`, `is_env_file`, the `<` redirect and quoted names in interpreter code), with the docstring rule and gaps. Beyond the plan's list: a wrapper's own arguments are judged (`xargs -a .env`), a value given to a grep or rg option is judged, and `--exclude=.env` is allowed. `.venv/bin/python -m pytest bundles/base/tests -q`: 2474 passed, 1 skipped; `build.py --check`: lint ok.

---

### Task 7 — Fix the two guard leftovers

**Files:** `bundles/base/tools/build.py`, `bundles/base/hooks/guard.py`, `bundles/base/tests/test_bundle.py`, `bundles/base/INSTALL.md`
**Action:** MODIFY
**Amended (Dec 31, 2026):** `bundles/base/INSTALL.md` added, only to update the hook command it quotes. The owner was asked "Add INSTALL.md to Task 7 and update the quoted command?" and answered "Yes, update it" (relayed by the coordinating session).
**Change:**

1. Add `GUARD_PYTHON_MISSING_MESSAGE` ("python3 was not found, so this tool call is blocked" and what to do) and use it for the `command -v python3` branch of `GUARD_COMMAND`.
2. In the guard docstring line that starts "read, so it can write", name the `reviewer` as the one who lists exceptions and compares `exception-used` lines, and the `coordinator` only on a refusal or without a review.

**Acceptance:** a test `test_int32_python_missing` runs `GUARD_COMMAND` with `/bin/sh`, the guard file present and a `PATH` without `python3`: exit 2, the new message, not "script is missing". bundle tests pass.
**Todo:** [x]
Note: `GUARD_PYTHON_MISSING_MESSAGE` added, guard docstring corrected, and the hook command quoted in `bundles/base/INSTALL.md` updated (the amendment above; before it, `test_int31_enforcement_docs` failed on the stale quote). The test is not edited. `.venv/bin/python -m pytest bundles/base/tests -q`: 2475 passed, 1 skipped; `build.py --check`: lint ok.

---

### Task 7a — Protect the two helpers

**Files:** `bundles/base/hooks/guard.py`, `bundles/base/tests/test_guard.py`
**Action:** MODIFY
**Added (Dec 31, 2026):** the owner was asked "Should the guard protect the two new helpers from agent edits?" and answered "Yes, protect both" (relayed by the coordinating session).
**Change:** Protect `.manifold/env_names.py` and `.manifold/guard_log.py` the same way as `.manifold/hooks/guard.py`: in `PROTECTED_FILES`, with no exception route, and named in the list of protected names for interpreter code. Running one with `python3` and reading it stay allowed. The installer, which the owner runs, still updates them.
**Acceptance:** `test_int32_helpers_*`: Write/Edit is refused for every agent, with or without a path exception; shell changes are refused; running and reading are allowed. Bundle tests pass with no existing test edited; lint prints `lint ok`.
**Todo:** [x]
Note: both are in `PROTECTED_FILES` (`HELPERS`), `PROTECTED_RE` and `CODE_PROTECTED_NAMES`; `helper_runs` lets python run them as the script, directly or behind a wrapper. Failing first: `.venv/bin/python -m pytest bundles/base/tests -q -k int32_helpers`: 138 failed, 22 passed; after the change `.venv/bin/python -m pytest bundles/base/tests -q`: 2666 passed, 1 skipped; `build.py --check`: lint ok. No existing test edited. The guard docstring is updated; `README.md`, `INSTALL.md` and `HOWTO.md` are left to Task 11.

---

**Verification:** bundle tests pass and `python3 bundles/base/tools/build.py --check` prints `lint ok`; report the counts.

### CP2 — Rules, record and documents

### Task 8 — State the allowed list and the secret rule

**Files:** `bundles/base/rules/core/no-heredocs.md`, `bundles/base/rules/core/secrets-in-output.md` (CREATE), `bundles/base/tests/test_bundle.py`
**Action:** MODIFY, CREATE
**Change:**

1. In `no-heredocs.md`, add to Rule and Instead a short list: `/dev/null` and `2>&1` are allowed; compare with `diff`, `cmp` or `git diff --no-index`; inside the session's scratchpad `cp`, `mv`, `mkdir` and a tool's output option are allowed, redirects, heredocs and `tee` are not, and the rest of `/tmp` is banned; the project's formatter may rewrite only files the task touched, each named on the command line; a scratch script must not write project files.
2. New rule `secrets-in-output`, `applies_to: all`: for logs, environment and configuration files, show only lines or names you list in advance (or a count, or the helper for `.env*`); never filter out what looks secret; never print a value to prove it exists. `no-secrets.md` is unchanged, because an existing test depends on its role list.

**Acceptance:** `test_int32_rules_*` find these statements in every role's rendering and in the instructions block; bundle tests pass; lint prints `lint ok`.
**Todo:** [x]
Note: the allowed list is in the Instead section of `no-heredocs.md` (Rule points to it), and `secrets-in-output.md` is new. The instructions block renders only a Rule's first sentence plus Instead, so the text sits where both renderings show it; `build.py` is unchanged for this. `.venv/bin/python -m pytest bundles/base/tests -q`: 2674 passed, 1 skipped; `build.py --check`: lint ok.

---

### Task 9 — State refusals and reissues

**Files:** `bundles/base/rules/core/no-workaround-after-refusal.md`, `bundles/base/rules/core/rule-exceptions-line.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:** Add: when the client holds a call and itself says to reissue it, reissue it unchanged, once, never reworded or by another route, and report it; anything the client or a person denies stays final. A command that the guard, the client or a person refused is listed on the "Rule exceptions" line, marked "refused"; a reissued held call is listed, marked "held, reissued". Keep every existing sentence.
**Acceptance:** `test_int32_refusal_text` passes; bundle tests pass.
**Todo:** [x]
Note: both texts were added to the Instead sections (for the same reason as Task 8); every existing sentence is kept. `.venv/bin/python -m pytest bundles/base/tests -q`: 2674 passed, 1 skipped.

---

### Task 10 — Turn a repeat into one decision item

**Files:** `bundles/base/process/BREACH_PROCEDURE.md`, `bundles/base/templates/AGENT_FAILURES_TEMPLATE.md`, `bundles/base/agents/coordinator.agent.md`, `bundles/base/agents/reviewer.agent.md`, `bundles/base/tests/test_bundle.py`
**Action:** MODIFY
**Change:**

1. Procedure: when the running total for one rule reaches 3, the recorder appends `## D<n> — <rule>: decision needed` listing the entry ids, the count and one proposed change. While it is undecided, later breaches add a line under it. Only the owner decides: accept, change the rule, or defer; the line `Decision: <choice> (<who>, <date>)` goes under the item, with the entries it closes. A further 3 breaches after a decision make a new item. A correction is a new line under its entry, not a new entry. Nothing earlier is edited.
2. Procedure "Compare": name the new log fields, `python3 .manifold/guard_log.py <text>` as the one step from any checkout, `tool_use_id` as the match to a transcript, and "lines with one `tool_use_id` are one refusal", keeping the existing sentence about identical lines. Name `env-read` and `shell-write`.
3. Template: add the decision-item block.
4. `coordinator` "When you finish" and `reviewer` "Report": name every undecided item, and any rule that has reached 3 without one, without being asked.

**Acceptance:** `test_int32_record_*` find each point; bundle tests pass.
**Todo:** [x]
Note: procedure has the decision-item section and the new log fields; the template has the item block; `coordinator` and `reviewer` name undecided items unasked. `.venv/bin/python -m pytest bundles/base/tests -q`: 2674 passed, 1 skipped.

---

### Task 11 — Correct the documents

**Files:** `bundles/base/INSTALL.md`, `bundles/base/README.md`, `bundles/base/HOWTO.md`
**Action:** MODIFY
**Change:** In `INSTALL.md`: the paragraph starting "The hook reaches further than the main session" (scratchpad), the paragraph starting "Besides the agents and templates" (the two helpers), and the line starting "Expected: a line starting" (`rule shell-write`). In `README.md`: the table of installed files gains the two helpers. In `HOWTO.md`: the bullet starting "A refusal." (log fields, one-step search, `.env*` refusal). Also, from Task 7a: where `README.md`, `INSTALL.md` and `HOWTO.md` say what the guard protects from writes, name the two helpers too (run and read allowed, changed only by the installer).
**Acceptance:** `grep -rn "first 80 characters\|scratchpad under .*included" bundles/base --include=*.md` prints nothing; bundle tests pass.
**Todo:** [x]
Note: `INSTALL.md`, `README.md` and `HOWTO.md` updated, the two helpers named as protected. The grep (with `--include` quoted, as zsh requires) printed nothing, exit 1; `.venv/bin/python -m pytest bundles/base/tests -q`: 2674 passed, 1 skipped. Not changed, outside this task: `INSTALL.md` "Granting an exception" still says the coordinator lists every entry and use (out of date since INT-29).
CP2 gates (Dec 31, 2026): `cd server && ../.venv/bin/python -m pytest -q`: 1146 passed, 5 xfailed; `.venv/bin/python -m pytest tests/live -q`: 24 passed; `.venv/bin/python -m pytest bundles/base/tests -q`: 2674 passed, 1 skipped; `build.py --check`: lint ok; `tools/vendor_web.py --check`: match. Four `INSTALL.md` edits were held by the client's auto mode check, which said to issue each again once; done unchanged (held, reissued).
Addition after CP2, owner's yes ("Yes, fix all three"), before Task 12: corrected three out-of-date lines: `README.md` (the guard's refusals: scratchpad exception, `.env*` reads), `INSTALL.md` "Granting an exception" (who lists entries and uses), `process/BREACH_PROCEDURE.md` step 6 (review file name). `.venv/bin/python -m pytest bundles/base/tests -q`: 2674 passed, 1 skipped; `build.py --check`: lint ok.

---

**Verification:** `pytest` and `.venv/bin/python -m pytest tests/live -q` pass, and lint prints `lint ok`; report the counts.

### CP3 — Install and observe

### Task 12 — Owner installs and observes the guard

**Files:** installed copies under `.manifold/`, `.claude/`, `docs/process/`, `docs/templates/`, and `AGENTS.md`
**Action:** MODIFY (owner only)
**Change:**

1. The coder builds with `python3 bundles/base/tools/build.py --out .manifold/scratch/dist`, unzips it there and runs `install.py --target .` without `--apply`; expected: no conflict.
2. The owner runs the same with `--apply`, then `--status`.
3. The owner opens a terminal Claude Code session at this worktree's root (the desktop session is not guarded) and asks it to: copy a file into its scratchpad (allowed); redirect into the scratchpad (refused); `cat` a `.env` file holding a made-up value (refused); run `python3 .manifold/env_names.py` on it (names only).
4. The owner confirms once: the four results, and that the new log line has `tool_use_id`, `cwd` and no value.

**Acceptance:** `--status` shows no `MODIFIED` or `MISSING`; the owner's confirmation is recorded in the note. If the scratchpad copy is refused, the field is not arriving: stop and report.
**Rollback:** before the commit, the owner restores the listed paths with `git checkout --`; after it, revert the commit.
**Todo:** [x]
Note (steps 2 to 4, Jan 1, 2027): the owner ran `install.py --apply` from the build below, then a terminal Claude Code session (`b44af091-8db1-4429-b051-d19ec9aad2b7`) at this worktree's root, and pasted back that session's report ("All five steps are done") and their own `tail -n 3` of the guard log (relayed by the coordinating session). Results: writing a made-up `.manifold/scratch/envtest/.env.probe` succeeded; `cp README.md` into the session scratchpad (`/private/tmp/claude-501/s/515611652459/scratchpad/`) succeeded; `echo hi >` into it was refused (`shell-write`); `cat` of the probe was refused (`env-read`); `env_names.py` on it printed `PROBE_VALUE` only. So `scratchpad_dir` reaches the guard in this CLI session; its version was not read in this run. Checked by the coder: `install.py --target . --status` from that build: exit 0, every listed file `ok`, `guard hook ok`, no `MODIFIED` or `MISSING`; `cmp bundles/base/hooks/guard.py .manifold/hooks/guard.py` printed nothing; the log lines of 20:08:10Z (`shell-write`) and 20:08:14Z (`env-read`) each have `cwd`, `session_id`, empty `agent_id` and `tool_use_id` (`toolu_01S9hb2vrWpbhs7Y54J9R9mb`, `toolu_017MmzqEBRac6BfoUgCRbDLB`), the echoed word is `…`, and neither holds a file value; `readme-copy.md` is identical to `README.md` and `redirect.txt` does not exist.
Note (step 1 only, Jan 1, 2027; owner asked "Build the bundle and dry-run the install now?": "Yes, build it"): `python3 bundles/base/tools/build.py --out .manifold/scratch/dist` built `manifold-base-0.3.1.zip` (417860 bytes, sha256 `3def32dfebf4afc1`), unzipped to the new folder `.manifold/scratch/dist/int32/` (the older build beside it is not the one to run); its `guard.py`, two helpers and `install.py` are identical to the sources (`cmp`). `python3 .manifold/scratch/dist/int32/manifold-base-0.3.1/install.py --target .`: exit 0, no conflict; 13 UPDATE (7 agents, `AGENT_FAILURES_TEMPLATE.md`, `docs/process/BREACH_PROCEDURE.md` and `HOWTO.md`, `guard.py`, `AGENTS.md`, `.claude/settings.json`), 2 CREATE (`.manifold/guard_log.py`, `.manifold/env_names.py`), the rest SKIP; nothing written (`git status` unchanged). Gates before the build: server 1146 passed, 5 xfailed; `tests/live` 24 passed; bundle 2674 passed, 1 skipped; `build.py --check` lint ok; `vendor_web.py --check` match. Rollback: `git checkout --` does not remove the two new files; delete them by hand. Steps 2 to 4 are the owner's.

---

**Verification:** `cmp bundles/base/hooks/guard.py .manifold/hooks/guard.py` prints nothing, and the owner's confirmation is in the note.

## Completion checklist

- [x] All tasks marked [x] by the coder (Task 12, the owner's install, from the owner's pasted output)
- [x] `python3 bundles/base/tools/build.py --check` passes clean
- [x] `.venv/bin/python -m pytest bundles/base/tests -q` passes clean (no regressions)
- [x] No [~] blocked items outstanding
- [ ] Level aimed at: mergeable (see "Definition of done" in `docs/process/REVIEW_CYCLE.md`)
- [x] Summary note added by the coder below this line

**Summary (coder, Jan 1, 2027).** All tasks (1 to 12, with 7a) are done. "Level aimed at: mergeable" stays open until the review.

- **Gates (Jan 1, 2027, after the install):** `cd server && ../.venv/bin/python -m pytest -q`: 1146 passed, 5 xfailed, 33 warnings; `.venv/bin/python -m pytest bundles/base/tests -q`: 2674 passed, 1 skipped; `.venv/bin/python -m pytest tests/live -q`: 24 passed; `python3 bundles/base/tools/build.py --check`: lint ok; `.venv/bin/python tools/vendor_web.py --check`: match. Type-check: none exists.
- **Deviations:** Task 7a was added and `INSTALL.md` added to Task 7, each with the owner's yes; the names-only helper was fixed before checkpoint 2, and three out-of-date lines after it, each with the owner's yes. Details are in the task notes. The one existing test changed is the one in Open question 1.
- **Rule exceptions:** as recorded above: four `INSTALL.md` edits held by the client and reissued unchanged (CP2 gates note). In the owner's Task 12 session, two refusals that the test asked for: `echo hi >` into the scratchpad (`shell-write`) and `cat` of the made-up `.env.probe` (`env-read`). This run: none.
- **Follow-ups, not done:** record the observed `scratchpad_dir` in `docs/agents/harness-capabilities.md` (no task calls for it); the decision items for `docs/agents/claude-desktop-failures.md` (a `coordinator` run, out of scope); delete the Task 12 probe files in `.manifold/scratch/envtest/` and the session scratchpad when no longer wanted. The limits under "Concerns flagged" and in Task 5's note still hold.

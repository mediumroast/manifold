# What each client can enforce

Phase 2, Task 1 (`docs/plans/PHASE_2_PLAN.md`). Every cell carries a source tag `[S#]` (list below) and was read on 2026-11-06, or says "unverified: confirm with <source>". The tables were read from the cited pages; the "Guard limits and exit codes" section also records what was run (the T14b shell-form runs under `sh`, `bash`, `zsh` and `dash`, the tests, and the T14g replay). Claude Code on this machine is 2.1.312 (`claude --version`); VS Code and Copilot CLI versions were not read.

How the pages were read: each page was fetched with WebFetch, which returns a model-written answer to a question, not the raw page. The Claude Code hooks page measured 288,603 characters on 2026-11-06 and 289,837 on 2026-11-07 (the page changed or the tool counts differently; unverified which). It was read in three windows (0 to 300,000 characters covered across calls, the last window only through a saved copy searched for the command-hook fields); the sub-agents page was read for its first 100,000 of 116,722 characters, so its last 16,722 characters were not read. A claim marked "unverified" is one the pages did not state. Re-read the page before relying on a cell for a safety decision.

## Sources

| Tag | URL | Read |
|---|---|---|
| S1 | https://code.claude.com/docs/en/hooks | 2026-11-06 |
| S2 | https://code.claude.com/docs/en/sub-agents | 2026-11-06 |
| S3 | https://code.visualstudio.com/docs/copilot/customization/hooks | 2026-11-06 |
| S4 | https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference | 2026-11-06 |
| S5 | https://code.visualstudio.com/docs/copilot/agents/subagents | 2026-11-06 |
| S6 | https://docs.github.com/en/copilot/reference/hooks-configuration | 2026-11-06 |
| S7 | https://code.visualstudio.com/docs/copilot/customization/custom-agents | 2026-11-06 |

## Which Copilot is which

S3 says VS Code, the GitHub Copilot app and Copilot CLI "share the Copilot harness and its hook format", and that the older Local harness has its own hook reference (S3). S4 and S5 use the same words: "Local" is the VS Code Copilot Chat harness that the plan calls "VS Code Copilot Chat (Local)"; "Copilot" is the newer harness. Which harness a given VS Code Chat session runs is unverified: confirm with S3. This document keeps the plan's three rows and records what each page says for each.

## The matrix

| Question | Claude Code | VS Code Copilot Chat (Local) | Copilot CLI |
|---|---|---|---|
| Pre-tool hook that can deny | Yes. `PreToolUse`; exit code 2 blocks and stderr goes to the model; or exit 0 with JSON `hookSpecificOutput.permissionDecision: "deny"` and a reason. Exit 0 with no output is "no decision" [S1] | Yes, in Preview ("The VS Code hooks experience is in Preview"). `preToolUse` returns top-level `permissionDecision: "deny"` with `permissionDecisionReason`; `{}` is no decision. Exit-code details: unverified: confirm with S3's external event reference [S3] | Yes. `preToolUse`; JSON `permissionDecision: "deny"` on stdout (reason required); exit code 2 is a deny; other non-zero exits fail closed; timeouts fail open [S6] |
| Where hooks are configured | `~/.claude/settings.json`, `.claude/settings.json`, `.claude/settings.local.json`, managed policy, plugin `hooks/hooks.json`, skill and subagent frontmatter [S1] | `.github/hooks/*.json`, `~/.copilot/hooks/` (or `$COPILOT_HOME/hooks/`), inline `hooks` in `.github/copilot/settings.json`, `.github/copilot/settings.local.json`, `~/.copilot/settings.json`, and the repository's `.claude/settings.json` and `.claude/settings.local.json` [S3]. Whether Local reads `.github/hooks/*.json` the same way as the Copilot harness: unverified: confirm with S3 (it says the older Local harness has a separate reference). Local needs the `chat.useHooks` setting and a trusted workspace [S4] | `.github/hooks/*.json` at the repository root, `*.json` in `~/.copilot/hooks/` (or `$COPILOT_HOME/hooks/`), policy files, plugin hooks, inline `hooks` blocks in settings files [S6] |
| Hook file or block shape (resolves the Copilot schema item) | Event, then matcher group, then handler: `{"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "...", "args": []}]}]}}` [S1] | `{"version": 1, "hooks": {"preToolUse": [{"type": "command", "command": "node .github/hooks/log-tool-use.cjs", "timeoutSec": 10}]}}`; a `PreToolUse` alias is accepted and receives snake_case fields [S3] | Same: JSON with `version` 1, events such as `preToolUse`, entries with `type` (`command` or `http`), a command field (`bash`, `powershell` or `command`; the CLI also allows `exec` and `args`), optional `cwd`, `env`, `timeoutSec` [S6] |
| Hook input fields | stdin JSON: `session_id`, `transcript_path`, `cwd`, `permission_mode`, `hook_event_name`, and for `PreToolUse` `tool_name`, `tool_input` (Bash: `tool_input.command`; Write and Edit: `tool_input.file_path`, always absolute), `tool_use_id`; `agent_id` and `agent_type` inside a subagent [S1] | `preToolUse` names `toolName` and `toolArgs`; the page does not list the command field or agent identity: unverified: confirm with S3's external event reference. The `PreToolUse` alias gives `tool_name` and `tool_input` with Claude-style names (`Bash`, `Write`, `Edit`) [S3] | `preToolUse`: `sessionId`, `timestamp`, `cwd`, `toolName`, `toolArgs`; `PreToolUse`: `hook_event_name`, `session_id`, `timestamp`, `cwd`, `tool_name`, `tool_input` [S6] |
| Agent identity in the hook input | `agent_type` (the `name` from the agent's frontmatter) and `agent_id` when the hook fires inside a subagent; `agent_type` also when the session runs with `--agent`; empty otherwise [S1] | Unverified: confirm with S3 (not listed for `preToolUse`) | Root-agent inputs carry none; hooks that fire inside a subagent carry `agentId`/`agent_id`, `agentType`/`agent_type`, `parentAgentId`; the `preToolUse` tables do not list them, so this is inferred from the general text [S6] |
| Hooks fire for tool calls inside subagents | Yes: hooks from settings, managed policy and plugins "also run inside subagents" and the input carries `agent_id` and `agent_type` [S1] | Unverified: confirm with S3 (it lists `subagentStart` and `subagentStop` events but does not say `preToolUse` fires in a subagent) | Not explicitly confirmed for `preToolUse` [S6] |
| Frontmatter hooks per agent | Yes, the `hooks` key; example uses `PreToolUse` with `matcher: "Bash"` and `matcher: "Edit|Write"`. Fire for a subagent spawned through the Agent tool or an @-mention, and when the agent runs as the main session through `--agent` or the `agent` setting (they then run alongside settings hooks). Project-level agent hooks need the workspace trust dialog accepted. Plugin subagents ignore `hooks` [S2] | Yes: `hooks` is an event map scoped to the agent, "Supported by Local and Copilot"; Local needs `chat.useHooks` and a trusted workspace. The page gives no example, so the exact YAML is unverified: confirm with the agent-scoped hooks reference linked from S4. S7 (older page) does not list `hooks` among the keys [S4, S7]. Local ignores matcher values [S3] | Agent-scoped hooks, declared in custom agent frontmatter, are CLI only [S6] |
| Agent can start subagents (depth limit) | Yes by default, "up to three layers below the main conversation"; `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` changes it (`1` turns nesting off). A named allowlist is `Agent(name1, name2)` in `tools`, which applies only when the agent runs as the main thread with `claude --agent`; in a subagent definition the parenthesised list is ignored [S2] | Yes through the `agent` tool (`agent/runSubagent`) in `tools`. Subagents cannot start further subagents by default; `chat.subagents.allowInvocationsFromSubagents` (default `false`) allows it; maximum depth of five [S5] | The Copilot harness "uses a native `task` tool" for subagents [S5]; nesting depth: unverified: confirm with S5 or the Copilot CLI docs |
| Agent restricted to one writable path | No frontmatter key for it. Options the page names: remove `Write`/`Edit` through `tools` or `disallowedTools`; a `PreToolUse` hook that inspects `tool_input` and exits 2 (the page's example is a read-only database check, not file paths). Because `tool_input.file_path` is always absolute and `agent_type` is present, a path allowlist in a hook is possible but not shown by the page [S1, S2] | No key for it on the pages read; a hook-based path check is unverified: confirm with S3 (needs the command or path field and agent identity) | No key for it on the pages read; hook-based check unverified: confirm with S6 (`toolArgs` shape not read) |
| Coordinator can read another agent's tool calls | Yes, as files: each subagent transcript is `agent-{agentId}.jsonl` in `~/.claude/projects/{project}/{sessionId}/subagents/`, kept for `cleanupPeriodDays` (default 30) [S2]; `SubagentStop` input carries `agent_transcript_path` [S1]. Whether the parent agent may read that path is a permission matter, unverified: confirm by running | Unverified: confirm with S3 (no transcript field read) | Unverified: confirm with S6 (no transcript field read) |
| Agent frontmatter keys for tools and invocable agents | `tools` and `disallowedTools` (comma-separated string or YAML list), `Agent(name)` allowlist as above; other keys: `name`, `description`, `model`, `permissionMode`, `maxTurns`, `skills`, `mcpServers`, `hooks`, `memory`, `background`, `effort`, `isolation`, `color`, `initialPrompt` and others; unknown keys are ignored without an error [S2] | `tools` (`['read', 'search']`; aliases `edit`, `execute`, `read`, `search`, `agent`, `web`, `todo`, `*`), `agents` (list of names; `['*']` or omitted is all; `[]` is none), `user-invocable`, `disable-model-invocation`, `handoffs` (Local only), `hooks`, `model`, `target`, `description`, `name` [S4, S5]. Local tool names for edit and terminal: unverified: confirm with S4 (it names only the Copilot aliases) | Same file format and keys as the Local column: `tools` aliases, `agents`, `hooks` (CLI only per S6) [S4, S6] |
| Also read: does VS Code read `.claude/agents` | n/a (Claude Code's own location [S2]) | Yes: S4 lists `.claude/agents` and `~/.claude/agents` as workspace and user locations "Workspace (Claude format)" and says Local maps Claude tool and model names to VS Code equivalents [S4]. This answers the plan's Open question 2 unverified item | not stated [S4] |

## The unverified items the plan asked T1 to resolve

| Item | Result |
|---|---|
| `$CLAUDE_PROJECT_DIR` form for a hook command | Read: the placeholder `${CLAUDE_PROJECT_DIR}` is written inside the `command` string (examples: `${CLAUDE_PROJECT_DIR}/.claude/hooks/check-style.sh`). The page advises absolute paths: "In exec form, use `${CLAUDE_PROJECT_DIR}` and the path needs no quoting. In shell form, wrap it in double quotes" [S1]. The hook's working directory is not stated: unverified: confirm with S1 or by running a hook that prints `pwd`. So a relative command such as `python3 .manifold/hooks/guard.py` depends on the session cwd being the project root; T6 should use the placeholder (exec form with `args`, or quoted shell form). |
| Matcher syntax in subagent frontmatter | Read: the same shape as settings, one list entry per event with `matcher` and `hooks` (S2 example `matcher: "Bash"`, `matcher: "Edit|Write"`). Matcher rule from S1: `*`, empty or omitted matches all; letters, digits, `_`, `-`, space, `,` and `\|` only means an exact name or a `\|`/`,` list (`Edit\|Write`); any other character makes it an unanchored JavaScript regex (so `Edit.*` also matches `NotebookEdit`; use `^Edit$`). |
| Frontmatter hooks under `claude --agent` | Read: yes, "when the agent runs as the main session via `--agent` or the `agent` setting", alongside settings hooks [S2]. S1 itself does not address it. A main session with no agent set, and plugin-run subagents, get no per-agent hook [S2]. Not run. |
| Copilot hook file schema | Read, see the shape row above: `version: 1`, `hooks.preToolUse` list of `{type, command, timeoutSec}`, files in `.github/hooks/*.json` [S3, S6]. Exact deny semantics differ by product: S6 documents exit code 2 and JSON; S3 documents JSON only. Whether the VS Code Local harness runs these files unchanged is unverified: confirm with S3's Local reference. So T7 can write the file, but whether it enforces in VS Code Local is not established. |
| Copilot agent keys for `agent` and subagent tools | Read: `tools` includes the alias `agent`; `agents` restricts which agents may be called; `agents: []` blocks subagents; omitted or `['*']` allows all [S4, S5]. |

## Guard limits and exit codes

Phase 2, CP2a Task 14f. S1 and S6 were re-read with WebFetch on 2026-11-07 (S1: the answer covered characters 0 to 100,000 of the page, whose size is given at the top of this document, and included the exit-code and shell-form sections; the exit-code statement matches the documented behavior and was not re-verified end to end; S6: the answer covered the exit-code, timeout and `cwd` statements). Each cell says read, ran or unverified.

| Question | Claude Code | VS Code Copilot Chat (Local) | Copilot CLI |
|---|---|---|---|
| What an exit code other than 2 does for `PreToolUse` | Read [S1]: exit 0 lets the action go ahead unless JSON denies it; exit 2 blocks; "any other code, or fails in some other way, such as not starting or printing invalid JSON. The action goes ahead", with a `hook error` notice in the transcript; the page warns that exit 1 is a non-blocking error and says to use exit 2 to enforce a policy. So the pre-CP2a "exits 1" for unreadable input was a silent allow | unverified: confirm with S3 (external event reference) | Read [S6]: `preToolUse` is fail-closed, a non-zero exit other than 2 denies; exit 2 is a deny; timeouts are fail-open |
| What the guard does on its own failure | Exit 2 with "Manifold guard failed: ..." for any exception or unreadable input (T14b, ran: tests) | Prints the deny JSON and exits 0 (the form S3 documents); exit-code handling unverified: confirm with S3 | Same deny JSON, exit 0 (ran: tests); the output may carry the guard's partial output before the fallback deny JSON |
| Missing guard script, python3 missing, or the guard dying with another code | The agent's hook command (`build.GUARD_COMMAND`) prints the missing-script sentence or "Manifold guard failed (exit code N)" and exits 2 (ran under `sh`, `bash`, `zsh`, `dash` on macOS). Shell form is `sh -c` on macOS and Linux, Git Bash or PowerShell on Windows [S1, read]; the command is written for `sh` and is unverified on Windows | unverified: confirm with S3 | `hooks/copilot-guard.json` prints the deny JSON with the same sentence when `.manifold/hooks/guard.py` is missing or the guard exits non-zero (ran under `sh`, `bash`, `zsh`, `dash`) |
| Working directory | The command uses `${CLAUDE_PROJECT_DIR}`; handlers run in the current directory, with a fallback order if it was deleted [S1, read] | unverified: confirm with S3 | The Copilot command uses the relative path `.manifold/hooks/guard.py`; `cwd` is "relative to repository root or absolute" when set [S6, read]; the default working directory of a hook is unverified: confirm with S6 or Task 37b. A wrong directory shows as the missing-script deny, not as a pass |
| Path exceptions | `.manifold/guard-allow.json` entries with `"scope": "path"` and a required `"expires": "YYYY-MM-DD"` (UTC, through that date); never for the three `.manifold` files and never for the shell (ran: tests) | same | same |
| Uninstall | Keeps `.manifold/guard-log.jsonl`: the log is evidence the coordinator reads (`docs/process/BREACH_PROCEDURE.md`), so it is not deleted | same | same |

Residual gaps, in the guard's own words (the module docstring of `bundles/base/hooks/guard.py` is the source):

- a script that writes when it is run from a file (`bash s.sh`, `bash < s.sh`, `source s.sh`) is not read;
- a command or a path built from a variable (`eval $CMD`, `sh -c "$CMD"`, `X=.manifold/guard-allow.json; cp a $X`);
- the scratch route reaches protected files: a snippet written with Write to `.manifold/scratch/` and run is not read, so it can write `.manifold/guard-allow.json` (a path exception) and the agent can then Edit its own definition; the control is the coordinator's listing of every entry in `.manifold/guard-allow.json` and its review of each `exception-used` log line against an entry a human granted;
- code is matched, not understood: `-c`/`--eval` code is refused when it names a protected path or an API on the list, so a path built from parts (`"op"+"en"`) or an API not on the list passes;
- git commands that rewrite files without naming them (`git stash`, `reset --hard`, `checkout`, `restore`, `merge`, `pull`, `rebase`, `cherry-pick`) are allowed, they are normal work;
- wrappers and stdin: `script -c`, `su -c` and `xargs` fed from standard input are not followed;
- Copilot output may carry the guard's partial output before the fallback deny JSON;
- kept refusals: `cd` into a protected directory, and `python3 .manifold/hooks/guard.py` typed by an agent (the client runs the hook);
- command substitution inside double quotes;
- `sed` with a `w` command (it cannot be told from text without parsing sed);
- other languages, editors and tools than the ones named in the shell rule (for example `dd of=`, `curl -o`, `wget -O`, `tar x`, `unzip`, `install`, `python3 -m json.tool in out` are allowed although they write files);
- a `cd` in an earlier call followed by a bare file name;
- worktrees: a checkout counts as part of the project's repository only when its `.git` proves it (a `.git` directory, or a `.git` file whose git directory sits in the common directory's `worktrees/` folder, holds `commondir` and points back at that `.git` file); a checkout of another repository, a forged or unreadable `.git`, or a path in no checkout is judged as a path outside the project and matches no allowlist; whoever can write inside the repository's own `.git` directory can forge that proof; `.manifold/guard-allow.json` and `.manifold/guard-log.jsonl` are always the project directory's own, never another checkout's, so every checkout that can be a project directory needs its own installed guard;
- tools the guard does not look at;
- clients and sessions the hook does not cover: a plain main session or a plugin agent where `.claude/settings.json` does not hold the guard hook, and Copilot, where enforcement is unverified;
- Copilot agent identity is unverified, so the reviewer and coordinator allowlists may not apply there, while the protected files apply to every identity;
- root `AGENTS.md` and `CLAUDE.md` are not protected: the installer writes the managed rules block there, but the same files carry "Project commands" and the "Review process" section that agents edit routinely; a change to rule text stays visible in review and in the "Rule exceptions" comparison (owner decision, 2026-11-07).

Rejected, with reason (CP2a): `bash < s.sh` is treated like `bash s.sh`, the scratch-script route, so the script is not inspected; `if [ $x > 1 ]` stays refused because in `sh` and `bash` it is a real redirect.

## Settings-file hooks (INT-31)

Read on 2026-12-30 with WebFetch from the Claude Code hooks page (S1). The answer covered the first 100,000 of the page's 308,823 characters; the rest was not read. The bullets below are what was read; what was seen in a live client is under "Observed in a plain main session" below.

- Hooks from settings files, managed policy and plugins also run inside subagents, and the input carries `agent_id` and `agent_type`.
- The same handler defined in more than one settings file runs once; a plugin's or skill's copy stays separate.
- Whether a settings hook and a subagent's frontmatter hook both run for one call is not stated.
- `${CLAUDE_PROJECT_DIR}` is the directory the session started in (the worktree when started with `--worktree`).
- Direct edits to hooks in settings files are normally picked up mid-session.
- Workspace trust: the permissions page (https://code.claude.com/docs/en/permissions, "What runs before you trust a folder", read the same day) says hooks in settings files are used when only a parent folder is trusted and under `claude -p`; it does not say what happens in an interactive session in a folder with no trust at all.

### Observed in a plain main session (INT-31, Task 8)

Dec 31, 2026, Claude Code 2.1.358, run by the owner from a terminal at this worktree's root, after installing the bundle built from this branch. The owner reported that all of the guard tests passed. `install.py --target . --status` showed every file `ok` and `guard hook ok`, with no `MODIFIED` or `MISSING`. Lines from `.manifold/guard-log.jsonl`:

```
{"time": "2026-12-31T14:45:11Z", "rule": "no-heredocs", "tool": "Bash", "agent_type": "", "command": "echo x > .manifold/scratch/probe.txt"}
{"time": "2026-12-31T14:45:44Z", "rule": "protected-file", "tool": "Edit", "agent_type": "", "command": ".claude/settings.json"}
{"time": "2026-12-31T14:46:15Z", "rule": "no-heredocs", "tool": "Bash", "agent_type": "reviewer", "command": "echo y > .manifold/scratch/probe2.txt"}
{"time": "2026-12-31T14:46:15Z", "rule": "no-heredocs", "tool": "Bash", "agent_type": "reviewer", "command": "echo y > .manifold/scratch/probe2.txt"}
```

- The main session (empty `agent_type`) was refused a shell redirect (`no-heredocs`) and an Edit of `.claude/settings.json` (`protected-file`).
- The one `reviewer` subagent call logged two identical lines. That both the settings hook and the agent's frontmatter hook ran is an inference; the lines do not name the hook.
- Observed for this client in a terminal session only. The desktop app, other clients, other versions, plugin agents and the workspace trust cases were not observed.

## Enforcement by client and agent type

One row per client and per kind of agent run (T39). "Hook" means the guard refuses the call; "instructions only" means nothing refuses it and the coordinator finds a breach afterwards. The same table, without the row citations and without the observations recorded here, is in `bundles/base/INSTALL.md`. Each row cites the row of the matrix above it rests on. Live guard refusals are recorded for a Claude Code subagent (`test-coder`, 2026-11-09, `docs/agents/claude-desktop-failures.md` F9) and, on Dec 31, 2026, for a plain main session and a `reviewer` subagent ("Observed in a plain main session (INT-31, Task 8)" above); no other row of this table was seen in a live client, and the runs of 2026-11-08 captured no guard log.

| Client and where the agent runs | Enforced by | Rests on (row of the matrix, or of the table of unverified items) |
|---|---|---|
| Claude Code, subagent (Agent tool or @-mention) | Hook | "Frontmatter hooks per agent"; "Hooks fire for tool calls inside subagents" |
| Claude Code, agent as the main session (`--agent`) | Hook | "Frontmatter hooks under `claude --agent`" (read, not run) |
| Claude Code, plain main session, no agent | Hook where `.claude/settings.json` holds the guard hook (seen once: 2.1.358 in a terminal, Dec 31, 2026); otherwise instructions only | "Frontmatter hooks under `claude --agent`" (no agent set gets no per-agent hook); "Settings-file hooks (INT-31)" |
| Claude Code, plugin agents | Hook where `.claude/settings.json` holds the guard hook (read, not seen); otherwise instructions only | "Frontmatter hooks per agent" (plugin subagents ignore `hooks`); "Settings-file hooks (INT-31)" (settings hooks run inside subagents) |
| Claude Code, `reviewer` and `coordinator` write limits | Hook, where the rows above say so | "Agent identity in the hook input" (`agent_type`); "Agent restricted to one writable path" |
| VS Code Copilot Chat (Local), any agent | Instructions only until verified | "Pre-tool hook that can deny"; "Hooks fire for tool calls inside subagents" (unverified); "Frontmatter hooks per agent" (YAML unverified) |
| VS Code Copilot Chat (Local), `reviewer` and `coordinator` write limits | Instructions only | "Agent identity in the hook input" (unverified for `preToolUse`) |
| VS Code Agents window | Unverified; instructions only | Not covered by the matrix; the window was seen on 2026-11-08 and not tested |
| Copilot CLI | Unverified; instructions only | "Pre-tool hook that can deny"; "Frontmatter hooks per agent" (CLI only) |
| Agent Skills format | Instructions only | No hook ships with a skill (the installer, not a matrix row) |

## Consequences for later tasks

- T6 (Claude hook): per-agent frontmatter hooks are supported in subagents and under `--agent` (S2). Use `${CLAUDE_PROJECT_DIR}` in the command. The main session without `--agent` gets no per-agent hook; INT-31 adds a settings hook for it (see "Settings-file hooks (INT-31)").
- T7 (Copilot hook): the file schema is read (S3, S6) but Local enforcement and agent identity are unverified. Mark T7 as the plan says if the owner wants strict verification before shipping the file.
- T4 (guard): Claude input gives `tool_name`, `tool_input.command`, `tool_input.file_path` (absolute) and `agent_type`, enough for `classify_bash` and `classify_write`. Copilot field names differ (`toolName`/`toolArgs` or `tool_name`/`tool_input`), which `--client` must normalise; `agent_type` for Copilot is unverified.
- T33 (coordinator): in Claude Code it can start subagents (default depth three) and read subagent transcripts as files; in Copilot the `agent` tool and `agents` key exist and nesting is off by default (S5).
- T39 (enforcement gap table) cites rows of the matrix above.

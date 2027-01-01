# Installing the Manifold base bundle

## Requirements

Python 3.10 or newer (the CI matrix tests 3.10 and 3.12; 3.11 was run by hand). The installer and the guard hook use only the standard library. No network access is needed. The agents' guard hook runs with `python3`, so `python3` must be on the PATH of the client that runs the agents (see "What each client enforces").

## Install

Unzip, then run the installer from inside the unzipped folder, pointing `--target` at your repository. The zip and its folder are named for the bundle's version; `<version>` stands for it below:

```bash
unzip manifold-base-<version>.zip
cd manifold-base-<version>
./install.sh --target /path/to/your/repo
```

That prints a plan and writes nothing. Read it, then add `--apply`:

```bash
./install.sh --target /path/to/your/repo --apply
```

Then review and commit the result in your repository:

```bash
cd /path/to/your/repo
git status
git add .claude docs/templates docs/process AGENTS.md CLAUDE.md .manifold
git commit -m "chore: add Manifold base bundle"
```

(`git commit` needs a git identity (`user.name` and `user.email`) to be configured already; if it is not, git says so.) (Stage only the paths the installer reported. `git add` stops with an error if a path does not exist, so drop any that were not created, and add `.github` if you installed a Copilot format. The guard's refusal log and the contents of the scratch folder are git-ignored by files the installer adds inside `.manifold/`.)

Next, open `AGENTS.md`. Outside the managed block the installer adds two empty sections for you: `Project commands` (an agent proposes your build and test commands and asks you to confirm them) and `Review process` (the repository type, solo or team, and the second approver for a team; agents read it and never fill it in). Then read `docs/process/HOWTO.md`, the guide to the whole cycle.

### Is it really installed? Finder hides dot-folders

The agents go in `.claude/` (and `.github/`), folders whose names start with a dot. **Finder on macOS hides them**, so an installed or unzipped bundle can look as if nothing arrived. Check in a terminal:

```bash
ls -la /path/to/your/repo/.claude/agents
```

or press Cmd+Shift+. in Finder to show hidden files.

## Options

| Option | Effect |
|---|---|
| `--apply` | Write the changes. Without it the installer only shows its plan. |
| `--profile <name>` | Which roles to install: `build` (default; a product repository), `quality` (a separate repository for behavior scenarios) or `single` (everything in one repository; prints a warning that verification is not independent). Profiles accumulate: installing `quality` after `build` makes the repository `single`. |
| `--format <list>` | What to install: `claude`, `copilot`, `skills` (experimental), `both` (claude and copilot), `all`, or a comma list such as `claude,skills`. Default `claude`. |
| `--skills-dir <path>` | Where skills are installed, relative to the repository. Default `.claude/skills`. Remembered for later runs. |
| `--allow-overlap` | Install even if the repository already has agents or skills for the same roles (for example `acme-planner`), or if the install would leave both agents and skills for the same roles. Without it, `--apply` refuses, because two entry points for one role can confuse routing. |
| `--no-instructions` | Do not add the managed block to `AGENTS.md` / `CLAUDE.md`. |
| `--force` | Replace files you modified. The old versions are copied to `.manifold/archive/<timestamp>/` first. It also replaces another hook that runs the guard script in `.claude/settings.json`, after the same copy. |
| `--no-guard-hook` | Do not touch `.claude/settings.json`, and keep any record of an earlier hook. The guard then does not run for a plain main session unless the hook is already there. It is not remembered: pass it on every run. |
| `--status` | Compare installed files with the manifest (ok, MODIFIED, MISSING), and report the guard hook (ok, MODIFIED, MISSING, not installed). |
| `--uninstall` | Remove the files that are unmodified since install, and the managed block. It removes only its own guard hook from `.claude/settings.json`, and deletes that file only if the installer created it and nothing else is in it. If the file cannot be read, or another hook in it names the guard script, `guard.py` is kept (exit 2), because without it that hook blocks every tool call. `AGENTS.md` and `CLAUDE.md` are removed too, but only if the installer created them and nothing of yours is in them; if either holds your content, both are kept. `.manifold/guard-log.jsonl` (evidence) and your `.manifold/guard-allow.json` are kept. Add `--apply` to do it. |

Exit status: `0` success, `1` error, `2` finished but some files were skipped because you had modified them, the guard hook could not be added, or `--uninstall` kept files.

## What the installer will and will not do

- It **creates** files that do not exist.
- It **updates** a file only if it is byte-for-byte what a previous install wrote (you have not touched it).
- It **skips and reports** a file you have edited, or that already existed and was not installed by this bundle. Use `--force` to replace it; your version is archived first.
- It edits `AGENTS.md` (or `CLAUDE.md`, if that is the file you have) **only between its own markers**, `<!-- manifold:begin v=1 -->` and `<!-- manifold:end -->`. Everything outside the markers is yours. If neither file exists it creates `AGENTS.md` and a `CLAUDE.md` that imports it.
- It adds empty **Project commands** and **Review process** sections outside the markers, once.
- With the `claude` format it adds one hook to `.claude/settings.json`, so the guard also runs for the main session. The dry run and `--apply` print the exact JSON. What happens depends on the file:

| `.claude/settings.json` | What the installer does |
|---|---|
| absent | **CREATE** it with only the hook |
| a JSON object without the hook | **UPDATE**: appends one group to `hooks.PreToolUse`, keeps your other values, and rewrites the file with two-space indentation |
| already holds the same hook | **SKIP** |
| holds the command an earlier install recorded | **UPDATE**: replaces that command |
| another command that runs the guard script, or this command with another matcher | **CONFLICT**: nothing is written; with `--force` the file is archived and that hook replaced |
| not readable, not UTF-8, not valid JSON, another shape at `hooks` or `PreToolUse`, or a link out of the repository, or cannot be written | **CONFLICT**: nothing is written; the entry to add by hand is printed, and the main session is not guarded |

A conflict makes `--apply` exit 2; the other files are still installed.

The hook reaches further than the main session. It runs for every subagent in the project too, including agents this bundle did not install, so shell writes are refused for all of them. In the session's scratchpad, and only when the hook input names it (`scratchpad_dir`; documented by the vendor; observed reaching the guard in a Claude Code terminal session, not observed in the desktop app), `cp`, `mv`, `mkdir`, `curl -o` and `wget -O` may put files there; redirects, heredocs and `tee` are refused there too, and the rest of `/tmp` stays banned. `.claude/settings.json` is usually committed, so every machine that shares the file needs `python3` on the PATH and `.manifold/hooks/guard.py` in the project, or those tool calls are blocked. Whether other clients that read `.claude/settings.json` run this hook is unverified: confirm with the capability record's sources (below). The command does nothing where `CLAUDE_PROJECT_DIR` is not set.

Besides the agents and templates, it installs these files in every profile: the guard hook `.manifold/hooks/guard.py`, its two helpers `.manifold/guard_log.py` (finds lines in the refusal log of every checkout) and `.manifold/env_names.py` (prints only the variable names of a `.env` file; agents may run and read both, and only the installer changes them), the scratch folder `.manifold/scratch/` (with its own `.gitignore`), `.manifold/.gitignore` (which keeps the local refusal log `.manifold/guard-log.jsonl` and the archived copies in `.manifold/archive/` out of git; copies already committed stay tracked), the procedures and guide in `docs/process/` (`REVIEW_CYCLE.md`, `BREACH_PROCEDURE.md`, `HOWTO.md`), and, with a Copilot format, `.github/hooks/manifold-guard.json`. The README has the full table.

## What each client enforces

The agents' rules say that files are created with the client's Write or Edit tool (or from a snippet written to `.manifold/scratch/` and run), not from the shell, and that each agent ends its report with a "Rule exceptions" line. The guard hook turns the shell rule, the write limits of the `reviewer` and the `coordinator`, and the protection of the guard, its two helpers (`.manifold/guard_log.py` and `.manifold/env_names.py`, which agents may still run and read) and the agent definitions into refusals at the tool call. Whether a refusal happens depends on the client:

| Client, format and where the agent runs | Enforced by the hook, or instruction only? |
|---|---|
| Claude Code, `claude` format, an agent started as a subagent (Agent tool or an @-mention) | **Enforced by hook.** A `PreToolUse` hook in each agent's definition; the vendor documentation says it runs for a subagent. If `python3` or `.manifold/hooks/guard.py` is missing, the agent's Bash, Edit and Write calls are blocked rather than allowed. Documented, and a live refusal has been recorded for a subagent. |
| Claude Code, an agent run as the main session (`claude --agent <name>`) | **Enforced by hook**, same hook, documented, not run. |
| Claude Code, a plain main session with no agent selected | **Enforced by hook** where `.claude/settings.json` holds the guard hook (documented, not seen; accept the workspace trust dialog if asked), otherwise **instruction only**. |
| Claude Code, agents that come from a plugin | The vendor documentation says plugin subagents ignore their own `hooks`. Where `.claude/settings.json` holds the guard hook it is documented to run inside subagents (not seen), otherwise **instruction only**. |
| Claude Code, the write limits of the `reviewer` and the `coordinator` | **Enforced by hook** wherever the rows above say so for those two agents: the hook input carries the agent's name. |
| GitHub Copilot in VS Code (Local), `copilot` format, any agent | **Instruction only until verified.** The installer adds `.github/hooks/manifold-guard.json` and the file shape is read from the vendor documentation, but whether VS Code Copilot Chat runs it, whether it fires for a subagent, and which exit code it honors are unverified: confirm by trying a refused command and looking for the refusal. |
| GitHub Copilot in VS Code (Local), the write limits of the `reviewer` and the `coordinator` | **Instruction only.** The hook input is not documented to carry the agent's name, so these limits may not apply. The protected files apply to every agent if the hook runs at all. |
| GitHub Copilot, the VS Code Agents window | **Unverified; treat as instruction only.** This window has not been tested. |
| GitHub Copilot CLI | **Unverified; treat as instruction only.** The documentation describes a `preToolUse` hook and agent-scoped hooks for the CLI, not tried here. |
| Agent Skills, `skills` format | **Instruction only.** No hook ships with a skill. |

The source of each row is the capability record `docs/agents/harness-capabilities.md` in the Manifold source (not installed), section "Enforcement by client and agent type".

**Instruction only** means: nothing refuses the breach, but the same rule, the same sanctioned route and the same "Rule exceptions" report line are in the agent's instructions in every format, and the `reviewer` compares that line with the diff afterwards; the `coordinator` compares only on a guard-log refusal or where there is no review (see `docs/process/BREACH_PROCEDURE.md`). The hook also has stated limits, even where it runs: it matches commands and does not read a script that writes when it is run from a file. They are listed at the top of `.manifold/hooks/guard.py`. The few live refusals recorded so far were seen in Claude Code while building Manifold, not in your install; the capability record that holds them is `docs/agents/harness-capabilities.md` in the Manifold source (not installed).

To check that the hook runs, from your repository's root with the Claude format installed, send it a command it must refuse (this adds one line to `.manifold/guard-log.jsonl`):

```bash
echo '{"tool_name":"Bash","tool_input":{"command":"echo x > f"}}' | python3 .manifold/hooks/guard.py --client claude; echo "exit $?"
```

Expected: a line starting `Refused by the Manifold guard (rule shell-write)` and `exit 2`. This checks the script, not that your client calls it.

To check the main session itself, open a new Claude Code session at the repository's root with no agent selected and ask it to run exactly `echo x > .manifold/scratch/probe.txt`. Expected: a Manifold refusal, no file, and a new line in `.manifold/guard-log.jsonl`. A model that declines without calling the tool proves nothing; ask again.

### Granting an exception

Only a person grants one. A blocked agent stops, says what it tried and what it needs, and asks. To allow a command, add an entry to `.manifold/guard-allow.json` by hand (the file is a JSON list; the guard refuses an agent's direct write to it):

```json
[
  {"pattern": "echo done > build/status\\.txt", "reason": "the build script needs this file", "granted_by": "Your Name", "date": "2026-11-07"}
]
```

`pattern` is a regular expression that must match the whole command. To lift a protected path, such as an agent definition, for a task, the entry also needs `"scope": "path"` and an `"expires": "YYYY-MM-DD"` date; the entry then holds through that date and grants nothing after it. Remove an entry when the work is done. Each use is logged as rule `exception-used` in `.manifold/guard-log.jsonl`. Whoever compares the "Rule exceptions" lines lists every entry and every use: the `reviewer`, once per pull request; the `coordinator` only where the guard log shows a refusal, or where there is no review. `docs/process/BREACH_PROCEDURE.md` says how an exception is recorded.

## Without Python

Copy the folders under `payload/` into your repository by hand:

- `payload/claude/.claude/` to `<repo>/.claude/`
- `payload/copilot/.github/` to `<repo>/.github/` (Copilot users)
- `payload/skills/.claude/skills/` to `<repo>/.claude/skills/` (experimental skills)
- `payload/common/docs/` to `<repo>/docs/`
- `payload/common/.manifold/hooks/` to `<repo>/.manifold/hooks/`, and `payload/common/.manifold/scratch/` and `payload/common/.manifold/.gitignore` to the same places under `<repo>/.manifold/`. Without the guard script the Claude agents' Bash, Edit and Write calls are blocked.
- For the main session in Claude Code, add this to `<repo>/.claude/settings.json` (keep what the file already holds, and append the group to `hooks.PreToolUse`). The hook needs `python3` on the PATH. Without `python3`, do not add it: it would block the `Bash`, `Edit` and `Write` calls of every session in the project, the main session included. The main session is then instruction only.

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash|Edit|Write|MultiEdit|NotebookEdit",
        "hooks": [
          {
            "type": "command",
            "command": "test -n \"${CLAUDE_PROJECT_DIR}\" || exit 0; g=\"${CLAUDE_PROJECT_DIR}/.manifold/hooks/guard.py\"; test -f \"$g\" || { echo 'The Manifold guard script .manifold/hooks/guard.py is missing, so this tool call is blocked. Restore it by re-running the installer from the Manifold bundle (install.py --apply; see INSTALL.md), or ask a human to.' >&2; exit 2; }; command -v python3 >/dev/null 2>&1 || { echo 'python3 was not found, so this tool call is blocked. Install Python 3.10 or newer, or put python3 on the PATH this client runs with; ask a human to.' >&2; exit 2; }; trap 'c=$?; if [ $c -ne 0 ] && [ $c -ne 2 ]; then echo \"Manifold guard failed (exit code $c), so this tool call is blocked; tell a human.\" >&2; exit 2; fi' EXIT; python3 \"${CLAUDE_PROJECT_DIR}/.manifold/hooks/guard.py\" --client claude"
          }
        ]
      }
    ]
  }
}
```

You will not get the manifest, conflict detection, the `AGENTS.md` block or the two empty sections.

## Upgrading

Unzip the newer bundle and run the installer again. Files you have not modified are updated; files you have modified are left alone and listed.

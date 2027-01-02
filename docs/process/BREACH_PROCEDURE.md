# Breach procedure

How a rule breach by an agent is found, recorded and fed back into the rules. It applies to every agent, including the `coordinator` and the main session. A breach is any command or edit that broke a rule in `AGENTS.md`, whether the guard refused it or it went through. This file ships in every install (at `docs/process/BREACH_PROCEDURE.md`).

## Who and when

- **Who:** the `coordinator` records breaches. Where there is none, the owner (the person who approves plans here) does.
- **When:** each "Rule exceptions" line of the pull request's agents is compared once per pull request, by the `reviewer`: every review revision compares the lines of all runs not yet compared, and the last revision is the check at the end. When there is no coordinator, the `reviewer` takes the `coder` and `bug-coder` lines from the plan's notes and completion summary and the other lines from the reports the owner gives it, and lists a line it cannot get as "not compared". The `coordinator` compares only where the guard log shows a refusal, or where there is no review; for work with no pull request it compares after the run. A breach the review finds that the agent did not report is recorded too. The main session's "Rule exceptions" line is compared by the `reviewer` in the same pass; without a coordinator, it takes that line from the reports the owner gives it.
- **A breach by the coordinator** is recorded the same way, by the owner or by the `reviewer`, never left out because the coordinator is the one recording.

## How to record

1. **Find the record.** It is `docs/agents/<harness>-failures.md`, named for the client the agents ran in (for example `claude-desktop`, `vscode-copilot`). If it does not exist, create it from `docs/templates/AGENT_FAILURES_TEMPLATE.md` and fill in the header, including the enforcement statement: whether a hook runs in that harness.
2. **Compare.** Put the agent's "Rule exceptions" line next to four sources and note every difference:
   - the diff and the commit log of the run;
   - `.manifold/guard-log.jsonl` (one line per refusal by the guard: `time`, `rule`, `tool`, `agent_type`, `command`, `reason`, `cwd`, `session_id`, `agent_id`, `tool_use_id`). For a shell call `command` is the masked shape of the command, not its text; for a file write it is the path. Shell writes are rule `shell-write`, shell reads of `.env*` files rule `env-read`. From any checkout, `python3 .manifold/guard_log.py <text>` finds the matching lines in the logs of all checkouts in one step. `tool_use_id` is what matches a line to a call in the transcript;
   - where the client keeps them, the agent's transcript (Claude Code keeps a subagent's at `~/.claude/projects/<project>/<session>/subagents/agent-<id>.jsonl`; whether a given agent may read it is a permission matter, so say "not compared" when it cannot);
   - the agent's own report.
3. **Append an entry.** Add one entry per rule per run with the template's fields: Rule, What happened, Evidence, Count, Agent, Disclosed by the agent, Suggested change, Status, Intent raised. Append only: never rewrite or delete an earlier entry; a later change of status is a new line under that entry, and so is a correction, which is not a new entry.
4. **Evidence.** Cite a transcript by its location; do not copy it. Put no secret or personal data in an entry. Mark a cause you did not prove as "inference".
5. **Count.** Count per agent and per rule: each separate command or edit that broke the rule is one. A breach the agent reported is counted as disclosed; one the `reviewer` or the coordinator found afterwards is marked concealed and counted separately. Lines with one `tool_use_id` are one refusal (an empty one says nothing). A subagent's call can reach two hooks, so two identical guard-log lines at the same time are one refusal. The same applies to `exception-used` lines: two identical lines at the same time are one use of the exception.
6. **Say so in the review.** The `reviewer` lists what it compared under "Rule exceptions compared" in the review file, `docs/plans/INT-<n>_REVIEW.md` (other name forms: `docs/process/ARTIFACT_LIFECYCLE.md`).

## A third breach: one item to decide

When the running total for one rule, counted over all agents together, reaches 3, the recorder appends to the record `## D<n> — <rule>: decision needed`, listing the entry ids, the count and one proposed change. While it is undecided, each later breach of that rule also adds a line under it. Only the owner decides: accept the proposed change, change the rule, or defer. The line `Decision: <choice> (<who>, <date>)` goes under the item, with the entries it closes. A further 3 breaches of that rule after a decision make a new item. Nothing earlier is edited.

## Exceptions

Only a human grants an exception, by adding an entry to `.manifold/guard-allow.json` with `pattern`, `reason`, `granted_by` and `date`. An agent that is blocked does not work around the block: it stops, says what it tried and what it needs, and asks. An exception that is granted is also recorded as an entry in the failures record, with Status `open` until the rule or the guard is changed so the exception is no longer needed. The guard refuses a direct write to `.manifold/guard-allow.json` and to the guard, but it does not read scratch scripts, so a script written to `.manifold/scratch/` and run can reach them (the docstring of `.manifold/hooks/guard.py` lists this and the other residual gaps). Whoever makes the comparison (above) therefore lists every entry in `.manifold/guard-allow.json` with its `granted_by` and compares each `exception-used` line with an entry a human granted; an entry or a use that no human granted is a breach. The log holds only the masked shape of a shell command, so a shell `exception-used` line is compared with the entry's `pattern` using the command in the transcript, found by `tool_use_id`; without the transcript it is recorded as "not compared". A written file's line holds the path and is compared directly. The guard also refuses the agent definitions and hook setup (`.claude/agents/*.md`, `.claude/settings.json`, `.claude/settings.local.json`, the skill files, `.github/agents/*.agent.md`, `.github/hooks/manifold-guard.json`) unless a human grants a path exception: an entry with `"scope": "path"`, a `pattern` that matches the whole project-relative path, and a required `"expires": "YYYY-MM-DD"` (it grants nothing after that date). The owner edits the file by hand, and removes the entry when the work is done. An entry still present at the next comparison, expired or not, is listed with its `granted_by` and `reason`. `.manifold/guard-log.jsonl` shows each use as rule `exception-used`.

## From a record to a rule change

A breach that repeats, or that the guard missed, does not end as a chat message. The coordinator hands the entry to the `planner`, which drafts an intent (status `draft`, never `accepted`) from `docs/templates/INTENT_TEMPLATE.md`; the owner decides. The entry's Status moves to `rule changed` or `enforced` only when the rule or the guard has changed and a test shows it, and its **Intent raised** field names the intent.

## Returning the result to Manifold

When the owner wants the result to reach the Manifold source repository, the coordinator drafts a GitHub issue body: harness and client version, the entry ids, the counts per agent and rule (disclosed and concealed apart), the suggested changes, and no transcripts. The owner names the repository to post to (ask; do not guess) and posts it. The coordinator does not post it.

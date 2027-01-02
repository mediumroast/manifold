---
id: rule-exceptions-line
title: Rule exceptions
severity: high
applies_to: all
status: active
source: incident
---
## Rule
Every report from an agent that changed files or ran commands has a "Rule exceptions" line: `none`, or each exception with the command, the file and the reason. Never fold an exception into notes or interpretations, and never leave the line out because it would be empty. The main session's report carries the same line when it changed files or ran commands.
## Why
A breach that is reported as a side note, or not reported, cannot be counted, and a rule that is never reported as broken looks like a rule that holds. Reviewers and the coordinator compare the line with the diff, the commit log and the guard log.

## Instead
If you are unsure whether something was an exception, list it. A command that the guard, the client or a person refused is listed on that line, marked "refused"; a held call that you reissued is listed, marked "held, reissued". The `reviewer` compares each line with the diff, the commit log and `.manifold/guard-log.jsonl` once per pull request, every review revision taking the lines not yet compared; the `coordinator` compares only where the guard log shows a refusal, or where there is no review. The main session's line is compared by the `reviewer` in the same pass.

## Enforce
- review: compare the "Rule exceptions" line with the diff, the commit log and .manifold/guard-log.jsonl

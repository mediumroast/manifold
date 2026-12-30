---
description: List what is still open in a plan, or the state of every intent and plan (read-only). Usage /phase-status <phase number | INT-<n> | PLAN_<slug> | --list> [--pr-body <file>]
argument-hint: <phase number | INT-<n> | PLAN_<slug> | --list> [--pr-body <file>]
allowed-tools: Bash(python3 *)
---
Status, read by a read-only script. Given a phase number, `INT-<n>` (with `_<suffix>` for a second plan) or `PLAN_<slug>`, it reads that plan, its test plan and review files, and the pull request description when `--pr-body <file>` is given; it then does not read intent files (an unreplaced `accepted_by` slug in an intent is found only by reading the intent). `--list` reads intents and plans on the current branch only, and takes no `--pr-body`:

!`python3 .manifold/phase_status.py $ARGUMENTS`

Show the output above to the user exactly as printed. Do not edit, reorder or summarise it, and do not change any file. If it printed an error, show the error and stop.

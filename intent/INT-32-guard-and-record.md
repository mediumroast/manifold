---
id: INT-32
title: A guard, secret rules and breach record that hold up in daily use
author: Michael Hay
created: 2026-12-29
status: draft
affects: [bundles/base, docs/process, docs/templates, .manifold/hooks/guard.py]
drafted_with: [claude-sonnet-5-6]
accepted_by: "<Insert Name of acceptor on Date of acceptance, ex. M. Kusanagi on Jan-01-2027>"
# Instructions: read the intent, set status to accepted, then replace the whole quoted slug above (the quotes stay, the brackets go) with your name and the date. An agent leaves it as it is.
---

# Intent: A guard, secret rules and breach record that hold up in daily use

## Problem

The guard's refusals held, but around them:

- Rules contradict the client or are unclear: the session's scratchpad sits under `/private/tmp`, which is banned; nobody can say whether `2>&1`, writing to `/dev/null` or a project formatter is allowed.
- The log is truncated, mostly shows a directory change, sits in the main checkout when agents work in worktrees, and uses a rule name that hides what happened. Records could not be compared with it.
- Some forbidden writes pass (formatters, scratch scripts that write) and some reads are refused.
- Twice, and independently, passwords reached output because an agent filtered out what looked secret.
- Refused attempts were left off the "Rule exceptions" line.
- The breach record piles up corrections and near-identical entries, every status stays `open`, and a repeated breach led to no change.

## Proposed outcome

Each rule is unambiguous and can be followed in the client it runs in. A refusal can be matched to a run from any checkout. Secrets are read by naming what may be shown, never by removing what looks secret. The record shows the owner what needs a decision, and a repeat reaches them without being asked for.

## Affected users and systems

All agents and the main session; the owner; the guard; `BREACH_PROCEDURE.md`; the breach template.

## Constraints

- The guard stays fail-closed, standard library only, and records no secret in its log.
- Transcripts are not committed or sent anywhere.
- The record stays append-only.

## Scenario seeds

### S1 — Match a refusal to a run
**Who:** The `coordinator` or owner.
**Wants:** To find the log line for an agent's report.
**So that:** Disclosure can be checked.
**We will know when:** From a worktree, one documented step finds the line, with agent, directory and enough of the command.
**Must never:** Write a secret into the log.

### S2 — Secrets stay out of output
**Who:** The owner.
**Wants:** Checks on logs and environment files to show only expected lines or names.
**So that:** A missed pattern cannot leak a password.
**We will know when:** Agents use an allow-list or a names-only helper for those files.
**Must never:** Print a secret value to prove that it exists.

### S3 — The record asks for a decision
**Who:** The owner.
**Wants:** Repeats grouped, with a count and a proposed change.
**So that:** Each pattern gets one decision.
**We will know when:** A third breach of one rule appears as one item to accept, change a rule for, or defer.
**Must never:** Rewrite an earlier entry or close one without a human.

### S4 — A permitted command is not refused
**Who:** The `coder`.
**Wants:** A short list of what is allowed for scratch files, comparisons and formatting.
**So that:** It stops probing the guard.
**We will know when:** Each case above has one stated answer that the guard matches.
**Must never:** Get a refused result another way.

## Out of scope

- The main session's role (INT-31). How often exceptions are compared (INT-29).

## Open questions

- **May the project formatter rewrite files the agent changed?** Recommendation: yes, only on files the task touched. Who: the owner. Answer:
- **Allow `/dev/null` and `2>&1`?** Recommendation: yes, they write no file. Who: the owner. Answer:
- **Except the client's named scratchpad from the `/tmp` ban?** Recommendation: yes. Who: the owner. Answer:
- **Should the guard refuse shell reads of `.env*`?** Recommendation: yes, with a names-only helper. Who: the owner. Answer:

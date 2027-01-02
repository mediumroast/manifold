---
id: INT-32
title: A guard, secret rules and breach record that hold up in daily use
author: Michael Hay
created: 2026-12-29
status: implemented
delivered_by: "#50"
affects: [bundles/base, docs/process, docs/templates, .manifold/hooks/guard.py]
drafted_with: [claude-sonnet-5-6]
accepted_by: Michael Hay on Dec 31, 2026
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

- **May the project formatter rewrite files the agent changed?** Recommendation: yes, only on files the task touched. Who: the owner. Answer: Yes, touched files only (Dec 31, 2026, in chat). As recommended in chat: the files are named one by one, and the rule text says so.
- **Allow `/dev/null` and `2>&1`?** Recommendation: yes, they write no file. Who: the owner. Answer: Yes, allow both (Dec 31, 2026, in chat).
- **Except the client's named scratchpad from the `/tmp` ban?** Recommendation: yes. Who: the owner. Answer: Yes, exempt it (Dec 31, 2026, in chat). As recommended in chat: copying, moving, creating folders and tool output are allowed inside the scratchpad; writing file contents with redirects, heredocs or `tee` stays refused there; the rest of `/tmp` stays banned.
- **Should the guard refuse shell reads of `.env*`?** Recommendation: yes, with a names-only helper. Who: the owner. Answer: Yes, refuse them (Dec 31, 2026, in chat).
- **Do the two guard leftovers belong in this intent?** Recommendation: yes. They are the guard reporting a missing `python3` as "the guard script is missing" (from INT-31) and the guard comment that names the old exceptions checker (deferred from INT-29). The installer leftovers from INT-31 stay out, as follow-ups. Who: the owner. Answer: Add the guard two (Dec 31, 2026, in chat).
- **Does an auto-mode hold that asks for a reissue count as a refusal?** Recommendation: no, when the client itself says to reissue the call. The agent reissues it unchanged, once, never reworded or by another route, and says so in its report. Anything the client or a person denies stays final. Who: the owner. Answer: Not a refusal (Dec 31, 2026, in chat).

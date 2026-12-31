---
id: INT-31
title: Give the main session a role and a guard
author: Michael Hay
created: 2026-12-29
status: implemented
delivered_by: "#48"
affects: [bundles/base, docs/process, .manifold/hooks/guard.py]
drafted_with: [claude-sonnet-5-6]
accepted_by: Michael Hay on Dec 30, 2026
# Instructions: read the intent, set status to accepted, then replace the whole quoted slug above (the quotes stay, the brackets go) with your name and the date. An agent leaves it as it is.
---

# Intent: Give the main session a role and a guard

## Problem

The person talks to the main session, not to an agent. That session has no defined role, and the guard is declared only in the agent definitions, so it does not run there. In all three repositories the most serious departures were the main session's: it ran plan tasks and review cycles itself, edited code and plans, committed and pushed without asking each time, wrote an approval line, and reported no rule exceptions. It also wrote briefs that gave other agents work or permissions they should not have.

## Proposed outcome

The main session knows what it may do itself and what it hands to an agent. The protections that apply to agents apply to it where the tool allows, and where they cannot, the person is told so.

## Affected users and systems

Everyone who works through a main session; the `coordinator`; the installed `AGENTS.md` / `CLAUDE.md` block; the guard and its client wiring; the installer.

## Constraints

- Small work must stay quick, or people turn the guard off.
- The installer does not overwrite a user's client settings without showing the change and asking.
- Where a client has no hook, say "instruction only" and do not imply enforcement.
- No agent or session fills a human approval field.

## Scenario seeds

### S1 — Plan work goes to the agent

**Who:** The owner.
**Wants:** "Carry out this plan" to start the right agent.
**So that:** The writer, reviewer and coordinator stay separate.
**We will know when:** The session starts the agent or says why it will not, and does not edit the files itself.
**Must never:** Act as the coordinator or coder by imitation when asked for the role.

### S2 — The same guard applies

**Who:** The owner.
**Wants:** A shell write or a protected file edit from the main session to be refused and logged.
**So that:** The strongest protection is not on the least active actor.
**We will know when:** A refused command from the main session appears in the guard log in a client that supports it.
**Must never:** Claim protection in a client where it was not tested.

### S3 — A bad brief is stopped

**Who:** The `coordinator` or `reviewer`.
**Wants:** To refuse a brief that asks for another role's work or grants a forbidden permission.
**So that:** Rules are not loosened by relay.
**We will know when:** The agent stops and tells the person what the brief asked.
**Must never:** Accept a permission with no human source.

## Out of scope

- Guard rule details and the breach record (INT-32).

## Open questions

- **What may the main session do itself?** Recommendation: read-only work and documents it is asked for; code, plans, reviews and commits of agent work go to agents, except a trivial edit the person names. Who: the owner. Answer: Use the recommendation given in chat (Dec 30, 2026), which changes the one above on commits. The main session does read-only work and documents it is asked for. Code, plans, reviews and the review cycle go to agents. It may make a trivial edit the person names, and the normal review still applies. It commits and pushes only when asked, each request covering that one time, agent work included.
- **Is the project-level guard on by default?** Recommendation: offered at install, on by default, with the settings change shown first. Who: the owner. Answer: Yes, on by default (Dec 30, 2026, in chat). As recommended in chat: the installer adds only the guard's hook entry to `.claude/settings.json`, the preview run shows the change, `--apply` writes it, and a flag skips it.
- **Does the main session report a "Rule exceptions" line, and is it checked?** Recommendation: yes, whenever it changed files or ran commands, compared by the `reviewer` in the same once-per-pull-request pass as the agents' lines; work with no pull request gets no new check. Who: the owner. Answer: Yes, report it (Dec 30, 2026, in chat).

---
id: INT-35
title: Teams, handoffs between agents and links to issues
author: Michael Hay
created: 2026-12-29
status: draft
affects: [bundles/base, server]
drafted_with: [claude-sonnet-5-6]
accepted_by: "<Insert Name of acceptor on Date of acceptance, ex. M. Kusanagi on Jan-01-2027>"
# Instructions: read the intent, set status to accepted, then replace the whole quoted slug above (the quotes stay, the brackets go) with your name and the date. An agent leaves it as it is.
---

# Intent: Teams, handoffs between agents and links to issues

> **Not net new work** (the owner, Dec 29, 2026). This is already part of the plans for Manifold's MCP tools and UI/UX. This intent only records field feedback that reinforces them; it adds no separate build and no new phase.

| Feedback | Where it is already planned or built |
|---|---|
| Handoffs that keep their fields | The server's handoff tools (`server/wiki_backend/handoff.py`); "Frozen formats" in `ROADMAP.md` |
| Handoff to a GitHub issue, tracked deferred work | INT-15; "Collaboration" in `ROADMAP.md` |
| Review state and exceptions a person can see | INT-16, INT-24, INT-9 |

## Problem

Work passed between agents as prose loses detail: rule exceptions did not reach the coordinator, a brief granted a permission nobody had given, and a second instance on another machine ran with rules but possibly no guard. A team repository has no way to say that its second approver is not available yet. Deferred findings and task state live in files spread over branches, with nothing that tracks them.

## Proposed outcome

A handoff between agents or machines has named fields that survive the relay. A temporary exception to team review is declared, dated and visible. Deferred work can be tracked where the team already looks.

## Affected users and systems

Teams; the `coordinator`; remote or second instances; the manifold server's handoffs; GitHub issues.

## Constraints

- A permission in a handoff names the human who gave it.
- The bundle still works without the server.
- Creating or closing an issue needs the owner's go-ahead.
- An exception to team review never reads as "met".

## Scenario seeds

### S1 — Nothing is lost in the relay
**Who:** The `coordinator`.
**Wants:** Each result with inputs, allowed writes, exceptions and open decisions.
**So that:** It can compare them.
**We will know when:** A missing exceptions field makes the handoff visibly incomplete.
**Must never:** Carry a secret or a whole transcript.

### S2 — Honest about a missing approver
**Who:** A team owner.
**Wants:** To record a one-off exception.
**So that:** The record is true.
**We will know when:** The ready check shows "exception" with its date and scope.
**Must never:** Extend an exception silently.

### S3 — Deferred work is findable
**Who:** A contributor.
**Wants:** Each deferred finding to have somewhere it is tracked.
**So that:** It is not forgotten.
**We will know when:** The plan and the tracked item link to each other.
**Must never:** Open an issue without a go-ahead.

## Out of scope

- A new server protocol before the need is shown with file handoffs. Turning handoffs into issues across repositories (INT-15).

## Open questions

- **Is the handoff first a file format or an MCP server?** Recommendation: the fields first as a file, then served by the existing manifold server. Who: the owner. Answer:
- **When plan and issue disagree, which wins?** Recommendation: the plan. Who: the owner. Answer:

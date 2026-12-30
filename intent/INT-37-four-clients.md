---
id: INT-37
title: One agent set for Claude Code, GitHub Copilot, Cursor and Grok Build
author: Michael Hay
created: 2026-12-29
status: draft
affects: [bundles/base]
drafted_with: [claude-sonnet-5-6]
accepted_by: "<Insert Name of acceptor on Date of acceptance, ex. M. Kusanagi on Jan-01-2027>"
# Instructions: read the intent, set status to accepted, then replace the whole quoted slug above (the quotes stay, the brackets go) with your name and the date. An agent leaves it as it is.
---

# Intent: One agent set for Claude Code, GitHub Copilot, Cursor and Grok Build

## Problem

The bundle renders for Claude Code and GitHub Copilot, plus an experimental skills format. A team that uses Cursor or Grok Build cannot work with the same roles and rules, and what is actually enforced differs by client.

## Proposed outcome

One source renders the agents for all four, each installable alone or together, with a plain statement per client of what is enforced and what is instruction only.

**GitHub Copilot is beta (the owner, Dec 29, 2026).** The owner no longer has a Copilot subscription, so it cannot be tested. It stays in the bundle, marked beta, and its install is optional.

## Affected users and systems

Mixed-tool teams; the build and installer; the guard wiring; `INSTALL.md`.

## Constraints

- One source, deterministic build, no per-client forks of the text.
- Nothing about a client's format or hooks is stated until verified against its documentation or a live run.
- A repository using several clients gets one set of rules, without conflicting files.
- GitHub Copilot is opt-in at install, never a default, and is labelled beta wherever it is offered or documented, until someone can test it again.

## Scenario seeds

### S1 — Same roles in each client
**Who:** A developer in any of the four.
**Wants:** The same agents by the same names.
**So that:** The process does not depend on the tool.
**We will know when:** A planned task runs through planner, coder and reviewer in each client.
**Must never:** Let one client's install overwrite another's files.

### S2 — Know what is enforced
**Who:** The owner.
**Wants:** A tested statement per client.
**So that:** They do not rely on protection that is not there.
**We will know when:** Each row says tested, with the date and version, or instruction only.
**Must never:** Mark a client enforced without a recorded refusal.

## Out of scope

- Other clients.

## Open questions

- **Are Cursor and Grok Build one format or two?** Unverified: the owner wrote "cursor/grok build". To be checked against both vendors' documentation before planning. Who: the planner. Answer:
- **Does this hold 0.4.0?** Recommendation: no, ship it when its client checks are done. Who: the owner. Answer:

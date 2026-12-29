---
id: INT-38
title: Give each agent strong, just-enough context
author: Michael Hay
created: 2026-12-29
status: draft
affects: [bundles/base, docs/process, docs/templates]
drafted_with: [claude-sonnet-5-6]
accepted_by: "<Insert Name of acceptor on Date of acceptance, ex. M. Kusanagi on Jan-01-2027>"
# Instructions: read the intent, set status to accepted, then replace the whole quoted slug above (the quotes stay, the brackets go) with your name and the date. An agent leaves it as it is.
---

# Intent: Give each agent strong, just-enough context

## Problem

Agents start with a lot of text, and much of it twice. Measured in this repository on Dec 29, 2026:

- The seven agent definitions are 18,000 to 26,000 characters each. `AGENTS.md` is 16,600.
- Rules whose titles also appear in `AGENTS.md` make up 26% (`coordinator`) to 68% (`coder`) of a definition. Titles were matched, not every word.
- The Phase 4 plan is 295,000 characters and its review 206,000. An agent told to read them in full pays for finished work.

Long instructions cost tokens and are followed less reliably. Claude Code's guidance for an instruction file is under 200 lines, and says imports do not reduce the cost.

## Proposed outcome

Each agent's definition holds what it needs on every run, or what is harmful to break. Occasional detail is read when needed. Mechanical steps are scripts with short output. Growth is caught by the build. No protection is lost.

## Affected users and systems

All agents and the main session; the managed `AGENTS.md` block; the build; every client the bundle renders for.

## Constraints

- Measure before cutting: the same tasks with the current and the trimmed definitions, comparing tokens, documents read and rules broken.
- A rule is removed from one place only after a live check shows that the client loads it from the other. Until then it stays.
- One source and a deterministic build; standard library only for scripts.
- Where a client does not load a shared file, its rendering still carries the rule.

## Scenario seeds

### S1 — Smaller, same behaviour
**Who:** The owner.
**Wants:** Trimmed agents that break no more rules than before.
**So that:** Runs are cheaper without being riskier.
**We will know when:** The same tasks show fewer input tokens and no new breaches.
**Must never:** Report a saving without the matching rule comparison.

### S2 — Growth is noticed
**Who:** A maintainer adding a rule.
**Wants:** The build to say when a definition passes its size budget.
**So that:** Bloat does not creep back.
**We will know when:** `build.py --check` names the file and the excess.
**Must never:** Cut text silently to fit.

### S3 — Finished work is not re-read
**Who:** An agent starting a task.
**Wants:** To load only live intents, plans and reviews.
**So that:** Its context holds the current work.
**We will know when:** Finished work is listed by state (INT-30) and not read unless asked.
**Must never:** Hide an open finding.

### S4 — Mechanical checks are scripts
**Who:** The `coordinator`.
**Wants:** The ready check, CI status and guard log as short script output.
**So that:** It does not reread procedures to compute facts.
**We will know when:** Each is one command with a few lines of output.
**Must never:** Let a script approve, tick or write a human field.

## Out of scope

- What the rules say. Guard and record behaviour (INT-32).

## Open questions

- **Its own intent, or part of INT-32?** Recommendation: its own; it covers all agent text, and INT-31, INT-34 and INT-36 each add to it. Who: the owner. Answer: Its own intent (the owner's answer in chat, Dec 29, 2026).
- **When is it built?** Recommendation: measure and set the budget right after INT-30, before the intents that add text; trim after. Who: the owner. Answer:
- **How is the budget set?** Recommendation: from the measurement, not a number chosen now. Who: the owner. Answer:
- **Which scripts come first?** Recommendation: `ready_check`, then `ci_status` and `guard_log`. Who: the owner. Answer:
- **Include the `new_intent`, `new_plan` and `check_plan` helpers?** Recommendation: yes, after the checks; checkpoints and tasks belong to plans only. Who: the owner. Answer:

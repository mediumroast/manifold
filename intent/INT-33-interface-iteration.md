---
id: INT-33
title: A light loop for rapid interface iteration
author: Michael Hay
created: 2026-12-29
status: draft
affects: [bundles/base]
drafted_with: [claude-sonnet-5-6]
accepted_by: "<Insert Name of acceptor on Date of acceptance, ex. M. Kusanagi on Jan-01-2027>"
# Instructions: read the intent, set status to accepted, then replace the whole quoted slug above (the quotes stay, the brackets go) with your name and the date. An agent leaves it as it is.
---

# Intent: A light loop for rapid interface iteration

## Problem

Interface polish is found by looking: change, look, react, change. The planner and coder assume the design is known first, and a full cycle for each visual change costs too much, so people let the main session edit directly, with no record and no review.

## Proposed outcome

Within an accepted intent and plan, a person iterates on the look with an agent, sees each change, and keeps a short log. One review covers the whole set at the end.

## Affected users and systems

People building interfaces; a new or extended agent; the plan and review templates.

## Constraints

- Limited to presentation files and their tests. A change to data, sign-in, routes or behavior stops the loop and returns to planning.
- The review is still independent, and a human still accepts.
- Works without a browser tool, by asking the person to look.

## Scenario seeds

### S1 — Change and look
**Who:** The owner.
**Wants:** To ask for a visual change and see it in minutes.
**So that:** The design converges by reaction.
**We will know when:** Each request gets a change, a view or clear steps to see it, and one log line in the owner's words.
**Must never:** Call a visual fix done without someone having seen it.

### S2 — Know when it stops being polish
**Who:** The owner.
**Wants:** To be told when a request changes behavior.
**So that:** It gets a plan.
**We will know when:** The agent declines that change in the loop and says why.
**Must never:** Change behavior under a visual request.

## Out of scope

- A design system (INT-8).

## Open questions

- **A new agent or a mode of `coder`?** Recommendation: a new agent, because its allowed files and stop rule differ. Who: the owner. Answer:

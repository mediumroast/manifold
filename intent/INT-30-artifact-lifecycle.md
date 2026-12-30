---
id: INT-30
title: Know when an intent or plan is finished, abandoned or replaced
author: Michael Hay
created: 2026-12-29
status: implemented
delivered_by: "#45"
affects: [bundles/base, docs/templates, docs/process]
drafted_with: [claude-sonnet-5-6]
accepted_by: Michael Hay on Dec 29. 2026
# Instructions: read the intent, set status to accepted, then replace the whole quoted slug above (the quotes stay, the brackets go) with your name and the date. An agent leaves it as it is.
---

# Intent: Know when an intent or plan is finished, abandoned or replaced

## Problem

There is no standard way to say that an intent and its plan have been implemented, abandoned or replaced. An intent's template offers `draft`, `accepted` and `closed`, with no difference between done and dropped. A plan has no status at all. A reader, human or agent, has to read the checkboxes, pull requests and chat to find out what is live, and may act on a dead plan. Separately, plan and review files are numbered in sequence, so two people working in parallel create files with the same name, which conflict on merge.

## Proposed outcome

Every intent and plan says in one place, at the top, what state it is in and why. A person can list what is live without opening each file. Ending work, well or badly, is a short defined step. Two branches never produce the same artifact name.

## Affected users and systems

Owners and contributors; the `planner`, `coder`, `reviewer` and `coordinator`; the intent, plan, test plan and review templates; `/phase-status`; every repository that installs the bundle, including ones that already have numbered files.

## Constraints

- A human decides that work is abandoned or replaced. An agent may propose it.
- History is kept: nothing is deleted, and earlier text is not rewritten.
- Existing links and `INT-<n>` references keep working, and existing files stay valid without renaming.
- Works with the files alone, with no server.

## Scenario seeds

### S1 — Done is visible

**Who:** A contributor new to the repository.
**Wants:** To see which intents and plans are implemented.
**So that:** They do not redo or re-read finished work.
**We will know when:** One command or one page lists each intent and plan with its state, and a finished one names the pull request or release that delivered it.
**Must never:** Show work as done while its acceptance lines are unmet and undeclared.

### S2 — Stopping is allowed and recorded

**Who:** The owner.
**Wants:** To abandon a plan, or part of it, with a reason.
**So that:** Nobody picks it up by mistake.
**We will know when:** The plan shows it was abandoned, by whom, when and why, what was already built, and what outside the repository still needs cleaning up.
**Must never:** Let an agent start a task of an abandoned plan.

### S3 — Replaced work points forward

**Who:** A reader of an old intent.
**Wants:** To be sent to what replaced it.
**So that:** They follow the current decision.
**We will know when:** The old one names its replacement and the replacement names it.
**Must never:** Leave two live documents that contradict each other.

### S4 — Parallel work does not collide

**Who:** Two contributors on separate branches.
**Wants:** To create plans and reviews at the same time.
**So that:** Merging does not conflict.
**We will know when:** Both merge with no add/add conflict and no duplicate identifier.
**Must never:** Require renaming another person's file.

## Out of scope

- Publishing state to the server or a web interface.
- Rewriting the history of earlier phases.

## Open questions

- **Status in the file, or move the file to an archive folder?** Recommendation: status in the file plus a generated index; moving breaks links. Who: the owner. Answer: Mark it in the file (the owner's answer in chat, Dec 29, 2026).
- **Which states?** Recommendation: draft, accepted, implemented, abandoned, superseded; `closed` stays readable in old files. Who: the owner. Answer: Add "in progress": draft, accepted, in progress, implemented, abandoned, superseded (the owner's answer in chat, Dec 29, 2026).
- **Who marks "in progress" and "implemented"?** Recommendation: agents mark them and the owner's merge confirms. Who: the owner. Answer: Agents mark, the owner merges: the `coder` sets "in progress" when it starts the first task; the `coordinator` sets "implemented" in the final pull request, and it counts only when the owner merges it. Abandoned and superseded stay the owner's decision (the owner's answer in chat, Dec 29, 2026).
- **How are new plans named?** Recommendation: by intent, for example `INT-30_PLAN.md`, with a short suffix for a second plan. Who: the owner. Answer: By intent; reviews and test plans follow the same pattern; existing files keep their names (the owner's answer in chat, Dec 29, 2026).
- **Does a partly abandoned plan stay one file?** Recommendation: yes, each dropped task marked with the reason. Who: the owner. Answer: Keep one file (the owner's answer in chat, Dec 29, 2026).
- **How do two people avoid taking the same intent number?** Raised because plans are now named by intent. Recommendation: the `planner` checks every local and remote branch for the highest number, and a new intent is pushed early to claim it. Who: the owner. Answer: Check branches, claim early (the owner's answer in chat, Dec 29, 2026).

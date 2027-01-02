---
id: INT-34
title: Ask the owner in chat, one clear question at a time
author: Michael Hay
created: 2026-12-29
status: implemented
delivered_by: "#51"
affects: [bundles/base]
drafted_with: [claude-sonnet-5-6]
accepted_by: Michael Hay on Jan 1, 2027
# Instructions: read the intent, set status to accepted, then replace the whole quoted slug above (the quotes stay, the brackets go) with your name and the date. An agent leaves it as it is.
---

# Intent: Ask the owner in chat, one clear question at a time

## Problem

Answering questions inside markdown files is slow, and the owner repeatedly asked for chat instead, while the `coordinator` is told to present them as one batch. Asks pointed at things the owner had not seen or used bare numbers. The owner could not find the line to sign, and once signed a version that had already been superseded. Asking before every push was not kept to.

## Proposed outcome

Open questions are asked in chat, one at a time, each understandable alone with a recommendation, with "accept all" for the rest. The agent records the answers in the document and shows the result before any signature. A signature points at exactly the text the person read.

## Affected users and systems

The owner; `planner`, `coordinator` and any agent that asks; the intent and plan templates.

## Constraints

- The document stays the record; chat is only where the answer is given.
- An agent records an answer in the person's words and never writes an approval.
- Works in clients with and without question buttons.
- A standing permission is narrow (one named pull request) and can be withdrawn.

## Scenario seeds

### S1 — Answer without opening the file
**Who:** The owner.
**Wants:** To settle a plan's open questions in chat.
**So that:** It takes minutes.
**We will know when:** Each answer appears beside its question and the owner saw the change.
**Must never:** Record an answer the owner did not give.

### S2 — Sign the right text
**Who:** The owner.
**Wants:** The file, the exact line and the version to sign.
**So that:** The approval matches what was read.
**We will know when:** A change after that version makes the agent say the approval is stale.
**Must never:** Hand over a line to sign while a revision is still being written.

## Out of scope

- Approving in a web page (INT-24). The pull request description (INT-29).

## Open questions

- **Does one-at-a-time replace the coordinator's single batch?** Recommendation: yes, with "accept all" always offered. Who: the owner. Answer: accept all (Jan 1, 2027, in chat). As recommended in chat: yes, for questions asked in chat; the pull request's decision table stays as it is.
- **May the owner grant a standing push permission for one pull request?** Recommendation: yes, recorded in the pull request. Who: the owner. Answer: accept all (Jan 1, 2027, in chat). As recommended in chat: one named pull request, recorded in it, can be withdrawn at any time, and never covers ticking, signing or merging.
- **Does the standing permission cover commits as well as pushes?** Recommendation: yes, both, on that pull request's branch only. Who: the owner. Answer: Yes, both (Jan 1, 2027, in chat).
- **Do status and "delivered by" changes leave a signature valid?** Recommendation: yes; status, "delivered by" and the signature lines do not count, and any change to the wording does. Who: the owner. Answer: Yes, keep it valid (Jan 1, 2027, in chat).

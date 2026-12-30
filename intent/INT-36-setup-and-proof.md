---
id: INT-36
title: Set up with the project's facts, and prove plans on the real thing
author: Michael Hay
created: 2026-12-29
status: draft
affects: [bundles/base]
drafted_with: [claude-sonnet-5-6]
accepted_by: "<Insert Name of acceptor on Date of acceptance, ex. M. Kusanagi on Jan-01-2027>"
# Instructions: read the intent, set status to accepted, then replace the whole quoted slug above (the quotes stay, the brackets go) with your name and the date. An agent leaves it as it is.
---

# Intent: Set up with the project's facts, and prove plans on the real thing

## Problem

After install, the repository type, approver and project commands are blank. Plans carried commands that did not work as written. Hundreds of tests passed against stand-ins before anything ran for real, and each report said so without making it happen. Some checks take up to a day with no early result. The test-planning agents were never used in one project, with nothing saying when they should be.

## Proposed outcome

Install ends with the project's facts filled in and confirmed. A plan's commands are run or marked unverified. A change to how something starts is shown running for real before it counts as done.

## Affected users and systems

People installing; `planner`, `coder`, `coordinator`, `test-planner`; the installer and plan template.

## Constraints

- The installer stays deterministic and offline; it offers what it detects and a person confirms.
- Any suggested command allowlist is read-only or the project's own checks, and is shown first.
- A real run that is outward-facing or risky needs the owner.

## Scenario seeds

### S1 — No blanks after install
**Who:** A new user.
**Wants:** To be asked solo or team and to confirm build and test commands.
**So that:** Agents do not guess.
**We will know when:** `AGENTS.md` has no empty project facts after setup, or says what was skipped.
**Must never:** Write a command as confirmed that nobody confirmed.

### S2 — Real run before done
**Who:** The owner.
**Wants:** One real-environment step where start-up behavior changes.
**So that:** Passing tests are not mistaken for proof.
**We will know when:** The checkpoint shows that step's result or stays unfinished.
**Must never:** Report a stand-in run as the real one.

### S3 — Long checks give early answers
**Who:** The owner.
**Wants:** Checks over about an hour flagged, with a shorter proxy and saved partial results.
**So that:** Work is not blocked for a day.
**We will know when:** The plan names them before approval.
**Must never:** Replace the full check without the owner's yes.

## Out of scope

- Harvesting a repository's existing agents (INT-5).

## Open questions

- **Should the coordinator ask for a test plan by default?** Recommendation: ask once per phase. Who: the owner. Answer:

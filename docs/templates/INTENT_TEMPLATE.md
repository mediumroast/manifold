---
id: INT-<n>
title: <short title>
author: <name>
created: YYYY-MM-DD
status: draft
affects: []
drafted_with: []
accepted_by: "<Insert Name of acceptor on Date of acceptance, ex. M. Kusanagi on Jan-01-2027>"
# Instructions: read the intent, set status to accepted, then replace the whole quoted slug above (the quotes stay, the brackets go) with your name and the date. An agent leaves it as it is.
---

# Intent: <short title>
<!--
  Template for an intent (a PRD in the originator's own words).
  Copy this file to intent/INT-<n>-<slug>.md. Delete these comments when you are done.
  Status: draft | accepted | in progress | implemented | abandoned | superseded
  ("closed" in older files stays valid).
  Only a human changes the status to accepted; an AI may draft and suggest, but never accepts.
  On acceptance, replace the whole slug on "accepted_by" with your name and the date (YYYY-MM-DD).
  Optional frontmatter keys, added when the state needs them (quote a value that contains a colon):
    status_by (abandoned, superseded), delivered_by (implemented),
    replaces / replaced_by (superseded, on both files),
    built and left_to_clean_up (abandoned; "none" if nothing).
  Always put the `delivered_by` value in double quotes.
  Claim the number before you write the intent: see "Claiming an intent number".
  Names, states and who changes them: `docs/process/ARTIFACT_LIFECYCLE.md`.
  "affects" lists the repositories or components that will need to change.
  "drafted_with" lists the models or tools that helped, if any.
-->

## Problem
<!-- What cannot be done today, who is affected, and why it matters. Plain language. -->

## Proposed outcome
<!-- What better looks like. A statement of outcome, not a list of tasks. -->

## Affected users and systems
<!-- Who uses it, and which systems, repositories or components are touched. -->

## Constraints
<!-- What must hold: security, privacy, compatibility, deadlines (as relative priorities), cost. -->

## Scenario seeds
<!--
  The input from which behavior scenarios are written separately, by the quality side.
  Seeds are PUBLIC: anyone, including the builders, may read them. The full scenarios
  that expand them are held out. Write each seed in user terms; number them S1, S2, ...
  Every seed needs an observable "we will know when" and a "must never".
-->

### S1 — <short name>
**Who:**
**Wants:**
**So that:**
**We will know when:** <!-- something a person can observe, without reading code -->
**Must never:**

### S2 — <short name>
**Who:**
**Wants:**
**So that:**
**We will know when:**
**Must never:**

<!-- Copy the seed block for each additional seed -->

## Out of scope
<!-- Things deliberately not part of this intent. -->
-

## Open questions
<!-- Each with who can answer it. The planner asks about the blocking ones first. Write "None." if there are none. -->
- **<question>** Recommendation: <answer>. Who: <who>. Answer:

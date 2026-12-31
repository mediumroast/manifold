# INT-<n>_REVIEW.md
<!--
  Template for the reviewer agent.
  Copy this file to docs/plans/INT-<n>_REVIEW.md (the same key as the plan), fill it in, and delete
  these comments. The older form `REVIEW_PLAN_<N>.md`, for a plan `PHASE_<N>_PLAN.md`, stays valid;
  all names are in `docs/process/ARTIFACT_LIFECYCLE.md`. It is the only file the reviewer writes. A re-review updates this same file in place:
  raise the Revision number, add a row to the revision log, and change the State of each earlier
  finding with its evidence; new findings get the next ids. Never delete an earlier finding.
  There is one review per pull request, of its final commit, at its end. A new revision follows only
  a repair: of an Important finding, of a Nit by signed amendment, or of small repairs (the
  closing revision, which checks only the changes since the reviewed commit).
  A re-review covers the open findings and the diff since the last reviewed commit. A pull request
  with no Important finding may have a short review file that fits on a page: omit only the sections
  that would be empty; keep the header, counts, findings, gates, "Rule exceptions compared" and
  "A human decides". It names the final commit and deletes no finding.
  The reviewer does not approve or block a change and never fills in an approval line.
  Keep it short: link to files and lines instead of copying them.
-->

**Phase:** <!-- INT-<n>_PLAN.md and the checkpoint reviewed, or "whole plan" -->
**Intent:** <!-- INT-<n> and its path, or "none" -->
**Commit reviewed:** <!-- full commit hash and branch -->
**Plan version:** <!-- the plan's last commit hash, or its Approved by line and any Amendment approved by line -->
**Policy used:** <!-- `REVIEW.md`, or "built-in defaults"; and whether the Review process approval rule applies / does not apply to this change -->
**Revision:** <!-- number (1 for the first review) and the timestamp, YYYY-MM-DD HH:MM -->

## Revision log

| Revision | Timestamp | Commit reviewed | What this revision did |
|---|---|---|---|
| 1 | | | First review |

## Counts by severity

| Severity | Open | Repaired |
|---|---|---|
| Important | | |
| Nit | | |

Deferred and rejected findings are a human's decision and are counted in the pull request, not here.

## Findings

Order by pass, then by severity. One block per finding, ids never reused (`F1`, `F2`, ...).

### Bugs
### Security
### Compliance
### Tests
### Context files

<!-- Each finding, under its pass:

**F1 (Important | Nit) — one-line title**
- **Location:** `path:line`, or the plan line it contradicts
- **Evidence:** how you know (the command and its output, or the lines compared)
- **Direction:** what to change, as a direction and not a patch
- **State:** `open` or `repaired`; for `repaired`, the evidence (the repair task and the command that shows it). A finding is never marked `repaired` without evidence. The reviewer never writes `deferred` or `rejected`: a human decides those and records the decision in the pull request.
-->

## Rule exceptions compared

Every "Rule exceptions" line of the pull request's agents, and the main session's, compared once: each revision adds the lines of all runs not yet compared and keeps the earlier rows, and the last revision is the check at the end. Compare against the diff, the commit log, `.manifold/guard-log.jsonl` (including `exception-used` lines) and the `.manifold/guard-allow.json` entries with their `granted_by`: what matched, what did not, or "not compared" and why.

## Gates run

| Command | Counts | Result |
|---|---|---|
| | | |

A gate you did not run is written "not run" with the reason.

## CI on the pushed commit

The workflow runs and their results for the commit reviewed, or "not checked" and why.

## Tests run and changed

The failing-first evidence for each bug fix (command, failing result, passing result), and every existing test that was changed, with the recorded approval for the change. "None changed" if none.

## Could not check

What you could not check and why.

## A human decides

This review does not approve or block the change. A human approves, informed by the findings above.

# Artifact lifecycle

The one place that says what intents, plans, test plans and reviews are called, what state they can be in, and how work is ended. It applies to people and to every agent, and needs only the files and git. This file ships in every install (at `docs/process/ARTIFACT_LIFECYCLE.md`).

## Names

New files, all in `docs/plans/`. `<n>` is the intent number. `<suffix>` and `<slug>` are lowercase letters, digits and single hyphens. A plan that covers several intents takes the first one named in **Source intent**.

| Document | From an intent | A second one for that intent | With no intent | Older form, still valid |
|---|---|---|---|---|
| Plan | `INT-<n>_PLAN.md` | `INT-<n>_PLAN_<suffix>.md` | `PLAN_<slug>.md` | `PHASE_<N>_PLAN.md` |
| Test plan | `INT-<n>_TEST_PLAN.md` | `INT-<n>_TEST_PLAN_<suffix>.md` | `TEST_PLAN_<slug>.md` | `PHASE_<N>_TEST_PLAN.md` |
| Review | `INT-<n>_REVIEW.md` | `INT-<n>_REVIEW_<suffix>.md` | `REVIEW_<slug>.md` | `REVIEW_PLAN_<N>.md` |

A second plan takes a short word, not a number, because two branches would both pick the same next number.

Older files keep their names and stay valid. Nothing is renamed.

## States

| State | Meaning |
|---|---|
| `draft` | being written; not agreed |
| `accepted` | agreed; no task started |
| `in progress` | at least one task started |
| `implemented` | delivered |
| `abandoned` | stopped; its open tasks are not to be started |
| `superseded` | replaced by another document |

`closed` in older intents stays readable. Test plans and reviews have no state of their own; they follow their plan. A file with no state line is "not recorded"; it stays valid.

## Fields

An intent carries these as frontmatter keys. A plan carries them as lines under **Approved by**. Quote a frontmatter value that contains a colon. Always put the `delivered_by` value in double quotes.

| Field | Intent (frontmatter key) | Plan (line under **Approved by**) | Needed when |
|---|---|---|---|
| State | `status:` | `**Status:**` | always (new files) |
| Who, when, why | `status_by:` | `**Status by:**` | abandoned, superseded |
| Delivered by (pull request or release) | `delivered_by:` | `**Delivered by:**` | implemented |
| Replaces / replaced by (path) | `replaces:` / `replaced_by:` | `**Replaces:**` / `**Replaced by:**` | superseded, on both files |
| Already built | `built:` | `**Built:**` | abandoned |
| Left to clean up outside the repository | `left_to_clean_up:` | `**Left to clean up:**` | abandoned ("none" if nothing) |

A dropped task keeps its text and is marked `**Todo:** [-] dropped: <why> (<who>, <date>)`.

## Who changes a state

| Change of state | Who writes it |
|---|---|
| `draft` | the drafter of the file |
| `accepted` | a human (intents). A plan with status `draft` and a filled **Approved by** counts as `accepted`; no extra act is asked. |
| `in progress` | the `coder`, when it starts the first task, on the plan and on its intent; on the plan only when its status line is missing, `draft`, `accepted` or `in progress`; on the intent only when it is `accepted` or already `in progress` |
| `implemented` | the `coordinator`, in the final pull request; it counts only when the owner merges |
| `abandoned`, `superseded`, `[-]` | the owner decides. An agent may propose, and writes it only after the owner's explicit yes, recording "the owner, in chat, <date>". |

No agent starts a task of an `abandoned` or `superseded` plan, or a task marked `[-]`. An approval or an instruction to execute does not change that.

## Ending work

Nothing is deleted and earlier text is not rewritten: add the fields and marks, and leave the rest.

### Implemented

1. Check that every task is `[x]` or `[-]`. With an open task (`[ ]` or `[~]`), do not mark the plan; say which tasks are open.
2. Set the plan's status to `implemented` and add **Delivered by** (the pull request or release).
3. Set the intent to `implemented`, with `delivered_by:`, only when every other plan of the intent is `implemented`, `abandoned` or `superseded`. Before you mark the intent, compare what its plans cover (in scope, out of scope, partial scope, and tasks marked `[-]`, dropped or deferred) with the intent, tell the owner what is left uncovered or that you found nothing, and ask. Mark it only after the owner's yes.
4. The owner's merge confirms it.

When the header of a plan or intent already has a "Delivered by" line, even an empty or placeholder one, change only its status and report the existing line.

### Abandoned in full

1. Get the owner's explicit yes.
2. Set the status to `abandoned`, and add **Status by** (who, when, why), **Built** and **Left to clean up** ("none" if nothing). An intent carries the same as frontmatter keys.
3. Mark every open task of the plan `[-]` with the reason.

### Abandoned in part

1. Get the owner's explicit yes.
2. Mark each dropped task `[-]` with the reason. The plan stays one file and keeps its state.

### Superseded

1. Get the owner's explicit yes.
2. Set the old file's status to `superseded`, with **Status by** and **Replaced by** (the path of the new file).
3. Add **Replaces** (the path of the old file) to the new file.
4. Commit both links in one commit.

## Claiming an intent number

Before you write a new intent:

1. Run `git fetch --all`.
2. List every local and remote branch: `git for-each-ref --format='%(refname)' refs/heads refs/remotes`.
3. For each of those, run `git ls-tree --name-only <ref> intent/ docs/plans/`.
4. Take the highest `INT-<n>` found, plus one.
5. Check that the new plan name is on no branch.
6. Ask the owner's go-ahead to commit and push the new intent early, so that others see the number is taken.

An agent with no shell asks the person to run these. A branch that someone has not pushed cannot be seen, so the number is best effort.

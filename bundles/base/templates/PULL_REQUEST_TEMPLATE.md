# <Title: what changed, in a few words>
<!--
  Template for the description of a pull request produced by a review cycle.
  The coordinator fills it in from evidence; a person can fill it in the same way. GitHub does not
  pre-fill this file (it pre-fills only .github/pull_request_template.md), so the author copies it.
  Delete these comments from the finished description. Keep it short: link to files, commits and
  runs instead of copying them. Write "none" where there is nothing; do not leave a field blank, and do
  not fill a section with text the evidence does not support.
  Where each fact is recorded: see "Where each fact is recorded" in docs/process/REVIEW_CYCLE.md; link
  to it, do not restate it.
  The pull request stays in draft until a human moves it out of draft. Neither the coordinator nor any
  other agent does, and none of them merges.
-->

## What and why
<!-- Two or three sentences: the change and the reason for it. -->

**Plan:** <!-- docs/plans/INT-<n>_PLAN.md and its Approved by line (name and date), and any Amendment approved by line; the plan's Status and, when implemented, its Delivered by -->
**Intent:** <!-- INT-<n> and its path, or "none" -->
**Description updates:** not yet allowed
<!-- The coordinator asks the owner once per pull request; after a yes this line reads "allowed by the owner, in chat, <date>". It covers the body only. -->
**Commits and pushes:** asked each time
<!-- The owner may give a standing permission for this pull request's branch: see "Commits and pushes" under "The pull request description" in docs/process/REVIEW_CYCLE.md. -->

## Final commit
<!-- Written once, when the final commit is known, not on every push. -->

**Commit (full hash):** <!-- the head of the branch -->
**Review:** <!-- one line: `docs/plans/INT-<n>_REVIEW.md`, revision, open and repaired counts by severity; or "no review yet". The older form `REVIEW_PLAN_<N>.md` stays valid. -->

<!-- The project's gates (the commands under "Project commands" in AGENTS.md), run on the commit above. Real counts, not "passed". A gate that was not run is "not run" with the reason. -->

| Command | Counts | Result |
|---|---|---|
| | | |

CI of this commit:

1. Ran: <!-- how the runs were read, for exactly this commit -->
   1. <workflow name>, run <run id>, <status>, <conclusion>, <link> <!-- one numbered sub-line per run; or "no run found" -->

**Rule exceptions:** <!-- one line: "none", or what did not match and the breach entries added; the comparison is in the review file -->
**Could not check:** <!-- what was not run or not read, and why -->
**Follow-ups:** <!-- noticed and not done, each with where it should go (a plan task, an intent, an issue) -->

## What remains for you
<!-- Checkboxes for the human; a tick is a human act. One box accepts all tasks, then one plain line (no box) per changed file: what to check. Levels of done: "Definition of done" in docs/process/REVIEW_CYCLE.md. -->

**Instructions:**
1. Changed files: open the pull request's Files changed tab, read each listed file's diff, and look for what its line says to check. The one tick accepts all tasks of this pull request and all files listed. If you do not accept them, leave it unticked and say why in a comment.
2. CI line: open each run link under "Final commit". Tick "CI of commit <full hash> is green" only if every run is `completed` with the conclusion `success` for that hash, and the hash is the head of the branch. If a run failed, is not `completed` or is missing, do not tick; tell the coordinator. The tick is the only CI confirmation, and a later push voids it.
3. Findings line: read the "Decisions for you" table below, then write "accept all" or name the exceptions.
4. GitHub's Approve review: a separate act from every tick and row in this description, and nothing written here satisfies it. It is needed when the repository's rules require an approving review (see the `Review process` section of `AGENTS.md` and the branch rules). To give it, open the Files changed tab, click "Review changes", choose Approve and submit (GitHub's steps: https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/reviewing-proposed-changes-in-a-pull-request). If the control is missing or disabled for you, do not write a name or tick a box here instead; ask the owner how approval is met in this repository.

- [ ] I accept all tasks of this pull request
- `<path>`: <what to check>
- [ ] CI of commit <full hash> is green
- [ ] Findings: decisions below

## Decisions for you
<!-- One batch, and the only place findings are listed. Plain words, no bare IDs (never "F2" or "task 7" alone). A finding that is deferred or rejected, and each Nit's end (repaired, deferred or rejected), is recorded in its row with the reason. Replying "accept all" settles every default; name any exception. Write "none" if nothing is open. -->

| What | Why | Consequence | Default |
|---|---|---|---|
| | | | |

## Ready check
The coordinator writes each State cell as exactly `met` (with its evidence) or `missing`; a human does not edit one.

| Line | State | Evidence |
|---|---|---|
| A review of the final commit exists | missing | |
| Each finding has a decision recorded in the pull request | missing | |
| CI of that exact commit was read and a human ticked it | missing | |

Approval follows the `Review process` section of `AGENTS.md`. When every line is `met` and you are satisfied, write your name and the date on the last line, replacing the whole slug: only a human moves a pull request out of draft or merges it, and the coordinator leaves the slug as it is.
One exception needs no further review: since the reviewed commit, only a status changed from `in progress` to `implemented` and the "delivered by" line added with it, nothing else (see "The ready check" in `docs/process/REVIEW_CYCLE.md`).

**Human confirmation:** <Insert Name of decider on Date of decision, ex. M. Kusanagi on Jan-01-2027>

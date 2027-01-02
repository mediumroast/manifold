# Review cycle

How a change is reviewed and repaired, who does each step and when it ends. This file ships in every install (at `docs/process/REVIEW_CYCLE.md`) and is read by the `reviewer`, the `planner`, the `coder` and the `coordinator`. It is not `REVIEW.md`: that file is optional and per repository, and the standard below cannot live there. The templates and agents are linked, not restated: the review document is written from `docs/templates/REVIEW_PLAN_TEMPLATE.md`, a plan is written from `docs/templates/PHASE_PLAN_TEMPLATE.md`, and each agent's rules are in its own definition.

## The sequence

In one line: review -> `docs/plans/INT-<n>_REVIEW.md` -> planner amendment -> human approval -> coder repair checkpoint -> re-review of the same file, repeated until the cycle ends (below).

A checkpoint is one pull request, reviewed at its end. The amendment and the human approval happen only when a finding needs a signed amendment (see "Nits and small repairs"). While that pull request is open, the amendment's repairs go under `Repairs to CP<m>`; a numbered repair checkpoint is added only after it is merged.

This page writes the names for a plan from an intent, `INT-<n>_PLAN.md` with `INT-<n>_REVIEW.md`; `<review file>` is the plan's review file under any name form. The other forms, and the older `PHASE_<N>_PLAN.md` and `REVIEW_PLAN_<N>.md`, stay valid: see `docs/process/ARTIFACT_LIFECYCLE.md`. The same document holds the state steps that go with this sequence: `in progress` when the `coder` starts the first task, and `implemented`, written by the `coordinator` in the final pull request, after the cycle ends.

| Step | Who | Input | Output |
|---|---|---|---|
| Review | the `reviewer`, in its own session (started by the `coordinator`, or by the owner when there is none) | the change, the approved plan with its completion notes, the intent, the review policy, the "Rule exceptions" line of every agent of the pull request, and the main session's | `docs/plans/INT-<n>_REVIEW.md`, revision 1 |
| Amendment | the `planner` | the review file and the plan | only when a finding needs one: a `## Review amendment (round <n>)` section in `INT-<n>_PLAN.md`: the repairs, the findings not repaired, each with the planner's proposed end and a reason (the planner proposes; the decision is the human's, in the pull request), open questions. **Amendment approved by** stays blank |
| Approval | a human (the owner) | the amendment | name and date on **Amendment approved by**, and answers to the open questions, recorded in the plan |
| Repair | the `coder`, not the agent that reviewed | the approved repairs, or the small repairs | the tasks checked off with evidence, gates reported with real counts, then a stop |
| Re-review | the `reviewer`, in a new session, never the agent that made the repair | the same review file, the new commit | a new revision of the same file: each earlier finding shown as repaired, with evidence, or still `open`, and any new findings |
| Close | a human | the last revision | the human says the cycle is done, or accepts the remainder in writing |

Nobody approves their own work in this sequence: the `planner` never fills in an approval line, the `reviewer` never approves or blocks, and the `coder` does not start an amendment's repairs before a human has approved it. Every finding ends in one of three states: repaired, deferred (with a reason) or rejected (with a reason). The reviewer's file records only `open` and `repaired` (with the evidence); a human decides deferred and rejected, and the decision is recorded in the pull request (see "Where each fact is recorded"). Every repair task names the finding it answers (**Source:** `<review file> F<id>`).

## How a review is handled

- **Who runs it, and in which session.** The `reviewer`, in its own session and never in the session of the agent that wrote the change. The `coordinator` starts it; where there is none, the owner does.
- **What it reads.** The change (a diff, a branch or a pull request), the approved `INT-<n>_PLAN.md` with its completion notes, the intent, the review policy (`REVIEW.md` if the repository has one, otherwise the reviewer's built-in defaults), the `Review process` section of `AGENTS.md`, and the "Rule exceptions" line of every agent of the pull request. Each line is compared once per pull request: every review revision compares the lines of all runs not yet compared, and the last revision is the check at the end (`docs/process/BREACH_PROCEDURE.md`). The `coordinator` passes the lines on; when there is no coordinator, the `reviewer` takes the `coder` and `bug-coder` lines from the plan's notes and completion summary and the other lines from the reports the owner gives it, and lists a line it cannot get as "not compared". The main session's line is compared in the same pass; without a coordinator, the `reviewer` takes it from the reports the owner gives it.
- **Where the output goes.** `docs/plans/INT-<n>_REVIEW.md`, next to the plan, the only file the `reviewer` writes. The chat reply is a pointer to it with the counts by severity. A re-review revises the same file in place: it raises the revision number, adds a row to the revision log with a timestamp, and moves each earlier finding from `open` to `repaired` with its evidence, or leaves it `open`. A finding is never deleted.
- **What a re-review covers.** The open findings and the diff since the last reviewed commit. A pull request with no Important finding may have a short review file that fits on a page: it names the final commit and deletes no finding.
- **Who consumes it.** The `planner`, which amends the plan; the owner, who decides what to repair, defer or reject; the `coordinator`, which checks it before a pull request is called ready.
- **How findings become plan tasks.** Each Important finding to be repaired, and each Nit to be repaired that is not a small repair (in a team repository, every Nit to be repaired), becomes one task in the amendment, tracing back to the finding. Other Nits and deferred items are not turned into tasks; an amendment lists them with a reason. No amendment is written when no finding needs one. The amendment adds to the plan: completed tasks keep their notes and the original acceptance lines stay as written.
- **What stops a pull request from being marked ready.** A pull request is not marked ready, and not merged, until a review of the final commit exists, each of its findings is repaired or has a decision (deferred or rejected) recorded in the pull request, and a human has said so. The `coordinator` states the result of this check (see "The ready check"); only a human moves a pull request out of draft or merges it. One exception needs no further review: since the reviewed commit, only a status changed from `in progress` to `implemented` and the "delivered by" line added with it, nothing else (see "The ready check").
- **How cycles end.** Each pull request has one review, of its final commit, at its end; a new revision follows only a repair. The ideal end is a re-review with nothing open, or only Nits. The limit is three runs per pull request (the first review is run 1, each re-review or closing revision the next) or until the human says enough. After the third run with an Important finding still open, the owner decides; the human may set another limit.

## Nits and small repairs

A Nit is only what the `reviewer` marked `Nit`; no agent changes a finding's severity. An Important finding always gets a human decision.

- **Small repair.** In a solo repository (the `Review process` section of `AGENTS.md`), a small repair is a Nit repair that changes only text or a comment, never code, rules, agent permissions, hooks or tests. It needs no amendment and no signature.
- **Where it is made.** Every pull request makes its own small repairs: the `coder` makes them there, also in files it had not otherwise changed or that no task's **Files** line names, and names those files in its report.
- **Which route.** An Important finding takes the amendment in every pull request, and a Nit follows this section. The light path is only for a pull request that the human who ticks judges to alter no behavior, in a solo repository (see "Light path for changes that alter no behavior").
- **Every other Nit repair**, and every Nit repair in a team repository, takes the signed amendment. A Nit that is not repaired is deferred or rejected, with a reason.
- **Record.** Each Nit's end (`repaired`, `deferred` or `rejected`) is recorded once, in the pull request.
- **Closing revision.** With an amendment, the re-review covers the small repairs and is the closing revision. A separate closing revision is added only when there is no amendment: after small repairs the `reviewer` adds one short revision to the review file, which checks only the changes since the reviewed commit and names the new commit.

## How tests are handled

- **Who writes tests.** The `coder` writes the local unit and integration checks alongside the code, and the `bug-coder` writes a regression test. The `test-planner` and `test-coder` are separate: the coder's checks are not a substitute for them. The `coder` neither writes nor reads held-out behavior scenarios, and neither does the `reviewer`.
- **Test plans.** A person approves the test plan, a failing gap check goes to the `bug-coder` and is not edited to pass, and the `reviewer` checks the test plan for reflection under its **Tests** pass (the signs the `reviewer` agent lists).
- **Failing-first evidence.** A fix has a regression test that is shown failing before the fix and passing after. The command and both results are recorded in the task's completion note, so the `reviewer` can reproduce them. A security fix with no failing-first test is an Important finding.
- **A fix that breaks a test that pinned the old behavior.** The rule is not to edit a test to make it pass. When a fix legitimately changes behavior an existing test pinned, the `coder` stops, names the test and the assertion, explains why the old expectation is wrong and asks the owner. It edits the test only after a yes, and records the approval and the change in the plan note. The `reviewer` lists every such change and checks that the approval is recorded.
- **How gates are run and reported.** The project's gates (the commands under "Project commands" in `AGENTS.md`) are run by the `coder` at the end of each checkpoint and by the `reviewer` to confirm. Each result is reported with the command and the real output, as counts and not as "passed". A gate that could not be run is reported as "not run", with the reason.
- **Who confirms CI on a pushed commit.** The `coordinator` reads the hosted CI result for the exact commit that is the pull request's final commit and reports it; a human confirms it by one tick before the pull request is marked ready. A run for an older commit is not the result for this one. A red or missing CI result is a finding, not a note.

## Where each fact is recorded

Each kind of fact has one home. Every other document links here and never copies the fact.

| Fact | Its single home | Who writes it |
|---|---|---|
| What was found | `docs/plans/INT-<n>_REVIEW.md` | only the `reviewer` |
| What was decided about a finding | the decision on each finding that is not repaired (deferred or rejected, with the reason), in a comment or checklist in the pull request that links the finding; the amendment's table of findings not repaired is the planner's proposal, not a second home; the amendment still carries the repair tasks | a human decides; the `coordinator` may record the decision |
| The CI confirmation | the tick of the CI line in the pull request, which names the full commit hash, never a commit | a human |
| Approval of a plan | its **Approved by** line | a human |
| Approval of the pull request | the checkbox in the pull request | a human |
| GitHub's Approve review | a separate act in GitHub's "Review changes" control on the pull request (steps: https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/reviewing-proposed-changes-in-a-pull-request), not a row or a tick of the description | a human |

## Human fields and slugs

Every place where a human writes a name and a date (an **Approved by** line, an **Amendment approved by** line, the **Human confirmation** line of the pull request, an intent's `accepted_by`) starts as one slug of one shape: `<Insert <role> on <date label>, ex. <Name> on <Mon-DD-YYYY>>`. Written out, for example: `<Insert Name of approver on Date of approval, ex. M. Kusanagi on Jan-01-2027>`. The detection pattern is `<Insert [^<>]*>`.

1. The human replaces the whole slug, brackets included, with their own name and the date.
2. An agent never replaces a slug, writes a name or date in a human field, or ticks a box for a human.
3. A human field that still holds a slug is missing, never met. A slug counts as a blank approval.

### The version signed

A signature covers one version of the text. This applies to **Approved by** (plans and test plans), **Amendment approved by** and an intent's `accepted_by`.

- **Before handing over.** All answers are recorded and no agent is still writing the file. Commit the finished file first, so the signed text stays in git: ask for that commit unless a standing permission covers it. If the owner says no, say that the check works only in this copy and only until git cleans up, about two weeks. A squash merge or a deleted branch can also remove the text. Run `git hash-object -w <file>`. Write `**Version to sign:** <id>` under the signature line's Instructions line (in an intent's frontmatter: `version_to_sign: <id>`), replacing an older one.
- **Hand over.** Give the file's full path, the opening words of the line to change, and the id. The agent that may edit the document writes the version line. Without a shell, it asks a session that has one for the id and writes the line itself; that session writes nothing. "Writes nothing" means no change to the document's text: before it takes the id, that session does the commit step of "Before handing over". The `coordinator` passes the id to the agent that owns the document.
- **Before acting on a filled signature.** Run `git hash-object -w <file>` again, then `git diff <signed id> <new id>`. Only these may differ: status, "delivered by", signature and version lines; task todo markers, completion notes and the completion summary; completion checklist ticks; in a test plan, each case's **Todo** marker and one-line note, each manual case's **Result** and **Notes** lines, the quality gate ticks, and the tester's and `test-coder`'s summaries; and, only when you check an **Approved by** line, review amendment sections, which have their own signature. When you check an **Amendment approved by** line, the section it signs may differ only in its signature and version lines, task todo markers and completion notes, and amendment sections of later rounds may be added. Otherwise say the approval is stale, name the changed lines and stop for a new signature.
- **No version line:** there is nothing to compare (files signed earlier). If git cannot read the id, say it cannot be checked and ask.

## The ready check

Before a pull request is called ready, the `coordinator` writes, in the pull request, what exists and what is missing. It refuses to say "ready" while any line is missing:

1. A review of the final commit exists: the latest revision of `docs/plans/INT-<n>_REVIEW.md` names the commit at the head of the branch. No further review is needed when the only changes since the reviewed commit are, in the headers of intents and plans, a status changed from `in progress` to `implemented` and the "delivered by" line added with it, and nothing else (check with `git diff <reviewed commit>..HEAD`); any other changed line needs a review. CI of the final commit is still read and confirmed by the owner.
2. Each finding has a decision recorded in the pull request (the reviewer's file keeps it `open`): repaired, deferred or rejected.
3. CI of that exact commit has been read by the `coordinator` and ticked by a human in the pull request (the tick is in the pull request, never a commit). The tick is the only CI confirmation, and its line names the full hash. CI is read for the final commit, not for every push. A later push voids the tick: the line is rewritten with the new hash, unticked. A run for an older commit is not the result.

Approval follows the `Review process` section of `AGENTS.md` (the repository type and, for a team, the second-approver rule written there). No other approval rule is invented. GitHub's Approve review is a separate act from the description's ticks, and nothing written in the description satisfies it.

Then a human decides. The `coordinator` does not move a pull request out of draft and does not merge.

## The pull request description

- **Route.** The `coordinator` writes the description body to `.manifold/scratch/pr-body-<n>.md` (`<n>` is the pull request number) and runs `gh pr edit <n> --body-file` on that file. Every human tick and human field is kept exactly as read, and none is added.
- **Go-ahead.** It asks the owner once per pull request and records `**Description updates:** allowed by the owner, in chat, <date>` in the description. A later session may rely on that line. The go-ahead covers the body only, in solo and team repositories alike; every other write to the pull request is asked each time, except the CI result line and the line that records the permission above; a push under that permission is not asked.
- **Commits and pushes.** The owner may give a standing permission for one named pull request, on its branch only. It is recorded as `**Commits and pushes:** allowed by the owner, in chat, <date>`, and the same yes covers writing that line. An agent reads the line with `gh pr view <n> --json body` before each commit or push. The owner withdraws it at any time, in chat or by changing the line; the agent stops at once and the line then reads "withdrawn by the owner, <date>". A withdrawal covers writing that line. The agent that is told writes it if it may edit the description; otherwise it passes the owner's words to the `coordinator` or the main session. If the line cannot be written, it tells the owner at once that the pull request still reads "allowed" and asks them to change it. It ends when the pull request is merged or closed. It never covers ticking, signing, merging, moving out of draft, a force-push or any other write to the pull request. Without it, each commit and push is asked.
- **Commit facts.** The hash, the gates, the CI runs and the ready check are written for the final commit, not on every push.

## Definition of done

Three levels, each with its conditions. The `coordinator`'s closing report names the level reached and what the next level lacks; it never declares a change done.

- **Mergeable:** the three lines of the ready check are met, approval follows the `Review process` section of `AGENTS.md`, and a human ticked the pull request.
- **Releasable:** mergeable; merged; the gates listed under "Project commands" in `AGENTS.md` are green on the merge commit; and the owner chose a version.
- **Done:** releasable; the plan's completion summary is written; and a human wrote the closure (the `human-confirms-closure` rule).

The pull request's "What remains for you" list (see `docs/templates/PULL_REQUEST_TEMPLATE.md`) is the tickable form of the level the phase aims at.

## Light path for changes that alter no behavior

A shorter route for changes that alter no behavior, so they do not need a full amendment round. All of these hold:

- the repository's `Review process` section of `AGENTS.md` says solo; a team repository uses the full amendment round;
- the change alters no behavior, as the human who ticks judges;
- the diff is shown in the pull request and a human ticks it.

What it skips: the planner amendment and the repairs. What it keeps: the diff, a review of the final commit by the `reviewer` (a revision of `docs/plans/INT-<n>_REVIEW.md`), the three lines of the ready check, CI of the final commit read and ticked, and the human's tick. An Important finding takes the full route. A code Nit in a light-path change is deferred or rejected, or the change takes the full route. One exception needs no further review: since the reviewed commit, only a status changed from `in progress` to `implemented` and the "delivered by" line added with it, nothing else (see "The ready check"). Who judges "alters no behavior": the human who ticks judges; the author's word does not count, and when the human doubts it, the full amendment round applies.

## What earlier cycles taught

These lessons are now part of the steps: the review must be a file, not a chat message; every finding's end is recorded (in the pull request, and in the amendment when there is one), so none is dropped; the first repair task is the failing tests and the last is a replay with the gates; the owner's decisions and answers are written into the plan, not left in chat; a completed task's note is not edited, so a correction goes in the note of a later task; and the loop has a limit, so a round can be declared the last.

## Compatibility

Plans and reviews written before this change stay valid. A plan without checkpoints is one checkpoint, and the `coder` runs it as such. A repository with no review file in `docs/plans/`, under any name form, is read as having had no review document: the `reviewer` creates one the next time it runs. An existing `REVIEW.md` stays the review policy; a repository without one uses the built-in defaults.

## Reviewing documents and agent instructions

The change is mostly documents and agent instructions, so a review of it, and of any similar change, means:

(a) traceability: every "we will know when" line maps to a named file and section (table under Completion checklist);
(b) consistency: no two documents, rules, agent definitions or templates contradict each other, including the rendered `AGENTS.md` against the rule sources;
(c) verified claims: every command, flag, path, key or file format a document states was run or read, or is marked "unverified: confirm with <source>", and every link and path resolves;
(d) behavior: a document that prescribes behavior is checked in real use on Manifold work, by agents and reviewers that did not write it, and the evidence is recorded (guard log, breach records, review documents, PR summaries, `tests/results/` records); until that use has happened the scenario is reported as "no evidence yet" (reworded 2026-11-06 because the owner replaced the toy walk-throughs with real use; reconfirmed by the owner on 2026-11-06 with the `tests/results/` records added to the evidence list);
(e) code gets normal tests plus the bundle build and lint;
(f) an independent reviewer, not the author, using the review policy in force;
(g) owner approval of any text that changes agent behavior.

Severity for prose: **Important** if an agent could behave differently or be misled by it; otherwise Nit.

The owner (Michael Hay) confirmed this on 2026-11-03.

## Where things live

`docs/process/REVIEW_CYCLE.md` is this file. The review document is `docs/plans/INT-<n>_REVIEW.md` (or another review name form, see `docs/process/ARTIFACT_LIFECYCLE.md`), written from `docs/templates/REVIEW_PLAN_TEMPLATE.md`. The optional repository policy is `REVIEW.md` (from `docs/templates/REVIEW_TEMPLATE.md`). Who approves is stated in `AGENTS.md` under "Review process". Breaches found during a cycle go to the record described in `docs/process/BREACH_PROCEDURE.md`. In the Manifold repository, `tests/results/` holds the records of runs.

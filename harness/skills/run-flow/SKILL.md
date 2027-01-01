---
name: run-flow
description: Lead approved tasks from building through review to their commits by starting each role in turn. Use when tasks are approved or when continuing unfinished work.
---

# Run the flow

Plan, approval, build, review, commit, close. Go from one step to the next by yourself. Do not stop between roles to ask whether to go on; stop only where this skill says so.

Every role starts as a new subagent, so that it begins with a clean context and its own instructions. Never do a role's work in this session.

## Task mode

This is the normal mode: one task passes through all roles before the next one starts.

1. Check that the task is `approved` and that the tasks it depends on are `done`.
2. Switch to the branch that the task names. For the first task of a piece of work, create it from the current branch. If uncommitted changes outside `.ai/` would move to another branch, ask the owner first.
3. Start the role that the task names, the Builder or the Writer. Say only: "Do task ID."
4. Read its handoff. Continue when the status is `built`.
5. Start the Reviewer. Say only: "Review task ID." Do not pass on anyone's reasoning or your own opinion.
6. Read the verdict and act on the status.

| Status after a role | What to do |
|---|---|
| `built` | Start the Reviewer |
| `changes-requested` | Start the task's role again, which reads the review handoff |
| `done` | Check that the commit exists, then take the next task |
| `blocked` | Bring the question to the owner with your recommendation. Go on with tasks that do not depend on the answer |

After two rounds of `changes-requested` on one task, stop and ask the owner. The task is probably wrong, not the work on it.

If a role ends without a handoff, look at `git status` and the task's status before you start it again.

## Batch mode

Use it when the profile sets `mode = "batch"` or the owner asks for it. Every task passes one stage before the next stage starts: all tasks are planned, then all are built or written, then all are reviewed and committed.

- Ask the owner nothing in between. Take the default that you recommend, and record it under Decisions. This never replaces the approval of tasks that the profile asks for.
- Skip a task that needs the owner or depends on a skipped one. Go on with the others.
- While building, a task may start when the tasks it depends on are `built`. Do not wait for their review.
- Two tasks that change the same file are reviewed together. Tell the Reviewer both IDs.
- The limits in `work-protocol` stay as they are.

## Continue unfinished work

The status in each task file says where the work stands. Read those and the newest handoffs, then go on from there. Do not rely on memory of an earlier conversation.

## When all tasks are done

Closing comes last, after every task is `done`.

1. Tell the owner what was built, the commits, the defaults you took, the tasks you skipped, and the open points from the handoffs.
2. Ask whether the work is complete. If it is, start the Reviewer. Say only: "Close the work on branch NAME."
3. Pass on its result. Pushing, opening the pull request and merging are the owner's steps.

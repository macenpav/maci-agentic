---
name: run-flow
description: Lead an approved task from building through review to its commit by starting each role in turn. Use when tasks are approved or when continuing unfinished work.
---

# Run the flow

Plan, approval, build, review, commit. Run one task at a time, in the order of the plan.

## For each task

1. Check that the task is `approved` and that the tasks it depends on are `done`.
2. Switch to the task's branch, or create it from the current branch. If uncommitted changes outside `.ai/` would move to another branch, ask the owner first.
3. Start the Builder as a subagent. Say only: "Build task ID."
4. Read its handoff. Continue when the status is `built`.
5. Start the Reviewer as a new subagent. Say only: "Review task ID." Do not pass on the Builder's reasoning or your own opinion.
6. Read the verdict and act on the status.

| Status after a role | What to do |
|---|---|
| `built` | Start the Reviewer |
| `changes-requested` | Start a new Builder, which reads the review handoff |
| `done` | Check that the commit exists, then take the next task |
| `blocked` | Bring the question to the owner with your recommendation |

After two rounds of `changes-requested` on one task, stop and ask the owner. The task is probably wrong, not the build.

If a role ends without a handoff, look at `git status` and the task's status before you start it again.

## Continue unfinished work

The status in each task file says where the work stands. Read those and the newest handoffs, then go on from there. Do not rely on memory of an earlier conversation.

## When all tasks are done

Tell the owner what was built, the commits, the checks that ran, and the open points from the handoffs. Pushing, merging and opening a pull request are the owner's steps.

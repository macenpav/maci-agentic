---
name: implement-task
description: Implement one approved task with the smallest coherent change, inside its listed paths. Use when building a task or fixing review findings.
---

# Implement a task

1. **Know the start.** Run the task's checks before you change anything. Note failures that already exist, so that nobody blames them on your change.
2. **Read around the change.** Find how the project already solves something similar, and follow it.
3. **Make the smallest change that meets every acceptance criterion.** Add no options, layers or clean-ups that the task does not ask for.
4. **Test the behaviour.** Add or change tests where the project has them. A test must fail without your change. Never weaken or skip a test to make it pass.
5. **Compare with the task.** Read the full diff, including new files. Go through the criteria one by one, and remove anything that serves none of them. Fix what a linter reports in the files you changed.
6. **Run the checks** as `run-checks` describes, set the task to `built`, and write the handoff.

## Outside the paths

If the change cannot work without editing a file that the task does not list, stop as `work-protocol` describes. If you notice an unrelated problem, write it under Open points and leave it alone.

## After a review

Read the newest review handoff. Fix each finding, or explain in your handoff with evidence why it is wrong. Change nothing else.

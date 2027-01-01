---
name: commit-task
description: Make one local commit for a task that was just approved in review. Use only after an approving verdict.
---

# Commit a task

1. Check that you are on the branch the task names. If not, stop.
2. Set the task's status to `done` and write your handoff with `next: architect`, or `next: contributor` for a batch of content. Both are part of the commit.
3. Stage by path: the files you reviewed, the task file, its handoffs, and decision records that it names. Never use `git add -A`, `git add .` or `git commit -a`.
4. Read `git diff --cached`. It must hold exactly what you approved, with no secrets and no protected paths.
5. Commit with the message pattern from `git.commit` in the profile. Say what changed and why, and mention the task ID. If two tasks changed the same file and you approved both, make one commit that names both.
6. Run `git status` and `git log -1 --stat` to confirm.

If a commit hook fails or changes files, the approved change is no longer what would be committed. Do not skip the hook. Unstage, set the task to `changes-requested`, and describe the failure in your handoff.

Never amend, rebase, push or merge.

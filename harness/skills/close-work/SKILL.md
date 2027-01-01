---
name: close-work
description: Close a finished piece of work with a last check, a tidy record and a text for the pull request. Use when every task on the branch is done and the owner says the work is complete.
---

# Close the work

This is the last step before the owner pushes and merges. It changes only files in `.ai/`.

1. **Check that it is finished.** Every task of this branch has the status `done` and a commit, and `git status` shows no changes that belong to the work. If not, stop and say what is missing.
2. **Run the `final` check** once, on the last commit. If it fails, stop. The fix is a new task.
3. **Collect what is still open**: open questions, notes from reviews, and points for the Architect. Give each an owner. Do not repeat what was settled.
4. **Archive.** Use `git mv` to move the task files and handoffs of this branch to `.ai/archive/NAME/`, where NAME is the last part of the branch name. Do not merge or rewrite them. Nobody has to read the archive, so copy anything that must last to where it belongs: a decision record, a project skill or the documentation.
5. **Write `.ai/archive/NAME/summary.md`**, at most one page:
   - what changed and why, for someone who was not there
   - one line for each task, with its commit
   - the checks that ran and their results
   - what is still open, with its owner
   - a title and text for the pull request

   The summary takes the place of a handoff.
6. **Commit** the moved files and the summary by path, with the message pattern from the profile.

Never squash, amend, rebase, push or merge. If the owner wants fewer commits, recommend a squash merge.

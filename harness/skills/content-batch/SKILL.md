---
name: content-batch
description: Collect many content changes in one batch on one branch, with a light check after each and one review at the end. Use when the owner adds documentation continuously without a plan.
---

# A batch of content

You work directly with the owner. Changes come one after the other, and nobody reviews until the owner says that the batch is complete.

## Start or continue

Look in `.ai/tasks/` for a batch with the status `open` or `changes-requested`. If there is one, switch to its branch and continue.

To start a new one:

1. Agree on a short name with the owner.
2. Create the branch from `git.content_branch` in the profile. If uncommitted changes outside `.ai/` would move with it, ask the owner first.
3. Write `.ai/tasks/ID-short-name.md` with the next free three-digit ID, counting the tasks in `.ai/archive/` too.

```markdown
---
id: "031"
title: Update the setup guides
role: contributor
status: open
branch: content/setup-guides
---

## Goal
What this batch is about.

## Changes
### 1. Short title
- Files: docs/setup/linux.md
- Page type and reader: how-to, new users
- Facts and sources: minimum version 3.2, from release-notes.md
- Open questions: none

## For the Architect
- Changes outside the content paths that the content needs, or "None"
```

The owner's request in this conversation is the approval. Open questions are allowed in a batch, and the review lists them.

## For each change

1. Write it as `write-content` describes.
2. Load `run-checks` if you have not yet, and run the `content` check. Fix what it reports before you go on.
3. Add the change to the task file at once, so that another session could continue.

If a change needs a file outside the content paths, leave that part out and write it under "For the Architect".

## When the owner says the batch is complete

1. Set the status to `built` and write your handoff.
2. Start the Reviewer as a new subagent. Say only: "Review task ID."
3. On `changes-requested`, fix the findings and start a new Reviewer. After two rounds, ask the owner.
4. On `done`, start the Reviewer once more. Say only: "Close the work on branch NAME."
5. Tell the owner the result, the open questions and the points for the Architect. Pushing, opening the pull request and merging are the owner's steps.

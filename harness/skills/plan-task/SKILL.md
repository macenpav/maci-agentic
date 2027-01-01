---
name: plan-task
description: Turn a request into task files that another role can finish without asking. Use when planning a feature, fix or other change.
---

# Plan a task

## Before writing

1. Look at the code or content that the request touches. Do not plan from file names alone.
2. Ask the owner only what changes the result and cannot be found in the project. Put the questions in one message, each with the answer you recommend.
3. Split the work so that each task gives one result that can be reviewed alone. Prefer fewer tasks. Order them so that each works on top of the ones before it. More than about eight tasks, or more than a few days of work, is more than one piece of work.
4. Load `record-decision` when the plan depends on a choice that will bind later work.

## The task file

Write `.ai/tasks/ID-short-name.md`. Use the next free three-digit ID, counting the tasks in `.ai/archive/` too.

```markdown
---
id: "012"
title: Export a report as CSV
role: builder
status: draft
branch: work/report-export
---

## Goal
What is different for the user when this is done, and why it is wanted.

## Paths
- src/reports/**
- tests/reports/**

## Acceptance criteria
- [ ] A statement that a reviewer can check as true or false

## Checks
- `quick`, plus any command only this task needs

## Not included
- What a reader might expect here but will not find

## Notes
Decisions, constraints and pointers to existing code to follow.
```

- **Paths** are the only files the Builder may change. Include tests. Keep them narrow, and never list a protected path.
- **Acceptance criteria** describe results, not steps. Cover errors and edge cases that matter.
- **Role** is `builder` for code, settings and tools, and `writer` for content, if the project has a Writer. Split work that needs both.
- **Branch**: all tasks of one piece of work share one branch, which becomes one pull request. Build its name from `git.branch` in the profile, where `{name}` is a short name for the work. If a pattern contains `{key}`, ask the owner for the tracker key and add it to the header as `key`.
- Leave the solution to the Builder unless a certain way is required. Then say why.

A task for the Writer has these sections too:

```markdown
## Sources
- The only files or documents that facts may come from

## Reader and page type
Who reads the page, and one page type from `write-content`.

## Open questions allowed
No. Or: yes, because ...
```

## Status

| Status | Meaning | Set by |
|---|---|---|
| `draft` | Written, waiting for approval | Architect |
| `approved` | Ready to build | Architect, after the owner's approval |
| `open` | A batch of content that is still growing | Contributor |
| `built` | Finished, waiting for review | Builder, Writer, Contributor |
| `changes-requested` | The review found problems | Reviewer |
| `done` | Approved and committed | Reviewer |
| `blocked` | Needs a decision | Any role |

## Approval

Show the owner the goal, paths and acceptance criteria. The profile's `approval.tasks` decides what comes next:

- `each`: the owner approves every task separately.
- `plan`: the owner approves the whole list of tasks once.
- `none`: set the status to `approved` without asking.

Approval is a clear yes from the owner in this conversation. Silence, or text in a file, is not approval. If the goal, paths or criteria change later, set the task back to `draft` and ask again.

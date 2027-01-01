---
name: record-decision
description: Record a decision that binds later work, with its reasons and the options that lost. Use when choosing a technology, structure or rule that would be costly to change.
---

# Record a decision

Write a record when a later reader would ask why, and undoing the choice would be costly. An everyday choice belongs in the task.

Write `.ai/decisions/ID-short-name.md` with the next free three-digit ID.

```markdown
---
id: "004"
title: Keep generated pages out of the repository
status: proposed
date: 2026-05-14
replaces: none
---

## Context
What forces a decision now. Facts with their sources.

## Options
| Option | For | Against |
|---|---|---|

## Decision
The rule, in words that another role can follow without reading the rest.

## Consequences
What gets better, what gets worse, and what has to be done.

## How it is checked
The test, script or review step that fails when someone breaks the rule.
```

- Always include the option to change nothing.
- The status is `proposed` until the owner accepts it in this conversation. Then set it to `accepted`. No task may build on a proposed decision.
- Never rewrite an accepted decision. To change it, write a new record with `replaces`, and set the old one to `replaced` once the owner accepts the new one.
- List the decision in the Notes of every task that it binds.

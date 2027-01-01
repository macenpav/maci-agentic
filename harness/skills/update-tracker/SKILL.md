---
name: update-tracker
description: Keep the issue tracker and an open pull request in step with the work, with short titles and a fixed description. Use when a task has a tracker key, or when its issue or pull request needs text or a comment.
---

# Update the tracker

The task files stay the source of truth. The tracker tells people outside the sessions what happens.

## Who does what

| Step | Who |
|---|---|
| Create the issue for the work, and one below it for each task if the project wants that | Architect, after the owner approved the plan |
| Comment and change the status of the task's own issue | The role that did the step |
| Add the commit to the issue after a review | Reviewer |
| Set a sprint, a priority or a person. Open, approve or merge the pull request. Close the main issue | Owner |

One piece of work has one main issue, one branch and one pull request. Commits and branches use the key of the main issue, never the key of an issue below it.

## Text

- **Title**: starts with a verb, at most about 65 characters, without keys or task IDs.
- **Description**: first one or two plain sentences on what is done and why. Then the details: scope, what is not included, acceptance criteria, risks.
- **Comment**: starts with the role, such as `[Reviewer]`, then the result, the commit and the checks. Comment when something changed for the reader, not for every step.
- When the scope of a task changes, change the description too.

## Pull request

Work only on the pull request of this branch, after the owner opened it. Keep its title and description true. Bring comments by people into the handoff as findings or open points. Answer them, but leave closing their threads to them.

## Access

- Use only a connected tool, or a command that is already signed in. Never open, print or ask for a file with tokens.
- Without access, write the text in your handoff under "Open points" for the owner. Do not stop the work for it.
- Before the first write, check that the issue or pull request is the one that the task names.
- The tracker may be read by people who cannot see the repository. Write no secrets, internal addresses or private details there.

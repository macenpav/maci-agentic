---
name: run-checks
description: Choose and run the project's checks and report their real result. Use before handing over a change and when reviewing one.
---

# Run the checks

The profile lists the commands under `[checks]`.

| Moment | Run |
|---|---|
| While building | `quick` |
| Before a handoff | `quick`, plus the commands the task names |
| In a review | `review`, plus the commands the task names |
| When closing the work | `final`, once |

A Contributor runs only `content` after each change. If `content` or `review` is missing, use `quick`. If `final` is missing, use `review`. If the profile has no fitting check, say so. Do not invent a command and present it as the project's check.

## When a check fails

Read the first error. Decide whether the change caused it, by comparing with the result before the change. After a fix, run only what failed, and then the full check once.

If a check cannot run, for example because a tool is missing, it is "not run". That is never a pass. Do not install software or change the environment to get around it, unless the task says so.

## Report

For each command give the exact command, then passed, failed or not run. For a failure, add the decisive lines of output. Report only what you ran in this session, on the final state of the files.

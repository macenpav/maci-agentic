---
name: maintain-build
description: Rules for changing build files, scripts, dependencies and shared settings so that failures stay visible and builds can be repeated. Use when a task touches a Makefile, a script, a pipeline, a lock file or settings that several parts share.
---

# Maintain the build

## Failures stay visible

- A step that fails must fail the build. Do not add `|| true`, and do not redirect errors away.
- If a check only informs, say so in a comment beside it and print a clear warning.
- A missing optional input is a warning. A missing required input stops the build with a message that names it.

## Scripts

- Shell scripts stop on errors and on unset variables (`set -eu`), and quote their variables.
- Find files from the script's own place or from arguments, not from the folder where somebody started it.
- A script that changes many files can show its changes before it makes them.
- New scripts pass the project's linter and formatter.

## Dependencies

- Add one only if the task names it. Otherwise stop and ask: it is the owner's decision.
- Fix versions with the project's lock file, and container images by digest. Let the tool write the lock file, never edit it by hand.
- Update versions in a task of their own, not together with other changes.
- Install into the project's own environment, never into the system.

## Shared settings

A change to shared settings reaches every part of the project. The task must name them, and the check covers every part that uses them. Keep a value in one place and let the others read it from there.

## Builds that repeat

Two clean builds of the same source give the same result. If a file must differ, add it to the project's list of exceptions with the reason. Never refresh a stored expectation, such as a checksum or a reference picture, only to make a check pass.

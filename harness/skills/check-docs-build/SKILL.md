---
name: check-docs-build
description: Build a documentation site, compare its warnings with the state before the change, and choose how much to test. Use when a change affects a documentation build or its result.
---

# Check the documentation build

`run-checks` says which command to run at which moment. This skill says how to work with a documentation build and read its result.

## No new warnings

A warning in a documentation build often is a missing page, a dead link or lost text. Treat it as an error.

1. Before the change, build and save the warnings.
2. After the change, build again in the same way and compare. A cached build hides warnings of unchanged pages, so start from a clean state both times.
3. Fix every new warning. Report old ones, and do not fix them unless the task asks for it.

If the task is to remove warnings, none may be left in its paths. Never hide a warning to pass.

## Start small

| Moment | Build and test |
|---|---|
| While writing | The one project or section you change, in its newest version |
| Before a handoff | Everything that the change can affect, with warnings as errors |
| In a review | The strict build of the whole site, its links and its main functions |
| When closing the work | Everything once, including slow checks |

- A change to shared settings, the theme or the navigation affects the whole site.
- Links between separately built projects can only be checked on the finished site.
- After a change to the navigation or the look, open the built site. Try the menu from a page deep inside it.

## Result

- The build must not need the network, unless the project says so.
- Never edit built files. Change the source.
- A check that only informs, such as one for external links, does not fail the work, but its findings belong in the handoff.

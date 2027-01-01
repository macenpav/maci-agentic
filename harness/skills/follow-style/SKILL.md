---
name: follow-style
description: Keep names, terms, file names and prose consistent across a documentation project. Use when writing or reviewing text, adding a product name or term, or fixing what a prose linter reports.
---

# Follow the style

`write-content` says what a page contains. This skill keeps its wording consistent with the rest of the project.

## Names and terms

- Write product, hardware and feature names exactly as the project's list of names has them. If there is no list, take the spelling from the newest page that the owner of the product maintains. Do not introduce a second spelling.
- Write the names of tools as their makers do, such as Python or Sphinx. A package, command, file or option goes in backticks, in its exact case.
- Use one term for one thing. If pages disagree, use the term of the page that owns the subject, and report the others.
- Copy technical data, such as sizes and supported versions, from the page that owns it.

## Files

- Use the naming pattern of the folder for new files. Do not rename old files to fit it.
- Use the project's one source format. If you must edit a page in a retired format, ask for a task that converts it completely: page, navigation and links together.
- Mark notes and warnings with the site tool's own syntax, not with HTML or the syntax of another tool.

## The prose linter

- Run it on the files you changed. Fix spelling, case and wording that it reports.
- If it does not know a correct name, add the name to the project's word list. Only add lines. Removing or regrouping them is a separate task.
- Switch a rule off only around the one block that needs it, and say why. Changing the linter's settings is work for the Builder.
- If a fix would change a fact, a command or a link target, it is not a style fix. Report it.

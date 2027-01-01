---
name: write-content
description: Write or update documentation in which every fact comes from a named source. Use when writing pages, guides, reference or release notes, or fixing review findings in them.
---

# Write content

1. **Know the sources.** Read every source in full before you write. If there is none, stop and ask for one.
2. **Know the page.** Look at a good page of the same type in this project, and follow its structure, terms and links.
3. **Note the start.** Run the check before you change anything, so that old warnings are not blamed on your change.
4. **Write**, with the rules below.
5. **Check every fact** in your diff against its source once more. Fix what a linter reports in the files you changed.
6. **Finish** as `work-protocol` describes. List each new or changed fact with its source in the handoff, and each open question.

## Facts

A fact is anything that a reader could rely on and that could be wrong: a version, number, command, option, address, product name or behaviour.

- Take it from a source that you were given, or from the project's own files. What you remember is not a source.
- If you cannot verify it, write `TODO(FACT: a precise question)` in its place. Never fill the gap with a likely value.
- If two sources disagree, do not choose. Write the question and name both.
- Copy commands, names and values exactly.

## Page types

Use the project's own page types if a project skill defines them. Otherwise:

| Type | Contains |
|---|---|
| Tutorial | The goal, what is needed, numbered steps each with a visible result, what to do next |
| How-to | The goal in one sentence, what is needed, steps with commands, the expected result, common problems |
| Reference | One subject: purpose, options or fields, examples. No story |
| Concept | What it is and why it matters, a diagram if it helps, links to the how-to pages |
| Release notes | One section per version, newest first: new, changed, fixed, known problems |

## Writing

- Write for the reader that the task names. Put what they came for first.
- Change only what the task needs. Do not reflow or reword text around it.
- Link to the page that owns a fact. Do not copy it.
- Add a new page to the navigation, as the project does it.
- Never run a notebook or change saved output, unless the task says so.

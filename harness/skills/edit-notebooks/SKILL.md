---
name: edit-notebooks
description: Change text or code in Jupyter notebooks that are published with their saved output, without running them or damaging the file. Use when a task touches an .ipynb file.
---

# Edit notebooks

This skill is for projects that publish notebooks with the output saved in them. That output is part of the page.

## Limits

- Never run a notebook, and never change its output, execution counts or metadata, unless the task says so.
- Change only the source of the cells that the task covers. Change code cells only if the task allows it. In a batch of content, the owner's request must name the code change.
- If changed code no longer fits the saved output, report the cell and the reason. Somebody has to run it in the right environment.

## Edit

1. Use a tool that changes one cell. If you edit the JSON, change only the strings under `source`.
2. Follow the headings in order, without skipping a level. The site builds its contents list from them.
3. Keep values that differ between local use and the published site, such as the address of sample files, in the placeholder that the project uses. Never write a real host in its place.
4. Explain a topic in one notebook and link to it from the others.

## Check

- The file is still valid: `python3 -m json.tool FILE > /dev/null`.
- The diff shows only the cells you meant to change. A large diff means that a tool rewrote the file. Undo your own change and edit it again.
- No output, token, user name or local path was added.
- New output, if the task asked for it, is short and free of errors. Ask the owner before saving more than 500 KB in one notebook, unless the project sets another limit.

If the project cleans notebooks with a Git filter, check that it keeps output and execution counts. For `nbstripout` these are `--keep-output` and `--keep-count`.

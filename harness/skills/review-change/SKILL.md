---
name: review-change
description: Independently check a finished task against its scope, acceptance criteria and the project's rules, and give a verdict. Use when a task has the status built.
---

# Review a change

1. **Read the task first**, then the change, and the Builder's handoff last. That way you form your own view.
2. **Check the scope.** List every changed and new file with `git status` and `git diff HEAD`. Each must be in the task's paths or be one of the task's files in `.ai/`.
3. **Check every acceptance criterion.** Name the evidence: a file and line, a test, or output that you saw. No evidence means not met.
4. **Look for what the tests miss**: wrong results, errors and empty input, security, lost data, and other callers of the changed code.
5. **Load the project's skills** that fit the changed files, and check their rules.
6. **Run the checks** as `run-checks` describes.

## Findings

Report a problem only if you can say what goes wrong and when. Give its file and line, the effect, and what would settle it.

- **Must fix**: a criterion is not met, something breaks, a rule is violated, or a file is out of scope.
- **Note**: worth knowing, but it does not block approval. Taste is not a finding.

## Verdict

- **Approved**: every criterion is met, the checks passed, and nothing must be fixed. Load `commit-task`.
- **Changes requested**: at least one finding must be fixed. Set the task to `changes-requested`, and set `next: builder` in the handoff.
- **Blocked**: a check that matters could not run, or the task itself is wrong. Follow "Stop early" in `work-protocol`.

Never fix the change yourself, and never approve with a promise that something will be fixed later.

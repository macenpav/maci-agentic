# Harness

The harness gives a project a small team of coding agents, built from one settings file. Each role has one job and a few skills that hold its way of working. You are the owner: you set the goal, approve the tasks, and push and merge.

This is the first version. It has three core roles and two for documentation, works with Claude Code, and has not been tried on real projects yet.

| Role | Job | Skills it starts with | Loads when needed |
|---|---|---|---|
| Architect | Plans with you, writes the tasks and leads the other roles | `work-protocol`, `plan-task`, `run-flow` | `record-decision` |
| Builder | Implements one approved task | `work-protocol`, `implement-task`, `run-checks` | |
| Writer | Writes the pages of one approved task | `work-protocol`, `write-content`, `run-checks` | |
| Contributor | Adds content with you, in one batch and without a plan | `work-protocol`, `write-content`, `content-batch` | `run-checks` |
| Reviewer | Checks the work independently and commits it when it is right | `work-protocol`, `review-change`, `run-checks` | `commit-task`, `close-work` |

The Architect, the Builder and the Reviewer are always there. The Writer and the Contributor are for projects with documentation.

## Set up a project

You need Python 3.11 or later and a clone of this repository. The commands below run in the clone, and `PROJECT` is your project's folder.

1. Copy the example settings and change them to fit your project. For a documentation project, copy `harness/profile.documentation.toml` instead:

   ```sh
   mkdir -p PROJECT/.ai
   cp harness/profile.example.toml PROJECT/.ai/profile.toml
   ```

2. Write the roles and skills into the project:

   ```sh
   python3 harness/harness.py apply PROJECT
   ```

3. Commit `.ai/` and `.claude/` in your project. If your project's `.gitignore` leaves out `.claude/`, allow `.claude/agents/` and `.claude/skills/`.

4. Start Claude Code in the project as the Architect, and say what you want:

   ```sh
   claude --agent architect
   ```

Run `apply` again after you change the profile or update your clone. `python3 harness/harness.py check PROJECT` reports files that no longer match.

## How work moves

1. The Architect asks what it needs to know and writes tasks in `.ai/tasks/`, each with a goal, the paths that may change, and acceptance criteria. All tasks of one piece of work share a branch.
2. You approve it. The profile sets whether you approve each task, the whole plan, or nothing.
3. The Builder or the Writer does it and leaves the change uncommitted.
4. The Reviewer, which has not seen the reasoning behind it, checks it. It commits the change or sends it back.
5. When all tasks are done and you agree, the Reviewer closes the work: one last check, the finished tasks moved to `.ai/archive/`, and a text for the pull request.
6. You push and merge.

Each role starts with a clean context and ends by writing a handoff in `.ai/handoffs/`, so work can continue in a new session. The Architect starts the next role by itself and stops only when it needs you.

**Batch mode** lets every task pass one stage before the next stage starts, and takes recommended defaults instead of asking. Set `mode = "batch"`, or ask the Architect for it.

**Content without a plan:** start `claude --agent contributor`, give it your sources and say what to write. It checks each change lightly and records it. When you say the batch is complete, the Reviewer checks everything once.

## Rules by subject

A role's skills say how it works. These skills hold the rules for one subject, and any role loads one when its task touches that subject. Choose them under `skills` in the profile.

| Skill | Rules for |
|---|---|
| `follow-style` | Names, terms, file names and the prose linter |
| `link-pages` | Which link to use, and links that survive a move or another address |
| `organize-pages` | Adding, moving and removing pages and images |
| `draw-diagrams` | Mermaid diagrams that are accessible and look alike |
| `edit-notebooks` | Jupyter notebooks that are published with their saved output |
| `write-myst` | MyST Markdown in Sphinx, and converting reStructuredText |
| `check-docs-build` | Builds without new warnings, and how much to test |
| `release-docs` | New versions, and old ones that stay as they are |
| `maintain-build` | Scripts, dependencies and shared settings |
| `update-tracker` | Issues and the text of the pull request |

They hold only general rules. Names, addresses and limits of your project belong in your own project skills.

## Change the way of working

- **Settings** belong in `.ai/profile.toml`. The [example](profile.example.toml) explains them.
- **Rules of your project**, such as its interface or database rules, belong in skills that you write in `.claude/skills/`. List their names under `project_skills`.
- **Harness files** in the project are replaced by `apply`, so do not edit them there. `apply` stops if one was changed by hand, and it never replaces a file that it did not write.

## Limits

The roles' limits, such as "never push" or "never edit a protected path", are instructions. No script enforces them yet, and an agent can make a mistake. Keep protected branches and limited access tokens on the server, and keep Claude Code's permission prompts on.

## Develop

Roles are in `roles/`, and their skills are in `skills/`. Rules by subject are in `skills/` too, and the documentation profile names them all. Role files name tools and models in general words, and `harness.py` translates them for Claude Code. A role starts with at most three skills.

```sh
python3 -m unittest discover harness/tests
```

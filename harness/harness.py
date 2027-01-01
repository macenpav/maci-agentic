#!/usr/bin/env python3
"""Build a project's agent roles and skills from its profile.

This script only writes files in the project, under .claude/ and .ai/. It
never commits, pushes or runs an agent. It needs Python 3.11 or later and no
other packages.

    python3 harness/harness.py apply PROJECT
        Write the roles and skills that PROJECT/.ai/profile.toml asks for.
    python3 harness/harness.py check PROJECT
        Report files that are missing, changed or out of date.
"""

import argparse
import hashlib
import json
import re
import sys
import tomllib
from pathlib import Path, PurePosixPath

HARNESS = Path(__file__).resolve().parent
PROFILE = ".ai/profile.toml"
LOCK = ".ai/harness-lock.json"
AGENTS = ".claude/agents"
SKILLS = ".claude/skills"

CORE_ROLES = {"architect", "builder", "reviewer"}
MAX_PRELOADED = 3
NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
PLACEHOLDER = re.compile(r"\{([^{}]*)\}")
MODEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9._\[\]-]*")

# Role files name models and tools in general words. These are the names that
# Claude Code uses for them.
CLAUDE_MODELS = {"deep": "opus", "standard": "sonnet"}
CLAUDE_TOOLS = {
    "read": ["Read", "Grep", "Glob"],
    "write": ["Edit", "Write"],
    "shell": ["Bash"],
    "skill": ["Skill"],
}


class HarnessError(Exception):
    pass


def read_toml(path):
    try:
        return tomllib.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise HarnessError(f"{path} does not exist") from None
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as error:
        raise HarnessError(f"{path} is not valid TOML: {error}") from error


def is_text(value):
    return isinstance(value, str) and bool(value.strip())


def is_text_list(value):
    return isinstance(value, list) and all(map(is_text, value))


def is_name_list(value):
    return (
        is_text_list(value)
        and all(map(NAME.fullmatch, value))
        and len(set(value)) == len(value)
    )


def pattern(*names):
    """Return the rule for a text that may contain the given placeholders."""
    known = ", ".join(f"{{{name}}}" for name in names)
    return (
        lambda value: is_text(value) and set(PLACEHOLDER.findall(value)) <= set(names),
        f"a text with no other placeholders than {known}",
    )


# Every setting of the profile: its test, and what the test expects.
TEXT = (is_text, "a text")
PATHS = (is_text_list, "a list of paths")
SETTINGS = {
    "project": TEXT,
    "roles": (is_name_list, "a list of different role names"),
    "skills": (is_name_list, "a list of different skill names"),
    "project_skills": (is_name_list, "a list of different skill names"),
    "mode": (lambda v: v in ("task", "batch"), '"task" or "batch"'),
    "approval": {
        "tasks": (lambda v: v in ("each", "plan", "none"), '"each", "plan" or "none"')
    },
    "git": {
        "branch": pattern("name", "key"),
        "content_branch": pattern("name", "key"),
        "commit": pattern("type", "summary", "id", "name", "key"),
    },
    "checks": {"content": TEXT, "quick": TEXT, "review": TEXT, "final": TEXT},
    "paths": {"content": PATHS, "protected": PATHS},
    "models": None,  # One entry for each role, checked in read_profile.
}
REQUIRED = ("project", "roles", "approval.tasks", "git.branch", "git.commit")


def read_profile(project):
    profile = read_toml(project / PROFILE)
    problems = []
    found = set()

    def test(label, value, rule):
        found.add(label)
        accepts, expected = rule
        if not accepts(value):
            problems.append(f"{label} must be {expected}")

    for key, value in profile.items():
        if key not in SETTINGS:
            problems.append(f"{key} is not a setting")
        elif isinstance(SETTINGS[key], tuple):
            test(key, value, SETTINGS[key])
        elif not isinstance(value, dict):
            problems.append(f"{key} must be a table, such as [{key}]")
        elif key != "models":
            for name, item in value.items():
                if name in SETTINGS[key]:
                    test(f"{key}.{name}", item, SETTINGS[key][name])
                else:
                    problems.append(f"{key}.{name} is not a setting")
    problems += [f"{label} is missing" for label in REQUIRED if label not in found]
    if problems:
        raise HarnessError("\n".join(f"{PROFILE}: {text}" for text in problems))

    roles = profile["roles"]
    available = {path.stem for path in (HARNESS / "roles").glob("*.toml")}
    for role in roles:
        if role not in available:
            problems.append(f"there is no role {role}")
    for role in sorted(CORE_ROLES - set(roles)):
        problems.append(f"the role {role} is required")
    if "contributor" in roles:
        for key, name in (("git", "content_branch"), ("paths", "content")):
            if not profile.get(key, {}).get(name):
                problems.append(f"the role contributor needs {key}.{name}")
    for role, model in profile.get("models", {}).items():
        if role not in roles:
            problems.append(f"models.{role} is not one of the project's roles")
        elif not (isinstance(model, str) and MODEL.fullmatch(model)):
            problems.append(f"models.{role} must be the name of a model")
    if problems:
        raise HarnessError("\n".join(f"{PROFILE}: {text}" for text in problems))
    return profile


def claude_role(role, profile):
    """Return the role as an agent file for Claude Code."""
    tools = []
    for tool in role["tools"]:
        tools += CLAUDE_TOOLS[tool]
    others = [name for name in role.get("starts", []) if name in profile["roles"]]
    if others:
        tools.append(f"Agent({', '.join(others)})")
    model = profile.get("models", {}).get(role["name"], CLAUDE_MODELS[role["model"]])
    preloaded = role["skills"]
    names = ", ".join(f"`{name}`" for name in preloaded)
    lines = [
        "---",
        f"name: {role['name']}",
        # A JSON string is also a valid YAML string.
        f"description: {json.dumps(role['description'], ensure_ascii=False)}",
        f"model: {json.dumps(model)}",
        f"tools: {', '.join(tools)}",
        "skills:",
        *(f"  - {name}" for name in preloaded),
        "---",
        "",
        role["instructions"].strip(),
        "",
        "## Skills",
        "",
        f"Your way of working is in {names}. If the text of any of them is not "
        "already in your context, load it with the Skill tool before you do "
        "anything else.",
    ]
    subjects = profile.get("skills", []) + profile.get("project_skills", [])
    if subjects:
        names = ", ".join(f"`{name}`" for name in subjects)
        lines += ["", f"This project's rules by subject: {names}. Load one when the task touches its subject."]
    return "\n".join(lines) + "\n"


def build(project, profile):
    """Map each file the profile asks for to its content."""
    files = {}
    skills = []
    for name in profile["roles"]:
        role = read_toml(HARNESS / "roles" / f"{name}.toml")
        if len(role["skills"]) > MAX_PRELOADED:
            raise HarnessError(f"{name} preloads more than {MAX_PRELOADED} skills")
        skills += role["skills"] + role.get("on_demand", [])
        files[f"{AGENTS}/{name}.md"] = claude_role(role, profile).encode()

    for name in profile.get("skills", []):
        if name in skills:
            raise HarnessError(f"{name} already comes with its role, remove it from skills")
    skills += profile.get("skills", [])

    for name in sorted(set(skills)):
        folder = HARNESS / "skills" / name
        if not (folder / "SKILL.md").is_file():
            raise HarnessError(f"the skill {name} does not exist")
        for path in sorted(folder.rglob("*")):
            if path.is_file():
                target = f"{SKILLS}/{name}/{path.relative_to(folder).as_posix()}"
                files[target] = path.read_bytes()

    for name in profile.get("project_skills", []):
        if name in skills:
            raise HarnessError(f"{name} is a harness skill, so a project skill needs another name")
        if not (project / SKILLS / name / "SKILL.md").is_file():
            raise HarnessError(f"the project skill {SKILLS}/{name}/SKILL.md does not exist")
    return files


def digest(content):
    return hashlib.sha256(content).hexdigest()


def read_lock(project):
    """Return the files that the last apply wrote, with their digests."""
    path = project / LOCK
    if not path.exists():
        return {}
    try:
        files = json.loads(path.read_text(encoding="utf-8"))["files"]
        valid = all(is_text(value) for value in files.values())
    except (ValueError, KeyError, TypeError, AttributeError):
        valid = False
    if not valid:
        raise HarnessError(f"{LOCK} is damaged, restore it from Git")
    for name in files:
        # apply deletes files named here, so never trust a path outside its folders.
        parts = PurePosixPath(name).parts
        inside = name.startswith((f"{AGENTS}/", f"{SKILLS}/"))
        if not inside or ".." in parts or "\\" in name:
            raise HarnessError(f"{LOCK} names a file outside the harness folders: {name}")
    return files


def refuse_links(project, names):
    """Raise if a file would be written or deleted through a symbolic link."""
    for name in names:
        path = project
        for part in PurePosixPath(name).parts:
            path /= part
            if path.is_symlink():
                raise HarnessError(f"{path.relative_to(project)} is a symbolic link")


def compare(project, files, lock):
    """Compare the project with the files it should have."""
    missing, outdated, edited, foreign, stale = [], [], [], [], []
    for name, content in files.items():
        path = project / name
        if not path.exists():
            missing.append(name)
        elif not path.is_file():
            foreign.append(name)
        else:
            current = path.read_bytes()
            if current == content:
                continue
            if name not in lock:
                foreign.append(name)
            elif digest(current) != lock[name]:
                edited.append(name)
            else:
                outdated.append(name)
    for name in lock.keys() - files.keys():
        path = project / name
        if path.is_file():
            (stale if digest(path.read_bytes()) == lock[name] else edited).append(name)
    return missing, outdated, edited, foreign, sorted(stale)


def apply(project, force=False):
    files = build(project, read_profile(project))
    lock = read_lock(project)
    refuse_links(project, [*files, *lock, LOCK])
    _, _, edited, foreign, stale = compare(project, files, lock)

    # Check everything before the first write, so a refusal changes nothing.
    if foreign:
        raise HarnessError(
            "these files were not written by the harness, move or rename them:\n"
            + "\n".join(foreign)
        )
    if edited and not force:
        raise HarnessError(
            "these harness files were changed by hand. Keep project rules in a "
            "project skill, then use --force to replace them:\n" + "\n".join(edited)
        )

    for name, content in files.items():
        path = project / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    removed = stale + [name for name in edited if name not in files]
    for name in removed:
        path = project / name
        path.unlink()
        if not any(path.parent.iterdir()):
            path.parent.rmdir()
    for folder in ("tasks", "handoffs"):
        (project / ".ai" / folder).mkdir(exist_ok=True)
    data = {"files": {name: digest(files[name]) for name in sorted(files)}}
    (project / LOCK).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(files)} files and removed {len(removed)}. Review them with git status.")


def check(project):
    files = build(project, read_profile(project))
    lock = read_lock(project)
    labels = ("missing", "out of date", "changed by hand", "not from the harness", "no longer needed")
    problems = [
        f"{label}: {name}"
        for label, names in zip(labels, compare(project, files, lock))
        for name in names
    ]
    if not problems and lock != {name: digest(content) for name, content in files.items()}:
        problems.append(f"out of date: {LOCK}")
    if problems:
        raise HarnessError("\n".join(problems))
    print(f"All {len(files)} harness files match the profile.")


def main(arguments=None):
    parser = argparse.ArgumentParser(
        description="Build a project's agent roles and skills from its profile."
    )
    commands = parser.add_subparsers(dest="command", required=True)
    command = commands.add_parser("apply", help="write the roles and skills")
    command.add_argument("project", type=Path, help="the project's folder")
    command.add_argument(
        "--force", action="store_true", help="replace harness files changed by hand"
    )
    command = commands.add_parser("check", help="report files that do not match")
    command.add_argument("project", type=Path, help="the project's folder")
    args = parser.parse_args(arguments)

    try:
        project = args.project.resolve()
        if args.command == "apply":
            apply(project, args.force)
        else:
            check(project)
    except (HarnessError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Prepare a release of the Cheems skills.

This script only changes local files. It never commits, tags, pushes or
publishes anything. It needs Python 3.9 or later and no other packages.

    python3 scripts/release.py check
        Check that the versions agree.
    python3 scripts/release.py prepare 0.1.0
        Set the version everywhere.
    python3 scripts/release.py package
        Build the archives for Gemini CLI and OpenAI.
    python3 scripts/release.py set-repository OWNER/NAME
        Change the repository address in all files.
"""

import argparse
import datetime
import json
import re
import struct
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN_ROOT = ROOT / "skills" / "cheems"
PLUGIN = PLUGIN_ROOT / ".claude-plugin" / "plugin.json"
SKILLS = PLUGIN_ROOT / "skills"
PORTABLE_PLUGIN = PLUGIN_ROOT / "plugin.json"
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
GEMINI = ROOT / "gemini-extension.json"
ANTIGRAVITY = ROOT / ".antigravity-plugin" / "plugin.json"
CHANGELOG = ROOT / "CHANGELOG.md"
README = ROOT / "README.md"
PLUGIN_README = PLUGIN_ROOT / "README.md"
OPENAI_LISTING = ROOT / "scripts" / "openai-listing.json"
OPENAI_ICON = ROOT / "scripts" / "openai-icon.png"

# Manifests that need a version, so this one stands for "not released yet".
# The Claude manifest leaves the version out until the first release.
UNRELEASED = "0.0.0"
VERSIONED = (PORTABLE_PLUGIN, GEMINI, ANTIGRAVITY)
NOT_RELEASED_NOTE = " No version has been released yet."
SEMVER = re.compile(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)")
GITHUB = "https://github.com/"

# Fields in the Claude manifest that only Anthropic's plugin directory reads.
CLAUDE_FIELDS = ("icon", "documentationUrl", "supportUrl")

# The longest texts that OpenAI's plugin directory accepts.
OPENAI_LIMITS = {
    "displayName": 30,
    "shortDescription": 30,
    "longDescription": 4000,
}

# OpenAI's limits for the icon, which are lower than the plugin icon needs.
OPENAI_ICON_PIXELS = 1024
OPENAI_ICON_BYTES = 1024 * 1024


class ReleaseError(Exception):
    pass


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def to_json(data):
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def write_json(path, data):
    path.write_text(to_json(data), encoding="utf-8")


def parse_version(text):
    match = SEMVER.fullmatch(text)
    if not match:
        raise ReleaseError(f"{text!r} is not a version such as 1.2.3")
    return tuple(int(part) for part in match.groups())


def repository():
    """Return the repository address as OWNER/NAME."""
    return read_json(PLUGIN)["repository"].removeprefix(GITHUB)


def png_size(path):
    """Return the width and height of a PNG image."""
    header = path.read_bytes()[:24]
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ReleaseError(f"{path.name} is not a PNG image")
    return struct.unpack(">II", header[16:24])


def changelog_version():
    """Return the newest released version in the changelog, or None."""
    text = CHANGELOG.read_text(encoding="utf-8")
    match = re.search(r"^## \[(\d[^\]]*)\]", text, re.MULTILINE)
    return match.group(1) if match else None


def check():
    """Return the current version, or raise if the files disagree."""
    plugin = read_json(PLUGIN)
    versioned = {path: read_json(path) for path in VERSIONED}
    entry = read_json(MARKETPLACE)["plugins"][0]
    problems = []

    released = changelog_version()
    current = released or UNRELEASED
    if plugin.get("version") != released:
        problems.append(
            f"{PLUGIN.relative_to(ROOT)} has version {plugin.get('version')}, "
            f"the changelog has {released}"
        )
    for path, manifest in versioned.items():
        if manifest["version"] != current:
            problems.append(
                f"{path.relative_to(ROOT)} has version {manifest['version']}, "
                f"expected {current}"
            )
    if "version" in entry:
        problems.append("marketplace.json must not repeat the version")
    for field in ("name", "description"):
        manifests = (entry, *versioned.values())
        if any(manifest[field] != plugin[field] for manifest in manifests):
            problems.append(f"the manifests have different values for {field}")
    for field in ("author", "license", "repository"):
        manifests = (versioned[PORTABLE_PLUGIN], versioned[ANTIGRAVITY])
        if any(manifest[field] != plugin[field] for manifest in manifests):
            problems.append(f"the manifests have different values for {field}")
    listing = read_json(OPENAI_LISTING)
    for field, limit in OPENAI_LIMITS.items():
        if not 0 < len(listing[field]) <= limit:
            problems.append(
                f"{OPENAI_LISTING.name}: {field} must have 1 to {limit} characters"
            )
    width, height = png_size(OPENAI_ICON)
    if (
        width != height
        or width > OPENAI_ICON_PIXELS
        or OPENAI_ICON.stat().st_size > OPENAI_ICON_BYTES
    ):
        problems.append(
            f"{OPENAI_ICON.name} must be square, with at most "
            f"{OPENAI_ICON_PIXELS} pixels per side and 1 MiB"
        )
    if problems:
        raise ReleaseError("\n".join(problems))
    return current


def openai_manifest(plugin, icon_name):
    """Return the manifest for OpenAI, made from plugin.json and the listing."""
    manifest = {
        key: value for key, value in plugin.items() if key not in CLAUDE_FIELDS
    }
    manifest["skills"] = "./skills/"
    manifest["interface"] = {
        **read_json(OPENAI_LISTING),
        "developerName": plugin["author"]["name"],
        "websiteURL": plugin["repository"],
        "supportURL": plugin["supportUrl"],
        "composerIcon": f"./{icon_name}",
        "logo": f"./{icon_name}",
    }
    return manifest


def prepare(version, date):
    current = check()
    if parse_version(version) <= parse_version(current):
        raise ReleaseError(f"{version} is not newer than {current}")

    text = CHANGELOG.read_text(encoding="utf-8")
    match = re.search(
        r"^## \[Unreleased\]\n(.*?)(?=^## \[|^\[Unreleased\]:)",
        text,
        re.MULTILINE | re.DOTALL,
    )
    if not match:
        raise ReleaseError("the changelog has no Unreleased section and link")
    if not re.search(r"^- ", match.group(1), re.MULTILINE):
        raise ReleaseError("the changelog has nothing under Unreleased")

    heading = f"## [Unreleased]\n\n## [{version}] - {date}\n"
    text = text[: match.start()] + heading + text[match.start(1) :]
    text = text.replace(NOT_RELEASED_NOTE, "")

    url = GITHUB + repository()
    if current == UNRELEASED:
        link = f"{url}/releases/tag/{version}"
    else:
        link = f"{url}/compare/{current}...{version}"
    links = f"[Unreleased]: {url}/compare/{version}...HEAD\n[{version}]: {link}"
    text, replaced = re.subn(
        r"^\[Unreleased\]: .*$", links, text, flags=re.MULTILINE
    )
    if replaced != 1:
        raise ReleaseError("the changelog must have one Unreleased link")

    plugin = {}
    for key, value in read_json(PLUGIN).items():
        plugin[key] = value
        if key == "name":
            plugin["version"] = version
    plugin["version"] = version

    CHANGELOG.write_text(text, encoding="utf-8")
    write_json(PLUGIN, plugin)
    for path in VERSIONED:
        write_json(path, {**read_json(path), "version": version})
    check()
    print(f"Version {version} is set. Review the changes with git diff.")


def package():
    """Build the archives for Gemini CLI and OpenAI's plugin portal.

    Both expect the manifest and skills/NAME/SKILL.md at the top, so the
    archives leave out the plugin folder that the repository uses.
    """
    version = check()
    check_committed()
    plugin = read_json(PLUGIN)
    name = plugin["name"]
    label = "unreleased" if version == UNRELEASED else version
    skills = skill_files()
    icon_name = "assets/icon.png"

    manifests = {
        "gemini": ("gemini-extension.json", read_json(GEMINI)),
        "openai": (".codex-plugin/plugin.json", openai_manifest(plugin, icon_name)),
    }
    target_folder = ROOT / "dist"
    target_folder.mkdir(exist_ok=True)
    for tool, (manifest_name, manifest) in manifests.items():
        target = target_folder / f"{name}-{tool}-{label}.zip"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
            archive.writestr(manifest_name, to_json(manifest))
            archive.write(ROOT / "LICENSE", "LICENSE")
            if tool == "openai":
                archive.write(OPENAI_ICON, icon_name)
            for archive_name, path in skills.items():
                archive.write(path, archive_name)
        print(f"Built {target.relative_to(ROOT)}")


def git_files(folder, *options):
    """List the files in a folder that Git tracks, relative to the folder."""
    try:
        result = subprocess.run(
            ["git", "ls-files", "-z", *options, "--", "."],
            cwd=folder,
            check=True,
            capture_output=True,
            encoding="utf-8",
        )
    except (OSError, subprocess.CalledProcessError) as error:
        raise ReleaseError(f"Git could not list the files: {error}") from error
    return [name for name in result.stdout.split("\0") if name]


def check_committed():
    """Raise if an archive could differ from the commit or hold ignored files."""
    ignored = git_files(ROOT, "-c", "-i", "--exclude-per-directory=.gitignore")
    if ignored:
        raise ReleaseError(
            "Git tracks files that .gitignore excludes: " + ", ".join(ignored)
        )
    try:
        changes = subprocess.run(
            ["git", "diff", "--quiet", "HEAD", "--"], cwd=ROOT
        ).returncode
    except OSError as error:
        raise ReleaseError(f"Git could not compare the files: {error}") from error
    if changes:
        raise ReleaseError("commit or undo your changes first, see git status")


def skill_files():
    """Map each skill file's name in an archive to its path in the repository.

    Only files that Git tracks are included, so that private local files
    never end up in an archive.
    """
    files = {f"skills/{name}": SKILLS / name for name in sorted(git_files(SKILLS))}
    if not files:
        raise ReleaseError(f"no skills found in {SKILLS}")
    return files


def set_repository(address):
    if not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9._-]+", address):
        raise ReleaseError(f"{address!r} is not an address such as OWNER/NAME")
    old = re.compile(re.escape(repository()) + r"(?![A-Za-z0-9_-])")
    for path in (
        README,
        PLUGIN_README,
        CHANGELOG,
        PLUGIN,
        PORTABLE_PLUGIN,
        ANTIGRAVITY,
    ):
        text = path.read_text(encoding="utf-8")
        path.write_text(old.sub(address, text), encoding="utf-8")
    print(f"The address is now {address}. Review the changes with git diff.")


def main():
    parser = argparse.ArgumentParser(
        description="Prepare a release. Nothing is committed, tagged or published."
    )
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="check that the versions agree")
    command = commands.add_parser("prepare", help="set the version everywhere")
    command.add_argument("version", help="the new version, such as 0.1.0")
    command.add_argument(
        "--date",
        type=datetime.date.fromisoformat,
        default=datetime.date.today(),
        help="release date as YYYY-MM-DD, today by default",
    )
    commands.add_parser("package", help="build the Gemini CLI and OpenAI archives")
    command = commands.add_parser(
        "set-repository", help="change the repository address in all files"
    )
    command.add_argument("address", help="the new address, as OWNER/NAME")
    args = parser.parse_args()

    try:
        if args.command == "check":
            version = check()
            state = "no release yet" if version == UNRELEASED else version
            print(f"The files agree: {state}")
        elif args.command == "prepare":
            prepare(args.version, args.date)
        elif args.command == "package":
            package()
        else:
            set_repository(args.address)
    except ReleaseError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

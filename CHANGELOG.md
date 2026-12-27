# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added

- A manifest for Antigravity, `.antigravity-plugin/plugin.json`, and the command to install the plugin there.
- A manifest in the open Agent Plugins 1.0.0 format, `skills/cheems/plugin.json`, for GitHub Copilot CLI and other clients of that format.

### Changed

- Each skill is now in `skills/cheems/skills/`, where the Agent Plugins format expects it. If you linked the skills by hand, link them again.
- The README installs the Gemini CLI extension from the latest release, in place of the separate skills.
- The OpenAI archive that `scripts/release.py` builds now has a Codex manifest with the listing texts from `scripts/openai-listing.json`, and a smaller icon, `scripts/openai-icon.png`.
- The README says why the plugin is not in OpenAI's directory and that Codex installs it from this repository.

## [0.1.1] - 2026-12-27

### Changed

- The plugin's README no longer has an install command. The repository's README still has them all.
- The examples in `cheems-talk` and `cheems-git` no longer name a settings file or a web address. The rules are the same.

### Fixed

- The plugin icon is saved again so that none of its bytes read as a command, which a directory check had reported. The picture is the same.

## [0.1.0] - 2026-12-27

### Added

- `skills/cheems/`, the folder that groups the three Cheems skills. It is also the plugin folder, with its own README and license, and holds only what people install.
- `cheems-talk` skill: the Cheems personality and Doge/Cheems talk in chat, in text only, without emoji.
- `cheems-git` skill: applies `cheems-talk` to commits, branch names, pull requests, reviews and comments on any Git host, with optional Cheems attribution lines.
- `cheems-bonk` skill: the bonk meme in chat, in text only.
- Plugin `cheems` with all three skills, and a plugin marketplace, `maci-agentic`, to install it from in Claude Code, Codex and GitHub Copilot CLI.
- Gemini CLI extension `cheems` with the same skills.
- `scripts/release.py`, which sets the version in the manifests and the changelog, builds the archives for Gemini CLI and OpenAI, and changes the repository address.
- Plugin icon, and links to the documentation and support, for the plugin's directory listing.
- README with an overview of the skills, example prompts, how to install them in each tool or by hand, and how to maintain the files.
- `.gitignore` for local agent folders, secrets, packaged skills, evaluation runs, and script, editor and system files.
- This changelog.
- MIT license.

[Unreleased]: https://github.com/macenpav/maci-agentic/compare/0.1.1...HEAD
[0.1.1]: https://github.com/macenpav/maci-agentic/compare/0.1.0...0.1.1
[0.1.0]: https://github.com/macenpav/maci-agentic/releases/tag/0.1.0

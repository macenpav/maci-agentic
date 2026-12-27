# Cheems skills

Skills that make a coding agent talk like Cheems, the timid Shiba Inu from the Doge memes, without getting in the way of the work. They change the tone of chat messages, commits and pull requests. Code, documentation, commands and error messages stay in normal English, and serious news is stated plainly first.

| Skill | What it does |
|---|---|
| [cheems-talk](skills/cheems/skills/cheems-talk/SKILL.md) | The Cheems personality and Doge/Cheems talk in chat |
| [cheems-git](skills/cheems/skills/cheems-git/SKILL.md) | Applies cheems-talk to commits, branches and pull requests, so it needs cheems-talk too |
| [cheems-bonk](skills/cheems/skills/cheems-bonk/SKILL.md) | The bonk meme in chat |

All three skills use text only: no pictures and no emoji. They follow the open [Agent Skills](https://agentskills.io/specification) format, so any coding agent that supports it can use them.

## Examples

| Ask | What you get |
|---|---|
| "Use Cheems talk in this chat." | Replies such as "All 42 tests pass. I may have a cheemsburbger now." |
| "Commit this with a Cheems commit message." | A commit such as `fix: remady the login rediremct, much safe` |
| "Write a Cheems pull request description for this branch." | A clear description of the change, with a little "Such rows, wow." |
| "Bonk that slow loop." | "Bonk. This loop queries the database once per row. Go to horny jail, loop. One joined query remadies it." |

To use the style in a whole project, add a line such as "Use Cheems talk in chat, commits and pull requests" to the project's instructions. To stop it, tell the agent to talk normally.

## Installing

All three skills come together. If a command cannot find the repository, check that your Git is signed in to a GitHub account that has access to it.

### Claude Code

```
/plugin install cheems --marketplace macenpav/maci-agentic
```

### Codex

```sh
codex plugin marketplace add macenpav/maci-agentic
codex plugin add cheems@maci-agentic
```

Cheems is not in OpenAI's plugin directory. As of 27 December 2026, OpenAI does not accept plugins that contain only skills, so these commands install it from this repository.

### GitHub Copilot CLI

```sh
copilot plugin marketplace add macenpav/maci-agentic
copilot plugin install cheems@maci-agentic
```

### Gemini CLI

```sh
gemini extensions install https://github.com/macenpav/maci-agentic
```

This installs the archive of the latest release. If Gemini CLI cannot download it and offers to use `git clone` instead, decline and try again later, because it does not find the skills in a clone.

Google has replaced Gemini CLI with Antigravity CLI for free and Google One accounts.

### Antigravity CLI

```sh
agy plugin install https://github.com/macenpav/maci-agentic
```

The Antigravity app on the same computer uses the same plugins.

### Other agents, with npx

The [skills](https://github.com/vercel-labs/skills) installer needs Node.js. It supports Cursor and many other agents, and asks which ones to install for:

```sh
npx skills add macenpav/maci-agentic
```

The installer sends anonymous usage data. Set `DISABLE_TELEMETRY=1` to turn that off.

### By hand

Agents do not look in `skills/` by themselves. Link or copy the skills into the folder your agent reads:

| Agent | Folder in a project |
|---|---|
| Codex, Cursor, Gemini CLI, GitHub Copilot | `.agents/skills/` |
| Claude Code | `.claude/skills/`, or `~/.claude/skills/` for all your projects |

For example, to link them for Claude Code instead of installing the plugin, run this in a clone of this repository:

```sh
mkdir -p ~/.claude/skills
ln -s "$PWD"/skills/cheems/skills/cheems-* ~/.claude/skills/
```

Links follow later changes to this repository. To copy the skills instead, use `cp -R skills/cheems/skills/cheems-*` with the same target folder.

## Privacy and security

The skills are plain text instructions. They contain no scripts, hooks or servers, and they collect and send no data. The script in `scripts/` is only for making releases, and no skill uses it.

## Support

Report a problem, a question or a security concern in the [GitHub issues](https://github.com/macenpav/maci-agentic/issues).

## Maintaining

The skills live only in `skills/`, in one plugin folder per group. The Cheems plugin is `skills/cheems/`, with each skill in `skills/cheems/skills/`, as the [Agent Plugins](https://agent-plugins.org/specification) format requires. People who install the plugin get only the plugin folder, so it has its own README and license and holds no scripts. Keep commands, install steps and names of settings files out of its texts too, because plugin directories can refuse them. These files make the skills installable:

| File | Used by |
|---|---|
| `.claude-plugin/marketplace.json` | Claude Code, Codex and GitHub Copilot CLI, to find the plugin |
| `skills/cheems/.claude-plugin/plugin.json` | Claude Code |
| `skills/cheems/plugin.json` | GitHub Copilot CLI and other clients of the Agent Plugins format. It targets version 1.0.0, which allows no fields of its own, so the icon is only in the Claude file. |
| `scripts/openai-listing.json` and `openai-icon.png` | OpenAI, for the texts and the icon of the listing. `package` puts them in the OpenAI archive. The icon is a smaller copy of the plugin icon, because OpenAI allows at most 1 MiB. |
| `gemini-extension.json` | Gemini CLI, as an extension. This works only from the archive that `package` builds, because Gemini CLI does not look in `skills/cheems/skills/`. Attach that archive to each GitHub release, and no other file, so that Gemini CLI picks it. |
| `.antigravity-plugin/plugin.json` | Antigravity. It names `skills/cheems/skills/` as the skills folder, so a plain clone works, and uses the same small icon as OpenAI. |

Record every change under Unreleased in the [changelog](CHANGELOG.md).

`scripts/release.py` keeps these files in step. It needs Python 3.9 or later and changes local files only:

| Command | What it does |
|---|---|
| `python3 scripts/release.py check` | Checks that the manifests and the changelog have the same version, and that the OpenAI texts and icon are within the limits |
| `python3 scripts/release.py prepare 0.2.0` | Sets the version everywhere and moves the Unreleased changes under it |
| `python3 scripts/release.py package` | Builds an archive for Gemini CLI and one for OpenAI in `dist/`, with each skill directly in `skills/`, as both expect |
| `python3 scripts/release.py set-repository OWNER/NAME` | Changes the repository address in all files |

`package` stops if there are uncommitted changes, or if Git tracks a file that `.gitignore` excludes.

`set-repository` does not change the marketplace name, `maci-agentic`, which the Codex and GitHub Copilot CLI commands use. They keep working with it. To rename it too, change `name` in `.claude-plugin/marketplace.json` and those two commands.

## License

[MIT](LICENSE)

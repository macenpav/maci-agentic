# Cheems skills

Skills that make a coding agent talk like Cheems, the timid Shiba Inu from the Doge memes, without getting in the way of the work. They change the tone of chat messages, commits and pull requests. Code, documentation, commands and error messages stay in normal English, and serious news is stated plainly first.

| Skill | What it does |
|---|---|
| [cheems-talk](skills/cheems/cheems-talk/SKILL.md) | The Cheems personality and Doge/Cheems talk in chat |
| [cheems-git](skills/cheems/cheems-git/SKILL.md) | Applies cheems-talk to commits, branches and pull requests, so it needs cheems-talk too |
| [cheems-bonk](skills/cheems/cheems-bonk/SKILL.md) | The bonk meme, as picture and text or as text only |

The skills follow the open [Agent Skills](https://agentskills.io/specification) format, so any coding agent that supports it can use them.

## Examples

| Ask | What you get |
|---|---|
| "Use Cheems talk in this chat." | Replies such as "All 42 tests pass. I may have a cheemsburbger now." |
| "Commit this with a Cheems commit message." | A commit such as `fix: remady the login rediremct, much safe` |
| "Write a Cheems pull request description for this branch." | A clear description of the change, with a little "Such rows, wow." |
| "Bonk that slow loop." | "Bonk. This loop queries the database once per row. Go to horny jail, loop. One joined query remadies it." |

To use the style in a whole project, add a line such as "Use Cheems talk in chat, commits and pull requests" to the project's instructions. To stop it, tell the agent to talk normally.

## Settings

`cheems-bonk` has two settings: the bonk mode, which can be `text only`, and the source image. No meme picture is included, so bonks are text only until you add your own picture and set its path. The [skill](skills/cheems/cheems-bonk/SKILL.md) explains both.

## Installing

All three skills come together. Pick your tool:

| Tool | Install from this repository | Public listing |
|---|---|---|
| [Claude Code](#claude-code) | Yes | Planned, after review by Anthropic |
| [Codex](#codex) | Yes | Planned, after review by OpenAI |
| [GitHub Copilot CLI](#github-copilot-cli) | Yes | Planned, after review by the Awesome Copilot maintainers |
| [Gemini CLI](#gemini-cli) | Yes, as skills | Planned, automatic after the first public release |
| [Other agents, with npx](#other-agents-with-npx) | Yes | Automatic once people install it from a public repository |

There is no release and no listing yet. While this repository is private, the commands work only for people who have access to it and whose Git is signed in to GitHub.

### Claude Code

```
/plugin install cheems --marketplace macenpav/maci-agentic
```

### Codex

```sh
codex plugin marketplace add macenpav/maci-agentic
codex plugin add cheems@maci-agentic
```

### GitHub Copilot CLI

```sh
copilot plugin marketplace add macenpav/maci-agentic
copilot plugin install cheems@maci-agentic
```

### Gemini CLI

```sh
gemini skills install https://github.com/macenpav/maci-agentic --path skills/cheems
```

After the first release, they can also be installed as an extension, which Gemini CLI can update. Before that, the extension installs without any skills:

```sh
gemini extensions install https://github.com/macenpav/maci-agentic
```

Google has replaced Gemini CLI with Antigravity CLI for free and Google One accounts. For Antigravity CLI, use npx with `-a antigravity-cli`.

### Other agents, with npx

The [skills](https://github.com/vercel-labs/skills) installer needs Node.js. It supports Cursor and many other agents, and asks which ones to install for:

```sh
npx skills add macenpav/maci-agentic
```

The installer sends anonymous usage data, which is also how skills get listed on [skills.sh](https://skills.sh). Set `DISABLE_TELEMETRY=1` to turn that off.

### By hand

Agents do not look in `skills/` by themselves. Link or copy the skills into the folder your agent reads:

| Agent | Folder in a project |
|---|---|
| Codex, Cursor, Gemini CLI, GitHub Copilot | `.agents/skills/` |
| Claude Code | `.claude/skills/`, or `~/.claude/skills/` for all your projects |

For example, to link them for Claude Code instead of installing the plugin, run this in a clone of this repository:

```sh
mkdir -p ~/.claude/skills
ln -s "$PWD"/skills/cheems/* ~/.claude/skills/
```

Links follow later changes to this repository. To copy the skills instead, use `cp -R skills/cheems/*` with the same target folder.

## Privacy and security

The skills are plain text instructions. They contain no scripts, hooks or servers, and they collect and send no data. The script in `scripts/` is only for making releases, and no skill uses it. The only file they ask an agent to open is the picture set for `cheems-bonk`.

## Support

Report a problem, a question or a security concern in the [GitHub issues](https://github.com/macenpav/maci-agentic/issues).

## Releasing

The skills live only in `skills/`, in one folder per group. The Cheems skills are in `skills/cheems/`. The other files make them installable:

| File | Used by |
|---|---|
| `.claude-plugin/plugin.json` and `marketplace.json` | Claude Code, Codex and GitHub Copilot CLI |
| `gemini-extension.json` | Gemini CLI gallery and extension |

Gemini CLI extensions and OpenAI's portal expect each skill directly in `skills/`, so `scripts/release.py package` builds an archive with that layout for each of them.

Record every change under Unreleased in the [changelog](CHANGELOG.md). Until the first release, `plugin.json` has no version and `gemini-extension.json` has the placeholder `0.0.0`, because Gemini CLI requires one.

`scripts/release.py` keeps the version the same in both manifests and the changelog. It needs Python 3.9 or later. It changes local files only, and never commits, tags or publishes.

1. Set the version and move the Unreleased changes under it:

   ```sh
   python3 scripts/release.py prepare 0.1.0
   python3 scripts/release.py check
   ```

2. Review the changes and merge them through a pull request. For the first release, also update the Installing and Releasing sections of this file, which say that there is no release yet.
3. Build the archives from the merged `main`. They are written to `dist/`:

   ```sh
   python3 scripts/release.py package
   ```

4. Create a GitHub release from `main`, with the version as its tag, such as `v0.1.0`. Attach only `cheems-gemini-0.1.0.zip`: Gemini CLI installs the attached file when there is exactly one, and finds no skills otherwise.
5. Update the public listings:

   | Listing | What to do |
   |---|---|
   | [Claude directory](https://claude.com/docs/plugins/submit) | Submit the repository in the [developer portal](https://claude.ai/directory/manage). It must be public to be published. |
   | [OpenAI plugin directory](https://developers.openai.com/plugins/guides/submit-claude-plugin) | Upload `cheems-openai-0.1.0.zip` in the [plugin portal](https://platform.openai.com/plugins). It needs a verified identity. |
   | [Awesome Copilot](https://github.com/github/awesome-copilot/blob/main/CONTRIBUTING.md) | Open an issue with its external plugin form. The repository must be public, and the form asks for the version and its tag or commit. |
   | [Gemini CLI gallery](https://geminicli.com/docs/extensions/releasing/) | Add the topic `gemini-cli-extension` to the public repository once. The gallery checks tagged repositories every day. |
   | [skills.sh](https://skills.sh/docs/faq) | Nothing. Skills appear there when people install them with npx. |

To move the project to another repository, update every address in one step:

```sh
python3 scripts/release.py set-repository OWNER/NAME
```

## License

[MIT](LICENSE)

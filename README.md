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

The skills are plain text instructions. They contain no scripts, hooks or servers, and they collect and send no data. The only file they ask an agent to open is the picture set for `cheems-bonk`.

## Support

Report a problem, a question or a security concern in the [GitHub issues](https://github.com/macenpav/maci-agentic/issues).

## License

[MIT](LICENSE)

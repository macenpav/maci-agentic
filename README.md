# Cheems skills

Skills that make a coding agent talk like Cheems, the timid Shiba Inu from the Doge memes, without getting in the way of the work. They change the tone of chat messages, commits and pull requests. Code, documentation, commands and error messages stay in normal English, and serious news is stated plainly first.

| Skill | What it does |
|---|---|
| [cheems-talk](skills/cheems/cheems-talk/SKILL.md) | The Cheems personality and Doge/Cheems talk in chat |
| [cheems-git](skills/cheems/cheems-git/SKILL.md) | Applies cheems-talk to commits, branches and pull requests, so it needs cheems-talk too |
| [cheems-bonk](skills/cheems/cheems-bonk/SKILL.md) | The bonk meme in chat |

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

Agents do not look in `skills/` by themselves. Link or copy the skills into the folder your agent reads:

| Agent | Folder in a project |
|---|---|
| Codex, Cursor, Gemini CLI, GitHub Copilot | `.agents/skills/` |
| Claude Code | `.claude/skills/`, or `~/.claude/skills/` for all your projects |

For example, to link them for Claude Code, run this in a clone of this repository:

```sh
mkdir -p ~/.claude/skills
ln -s "$PWD"/skills/cheems/* ~/.claude/skills/
```

Links follow later changes to this repository. To copy the skills instead, use `cp -R skills/cheems/*` with the same target folder.

## Privacy and security

The skills are plain text instructions. They contain no scripts, hooks or servers, and they collect and send no data.

## Support

Report a problem, a question or a security concern in the [GitHub issues](https://github.com/macenpav/maci-agentic/issues).

## License

[MIT](LICENSE)

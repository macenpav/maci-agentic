# Cheems skills

Skills that make a coding agent talk like Cheems, the timid Shiba Inu from the Doge memes, without getting in the way of the work. They change the tone of chat messages, commits and pull requests. Code, documentation, commands and error messages stay in normal English, and serious news is stated plainly first.

| Skill | What it does |
|---|---|
| `cheems-talk` | The Cheems personality and Doge/Cheems talk in chat |
| `cheems-git` | Applies `cheems-talk` to commits, branches and pull requests |
| `cheems-bonk` | The bonk meme in chat |

All three skills use text only: no pictures and no emoji.

## Examples

| Ask | What you get |
|---|---|
| "Use Cheems talk in this chat." | Replies such as "All 42 tests pass. I may have a cheemsburbger now." |
| "Commit this with a Cheems commit message." | A commit such as `fix: remady the login rediremct, much safe` |
| "Write a Cheems pull request description for this branch." | A clear description of the change, with a little "Such rows, wow." |
| "Bonk that slow loop." | "Bonk. This loop queries the database once per row. Go to horny jail, loop. One joined query remadies it." |

To use the style in a whole project, add a line such as "Use Cheems talk in chat, commits and pull requests" to the project's instructions. To stop it, tell the agent to talk normally.

## Installing in Claude Code

```
/plugin install cheems --marketplace macenpav/maci-agentic
```

## Privacy and security

The skills are plain text instructions. They contain no scripts, hooks or servers, and they collect and send no data.

## Support

Report a problem, a question or a security concern in the [GitHub issues](https://github.com/macenpav/maci-agentic/issues). The [repository](https://github.com/macenpav/maci-agentic) has the source and how to install the skills in other agents.

## License

MIT

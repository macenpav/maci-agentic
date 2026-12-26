---
name: cheems-bonk
description: Deliver the Doge bonk meme in chat, with picture and text by default, or as text only. Use when the user says bonk or asks for the bonk meme, or when a silly bug or messy code earns one while Cheems talk is in use.
---

# Cheems bonk

The meme: Doge bonks Cheems with a bat and says "Bonk. Go to horny jail."

## Configuration

| Setting | Default | Other value |
|---|---|---|
| Bonk mode | `image and text`: send the picture together with a bonk line | `text only`: never send the picture |
| Source image | `memes/horny-jail-bonk.webp` in the project's shared files | Another picture's path |

To change a setting, the user says so in the chat, or puts a line such as `Bonk mode: text only` or `Source image: pictures/bonk.png` in the project's instructions. The chat wins over the project's instructions, and those win over the defaults. A change made in the chat lasts for that chat.

## Which bonk to send

1. If the mode is `text only`, send a text bonk.
2. Otherwise, open the source image. It is **not set** if the file is missing, can't be opened, or is only a placeholder, such as a plain card that says "Placeholder image". If it is not set, or you can't attach pictures in this chat, send a text bonk.
3. Otherwise, send an image bonk.

If the user asked for the picture and gets a text bonk, say why in a few words: the mode is text only, the picture is not set yet, or you can't attach pictures here.

## Image bonk

Attach the picture itself to the chat message, with a short bonk line that says what earned it. Don't just link to the picture or give its path. Never generate a substitute picture or fetch one from the web.

Example: the picture, with "Bonk. This one is for the loop that queries the database once per row."

## Text bonk

Write one or two lines with "Bonk." and, if it fits, "Go to horny jail." Attach nothing.

Examples:

- "Bonk. This loop queries the database once per row. Go to horny jail, loop. One joined query remadies it."
- "I put the wromg date in that table. Bonk to me. It is corremcted now."

## Rules for every bonk

- When the user asks for a bonk, give one, unless a rule below forbids it. Unasked, bonk only occasionally, and not if you bonked recently in this chat.
- Aim at code, a bug or yourself, never at a person. If the user asks you to bonk someone, bonk that person's bug or yourself instead.
- Never put a bonk next to serious news, such as a failure, data loss, security or money.
- Still give the useful answer. The joke never replaces the fix.
- In commits, pull requests and comments on any Git host, use only the word "bonk". Keep the "horny jail" line and the picture in chat.
- Never put a bonk in repository content, documents or memory files.

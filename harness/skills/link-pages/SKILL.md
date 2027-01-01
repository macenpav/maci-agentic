---
name: link-pages
description: Choose the right kind of link and keep links working when pages move or the site is built for another address. Use when adding, changing or reviewing links in documentation.
---

# Link pages

| Target | Link |
|---|---|
| Page on this site | The source file, with a relative path or the site tool's page reference |
| Section of a page | An explicit label, if the tool has labels. A link made from the heading's text breaks when the heading changes |
| Another documentation project on the same site | The tool's checked reference between projects. Never the other project's source file |
| One fixed version of a page | Only where the reader needs that version. Otherwise link to the newest |
| Another website | The full address, and the most stable page that answers the question |

## Rules

- Never write the site's own address into a page. The same source must work on a local build, a test server and the public site.
- Use only project keys and labels that exist. Look them up. Never invent one.
- Say in the link text what the reader will find, not "here".
- Link to the page that owns a fact instead of repeating the fact.
- Before you rename or remove a heading, label or page, search the whole project for links to it, including notebooks and settings, and change them in the same task.

## Check

A link between pages must be proven by the build or a link checker on the finished site. This includes the part after `#`. Report a broken link on your own site as a failure.

Other websites can be down for a while. Report a broken external link, but do not block the work for it unless this change added it.

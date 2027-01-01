---
name: organize-pages
description: Add, move, rename or remove documentation pages and images without losing them from the navigation. Use when a change creates, moves or deletes a page or an asset.
---

# Organize pages

## Add a page

1. Put it in the folder of its subject.
2. Add it to the navigation. If the section's index page also lists its pages by hand, add it there too.
3. If a page is left out of the navigation on purpose, mark it the way the site tool expects.

## Move or rename a page

1. Search the whole project for the old name: navigation, links, notebooks, settings, scripts and tests.
2. Change all of them in the same task.
3. If the page was already published, keep the old address working with a redirect. If the project has no way to do that, ask the owner.

## Remove a page

Check what links to it and where its readers should go instead. Then treat its address as in a move. Remove images that no other page uses.

## Images and other files

- Keep them in the project's asset folder, sorted by section, and refer to them the way the other pages do.
- Use a compressed image that is no larger than the page needs. Ask the owner before adding one over 2 MB, unless the project sets another limit.
- Give every image a text that says what it shows.
- If the project keeps binary files in Git LFS, check with `git lfs status` that a new file is covered.

## Shared pages

Start pages, overviews and indexes belong to everybody. Change only the lines that your page needs. Never edit a generated page: change its source and run the generator, or ask for a task if that is outside your paths.

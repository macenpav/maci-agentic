---
name: write-myst
description: Syntax for MyST Markdown pages in a Sphinx site, and how to convert reStructuredText to it. Use when writing, converting or reviewing .md pages or notebook text that Sphinx builds.
---

# Write MyST Markdown

| Need | Write |
|---|---|
| Note, tip or warning | A fenced directive such as ```` ```{note} ````. Use `:::{note}` when it contains other blocks. Not `> [!NOTE]` and not HTML |
| Link to a page | `[text](../folder/page.md)`, or `[](page.md)` to use the page's title |
| Label a section | `(my-label)=` on the line above the heading |
| Link to a label | `[text](my-label)` or `` {ref}`text <my-label>` `` |
| Link to another Sphinx project | `` {external+KEY:doc}`text <page>` `` or `` {external+KEY:ref}`text <label>` ``, with a `KEY` from `intersphinx_mapping` |
| Image | `![what it shows](path)`, or ```` ```{figure} path ```` when it has a caption |
| Page outside the navigation | `orphan: true` in the front matter |
| Plain web address | `<https://example.com>` |

- Every page is in a `toctree` or marked as an orphan. When the `toctree` is hidden and the index page lists its pages by hand, change both.
- `:::` needs the `colon_fence` extension, and links to headings such as `page.md#section` need `myst_heading_anchors`. Check `conf.py` before you use them.
- When blocks are nested, the outer fence has more colons or backticks than the inner one.
- Headings go down one level at a time.

To convert a page from reStructuredText, follow [convert.md](convert.md).

---
name: draw-diagrams
description: Write Mermaid diagrams that are accessible, easy to review and consistent across a site. Use when adding, changing or reviewing a diagram in documentation.
---

# Draw diagrams

Draw a diagram when the reader has to see how parts connect or in what order things happen. Otherwise a list or table is better.

## Source

```text
flowchart LR
    accTitle: How a request is answered
    accDescr: The app asks the server, which reads the database and returns the result.

    app["App"] -->|"request"| server["Server"]
    server --> database[("Database")]
```

- Start with the diagram type, then `accTitle` and a one-line `accDescr` that states the facts shown, for readers who cannot see the diagram.
- Put every label in double quotes and break lines with `<br/>`.
- Keep labels short. Explain in the text below the diagram.
- Show only facts from your sources, as in the rest of the page.

## Look

- Colours, fonts and spacing come from the project's one theme. Do not use `style`, `classDef`, `linkStyle` or an `init` block in a single diagram.
- If a diagram is hard to read, first remove or regroup content, or split it. If the theme is the problem, ask for a task for the Builder.

## Files

- Commit the source of the diagram. Do not commit the rendered picture if the build makes it.
- A diagram that several pages use lives in one file that they all include.

## Check

Build the page with the project's own renderer and look at the result: no overlapping labels, no cut text, readable at the width of the page. If no renderer is available, report the check as "not run". Do not send the source to an online renderer.

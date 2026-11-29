---
name: markdown-to-pdf
description: Render a local Markdown document as a shareable PDF using the user's `mdtopdf` wrapper around Quarto and Typst. Use when asked to convert a `.md` file, such as a status report or meeting note, to PDF; especially when Obsidian-style callouts, wikilinks, image embeds, or relative assets may be present.
---

# Markdown to PDF

Use the existing `mdtopdf` command. It preprocesses Markdown, including supported Obsidian syntax, then renders with Quarto and Typst. Do not replace this path with a generic Pandoc, LaTeX, or direct Quarto invocation.

## Render

1. Confirm the input is a local Markdown file and choose its desired output path. Unless asked otherwise, place the PDF beside the Markdown file with the same basename.
2. Run:

   ```bash
   mdtopdf input.md
   ```

   Or use an explicit destination:

   ```bash
   mdtopdf -o report.pdf input.md
   ```

   `md2pdf` is an interactive-shell alias for `mdtopdf`; prefer the command name in non-interactive execution.

3. Check that the requested PDF was created. When layout or sharing quality matters, render or inspect the PDF before delivering it.

Keep the source Markdown unchanged unless the user specifically requests edits. Let the wrapper's errors identify missing Quarto or rendering failures; report them clearly rather than silently substituting another converter.

---
name: ipynb-inspector
description: Read-only Jupyter notebook inspection for Codex. Use when the user asks to inspect, understand, summarize, search, or extract context from `.ipynb` notebooks; when Codex needs to identify notebook imports/includes, cell structure, outputs, or specific cell source; or when notebook context is needed before making changes in plaintext files. This skill is for safe notebook reading only and must not be used to edit notebooks.
---

# IPYNB Inspector

## Core Rule

Never write, patch, format, or otherwise mutate `.ipynb` files. Treat notebooks as user-managed JSON artifacts. Use this skill only to read notebook context, then make implementation changes in plaintext files such as `.jl`, `.md`, tests, or config files.

## Tool

Use `scripts/nbinspect` relative to this skill's `SKILL.md`. If the executable is missing, build it from the bundled source with Go 1.22 or newer. Set `skill_dir` to the absolute path of the installed skill directory. For a standard Codex user install, run:

```bash
skill_dir="$HOME/.agents/skills/ipynb-inspector"
(cd "$skill_dir/scripts/nbinspect-src" && go build -o ../nbinspect .)
```

Run the executable from the notebook's working directory. The CLI opens notebooks read-only and never writes files.

## Workflow

1. Start with `summary` to understand notebook size, cell types, first lines, and output counts.
2. Use `imports` to find `using`, `import`, `include`, `Revise`, and path-loading lines.
3. Use `cell` only for specific cells whose full source is needed.
4. Use `find` to locate terms, functions, parameters, or equations in cell sources.
5. Use `outputs` only when output presence, MIME types, errors, or plot-heavy cells matter.
6. Keep notebook edits out of scope. If behavior needs to change, modify imported plaintext files and tell the user which notebook cell should be rerun or manually adjusted.

## Commands

```bash
nbinspect summary <path.ipynb>
nbinspect imports <path.ipynb>
nbinspect cell <path.ipynb> <index>
nbinspect find <path.ipynb> <pattern>
nbinspect outputs <path.ipynb>
```

Useful flags:

```bash
--max-cells N   # cap listed cells/output rows; 0 means no limit
--snippet N     # cap snippet length
--force         # allow non-.ipynb paths only when intentionally inspecting notebook-like JSON
```

## Output Discipline

Prefer compact summaries over full cell dumps. Do not paste large notebook outputs into the conversation. When a notebook is large, inspect only the cells needed to identify the relevant imported `.jl` files or user-facing notebook entry points.

---
name: core-memory-bank
description: >-
  Hazarski rečnik static graph viewer — read ALL files in .cursor/memory/ at
  the start of each task (project_brief, product_context, tech_context,
  system_patterns, active_context, progress). Use when working in this repo
  on docs/, data JSON, or .cursor config.
---

# Cursor memory bank (Hazarski rečnik)

Memory resets between sessions. Read **every** file in `.cursor/memory/` at the start of **every** non-trivial task.

## Memory bank structure

```mermaid
flowchart TD
    PB[project_brief.md] --> PC[product_context.md]
    PB --> SP[system_patterns.md]
    PB --> TC[tech_context.md]
    PC --> AC[active_context.md]
    SP --> AC
    TC --> AC
    AC --> P[progress.md]
```

### Core files

| File | Purpose |
|------|---------|
| `project_brief.md` | Scope: static 3D graph, three path layers, no backend |
| `product_context.md` | UX: colors, bridges, Lovci snova, interactions |
| `tech_context.md` | `docs/`, 3d-force-graph, local server, file roles |
| `system_patterns.md` | Data layers, slugs, notes notation, graph shapes |
| `active_context.md` | Current focus and next steps |
| `progress.md` | Done / not done / limitations |

## Workflows

**Plan:** Read memory → verify against `docs/` → propose approach.

**Act:** Read memory → implement → update `active_context.md` and `progress.md` when state changes materially.

**User says "update memory bank":** Re-read and refresh all six files.

## Project intelligence

Learned patterns belong in `.cursor/rules/` (workflow, viewer-ui, book-data). Memory bank is **facts and status**; rules are **how to edit**.
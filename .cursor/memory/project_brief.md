# Project brief

**Hazarski rečnik** (Milorad Pavić) interactive graph for portfolio and readers.

## Core idea

The lexicon is a **network**, not a sequence. The visual should make that obvious at a glance.

## Deliverable

One **static** site (GitHub Pages from `docs/`): a beautiful, user-friendly HTML viewer with a 3D force-directed graph.

## Three layers of meaning

1. **Full book** - every entry and how entries name each other (from `links.json` + `structure.json`).
2. **Author path** - one reading order through the graph (from `my-path.md` / `graph.json`).
3. **Visitor path** - pick entries in order in the browser; draw the path client-side; **no accounts, no server storage**.

## Session model

- Live session only for visitor paths.
- **Downloads:** PNG of the 3D view; small JSON of reading order (re-upload to restore).

## Constraints

- No backend, database, or build step unless explicitly requested.
- Do not reproduce the book's prose in the repo (titles, slugs, structure only).
- PDF is local reference for extraction; symbol-perfect cross-references are not recoverable from the current PDF text layer.
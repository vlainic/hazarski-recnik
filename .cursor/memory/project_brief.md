# Project brief

**Hazarski rečnik** (Milorad Pavić) interactive graph for portfolio and readers.

## Core idea

The lexicon is a **network**, not a sequence. The visual should make that obvious at a glance.

## Deliverable

A **static** site (no backend). Full-book graphs live at the **repo root**; JSON and the notes prototype live in `docs/`.

Three full-book views of the same `links.json` + `structure.json` graph:

1. **3D** — [`index3D.html`](../../index3D.html) (galaxy / particles).
2. **2D ReGraph** — [`index2Dr.html`](../../index2Dr.html) (dark chart, neighbor ghost).
3. **2D Altair** — [`index2Da.html`](../../index2Da.html) (dark chart, directed gray arrows, six layouts; Krug = book-order slots).

Plus a legacy notes prototype: [`docs/index.html`](../../docs/index.html) (`graph.json` only).

GitHub Pages was originally planned from `docs/`; the full-book HTML is currently at root, so Pages folder must match that layout if deployed.

## Three layers of meaning

1. **Full book** — every entry and how entries name each other (from `links.json` + `structure.json`). This layer is what the three viewers show.
2. **Author path** — one reading order through the graph (from `my-path.md` / `graph.json`). Not overlaid on the full-book viewers yet.
3. **Visitor path** — pick entries in order in the browser; draw the path client-side; **no accounts, no server storage**. Not built yet.

## Session model

- Live session only for visitor paths (when implemented).
- **Downloads (planned):** PNG of the view; small JSON of reading order (re-upload to restore).

## Constraints

- No backend, database, or build step unless explicitly requested.
- Do not reproduce the book's prose in the repo (titles, slugs, structure only).
- PDF is local reference for extraction; symbol-perfect cross-references are not recoverable from the current PDF text layer.

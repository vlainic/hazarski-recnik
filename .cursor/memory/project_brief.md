# Project brief

**Hazarski rečnik** (Milorad Pavić) interactive graph for portfolio and readers.

## Core idea

The lexicon is a **network**, not a sequence. The visual should make that obvious at a glance.

## Deliverable

A **static** site (no backend). Full-book graphs live at the **repo root**; JSON and the notes prototype live in `docs/`.

Three full-book views of the same `links.json` + `structure.json` graph:

1. **3D flexible** — [`index3D.html`](../../index3D.html) (Shape Galaxy / Sphere × Rule, same controls and Draw Reading Path as 2D; particles on links).
2. **2D ReGraph** — [`index2Dr.html`](../../index2Dr.html) (dark chart, neighbor ghost, draggable nodes, Altair-matched layouts + Draw Reading Path).
3. **2D Altair** — [`index2Da.html`](../../index2Da.html) (dark chart, directed gray arrows, nine layouts incl. Swimlane / Sugiyama / Arc slot views; Krug = book-order slots; Draw Reading Path panel with Vlainic preset and custom indent).

Plus a legacy notes prototype: [`docs/index.html`](../../docs/index.html) (`graph.json` only).

GitHub Pages was originally planned from `docs/`; the full-book HTML is currently at root, so Pages folder must match that layout if deployed.

## Three layers of meaning

1. **Full book** — every entry and how entries name each other (from `links.json` + `structure.json`). This layer is what the three viewers show.
2. **Author path** — one reading order through the graph. Sources: `my-path-mermaid.md` → `vlainic-path.json` (Vlainic preset on `index2Da.html` and `index2Dr.html`); `my-path.md` → `graph.json` (notes proto only). Not overlaid on the 3D viewer yet.
3. **Visitor path** — pick entries in order in the browser; draw the path client-side; **no accounts, no server storage**. Partly built: **Draw Reading Path** on `index2Da.html`, `index2Dr.html`, and `index3D.html` (order presets, Path/Unused lists, reorder, custom indent). No JSON save/load or PNG yet.

## Session model

- Live session only for visitor paths.
- **Downloads (planned):** PNG of the view; small JSON of reading order (re-upload to restore).

## Constraints

- No backend, database, or build step unless explicitly requested.
- Do not reproduce the book's prose in the repo (titles, slugs, structure only).
- PDF is local reference for extraction; symbol-perfect cross-references are not recoverable from the current PDF text layer.

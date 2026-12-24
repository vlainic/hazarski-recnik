# System patterns

## Data layers (do not mix)

```text
structure.json       →  metadata (pages, titles, sections)
links.json           →  full-book directed edges (by section + slug)
my-path.md           →  parse_hazrec.py            →  graph.json          →  notes proto (docs/index.html)
my-path-mermaid.md   →  parse_vlainic_path.py      →  vlainic-path.json   →  Altair + ReGraph "Vlainic path" preset
```

`map.json` is an intermediate full export; prefer `links.json` for the whole book.

## Section keys

- `intro`, `crvena`, `zelena`, `zuta`, `appendix`
- Slugs: `ateh`, `kagan`, `mokadasa-al-safer`, `appendix_I`, `veridbeni-ugovor-koena`, etc.
- Same entity in multiple books: **one merged node** in non-circular Altair, ReGraph, and 3D Force / Spring / Spectral / Kamada; `structure.json` lists `crvena:ateh`, `zelena:ateh`, … **Exception:** slot layouts (Altair Krug / Swimlane / Sugiyama / Arc / Shells, ReGraph the same, 3D Swimlane / Sugiyama / Arc / Shells) expand to one node per book index slot (`id@crvena`, etc.). In 3D, entries in all three books collapse to a single hub `entity@allThree` at the core; `resolveSlotId` maps old `entity@book` ids (Vlainic path) onto it.
- Sub-pieces of an entry can be their own slug when they are a distinct index-level block. Example: `veridbeni-ugovor-koena` (yellow book, pages 192–194) was split out of Ateh (pages 189–191).

## Full-book graph (shared by the three viewers)

Each of `index3D.html`, `index2Dr.html`, `index2Da.html` builds the same graph in page JS:

1. Collect slugs from `links.json` plus titles/kinds from `structure.json`.
2. Merge appearances into one node per slug; drop empty redirect entities (e.g. Grgur with no links).
3. Directed edges = mention lists; skip self-links. Record reverse pairs for curvature / threads.
4. **Kind:** `crvena` / `zelena` / `zuta` from a single home book; `allThree` if in `same_entity_in_several_books` or three books; `dual` if two books or slug `mokadasa-al-safer`; `intro`; `appendix` (`appendix_I`, `appendix_II`, `zavrsna_napomena`).
5. Node `degree` = incident directed edges (used for size).

Expect ~38 merged nodes; ~184 mention links from `links.json`, plus sequential edges along `bookOrder` in Altair JS. Krug displays more graph nodes (slots). Link records keep **section** key for circular remapping.

## Notes notation (`my-path.md`, graph only)

| Symbol | Meaning |
|--------|---------|
| `÷` `(` `×` | Entity's book: Christian / Islamic / Judaic |
| `§` | Shared across all three books |
| `1.1.2.1)` | Tree address (reading structure); **tree parent** = tail of nearest ancestor line's `>` chain (not the line head) |
| `1.1.2.1×)` | Same numeric stem as `1.1.2.1(` but a **distinct** tree key (alternate book branch) |
| `>` | Cross-reference edge |
| `->` | Mentioned but not read (e.g. `[A1]`) |
| `\|` | Unlinked entries on one line |
| `{Name}` | Ubiquitous / comment entity (e.g. Lovci Snova) |
| `A1:` `A2:` | Annexes outside the three books |

Edge types in `graph.json`: `tree`, reference types, `cross` flag for cross-book.

## Vlainic path (`my-path-mermaid.md`)

- **Source of truth** for the Vlainic preset order, `parent` hops, indent, and start/end marks in `index2Da.html`, `index2Dr.html`, and `index3D.html` (3D shows the order and hops only; no marks). `my-path.md` does not drive the path.
- Syntax: `-->` = chain; `&` = fork; `[1']` / `[1"]` (and `[2]`…`[8"]`) are **start/end marks** on the first/last node of that span; `[...]` markers are stripped from names. One graph per `## Tree N` block, emitted in **DFS preorder** so each branch's children stay directly below it.
- **`depth`** (padding): roots start at 0; a child steps in (+1) when its parent forks (`>1` children) or has siblings; unbranched chains stay flat.
- `vlainic-path.json` shape: `{ "steps": [{ id, depth, parent, mark? }], "slotIds": [...] }`. The viewer reads `steps` first, then falls back to `slotIds` at depth 0.

## Draw Reading Path rules (`index2Da.html` and `index2Dr.html`, formerly "Tvoj put")

UI: heading/toggle `drawReadingPath*` IDs, `initDrawReadingPathPanel()`, i18n `T.drawReadingPath` / `T.modeDrawReadingPath` (SR "Nacrtaj put čitanja"). Graph/path state still uses `pathIds`, `pathMode`, etc.

- Order modes: **Empty** and **Custom** are editable; **Book order** and **Vlainic path** are locked.
- Lists: whole-row SortableJS drag between Path and Unused (grip is visual only). Path and Unused heights use flex `(count + 1)` with a 96px minimum each.
- Custom depth is stored in `customPathMeta` (`{ depth, parent }` per slot). Parents come from order + depth: a row's parent is the nearest earlier row at `depth - 1`. Depth is clamped to `prev.depth + 1`.
- Indent gesture: horizontal drag on a Path row (about 4px sideways to start, 8px per level). Preview is local to the row; commit on pointerup.
- Hops: flat Custom uses consecutive `i → i+1`. Any indented row, and Vlainic, use parent → child.
- Graph overlay: existing hops thicken to 3×. Path hops missing from `links.json` / reading-order chain draw as dashed 0.7 / 2× arrows (`pathGhost`).

## Graph JSON shapes

**Personal (`graph.json`):** nodes with `id`, `group`, `degree`, `appears_in`, etc.; links with `type`, `cross`.

**Full book:** derived in the viewer as above; mark cross-book when source section ≠ target's home section (used more in 3D threads / future toggles than in Altair).

## UI architecture

- Full-viewport canvas `#g`; left panel `#ui` (legend, raspored, razmak, Ponovo, selection).
- Right panel `#drawReadingPathPanel` (Altair + ReGraph): Draw Reading Path, order select, Path and Unused lists.
- Serbian copy; mode line states which chart (Cela knjiga · 2D · Altair mreža, etc.).
- Layouts pin nodes (`fx`/`fy` or 3D coords) then reheat forces; isolated nodes must stay anchored.
- 3D flexible: default spheres + hairline links (`linkWidth` 0, `linkOpacity` 1, grey `rgba` color) + `linkDirectionalParticles`; selected and path links use endpoint/white color and `linkDirectionalParticleWidth` 2× / 3×; path ghosts via `linkThreeObject` (`THREE.LineDashedMaterial`); ESM Three pinned via `?deps=three@0.188.0`.
- 2D ReGraph: same pinned layouts and path panel as Altair; gray web without arrows; custom canvas for dual/slot split discs; fade non-neighbors on click; nodes draggable with pin-on-drop; Swimlane/Sugiyama book-rects cached from layout positions (static while dragging); refresh icon after small drag on layouts that normally hide it.
- 2D Altair: fixed layouts (precompute `x`/`y`, pin `fx`/`fy`, null d3 forces); `nodeLabel` tooltips; gray links; `linkCurvature` ± ~0.28 on mutual pairs on Krug/Ljuske/force; **Arc, Swimlane, Sugiyama**: straight only for same-book adjacent slots, else distance-based arc bow; link width and arrow size × `spacingRatio()` (Razmak); selection ring only; circular slot expansion + `makeCircularLinks()` for Krug, Ljuske, Swimlane, Sugiyama, Arc. **Sugiyama** uses the five book sections as ranks (vertical columns), dummy nodes on cross-rank skips, and barycenter sweeps to reorder within each book. Vlainic start/end marks are drawn as black text centered in the disc.

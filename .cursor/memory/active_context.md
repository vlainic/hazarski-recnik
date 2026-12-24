# Active context

**Last focus:** `index2Da.html` **Draw Reading Path** panel (formerly "Tvoj put"; SR "Nacrtaj put čitanja"): Vlainic preset from `my-path-mermaid.md`, custom indent by horizontal drag, whole-row reorder, Path/Unused split by count+1 with a 96px floor, black start/end marks inside Vlainic discs. Also: Arc/Swimlane/Sugiyama straight-only-between-same-book-neighbors link rule, and Razmak scales link width + arrow size. English default, `?lang=sr`.

## Current state

- **3D flexible:** [`index3D.html`](../../index3D.html) — English default (`?lang=sr` for Serbian Latin: `3D fleksibilno`). Galaxy / Force / By books; particles; ESM `3d-force-graph` + `three@0.181.0`.
- **2D flexible:** [`index2Dr.html`](../../index2Dr.html) — English default (`?lang=sr`: `2D fleksibilno`). Dark `force-graph`, neighbor ghost on click, Organic / By books / Radial. Cross-links keep `lang`.
- **2D fixed:** [`index2Da.html`](../../index2Da.html) — English default; Serbian Latin via `?lang=sr` (`2D fiksno`). Dark canvas (`#1a1b22`), **`nodeLabel` tooltips** (no canvas labels), selection/hover ring; **Show Nodes** checkbox on the Layout row (default on): when off, every node is a uniform circle at half the smallest degree radius and Vlainic marks are hidden; node radius scales inversely with **Razmak** (`90 / spacing`, default 90 → ratio 1; larger spacing → smaller circles); **gray links** `rgba(128,128,128,0.5)`, width **0.35** × `spacingRatio()`; **selected node's links** white `#ffffff`, width **0.7** × ratio; arrow length per link (`linkDirectionalArrowLengthFor`, 0 when chord < 8px × ratio, cap 2.5 × ratio), rel pos 0.88; so higher Razmak gives thinner strokes and smaller heads, matching the discs; mutual curvature off when nodes < 32px apart; **no** `.linkOpacity()` (invalid on 2D `force-graph`). Layouts: Circle / Shells / **Swimlane** (5 horizontal book lanes, nodes left-aligned) / **Sugiyama** (book ranks: intro / Red / Green / Yellow / appendices as vertical columns, top-aligned; dummy long edges + barycenter reorder within each book to cut crossings) / **Arc** (vertical book-order queue; straight only between same-book adjacent slots, else distance-based arc) / Force / Spring / Spectral / Kamada–Kawai (one language, no mixed brackets); Swimlane, Sugiyama, and Arc use the same **slot** graph as Krug (multi-book entries repeated). Pinned nodes, forces nulled; `zoomToFit` on layout change. After Sila / Opruga / Spektralni / Kamada: `separateNodePositions` pushes overlapping discs apart (`gap = (rₐ+rᵦ)/2`).
- **Krug i Ljuske:** one **slot per structure index** (`entity@book`); tri-knjige → 3 nodes; dve knjige → 2 nodes; section-mapped links + reading-order chain. **Ljuske:** angles cached (key includes **Min. ugao** 5–20°, default 15); pass 1 + pass 2 slide; Razmak scales radii. **Ponovo** = refresh icon on Razmak row (Sila, Opruga only); hidden on Krug, Ljuske, Spektralni, Kamada–Kawai; clear selection = click background.
- **Other layouts:** one merged node per slug (as before). **Sila / Opruga:** same node weights on links — Sila multiplies d3 link strength; Opruga multiplies attraction `(d²/k) × weight(a)×weight(b)` (intro 0.5, one book 1, dual 2, allThree 3).
- Graph build adds **reading-order** edges along deduped `bookOrder`; stat link count is above raw mention count.
- Display titles: **Uvod**, **Prilog 1/2**, **Napomena** for front/back matter slugs (`SHORT_TITLES`).
- Cross-links: each full-book page points at the other two.
- **Draw Reading Path (Altair only):** right panel with Order = Empty / Book order / Vlainic path / Custom. Path and Unused are SortableJS lists with whole-row drag (grip is visual only). Empty and Custom are editable; Book order and Vlainic are locked. Path and Unused split height by **(count + 1)** each, with a **96px** minimum per list.
- **Custom indent:** horizontal drag on a Path row (about 4px sideways to start, 8px per level). Preview is live on that row only; depth, parents, hops, and graph update on pointerup. Parent = nearest shallower row above. Flat Custom uses consecutive hops; any indent switches to parent→child.
- **Path overlay:** existing directed hops thicken to 3× (width 1.05); path hops missing from `links.json` get **dashed 0.7 / 2×** arrows (`pathGhost`, `linkLineDash`).
- **Vlainic marks:** `[1']`…`[8"]` from `my-path-mermaid.md` drawn as black text centered in the node disc (Krug / slot mode) and as a small label on the Path row. Shown only in Vlainic mode.
- **Veridbeni ugovor Koena** is its own yellow-book slug `veridbeni-ugovor-koena` (pages 192–194); Ateh is pages 189–191. Mention edges: Ateh → Veridbeni; Veridbeni → Koen, Lukarević, Lovci, Brankovic; Koen → Veridbeni.
- [`docs/index.html`](../../docs/index.html) — notes prototype (`graph.json`).
- Serve from **repo root** with `python3 -m http.server`. Use `python3`, not `python`.
- Rules: **agent-approach** (simple first, ask before long loops). `index2Dr.html` unchanged when editing Altair.

## Next priorities

1. **Moj put** overlay on a full-book viewer.
2. **Draw Reading Path** — path JSON download/upload + PNG export (list, reorder, indent, and Vlainic preset on Altair done).
3. Root `index.html` / Pages folder if published.
4. Lovci snova distinct styling if given a dedicated slug.
5. Circular-only polish if needed (e.g. sidebar-aware framing).

## Reference

- `docs/claude-chat.md`, `docs/my-path.md`, `docs/my-path-mermaid.md`
- Altair drawing metaphor: [Panopticon Network Graph](https://help.altair.com/2023.2/panopticon/vizguide/Visualization_Guide/Network_Graph.htm) (implementation is `force-graph`, not Vega)

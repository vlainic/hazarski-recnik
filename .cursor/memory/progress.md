# Progress

## Done

- [x] Book structure → `structure.json`.
- [x] Name-based link map → `links.json`.
- [x] `veridbeni-ugovor-koena` split out of Ateh (structure + links).
- [x] Author notes → `parse_hazrec.py` → `graph.json` (wired only in `docs/index.html`, not on full-book pages).
- [x] **Full-book 3D viewer** → `index3D.html`.
- [x] **2D ReGraph-style viewer** → `index2Dr.html` (dark force-graph, neighbor ghost; Altair-matched layouts + Draw Reading Path; node drag + refresh-after-move).
- [x] **2D Altair-style viewer** → `index2Da.html`: dark UI; nine layouts (incl. **Swimlane** left-aligned lanes, **Sugiyama** book-rank vertical columns with within-book crossing reorder, **Arc** book-order slot layouts); tooltips; gray thin arrows; mutual-link curvature; degree-sized nodes; reading-order chain edges; **circular multi-slot** tri/dual nodes; short uvod/prilog titles.
- [x] **ReGraph (2D flexible) fixes**, 2026-12-24: removed invalid `.nodeOpacity()` / `.linkOpacity()` that left the canvas blank; neighbor ghost via `globalAlpha` + `LINK_GHOST`; refresh icon shows after total drag ≥ 4px on hidden-refresh layouts; Swimlane/Sugiyama lane rects no longer stretch during drag.
- [x] **English default + Serbian Latin** (`?lang=sr`) on `index2Da.html`, `index2Dr.html`, `index3D.html`; language kept on cross-links.
- [x] Altair: Ljuske min-angle slider (5–20°); refresh icon only where useful; selected-node links white at 2× width.
- [x] Altair: **Show Nodes** checkbox (default on) on the Layout row; unchecked shrinks every node to half the smallest radius and hides disc marks.
- [x] Altair: node radius scales inversely with **Razmak** (`90 / spacing`; default 90 keeps ratio 1; larger spacing → smaller circles).
- [x] **Draw Reading Path** (formerly "Tvoj put") on `index2Da.html` and `index2Dr.html`: right panel, Order = Empty / Book order / Vlainic path / Custom, Path + Unused lists with SortableJS whole-row drag, count+1 height split with 96px minimum.
- [x] Altair: Arc / Swimlane / Sugiyama links straight only between same-book adjacent slots; everything else uses arc bow (`sameBookNeighborLink` in `linkCurvature`).
- [x] Altair: link width and arrow size scale with Razmak (`spacingRatio()`), same as node discs.
- [x] Altair: layout menu order Circle → Swimlane → Sugiyama → Arc → Shells → Force → …
- [x] **Vlainic path preset**: `parse_vlainic_path.py` reads `my-path-mermaid.md` → `vlainic-path.json` (DFS order, fork-only indent, parent hops, start/end marks). Viewer shows indent, parent→child hops, and black marks inside discs.
- [x] **Path overlay**: existing hops 3×; missing hops as dashed 0.7 / 2× ghost arrows.
- [x] **Custom indent** by horizontal drag on Path rows; commits on release; parents and hops follow depth.
- [x] **3D flexible parity** (`index3D.html`), 2026-12-24: Shape Galaxy / Sphere × 8 rules (Swimlane, Sugiyama, Arc, Shells, Force, Spring, Spectral, Kamada–Kawai); Show Nodes; Spacing + Refresh icon rules; axis legend (EN/SR); click selection with camera fly-to; drag pins + refresh after move; Draw Reading Path panel and 3D path overlay.
- [x] **Longest chain + largest tree presets** (mention-only): Draw Reading Path Order adds Longest chain (`tsp/tsp-path-intro.json`, 27 slots) and Largest tree (`tsp/tree-dfs.json`, 38 slots) on all three viewers.
- [x] **3D blank canvas fix:** `three@0.181.0` made `three-forcegraph@1.44.6` throw on `getMatrixAt(...).setPosition` every frame; pinned `three@0.188.0`.
- [x] **3D three-book hub:** entries in all three books are one white node at the core (`entity@allThree`); `resolveSlotId` maps old `entity@book` ids (Vlainic path) onto it.
- [x] **3D Vlainic tree marks removed** (path list and node sprites). Step numbers in the path list stay.
- [x] **Legend:** intro + appendices combined into one "Introduction and appendices" row (`meta`, `#8aa8c8`) on `index2Dr.html` and `index3D.html`, matching `index2Da.html`.
- [x] Cursor memory / rules / skills (incl. **agent-approach**, dark Altair in `viewer-ui`).

## Not done

- [ ] Overlay **moj put** on a full-book graph.
- [ ] Visitor path JSON download/upload + PNG export.
- [ ] Root `index.html` / GitHub Pages folder aligned with the three viewers.
- [ ] Symbol-accurate cross-references (PDF symbols largely absent).
- [ ] Lovci snova as dedicated ubiquitous node in full-book graph.
- [ ] Custom path save/load (only in-memory today).
- [ ] Rule `book-data.mdc` still describes `my-path.md` as the Vlainic source; update it to `my-path-mermaid.md`.

## Known limitations

- Links are text **mentions**, not printed cross symbols.
- "Hazari" excluded as link target in `links.json`.
- Empty redirect slugs omitted so they do not fly off force layouts.
- `map.json` legacy only.
- Non-circular Altair layouts can be dense; use Razmak / zoom.
- Circular layout shows **more nodes** than merged count (~slots along book index).
- Vlainic path and Custom are on Altair, ReGraph, and 3D. 3D has no Vlainic tree marks (removed on request).
- 3D link thickness is always hairline; emphasis comes from color and traveling sphere size.
- 3D visual checks were headless smoke tests plus `node --check`; the user does the visual review.
- Horizontal indent is a short sideways drag; it can feel tight on touch screens.
- `python` may be missing; use `python3`. A server whose cwd is `docs/` will 404 the root HTML pages.

# Active context

**Last focus:** `index2Da.html` — dark Altair 2D viewer: six fixed layouts, gray thin directed links, circular multi-slot book positions, short front/back matter titles.

## Current state

- **3D:** [`index3D.html`](../../index3D.html) — English default (`?lang=sr` for Serbian Latin). Galaxy / Force / By books; particles; ESM `3d-force-graph` + `three@0.181.0`.
- **2D ReGraph:** [`index2Dr.html`](../../index2Dr.html) — English default (`?lang=sr`). Dark `force-graph`, neighbor ghost on click, Organic / By books / Radial. Cross-links keep `lang`.
- **2D Altair:** [`index2Da.html`](../../index2Da.html) — English default; Serbian Latin via `?lang=sr`. Dark canvas (`#1a1b22`), **`nodeLabel` tooltips** (no canvas labels), selection/hover ring; **gray links** `rgba(128,128,128,0.5)`, width ~0.35, arrows ~2.5; **no** `.linkOpacity()` (invalid on 2D `force-graph`). Layouts: Circle / Shells / Force / Spring / Spectral / Kamada–Kawai (one language, no mixed brackets); pinned nodes, forces nulled; `zoomToFit` on layout change.
- **Krug i Ljuske:** one **slot per structure index** (`entity@book`); tri-knjige → 3 nodes; dve knjige → 2 nodes; section-mapped links + reading-order chain. **Ljuske:** angles cached (key includes **Min. ugao** 5–20°, default 15); pass 1 + pass 2 slide; Razmak scales radii. **Ponovo** = refresh icon on Razmak row (Sila, Opruga only); hidden on Krug, Ljuske, Spektralni, Kamada–Kawai; clear selection = click background.
- **Other layouts:** one merged node per slug (as before). **Sila / Opruga:** same node weights on links — Sila multiplies d3 link strength; Opruga multiplies attraction `(d²/k) × weight(a)×weight(b)` (intro 0.5, one book 1, dual 2, allThree 3).
- Graph build adds **reading-order** edges along deduped `bookOrder`; stat link count is above raw mention count.
- Display titles: **Uvod**, **Prilog 1/2**, **Napomena** for front/back matter slugs (`SHORT_TITLES`).
- Cross-links: each full-book page points at the other two.
- [`docs/index.html`](../../docs/index.html) — notes prototype (`graph.json`).
- Serve from **repo root** with `python3 -m http.server`. Use `python3`, not `python`.
- Rules: **agent-approach** (simple first, ask before long loops). `index2Dr.html` unchanged when editing Altair.

## Next priorities

1. **Moj put** overlay on a full-book viewer.
2. **Tvoj put** builder + JSON download/upload + PNG export.
3. Root `index.html` / Pages folder if published.
4. Lovci snova distinct styling if given a dedicated slug.
5. Circular-only polish if needed (e.g. sidebar-aware framing).

## Reference

- `docs/claude-chat.md`, `docs/my-path.md`
- Altair drawing metaphor: [Panopticon Network Graph](https://help.altair.com/2023.2/panopticon/vizguide/Visualization_Guide/Network_Graph.htm) (implementation is `force-graph`, not Vega)
# Active context

**Last focus:** First full-book 3D viewer in `docs/index.html`.

## Current state

- **3D:** [index3D.html](index3D.html) — Galaksija / particles. **2D:** [index2Dr.html](index2Dr.html) — force-graph, ReGraph-style dark chart, neighbor highlight, Organski / Po knjigama / Radijalno.
- `docs/index.html` is the old **notes** prototype (`graph.json` only).
- Node colors: crvena / zelena / žuta; four **white** shared entries; Mokadasa as **dual bubble**; uvod + prilozi muted.
- Thin **white directed** edges; optional **Sila** vs **Po knjigama** layout, razmak slider, Ponovo / Otkači.
- ESM imports: `3d-force-graph` + `three` via `esm.sh` (UMD CDN broke when bundled with separate Three).

## Next priorities

1. **Moj put** overlay on full graph (`graph.json` / reading order highlight).
2. **Tvoj put** builder + JSON download/upload + PNG export.
3. Polish: Lovci snova distinct styling if given a dedicated slug in data.

## Reference

- `docs/claude-chat.md`, `docs/my-path.md`
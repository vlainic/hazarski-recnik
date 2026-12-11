# Active context

**Last focus:** First full-book 3D viewer in `docs/index.html`.

## Current state

- **Main viewer:** repo root `index.html` → `docs/links.json` + `docs/structure.json` (39 odrednica, 184 strelica).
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
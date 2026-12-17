# Active context

**Last focus:** Altair-style 2D network as a **new** page. Plan `altair_2d_network` is implemented; `index2Dr.html` was not restyled.

## Current state

- **3D:** [`index3D.html`](../../index3D.html) — Galaksija (default), Sila, Po knjigama; particles; ESM `3d-force-graph` + `three@0.181.0`.
- **2D ReGraph:** [`index2Dr.html`](../../index2Dr.html) — dark `force-graph`, neighbor ghost on click, Organski / Po knjigama / Radijalno.
- **2D Altair:** [`index2Da.html`](../../index2Da.html) — light chart, degree radius ~5–16, book-colored directed arrows, opposite curves on mutual links, one color for Mokadasa, labels, selection ring (no ghost).
- Cross-links: each full-book page points at the other two.
- [`docs/index.html`](../../docs/index.html) remains the old **notes** prototype (`graph.json`).
- Node kinds: crvena / zelena / žuta; four **allThree** entries; Mokadasa **dual**; uvod + prilozi muted.
- Serve from **repo root** with `python3 -m http.server`. Do not assume port 8765 is the root (it has served `docs/`).
- Cursor rules/skills name the three root viewers. `viewer-ui` globs include `index3D.html`, `index2Dr.html`, and `index2Da.html`. `be-brief` stays a skill (no `disable-model-invocation`).

## Next priorities

1. **Moj put** overlay on a full-book viewer (`graph.json` / reading order highlight).
2. **Tvoj put** builder + JSON download/upload + PNG export.
3. Default entry page (root `index.html` or Pages folder) if this is published.
4. Polish: Lovci snova distinct styling if given a dedicated slug in data.
5. Optional Altair zoom/spread so arrows and paired curves are readable at first load.

## Reference

- `docs/claude-chat.md`, `docs/my-path.md`
- Altair drawing rules: [Panopticon Network Graph](https://help.altair.com/2023.2/panopticon/vizguide/Visualization_Guide/Network_Graph.htm)

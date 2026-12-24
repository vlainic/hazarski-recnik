# Tech context

## Stack

- **Hosting:** static files. Full-book HTML at **repo root**; data and notes proto in `docs/`.
- **No** Jekyll, React build, or Node bundler unless the user asks.
- Libraries from **esm.sh** (UMD + a separate `three` CDN broke WebGL on the 3D page).

| Page | Library |
|------|---------|
| [`index3D.html`](../../index3D.html) | `3d-force-graph@1.80.3?deps=three@0.188.0`, `d3-force-3d@3`, `sortablejs@1.15.6` |
| [`index2Dr.html`](../../index2Dr.html), [`index2Da.html`](../../index2Da.html) | `force-graph@1.49.0` + `d3-force@3` (`forceCollide`) |
| `index2Dr.html` / `index2Da.html` path panel | `sortablejs@1.15.6` (esm.sh) |
| [`docs/index.html`](../../docs/index.html) | UMD `3d-force-graph` CDN, `graph.json` only |

There is **no** root `index.html`. Open a named page.

### force-graph 2D API gotchas

- **No** `.nodeOpacity()` / `.linkOpacity()` on 2D `force-graph`. Those exist only on `3d-force-graph`. Calling them throws mid-chain and leaves the canvas blank with no visible error (`loadEl.remove()` hides the message). Ghost with `ctx.globalAlpha` in `nodeCanvasObject` and a faded color in `linkColor`.
- `onNodeDrag(node, translate)`: `translate` is the change since the **last frame**. Use `graph2ScreenCoords` against the drag start to measure total movement.
- `onNodeDragEnd(node, translate)`: `translate` is the **total** change from the start position.
- Check edits without a browser: extract the `<script type="module">` body and run `node --check` on it.

### 3d-force-graph gotchas (`index3D.html`)

- **Pin `three@0.188.0`, not 0.181.** On 0.181, `three-forcegraph@1.44.6` calls `instancedMesh.getMatrixAt(i, m).setPosition(...)`. `getMatrixAt` returns `undefined` there, so the canvas stays blank with `TypeError: ... reading 'setPosition'`. Keep the `deps=` query in sync with the `three` import.
- `linkOpacity` is a number, not an accessor (the bundle multiplies it). Pass `1` and bake alpha into `linkColor` as `rgba(...)`.
- `linkWidth` > 0 renders thick tubes. Use `0` for hairline links. Selected and path emphasis uses `linkDirectionalParticleWidth` (accessor, works) plus color.
- Headless smoke test: `google-chrome --headless=new --use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader --virtual-time-budget=8000 --dump-dom "http://127.0.0.1:PORT/index3D.html"`, then grep stderr for `Uncaught`.

## Local development

This machine has **`python3`**, not `python`. Serve from **repo root**:

```bash
python3 -m http.server
```

Open `http://localhost:8000/index3D.html` (or `index2Dr.html` / `index2Da.html`; add `?lang=sr` for Serbian Latin). **`file://` breaks `fetch()`** for JSON.

A process on port **8765** has served `docs/` as cwd; then `/index2Da.html` is 404. Confirm `cwd` or use another port from root.

After HTML / viewer changes: no automatic browser preview (`.cursor/rules/no-auto-browser.mdc`); manual check only when the user wants it.

## Data files (`docs/`)

| File | Role |
|------|------|
| `structure.json` | Entry titles, order, PDF page ranges; intro; three books; appendices; `same_entity_in_several_books` |
| `links.json` | Full-book map: `{ section: { slug: [targetSlugs] } }` |
| `graph.json` | Author notes graph: `{ nodes, links }` (notes proto only) |
| `my-path.md` | Source notes for `graph.json` (via `parse_hazrec.py`). Not the Vlainic path source. |
| `my-path-mermaid.md` | **Vlainic path source** (`## Tree N` blocks, `-->` chains, `&` forks, `[..]` marks) |
| `parse_hazrec.py` | Parser: `my-path.md` → `graph.json` |
| `parse_vlainic_path.py` | Parser: `my-path-mermaid.md` → `vlainic-path.json` |
| `vlainic-path.json` | Viewer preset: `{ steps: [{ id, depth, parent, mark? }], slotIds }` |
| `map.json` | Legacy heavy export; not viewer input |

Regenerate from `docs/`:

```bash
python3 parse_hazrec.py my-path.md graph.json
python3 parse_vlainic_path.py my-path-mermaid.md vlainic-path.json
```

## PDF

- `docs/153853961-Milorad-Pavić-Hazarski-rečnik.pdf` - ženski primerak, 312 pages.
- Cross marks (✝ ☪ ✡ ∇) are mostly missing as extractable symbols; links are **name-inferred**.

## Deployment

Repository Settings → Pages: folder must include the root HTML if those are the public viewers. Deploying **only** `/docs` would expose the notes proto, not `index3D.html` / `index2D*.html`.

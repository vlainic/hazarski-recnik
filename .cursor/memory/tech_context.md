# Tech context

## Stack

- **Hosting:** GitHub Pages (static); content under `docs/`.
- **Viewer:** Root [`index.html`](../index.html) (full book); data in `docs/*.json`. Legacy notes proto: `docs/index.html`.
- **Graph library:** [3d-force-graph](https://github.com/vasturiano/3d-force-graph) (Three.js / WebGL), loaded from CDN.
- **No** Jekyll, React build, or Node bundler for the viewer unless the user asks.

## Local development

```bash
python -m http.server
```

Open `http://localhost:8000/` from **repo root** - **`file://` breaks `fetch()`** for JSON.

## Data files (`docs/`)

| File | Role |
|------|------|
| `structure.json` | Entry titles, order, PDF page ranges; intro; three books; appendices |
| `links.json` | Full-book map: `{ section: { slug: [targetSlugs] } }` |
| `graph.json` | Author notes graph: `{ nodes, links }` for personal reading |
| `my-path.md` | Source notes for personal path |
| `parse_hazrec.py` | Parser: notes → `graph.json` |
| `map.json` | Legacy heavy export; not viewer input |

## PDF

- `docs/153853961-Milorad-Pavić-Hazarski-rečnik.pdf` - ženski primerak, 312 pages.
- Cross marks (✝ ☪ ✡ ∇) are mostly missing as extractable symbols; links are **name-inferred**.

## Deployment

Repository Settings → Pages → deploy from branch, folder `/docs` (or root if layout changes later).
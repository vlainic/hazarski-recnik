# Progress

## Done

- [x] Book structure → `structure.json`.
- [x] Name-based link map → `links.json`.
- [x] Author notes → `parse_hazrec.py` → `graph.json` (wired only in `docs/index.html`, not on full-book pages).
- [x] **Full-book 3D viewer** → `index3D.html` (`docs/links.json` + `structure.json`; Galaksija / particles).
- [x] **2D ReGraph-style viewer** → `index2Dr.html` (dark force-graph, neighbor ghost).
- [x] **2D Altair-style viewer** → `index2Da.html` (arrows, mutual curves, degree size, selection ring; ReGraph page left unchanged).
- [x] Cursor memory / rules / skills for lexicon project.

## Not done

- [ ] Overlay **moj put** on a full-book graph.
- [ ] Visitor path picker + session JSON + PNG download.
- [ ] Root `index.html` / GitHub Pages folder aligned with the three viewers.
- [ ] Symbol-accurate cross-references (PDF symbols largely absent).
- [ ] Lovci snova as dedicated ubiquitous node in full-book graph.

## Known limitations

- Links are text **mentions**, not printed cross symbols.
- "Hazari" excluded as link target in `links.json`.
- Empty redirect slugs (e.g. Grgur) omitted so they do not fly off the force layout.
- `map.json` legacy only.
- Altair organic layout starts as a tight cluster; arrows/curves need zoom.
- `python` may be missing; use `python3`. A server whose cwd is `docs/` will 404 the root HTML pages.

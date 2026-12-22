# Progress

## Done

- [x] Book structure → `structure.json`.
- [x] Name-based link map → `links.json`.
- [x] Author notes → `parse_hazrec.py` → `graph.json` (wired only in `docs/index.html`, not on full-book pages).
- [x] **Full-book 3D viewer** → `index3D.html`.
- [x] **2D ReGraph-style viewer** → `index2Dr.html` (dark force-graph, neighbor ghost).
- [x] **2D Altair-style viewer** → `index2Da.html`: dark UI; six layouts; tooltips; gray thin arrows; mutual-link curvature; degree-sized nodes; reading-order chain edges; **circular multi-slot** tri/dual nodes; short uvod/prilog titles; ReGraph page untouched.
- [x] **English default + Serbian Latin** (`?lang=sr`) on `index2Da.html`, `index2Dr.html`, `index3D.html`; language kept on cross-links.
- [x] Altair: Ljuske min-angle slider (5–20°); refresh icon only where useful; selected-node links white at 2× width.
- [x] Cursor memory / rules / skills (incl. **agent-approach**, dark Altair in `viewer-ui`).

## Not done

- [ ] Overlay **moj put** on a full-book graph.
- [x] **Tvoj put** on `index2Da.html` — full-height RHS panel, Empty/Book order/Custom, Path+Unused slot lists, SortableJS, path overlay.
- [ ] Visitor path JSON download/upload + PNG export.
- [ ] Root `index.html` / GitHub Pages folder aligned with the three viewers.
- [ ] Symbol-accurate cross-references (PDF symbols largely absent).
- [ ] Lovci snova as dedicated ubiquitous node in full-book graph.

## Known limitations

- Links are text **mentions**, not printed cross symbols.
- "Hazari" excluded as link target in `links.json`.
- Empty redirect slugs omitted so they do not fly off force layouts.
- `map.json` legacy only.
- Non-circular Altair layouts can be dense; use Razmak / zoom.
- Circular layout shows **more nodes** than merged count (~slots along book index).
- `python` may be missing; use `python3`. A server whose cwd is `docs/` will 404 the root HTML pages.
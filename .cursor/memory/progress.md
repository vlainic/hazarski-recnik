# Progress

## Done

- [x] Book structure → `structure.json`.
- [x] Name-based link map → `links.json`.
- [x] Author notes → `parse_hazrec.py` → `graph.json` (not wired in viewer yet).
- [x] **Full-book 3D viewer** → `index3D.html` (`docs/links.json` + `structure.json`).
- [x] **2D ReGraph-style viewer** → `index2Dr.html` (force-graph, neighbor highlight).
- [x] Cursor memory / rules / skills for lexicon project.

## Not done

- [ ] Overlay **moj put** on full graph.
- [ ] Visitor path picker + session JSON + PNG download.
- [ ] Symbol-accurate cross-references (PDF symbols largely absent).
- [ ] Lovci snova as dedicated ubiquitous node in full-book graph.

## Known limitations

- Links are text **mentions**, not printed cross symbols.
- "Hazari" excluded as link target in `links.json`.
- `map.json` legacy only.
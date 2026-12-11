# Progress

## Done

- [x] Book structure extracted → `structure.json` (intro, 14+16+14 entries, appendices, index metadata).
- [x] Name-based link map → `links.json` (simple `{ section: { slug: [links] } }`).
- [x] Lovci snova pattern fixed in link generation (lovaca na snove).
- [x] Author reading notes → `parse_hazrec.py` → `graph.json`.
- [x] Basic 3D viewer prototype → `docs/index.html` (notes graph, toggles, click-to-focus).
- [x] Cursor memory bank + rules + skills retargeted for this repo.

## Not done

- [ ] Beautiful, user-friendly UI (see `viewer-ui` rule/skill).
- [ ] Full-book graph in the viewer.
- [ ] Reading-order animation / highlight on full graph.
- [ ] Visitor path picker + session JSON + PNG download.
- [ ] Symbol-accurate cross-references (blocked: PDF symbols largely absent).

## Known limitations

- Links are **mentions**, not Pavić's marked cross-references.
- "Hazari" omitted as link target (too noisy).
- Bare first names may over-match in counts.
- `map.json` kept for reference; prefer `links.json`.

## Odd index items

- "Sanela, Tobacco Road" and "BABAC" in index only; unclassified in structure.
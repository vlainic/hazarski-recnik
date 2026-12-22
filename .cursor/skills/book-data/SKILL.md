---
name: book-data
description: >-
  Maintains Hazarski rečnik graph data in docs/ (structure.json, links.json,
  graph.json, parse_hazrec.py, my-path.md). Use when editing JSON, regenerating
  links from the PDF, parsing reading notes, or adding entities/slugs.
---

# Book data skill

Read `system_patterns.md` and **book-data** rule first.

## Shapes

**links.json** - only adjacency lists, no duplicate metadata:

```json
{ "crvena": { "ateh": ["kagan", "cirilo"] }, "zelena": { ... }, "intro": { ... } }
```

**structure.json** - pages, titles, `same_entity_in_several_books`, section lists.

**graph.json** - 3d-force-graph personal export: `nodes[]`, `links[]` with `type`, `cross`, `group`.

## Notes → graph

Source: `docs/my-path.md`. Parser: `docs/parse_hazrec.py`.

```bash
cd docs && python3 parse_hazrec.py my-path.md graph.json
cd docs && python3 parse_vlainic_path.py my-path-mermaid.md vlainic-path.json
```

Notation reference in parser docstring and `system_patterns.md`.

## Regenerating full-book links

- Scan entry text for other entry **titles/slugs**; order targets by mention count if needed.
- Mark Lovci snova via widened pattern (`lovaca na snove`).
- Teoktist → `appendix_I` when no own entry.

## Hubs (sanity check)

High mention counts expected: Kagan, Ćirilo, Sevast Nikon, Daubmanus, Koen.

## Do not

- Ship book paragraphs in JSON.
- Claim symbol-perfect ✝ ☪ ✡ ∇ links from this PDF.
- Point the main viewer at `map.json` instead of `links.json`.
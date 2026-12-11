# System patterns

## Data layers (do not mix)

```text
structure.json  →  metadata (pages, titles, sections)
links.json      →  full-book directed edges (by section + slug)
my-path.md      →  parse_hazrec.py  →  graph.json  →  personal subgraph
```

`map.json` is an intermediate full export; prefer `links.json` for the whole book.

## Section keys

- `intro`, `crvena`, `zelena`, `zuta`, `appendix`
- Slugs: `ateh`, `kagan`, `mokadasa-al-safer`, `appendix_I`, etc.
- Same entity in multiple books: one merged node in the graph; `structure.json` lists `crvena:ateh`, `zelena:ateh`, …

## Notes notation (`my-path.md`)

| Symbol | Meaning |
|--------|---------|
| `÷` `( ` `×` | Entity's book: Christian / Islamic / Judaic |
| `§` | Shared across all three books |
| `1.1.2.1)` | Tree address (reading structure); parent = id minus last segment |
| `>` | Cross-reference edge |
| `->` | Mentioned but not read (e.g. `[A1]`) |
| `\|` | Unlinked entries on one line |
| `{Name}` | Ubiquitous / comment entity (e.g. Lovci Snova) |
| `A1:` `A2:` | Annexes outside the three books |

Edge types in `graph.json`: `tree`, reference types, `cross` flag for cross-book.

## Graph JSON shapes

**Personal (`graph.json`):** nodes with `id`, `group`, `degree`, `appears_in`, etc.; links with `type`, `cross`.

**Full book (to build for viewer):** derive nodes from slugs across `links.json` + `structure.json`; links from each section's adjacency lists; mark cross-book when source section ≠ target's home section.

## UI architecture (target)

- Full-viewport canvas `#g`
- Side panel: mode (full book / my path / build path), legend, toggles, selected node, export buttons
- Single source of truth in page JS for which dataset is loaded
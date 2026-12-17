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
- Same entity in multiple books: **one merged node** in 3D/ReGraph/non-circular Altair; `structure.json` lists `crvena:ateh`, `zelena:ateh`, … **Exception:** Altair **Krug** expands to one node per book index slot (`id@crvena`, etc.).

## Full-book graph (shared by the three viewers)

Each of `index3D.html`, `index2Dr.html`, `index2Da.html` builds the same graph in page JS:

1. Collect slugs from `links.json` plus titles/kinds from `structure.json`.
2. Merge appearances into one node per slug; drop empty redirect entities (e.g. Grgur with no links).
3. Directed edges = mention lists; skip self-links. Record reverse pairs for curvature / threads.
4. **Kind:** `crvena` / `zelena` / `zuta` from a single home book; `allThree` if in `same_entity_in_several_books` or three books; `dual` if two books or slug `mokadasa-al-safer`; `intro`; `appendix` (`appendix_I`, `appendix_II`, `zavrsna_napomena`).
5. Node `degree` = incident directed edges (used for size).

Expect ~38 merged nodes; ~184 mention links from `links.json`, plus sequential edges along `bookOrder` in Altair JS. Krug displays more graph nodes (slots). Link records keep **section** key for circular remapping.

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

**Full book:** derived in the viewer as above; mark cross-book when source section ≠ target's home section (used more in 3D threads / future toggles than in Altair).

## UI architecture

- Full-viewport canvas `#g`; left panel `#ui` (legend, raspored, razmak, Ponovo, selection).
- Serbian copy; mode line states which chart (Cela knjiga · 2D · Altair mreža, etc.).
- Layouts pin nodes (`fx`/`fy` or 3D coords) then reheat forces; isolated nodes must stay anchored.
- 3D: default spheres + `linkWidth(0)` + `linkDirectionalParticles`; ESM Three pinned via `?deps=three@0.181.0`.
- 2D ReGraph: gray web, custom canvas for dual split disc, fade non-neighbors on click.
- 2D Altair: fixed layouts (precompute `x`/`y`, pin `fx`/`fy`, null d3 forces); `nodeLabel` tooltips; gray links; `linkCurvature` ± ~0.28 on mutual pairs; selection ring only; circular slot expansion + `makeCircularLinks()`.

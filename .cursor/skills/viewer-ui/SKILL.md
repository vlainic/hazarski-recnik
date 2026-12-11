---
name: viewer-ui
description: >-
  Designs and implements the Hazarski rečnik 3D graph page in docs/ (HTML/CSS/JS,
  3d-force-graph). Use when improving layout, colors, Serbian labels, toggles,
  path overlay, PNG export, or path JSON load/save; or when the user wants a
  beautiful or user-friendly viewer.
---

# Viewer UI skill

Load **viewer-ui** rule and `product_context.md` before editing.

## Target experience

1. **Full viewport** force graph, dark restrained background.
2. **Panel** (left or right): title *Hazarski rečnik*, mode selector, legend with book colors, toggles, stats line, selected node.
3. **Focus on click** - `cameraPosition` toward node (~1.5s).
4. **Layers** - reference edges vs cross-book (and tree only in "moj put" mode).
5. **Path** - highlight nodes/edges in reading order; optional fly-through timer.
6. **Export** - PNG of canvas (or library screenshot path); download `path.json` / file input to restore.

## Color map (starting point)

Align with edition metaphors; tune for contrast on `#0b0d12`-style backgrounds:

- Crvena: `#c45c4a` / gold highlights
- Zelena: `#4a9b6e`
- Žuta: `#d4a84b`
- Zajedničko (§): `#e8e4dc`
- Prilozi: `#7a8088`
- Preko knjiga (edge): `#e87d5c`

## Modes (explicit in UI)

| Mode | Data source |
|------|-------------|
| Cela knjiga | Build graph from `links.json` + `structure.json` |
| Moj put | Overlay on full graph or `graph.json` with banner |
| Tvoj put | User-ordered slug list in memory |

Never switch datasets without updating the panel heading.

## Verification

Serve `docs/`, test load, toggles, click, resize to mobile width, failed fetch message.

## Avoid

- Tiny 13px-only UI from the current prototype as the final design.
- Mixing English internal `group` names in the visible legend.
- New npm build pipeline for styling only.
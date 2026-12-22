---
name: viewer-ui
description: >-
  Designs the Hazarski rečnik viewers: index3D.html (3d-force-graph),
  index2Dr.html and index2Da.html (force-graph), and the docs/index.html notes
  prototype. Use when changing layout, colors, Serbian labels, toggles, path
  overlay, PNG export, or path JSON load/save.
---

# Viewer UI skill

Load **viewer-ui** rule and `product_context.md` before editing.

## Target experience

1. **Full viewport** graph. 3D, ReGraph, and Altair use the same dark canvas (`#1a1b22`).
2. **Panel**: title *Hazarski rečnik*, legend with book colors, layout controls, selected node.
3. **Click** updates the panel. On `index3D.html`, also `cameraPosition` toward the node (~1.5s).
4. **Do not mix drawings.** Ghost fade is ReGraph only. Altair keeps arrows and a selection ring.
5. **Path** (not built yet) — highlight nodes/edges in reading order.
6. **Export** (not built yet) — PNG of the canvas; download `path.json` / file input to restore.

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

Browser MCP only when the user requests it (**no-auto-browser** rule). Optional manual check: serve repo root with `python3 -m http.server`, open the page changed; toggles, node click, narrow viewport.

## Avoid

- Tiny 13px-only UI from the current prototype as the final design.
- Mixing English internal `group` names in the visible legend.
- New npm build pipeline for styling only.
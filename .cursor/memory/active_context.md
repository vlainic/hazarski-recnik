# Active context

**Last focus:** Reset `.cursor/` for the lexicon viewer project (memory, rules, skills).

## Current state

- `docs/index.html` is a **prototype** wired to `graph.json` only (author notes).
- UI is utilitarian: small English legend, debug-style checkboxes.
- Full-book `links.json` and `structure.json` exist but are **not** loaded in the viewer yet.

## Next priorities (product)

1. **Friendly UI** - Serbian book labels, readable typography, clear panel, book colors (crvena / zelena / žuta).
2. Wire **full-book graph** from `links.json` (+ titles from `structure.json`).
3. **My path** overlay on the full graph (not a separate dataset without labeling).
4. **Visitor path** builder + JSON download/upload + PNG export.

## Decisions

- No server-side storage for visitor paths.
- Optional future: URL-encoded path or emailed JSON for multi-path overlay (manual aggregate).

## Reference

- Conversation spec: `docs/claude-chat.md`
- Author notes: `docs/my-path.md`
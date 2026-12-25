# Longest reading path (OR-Tools CP-SAT)

Finds a longest simple directed path over **book slots** (`entity@book`).

```bash
# from repo root
uv run --project tsp python tsp/solve_longest_path.py --start both
```

`--edges mentions|chain|both` (default `both`). Mention-only uses `docs/links.json`. Chain adds the viewer slot sequence (`circularSlots[i] → [i+1]`).

Outputs:
- mention-only: `tsp/tsp-path-any.json`, `tsp/tsp-path-intro.json`
- mentions + chain: `tsp/tsp-path-any-chain.json`, `tsp/tsp-path-intro-chain.json`

## Largest spanning tree (stdlib)

```bash
python3 tsp/tree-finder.py
```

Same `--edges` flag. Outputs:
- mention-only: `tsp/tree-dfs.json`, `tsp/tree-bfs.json`
- mentions + chain: `tsp/tree-dfs-chain.json`, `tsp/tree-bfs-chain.json`

## Count spanning trees (stdlib)

```bash
python3 tsp/tree-count.py
```

Exact Kirchhoff count of intro-rooted trees. Default `--edges chain` (mentions + book chain). `--edges mentions` counts trees on the reachable subgraph only.

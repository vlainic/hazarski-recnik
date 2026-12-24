# Longest reading path (OR-Tools CP-SAT)

Finds a longest simple directed path over **book slots** (`entity@book`) using mention edges from `docs/links.json`.

```bash
# from repo root
uv run --project tsp python tsp/solve_longest_path.py --start both
```

Outputs: `tsp/tsp-path-any.json`, `tsp/tsp-path-intro.json` (viewer-compatible `steps` / `slotIds` plus `meta`).
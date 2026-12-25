#!/usr/bin/env python3
"""Count intro-rooted spanning trees (arborescences) on book slots.

usage (repo root):
  python3 tsp/tree-count.py

Exact count via the directed matrix-tree theorem (Kirchhoff):
in-degree Laplacian, delete the root row/column, integer determinant.
Default graph is mentions + viewer book-chain, which is the 48/48 case.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
from pathlib import Path

TSP_DIR = Path(__file__).resolve().parent
DOCS = TSP_DIR.parent / 'docs'
INTRO_SLOT = 'prethodne_napomene@intro'


def load_tree_finder():
    spec = importlib.util.spec_from_file_location(
        'tree_finder', TSP_DIR / 'tree-finder.py'
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def det_bareiss(matrix: list[list[int]]) -> int:
    """Exact integer determinant (fraction-free Gaussian elimination)."""
    n = len(matrix)
    if n == 0:
        return 1
    a = [row[:] for row in matrix]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            swap = next((i for i in range(k + 1, n) if a[i][k] != 0), None)
            if swap is None:
                return 0
            a[k], a[swap] = a[swap], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * pivot - a[i][k] * a[k][j]) // prev
        prev = pivot
    return sign * a[n - 1][n - 1]


def count_arborescences(n: int, arcs: set[tuple[int, int]], root: int) -> int:
    """Spanning out-trees rooted at `root` (each other node has in-degree 1)."""
    indeg = [0] * n
    preds: list[list[int]] = [[] for _ in range(n)]
    for u, v in arcs:
        indeg[v] += 1
        preds[v].append(u)

    keep = [i for i in range(n) if i != root]
    pos = {node: k for k, node in enumerate(keep)}
    m = len(keep)
    lap = [[0] * m for _ in range(m)]
    for i in keep:
        ii = pos[i]
        lap[ii][ii] = indeg[i]
        for j in preds[i]:
            if j == root:
                continue
            lap[ii][pos[j]] -= 1
    return det_bareiss(lap)


def build_graph(edge_set: str):
    tf = load_tree_finder()
    structure = json.loads((DOCS / 'structure.json').read_text(encoding='utf-8'))
    links = json.loads((DOCS / 'links.json').read_text(encoding='utf-8'))
    slug_set = tf.slug_set_from_links(links, structure)
    slots = tf.build_circular_slots(structure, slug_set)
    slot_ids = [s['id'] for s in slots]
    index_of = {sid: i for i, sid in enumerate(slot_ids)}
    n = len(slot_ids)
    adj, arcs = tf.build_adjacency_and_arcs(links, set(slot_ids), slots, index_of, n)
    if edge_set == 'chain':
        tf.add_book_chain(slots, index_of, adj, arcs)
    return slot_ids, index_of, adj, arcs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--edges',
        choices=('mentions', 'chain'),
        default='chain',
        help='mentions only, or mentions+book chain (default: chain)',
    )
    parser.add_argument(
        '--root',
        default=INTRO_SLOT,
        help=f'root slot id (default: {INTRO_SLOT})',
    )
    args = parser.parse_args()

    slot_ids, index_of, adj, arcs = build_graph(args.edges)
    if args.root not in index_of:
        raise SystemExit(f'unknown root: {args.root}')
    root = index_of[args.root]
    tf = load_tree_finder()
    reachable = tf.reachable_from(root, adj)
    count = 0
    if len(reachable) == len(slot_ids):
        count = count_arborescences(len(slot_ids), arcs, root)
    elif reachable:
        # Count trees on the reachable subgraph only (mention-only is not 48/48).
        remap = {old: i for i, old in enumerate(sorted(reachable))}
        sub_arcs = {
            (remap[u], remap[v])
            for u, v in arcs
            if u in reachable and v in reachable
        }
        count = count_arborescences(len(reachable), sub_arcs, remap[root])

    print(
        f'edges={args.edges} root={args.root} '
        f'reachable={len(reachable)}/{len(slot_ids)} '
        f'arcs={len(arcs)} trees={count}'
    )
    if len(reachable) != len(slot_ids):
        print(
            'note: not a 48/48 cover; count is spanning trees on the reachable slots only',
            file=sys.stderr,
        )


if __name__ == '__main__':
    main()

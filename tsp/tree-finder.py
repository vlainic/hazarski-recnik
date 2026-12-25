#!/usr/bin/env python3
"""Largest spanning tree over book slots.

usage (repo root):
  python3 tsp/tree-finder.py

Mention arcs from docs/links.json, optionally plus the viewer slot chain
(circularSlots[i] -> circularSlots[i+1]). Default --edges both writes mention-only
and mentions+chain JSON. DFS/BFS from the best-reach root; Vlainic-compatible JSON.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import deque
from collections import defaultdict
from pathlib import Path

APPENDIX_SLUGS = {'appendix_I', 'appendix_II', 'zavrsna_napomena'}
INTRO_SLOT = 'prethodne_napomene@intro'
REPO_ROOT = Path(__file__).resolve().parent.parent
TSP_DIR = Path(__file__).resolve().parent
DOCS = REPO_ROOT / 'docs'


def slug_set_from_links(links: dict, structure: dict) -> set[str]:
    redirects_empty = set()
    for book in structure.get('books', []):
        for e in book.get('entries', []):
            if e.get('redirect_to_entity'):
                redirects_empty.add(e['entity'])
    slug_set: set[str] = set()
    for entries in links.values():
        for src, tgts in entries.items():
            if src in redirects_empty and len(tgts) == 0:
                continue
            slug_set.add(src)
            slug_set.update(tgts)
    slug_set.add('prethodne_napomene')
    slug_set.update(APPENDIX_SLUGS)
    slug_set.add('veridbeni-ugovor-koena')
    return slug_set


def build_circular_slots(structure: dict, slug_set: set[str]) -> list[dict]:
    slot_ids: set[str] = set()
    slots: list[dict] = []

    def push(entity: str, book: str) -> None:
        if entity not in slug_set:
            return
        sid = f'{entity}@{book}'
        if sid in slot_ids:
            return
        slot_ids.add(sid)
        slots.append({'id': sid, 'entity': entity, 'book': book})

    if 'prethodne_napomene' in slug_set:
        push('prethodne_napomene', 'intro')
    for book in structure.get('books', []):
        for e in book.get('entries', []):
            push(e.get('redirect_to_entity') or e['entity'], book['key'])
    for k in ['appendix_I', 'appendix_II', 'zavrsna_napomena']:
        push(k, 'appendix')
    for sid in slug_set:
        if not any(s['entity'] == sid for s in slots):
            push(sid, 'extra')
    return slots


def section_book_key(section: str) -> str:
    if section == 'intro':
        return 'intro'
    if section in ('crvena', 'zelena', 'zuta'):
        return section
    return 'appendix'


def circular_node_id(
    entity: str,
    section: str,
    slot_ids: set[str],
    slots: list[dict],
) -> str:
    book = section_book_key(section)
    sid = f'{entity}@{book}'
    if sid in slot_ids:
        return sid
    for slot in slots:
        if slot['entity'] == entity:
            return slot['id']
    return entity


def build_adjacency_and_arcs(
    links: dict,
    slot_ids: set[str],
    slots: list[dict],
    index_of: dict[str, int],
    n: int,
) -> tuple[list[list[int]], set[tuple[int, int]]]:
    """Ordered adjacency (viewer dedup by src,tgt slug) + arc set for validation."""
    edge_keys: set[tuple[str, str]] = set()
    arcs: set[tuple[int, int]] = set()
    adj: list[list[int]] = [[] for _ in range(n)]

    for section, entries in links.items():
        for src, tgts in entries.items():
            for tgt in tgts:
                if src == tgt:
                    continue
                key = (src, tgt)
                if key in edge_keys:
                    continue
                edge_keys.add(key)
                u = circular_node_id(src, section, slot_ids, slots)
                v = circular_node_id(tgt, section, slot_ids, slots)
                if u not in index_of or v not in index_of or u == v:
                    continue
                ui, vi = index_of[u], index_of[v]
                arcs.add((ui, vi))
                adj[ui].append(vi)
    return adj, arcs


def add_book_chain(
    slots: list[dict],
    index_of: dict[str, int],
    adj: list[list[int]],
    arcs: set[tuple[int, int]],
) -> None:
    """Viewer slot chain: consecutive circularSlots, same as makeCircularLinks()."""
    for i in range(len(slots) - 1):
        u = index_of[slots[i]['id']]
        v = index_of[slots[i + 1]['id']]
        if u == v:
            continue
        if (u, v) not in arcs:
            arcs.add((u, v))
            adj[u].append(v)


def reachable_from(root: int, adj: list[list[int]]) -> set[int]:
    seen = {root}
    q = deque([root])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                q.append(v)
    return seen


def pick_root(
    n: int,
    slot_ids: list[str],
    adj: list[list[int]],
    root_arg: str,
) -> tuple[int, list[str]]:
    sizes = [(len(reachable_from(i, adj)), i) for i in range(n)]
    max_size = max(s for s, _ in sizes)
    tied = sorted(slot_ids[i] for s, i in sizes if s == max_size)

    if root_arg == 'best':
        if INTRO_SLOT in tied:
            idx = slot_ids.index(INTRO_SLOT)
        else:
            idx = next(i for s, i in sizes if s == max_size)
        return idx, tied
    if root_arg == 'intro':
        if INTRO_SLOT not in slot_ids:
            raise ValueError(f'missing {INTRO_SLOT}')
        return slot_ids.index(INTRO_SLOT), tied
    if root_arg not in slot_ids:
        raise ValueError(f'unknown slot id: {root_arg}')
    return slot_ids.index(root_arg), tied


def spanning_dfs(root: int, adj: list[list[int]], reachable: set[int]) -> dict[int, int | None]:
    parent: dict[int, int | None] = {root: None}
    stack = [root]
    while stack:
        u = stack[-1]
        expanded = False
        for v in adj[u]:
            if v not in reachable or v in parent:
                continue
            parent[v] = u
            stack.append(v)
            expanded = True
            break
        if not expanded:
            stack.pop()
    return parent


def spanning_bfs(root: int, adj: list[list[int]], reachable: set[int]) -> dict[int, int | None]:
    parent: dict[int, int | None] = {root: None}
    q = deque([root])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in reachable or v in parent:
                continue
            parent[v] = u
            q.append(v)
    return parent


def parent_map_to_children(
    parent: dict[int, int | None],
    adj: list[list[int]],
) -> dict[int, list[int]]:
    """Child order follows adjacency list order among tree edges."""
    children: dict[int, list[int]] = defaultdict(list)
    for u, p in parent.items():
        if p is None:
            continue
        children[p].append(u)
    # Preserve adj order
    for p in children:
        order = {v: i for i, v in enumerate(adj[p])}
        children[p].sort(key=lambda v: order.get(v, 10**9))
    return children


def emit_dfs_steps(
    root_idx: int,
    slot_ids: list[str],
    parent_of_sid: dict[str, str | None],
    children_of_sid: dict[str, list[str]],
) -> list[dict]:
    root_sid = slot_ids[root_idx]
    steps: list[dict] = []
    emitted: set[str] = set()

    def walk(sid: str, depth: int, has_siblings: bool) -> None:
        if sid in emitted:
            return
        emitted.add(sid)
        steps.append({
            'id': sid,
            'depth': depth,
            'parent': parent_of_sid.get(sid),
        })
        kids = children_of_sid.get(sid, [])
        step_in = len(kids) > 1 or has_siblings
        child_depth = depth + 1 if step_in else depth
        kids_have_siblings = len(kids) > 1
        for k in kids:
            walk(k, child_depth, kids_have_siblings)

    walk(root_sid, 0, False)
    return steps


def tree_stats(children_of_sid: dict[str, list[str]], steps: list[dict]) -> dict:
    fork = sum(1 for kids in children_of_sid.values() if len(kids) > 1)
    leaf = sum(1 for kids in children_of_sid.values() if len(kids) == 0)
    max_depth = max((s['depth'] for s in steps), default=0)
    return {'forkCount': fork, 'leafCount': leaf, 'maxDepth': max_depth}


def validate_tree(
    steps: list[dict],
    root_sid: str,
    mention_arcs: set[tuple[int, int]],
    index_of: dict[str, int],
    expected_count: int,
) -> None:
    ids = [s['id'] for s in steps]
    if len(ids) != len(set(ids)):
        raise ValueError('duplicate slot ids in steps')
    if len(ids) != expected_count:
        raise ValueError(f'expected {expected_count} steps, got {len(ids)}')
    roots = [s for s in steps if s['parent'] is None]
    if len(roots) != 1 or roots[0]['id'] != root_sid:
        raise ValueError(f'single root must be {root_sid}')
    for s in steps:
        p = s['parent']
        if p is None:
            continue
        u, v = index_of[p], index_of[s['id']]
        if (u, v) not in mention_arcs:
            raise ValueError(f'missing edge: {p} -> {s["id"]}')


def build_tree(
    mode: str,
    root_idx: int,
    slot_ids: list[str],
    adj: list[list[int]],
    reachable: set[int],
) -> tuple[dict[str, str | None], dict[str, list[str]], list[dict]]:
    if mode == 'dfs':
        parent_idx = spanning_dfs(root_idx, adj, reachable)
    else:
        parent_idx = spanning_bfs(root_idx, adj, reachable)

    parent_of_sid: dict[str, str | None] = {
        slot_ids[i]: slot_ids[p] if p is not None else None
        for i, p in parent_idx.items()
    }
    children_idx = parent_map_to_children(parent_idx, adj)
    children_of_sid: dict[str, list[str]] = {
        slot_ids[p]: [slot_ids[c] for c in kids]
        for p, kids in children_idx.items()
    }
    steps = emit_dfs_steps(root_idx, slot_ids, parent_of_sid, children_of_sid)
    return parent_of_sid, children_of_sid, steps


def export_json(
    out_path: Path,
    mode: str,
    root_sid: str,
    slot_ids: list[str],
    steps: list[dict],
    children_of_sid: dict[str, list[str]],
    tied_best_roots: list[str],
    reachable_count: int,
    edge_set: str,
) -> None:
    visited = {s['id'] for s in steps}
    stats = tree_stats(children_of_sid, steps)
    payload = {
        'meta': {
            'mode': mode,
            'edgeSet': edge_set,
            'root': root_sid,
            'visitedCount': len(steps),
            'totalSlots': len(slot_ids),
            'reachableFromRoot': reachable_count,
            'tiedBestRoots': tied_best_roots,
            'unvisited': sorted(set(slot_ids) - visited),
            **stats,
        },
        'steps': steps,
        'slotIds': [s['id'] for s in steps],
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    print(
        f'{mode}/{edge_set}: root={root_sid} nodes={len(steps)}/{len(slot_ids)} '
        f'forks={stats["forkCount"]} -> {out_path}',
        file=sys.stderr,
    )


def run_mode(
    mode: str,
    root_idx: int,
    root_sid: str,
    tied: list[str],
    slot_ids: list[str],
    adj: list[list[int]],
    arcs: set[tuple[int, int]],
    index_of: dict[str, int],
    out_dir: Path,
    edge_set: str,
) -> None:
    reachable = reachable_from(root_idx, adj)
    _, children_of_sid, steps = build_tree(mode, root_idx, slot_ids, adj, reachable)
    validate_tree(steps, root_sid, arcs, index_of, len(reachable))
    suffix = '' if edge_set == 'mentions' else '-chain'
    export_json(
        out_dir / f'tree-{mode}{suffix}.json',
        mode,
        root_sid,
        slot_ids,
        steps,
        children_of_sid,
        tied,
        len(reachable),
        edge_set,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--mode',
        choices=('dfs', 'bfs', 'both'),
        default='both',
    )
    parser.add_argument(
        '--root',
        default='best',
        help='best | intro | <slot_id> (default: best)',
    )
    parser.add_argument(
        '--edges',
        choices=('mentions', 'chain', 'both'),
        default='both',
        help='mentions only, mentions+book chain, or both (default: both)',
    )
    parser.add_argument('--out-dir', type=Path, default=TSP_DIR)
    args = parser.parse_args()

    structure = json.loads((DOCS / 'structure.json').read_text(encoding='utf-8'))
    links = json.loads((DOCS / 'links.json').read_text(encoding='utf-8'))

    slug_set = slug_set_from_links(links, structure)
    slots = build_circular_slots(structure, slug_set)
    slot_ids = [s['id'] for s in slots]
    slot_id_set = set(slot_ids)
    index_of = {sid: i for i, sid in enumerate(slot_ids)}
    n = len(slot_ids)

    edge_sets = ['mentions', 'chain'] if args.edges == 'both' else [args.edges]
    modes = ['dfs', 'bfs'] if args.mode == 'both' else [args.mode]
    for edge_set in edge_sets:
        adj, arcs = build_adjacency_and_arcs(links, slot_id_set, slots, index_of, n)
        if edge_set == 'chain':
            add_book_chain(slots, index_of, adj, arcs)
        root_idx, tied = pick_root(n, slot_ids, adj, args.root)
        root_sid = slot_ids[root_idx]
        for mode in modes:
            run_mode(
                mode, root_idx, root_sid, tied, slot_ids, adj, arcs, index_of,
                args.out_dir, edge_set,
            )


if __name__ == '__main__':
    main()
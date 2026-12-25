#!/usr/bin/env python3
"""Longest revisit-free reading path over book slots.

usage (repo root):
  uv run --project tsp python tsp/solve_longest_path.py --start both

Edges: mention arcs from docs/links.json, optionally plus the viewer slot chain
(circularSlots[i] -> circularSlots[i+1]). Default --edges both writes mention-only
and mentions+chain JSON.

CP-SAT model: rank along the path (strict increase on arcs) + maximize visited nodes.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from ortools.sat.python import cp_model

APPENDIX_SLUGS = {'appendix_I', 'appendix_II', 'zavrsna_napomena'}
INTRO_SLOT = 'prethodne_napomene@intro'
REPO_ROOT = Path(__file__).resolve().parent.parent
TSP_DIR = Path(__file__).resolve().parent
DOCS = REPO_ROOT / 'docs'


def load_redirects(structure: dict) -> dict[str, str]:
    redirects = {}
    for book in structure.get('books', []):
        for e in book.get('entries', []):
            if e.get('redirect_to_entity'):
                redirects[e['entity']] = e['redirect_to_entity']
    return redirects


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


def build_mention_edges(
    links: dict,
    slot_ids: set[str],
    slots: list[dict],
    index_of: dict[str, int],
) -> set[tuple[int, int]]:
    edge_keys: set[tuple[str, str]] = set()
    arcs: set[tuple[int, int]] = set()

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
                arcs.add((index_of[u], index_of[v]))
    return arcs


def add_book_chain_arcs(
    slots: list[dict],
    index_of: dict[str, int],
    arcs: set[tuple[int, int]],
) -> set[tuple[int, int]]:
    """Viewer slot chain: consecutive circularSlots, same as makeCircularLinks()."""
    out = set(arcs)
    for i in range(len(slots) - 1):
        u = index_of[slots[i]['id']]
        v = index_of[slots[i + 1]['id']]
        if u != v:
            out.add((u, v))
    return out


def extract_path_from_solution(
    n: int,
    arc_lit: dict[tuple[int, int], cp_model.IntVar],
    out_by_u: dict[int, list[cp_model.IntVar]],
    rank: list[cp_model.IntVar],
    visited: list[cp_model.IntVar],
    solver: cp_model.CpSolver,
) -> list[int]:
    start = next(i for i in range(n) if solver.value(visited[i]) and solver.value(rank[i]) == 0)
    path = [start]
    while True:
        u = path[-1]
        nxt = None
        for (uu, vv), lit in arc_lit.items():
            if uu == u and solver.value(lit):
                nxt = vv
                break
        if nxt is None:
            break
        path.append(nxt)
    return path


def solve_longest_path(
    n: int,
    arcs: set[tuple[int, int]],
    start_rule: str,
    intro_index: int | None,
    time_limit_sec: float,
) -> tuple[str, list[int], float]:
    """Returns (status_name, visited_indices_in_path_order, solve_time_sec)."""
    model = cp_model.CpModel()
    visited = [model.new_bool_var(f'vis_{i}') for i in range(n)]
    rank = [model.new_int_var(-1, n - 1, f'rank_{i}') for i in range(n)]
    arc_lit: dict[tuple[int, int], cp_model.IntVar] = {}

    for u, v in arcs:
        a = model.new_bool_var(f'arc_{u}_{v}')
        arc_lit[u, v] = a
        model.add(rank[v] == rank[u] + 1).only_enforce_if(a)
        model.add(visited[u] == 1).only_enforce_if(a)
        model.add(visited[v] == 1).only_enforce_if(a)

    for i in range(n):
        model.add(rank[i] == -1).only_enforce_if(visited[i].Not())
        model.add(rank[i] >= 0).only_enforce_if(visited[i])

    out_by_u: dict[int, list[cp_model.IntVar]] = {i: [] for i in range(n)}
    in_by_v: dict[int, list[cp_model.IntVar]] = {i: [] for i in range(n)}
    for (u, v), a in arc_lit.items():
        out_by_u[u].append(a)
        in_by_v[v].append(a)
    for u in range(n):
        if out_by_u[u]:
            model.add(sum(out_by_u[u]) <= 1)
    for v in range(n):
        if in_by_v[v]:
            model.add(sum(in_by_v[v]) <= 1)

    total = model.new_int_var(0, n, 'total_visited')
    model.add(total == sum(visited))

    for i in range(n):
        model.add(rank[i] <= total - 1).only_enforce_if(visited[i])

    for i in range(n):
        for j in range(i + 1, n):
            model.add(rank[i] != rank[j]).only_enforce_if([visited[i], visited[j]])

    for k in range(n):
        at_k = []
        for i in range(n):
            eq = model.new_bool_var(f'rank_eq_{i}_{k}')
            model.add(rank[i] == k).only_enforce_if(eq)
            model.add(rank[i] != k).only_enforce_if(eq.Not())
            at_k.append(eq)
        slot_used = model.new_bool_var(f'rank_slot_{k}')
        model.add(total > k).only_enforce_if(slot_used)
        model.add(total <= k).only_enforce_if(slot_used.Not())
        model.add(sum(at_k) == 1).only_enforce_if(slot_used)

    for i in range(n):
        is_start = model.new_bool_var(f'is_start_{i}')
        model.add(rank[i] == 0).only_enforce_if(is_start)
        model.add(rank[i] != 0).only_enforce_if(is_start.Not())
        is_end = model.new_bool_var(f'is_end_{i}')
        model.add(rank[i] == total - 1).only_enforce_if(is_end)
        model.add(rank[i] != total - 1).only_enforce_if(is_end.Not())
        if in_by_v[i]:
            model.add(sum(in_by_v[i]) == 0).only_enforce_if([visited[i], is_start])
            model.add(sum(in_by_v[i]) == 1).only_enforce_if([visited[i], is_start.Not()])
        else:
            # No incoming mention/chain arc: if visited, this node must be the start.
            model.add(is_start == 1).only_enforce_if(visited[i])
        if out_by_u[i]:
            model.add(sum(out_by_u[i]) == 0).only_enforce_if([visited[i], is_end])
            model.add(sum(out_by_u[i]) == 1).only_enforce_if([visited[i], is_end.Not()])
        else:
            # No outgoing arc: if visited, this node must be the end.
            model.add(is_end == 1).only_enforce_if(visited[i])

    if start_rule == 'intro':
        if intro_index is None:
            raise ValueError('intro slot not in graph')
        model.add(visited[intro_index] == 1)
        model.add(rank[intro_index] == 0)

    model.maximize(total)

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit_sec
    t0 = time.perf_counter()
    status = solver.solve(model)
    elapsed = time.perf_counter() - t0

    status_name = solver.status_name(status)
    if status not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return status_name, [], elapsed

    path = extract_path_from_solution(n, arc_lit, out_by_u, rank, visited, solver)
    expected = int(solver.value(total))
    if len(path) != expected:
        raise RuntimeError(
            f'extracted path length {len(path)} != objective {expected}'
        )
    return status_name, path, elapsed


def path_to_steps(slot_ids: list[str], path_indices: list[int]) -> list[dict]:
    steps = []
    prev_id = None
    for idx in path_indices:
        sid = slot_ids[idx]
        steps.append({
            'id': sid,
            'depth': 0,
            'parent': prev_id,
        })
        prev_id = sid
    return steps


def validate_solution(
    steps: list[dict],
    mention_arcs: set[tuple[int, int]],
    index_of: dict[str, int],
    start_rule: str,
) -> None:
    ids = [s['id'] for s in steps]
    if len(ids) != len(set(ids)):
        raise ValueError('duplicate slot ids on path')
    if start_rule == 'intro' and ids and ids[0] != INTRO_SLOT:
        raise ValueError(f'intro mode must start at {INTRO_SLOT}, got {ids[0]}')
    for i in range(1, len(ids)):
        u = index_of[ids[i - 1]]
        v = index_of[ids[i]]
        if (u, v) not in mention_arcs:
            raise ValueError(f'missing edge: {ids[i - 1]} -> {ids[i]}')


def export_json(
    out_path: Path,
    start_rule: str,
    status: str,
    slot_ids: list[str],
    path_indices: list[int],
    solve_time_sec: float,
    edge_set: str,
) -> None:
    steps = path_to_steps(slot_ids, path_indices)
    visited_set = {slot_ids[i] for i in path_indices}
    unvisited = sorted(set(slot_ids) - visited_set)
    payload = {
        'meta': {
            'startRule': start_rule,
            'edgeSet': edge_set,
            'status': status,
            'visitedCount': len(path_indices),
            'totalSlots': len(slot_ids),
            'solveTimeSec': round(solve_time_sec, 4),
            'unvisited': unvisited,
        },
        'steps': steps,
        'slotIds': [s['id'] for s in steps],
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=1)
    print(
        f'{start_rule}/{edge_set}: {status} visited={len(path_indices)}/{len(slot_ids)} '
        f'time={solve_time_sec:.3f}s -> {out_path}',
        file=sys.stderr,
    )


def run_mode(
    start_rule: str,
    out_dir: Path,
    time_limit: float,
    structure: dict,
    links: dict,
    edge_set: str,
) -> None:
    slug_set = slug_set_from_links(links, structure)
    slots = build_circular_slots(structure, slug_set)
    slot_ids = [s['id'] for s in slots]
    slot_id_set = set(slot_ids)
    index_of = {sid: i for i, sid in enumerate(slot_ids)}
    intro_index = index_of.get(INTRO_SLOT)
    arcs = build_mention_edges(links, slot_id_set, slots, index_of)
    if edge_set == 'chain':
        arcs = add_book_chain_arcs(slots, index_of, arcs)

    status, path_indices, elapsed = solve_longest_path(
        len(slot_ids),
        arcs,
        start_rule,
        intro_index,
        time_limit,
    )
    suffix = '' if edge_set == 'mentions' else '-chain'
    fname = f'tsp-path-{start_rule}{suffix}.json'
    out_path = out_dir / fname

    if not path_indices and status not in ('OPTIMAL', 'FEASIBLE'):
        export_json(out_path, start_rule, status, slot_ids, [], elapsed, edge_set)
        raise SystemExit(f'solver failed for start={start_rule} edges={edge_set}: {status}')

    validate_solution(
        path_to_steps(slot_ids, path_indices),
        arcs,
        index_of,
        start_rule,
    )
    export_json(out_path, start_rule, status, slot_ids, path_indices, elapsed, edge_set)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--start',
        choices=('any', 'intro', 'both'),
        default='both',
        help='start node rule (default: both)',
    )
    parser.add_argument(
        '--time-limit',
        type=float,
        default=60.0,
        help='CP-SAT time limit per solve (seconds)',
    )
    parser.add_argument(
        '--edges',
        choices=('mentions', 'chain', 'both'),
        default='both',
        help='mentions only, mentions+book chain, or both (default: both)',
    )
    parser.add_argument(
        '--out-dir',
        type=Path,
        default=TSP_DIR,
        help='output directory for JSON (default: tsp/)',
    )
    args = parser.parse_args()

    structure = json.loads((DOCS / 'structure.json').read_text(encoding='utf-8'))
    links = json.loads((DOCS / 'links.json').read_text(encoding='utf-8'))

    modes = ['any', 'intro'] if args.start == 'both' else [args.start]
    edge_sets = ['mentions', 'chain'] if args.edges == 'both' else [args.edges]
    for edge_set in edge_sets:
        for mode in modes:
            run_mode(mode, args.out_dir, args.time_limit, structure, links, edge_set)


if __name__ == '__main__':
    main()
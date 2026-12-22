#!/usr/bin/env python3
"""my-path-mermaid.md -> vlainic-path.json (indented steps for index2Da.html).

usage: python3 parse_vlainic_path.py my-path-mermaid.md vlainic-path.json

Reads structure.json and links.json for slot resolution. Builds the forest from
my-path-mermaid.md and emits each tree in DFS preorder so every node's children
appear immediately below it.

Depth:
- roots start at 0
- a child of u steps in (+1) if u forks (>1 children) or u itself has siblings
- otherwise (lone child along an unbranched chain) it keeps u's depth
"""
import json
import re
import sys
from pathlib import Path

APPENDIX_SLUGS = {'appendix_I', 'appendix_II', 'zavrsna_napomena'}

# Mermaid shorthand -> structure entity slug
ENTITY_ALIASES = {
    'metodije': 'metodije-solunski',
}

# Bare slug -> book when multiple slots exist (matches my-path-mermaid.md)
BARE_ENTITY_BOOK = {
    'cirilo': 'crvena',
    'lovci-snova': 'crvena',
    'daubmanus-joanes': 'zuta',
    'celarevo': 'crvena',
    'suk-dr-isajlo': 'crvena',
    'kora-farabi': 'zelena',
    'ku': 'zelena',
    'ibn-hadras': 'zelena',
    'prstomet': 'zelena',
    'aksani-jabir-ibn': 'zelena',
    'al-bekri-spanjard': 'zelena',
    'sevast-nikon': 'crvena',
    'skila-averkije': 'crvena',
    'mustaj-beg-sabljak': 'zelena',
    'tibon-jehuda-ibn': 'zuta',
}

TREE_HEADING_RE = re.compile(r'^##\s+Tree\b', re.I)
LEADING_MARK_RE = re.compile(r'^\[([^\]]+)\]\s*')
TRAILING_MARK_RE = re.compile(r'\s*\[([^\]]+)\]\s*$')


def load_redirects(structure):
    redirects = {}
    for book in structure.get('books', []):
        for e in book.get('entries', []):
            if e.get('redirect_to_entity'):
                redirects[e['entity']] = e['redirect_to_entity']
    return redirects


def entity_books(structure):
    books_for = {}
    for book in structure.get('books', []):
        key = book['key']
        for e in book.get('entries', []):
            ent = e.get('redirect_to_entity') or e['entity']
            books_for.setdefault(ent, set()).add(key)
    if structure.get('front_matter', {}).get('prethodne_napomene'):
        books_for.setdefault('prethodne_napomene', set()).add('intro')
    for k in APPENDIX_SLUGS:
        books_for.setdefault(k, set()).add('appendix')
    return books_for


def slug_set_from_links(links, structure):
    redirects = set()
    for book in structure.get('books', []):
        for e in book.get('entries', []):
            if e.get('redirect_to_entity'):
                redirects.add(e['entity'])
    slug_set = set()
    for entries in links.values():
        for src, tgts in entries.items():
            if src in redirects and len(tgts) == 0:
                continue
            slug_set.add(src)
            slug_set.update(tgts)
    slug_set.add('prethodne_napomene')
    slug_set.update(APPENDIX_SLUGS)
    slug_set.add('veridbeni-ugovor-koena')
    return slug_set


def build_circular_slots(structure, slug_set):
    slot_ids = set()

    def push(entity, book):
        if entity not in slug_set:
            return
        slot_ids.add(f'{entity}@{book}')

    if 'prethodne_napomene' in slug_set:
        push('prethodne_napomene', 'intro')
    for book in structure.get('books', []):
        for e in book.get('entries', []):
            push(e.get('redirect_to_entity') or e['entity'], book['key'])
    for k in APPENDIX_SLUGS:
        push(k, 'appendix')
    for sid in slug_set:
        if not any(sid == x.split('@')[0] for x in slot_ids):
            push(sid, 'extra')
    return slot_ids


def parse_line(raw):
    line = raw.strip()
    if not line or TREE_HEADING_RE.match(line) or line.startswith('#'):
        return None
    leading = []
    trailing = []
    while True:
        m = LEADING_MARK_RE.match(line)
        if not m:
            break
        leading.append(m.group(1))
        line = line[m.end():]
    while True:
        m = TRAILING_MARK_RE.search(line)
        if not m:
            break
        trailing.append(m.group(1))
        line = line[:m.start()]
    line = line.strip()
    if not line:
        return None
    return line, leading, trailing


def normalize_entity(entity, redirects):
    entity = redirects.get(entity, entity)
    return ENTITY_ALIASES.get(entity, entity)


def resolve_token(token, slot_ids, redirects, ent_books):
    token = token.strip()
    if not token:
        return None
    if token.lower() == 'intro':
        sid = 'prethodne_napomene@intro'
        return sid if sid in slot_ids else None
    if '@' in token:
        entity, book = token.split('@', 1)
        entity = normalize_entity(entity, redirects)
        sid = f'{entity}@{book}'
        return sid if sid in slot_ids else None
    entity = normalize_entity(token, redirects)
    if entity in APPENDIX_SLUGS:
        sid = f'{entity}@appendix'
        return sid if sid in slot_ids else None
    candidates = sorted(s for s in slot_ids if s.split('@')[0] == entity)
    if len(candidates) == 1:
        return candidates[0]
    book = BARE_ENTITY_BOOK.get(entity)
    if book:
        sid = f'{entity}@{book}'
        if sid in slot_ids:
            return sid
    books = ent_books.get(entity, ())
    if len(books) == 1:
        book = next(iter(books))
        sid = f'{entity}@{book}'
        return sid if sid in slot_ids else None
    for book in ('crvena', 'zelena', 'zuta', 'intro', 'appendix', 'extra'):
        sid = f'{entity}@{book}'
        if sid in slot_ids:
            return sid
    return None


def parse_forest(src, slot_ids, redirects, ent_books):
    """Parse ## Tree sections into a list of root-groups + parent/children maps."""
    trees = []  # each item: list of root slot_ids in that ## Tree section
    current_roots = None
    seen = set()
    parent_of = {}
    children_of = {}
    marks = {}

    def ensure_tree():
        nonlocal current_roots
        if current_roots is None:
            current_roots = []
            trees.append(current_roots)

    def add_root(sid):
        ensure_tree()
        if sid in seen:
            return
        seen.add(sid)
        parent_of[sid] = None
        children_of.setdefault(sid, [])
        current_roots.append(sid)

    def add_edge(u, v):
        if v in seen:
            return
        seen.add(v)
        parent_of[v] = u
        children_of.setdefault(u, []).append(v)
        children_of.setdefault(v, [])

    for raw in open(src, encoding='utf-8'):
        if TREE_HEADING_RE.match(raw.strip()):
            current_roots = []
            trees.append(current_roots)
            continue
        parsed = parse_line(raw)
        if not parsed:
            continue
        line, leading, trailing = parsed

        segments = [s.strip() for s in re.split(r'\s*-->\s*', line)]
        prev_nodes = []
        line_nodes = []
        for seg_i, segment in enumerate(segments):
            names = [n.strip() for n in segment.split('&') if n.strip()]
            resolved = []
            for n in names:
                sid = resolve_token(n, slot_ids, redirects, ent_books)
                if not sid:
                    print('WARN unmapped:', n, file=sys.stderr)
                    continue
                resolved.append(sid)
            if not resolved:
                continue
            line_nodes.extend(resolved)

            if seg_i == 0:
                for sid in resolved:
                    if sid not in seen:
                        add_root(sid)
                prev_nodes = resolved
            else:
                anchor = prev_nodes[-1]
                for sid in resolved:
                    add_edge(anchor, sid)
                prev_nodes = resolved

        if line_nodes and leading:
            marks[line_nodes[0]] = leading[0]
        if line_nodes and trailing:
            marks[line_nodes[-1]] = trailing[0]

    return trees, parent_of, children_of, marks


def emit_dfs(trees, parent_of, children_of, marks):
    steps = []
    emitted = set()

    def walk(sid, depth, has_siblings):
        if sid in emitted:
            return
        emitted.add(sid)
        rec = {
            'id': sid,
            'depth': depth,
            'parent': parent_of.get(sid),
        }
        if sid in marks:
            rec['mark'] = marks[sid]
        steps.append(rec)
        kids = children_of.get(sid, [])
        step_in = len(kids) > 1 or has_siblings
        child_depth = depth + 1 if step_in else depth
        kids_have_siblings = len(kids) > 1
        for k in kids:
            walk(k, child_depth, kids_have_siblings)

    for roots in trees:
        roots_have_siblings = len(roots) > 1
        for r in roots:
            walk(r, 0, roots_have_siblings)

    return steps


def main(src, dst):
    docs = Path(src).resolve().parent
    structure = json.load(open(docs / 'structure.json', encoding='utf-8'))
    links = json.load(open(docs / 'links.json', encoding='utf-8'))

    redirects = load_redirects(structure)
    ent_books = entity_books(structure)
    slug_set = slug_set_from_links(links, structure)
    slot_ids = build_circular_slots(structure, slug_set)

    trees, parent_of, children_of, marks = parse_forest(
        src, slot_ids, redirects, ent_books
    )
    steps = emit_dfs(trees, parent_of, children_of, marks)

    out = {'steps': steps, 'slotIds': [s['id'] for s in steps]}
    json.dump(out, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('steps', len(steps), '->', dst, file=sys.stderr)


if __name__ == '__main__':
    main(
        sys.argv[1] if len(sys.argv) > 1 else 'my-path-mermaid.md',
        sys.argv[2] if len(sys.argv) > 2 else 'vlainic-path.json',
    )

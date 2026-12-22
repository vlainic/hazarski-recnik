#!/usr/bin/env python3
"""HazRec notes -> graph.json.   usage: python parse_hazrec.py notes.txt graph.json

Notation (as read from the notes):
  ÷ ( ×   = Christian / Islamic / Judaic;  § = shared across books
  marker after a name = the entity's own book; section header = book being read
  unmarked name in a line = belongs to the section it appears in
  1.1.2.1)  = tree address; line registers its **tail** (last read name on the line)
  1.1.2.1×)  = same numeric id, different book branch (distinct tree key)
  a > b     = reference;  a -> b = "mentioned, not read";  | = unlinked entries
  {text}    = comment (but a {name} inside a chain = ubiquitous entity)
  ;  text   = note,  &... = "and more",  ? = uncertain
  A1:, A2:  = annexes outside the three books
"""
import json, re, sys
from collections import Counter

MARK = {'÷': 'christian', '(': 'islamic', '×': 'judaic', '§': 'shared'}
BOOKS = {'christian', 'islamic', 'judaic'}
SECTION_RE = re.compile(r'^\w+\s*=\s*([÷(×])\s*$')
ANNEX_RE = re.compile(r'^(A\d+):\s*(.*)$')
ID_RE = re.compile(r'^(\d+(?:\.\d+)*)([÷(×§*]?)\)\s*(.*)$')
OP_RE = re.compile(r'\s*(->|>)\s*')

nodes, links, idmap = {}, {}, {}


def get_node(name):
    return nodes.setdefault(name, dict(id=name, markers=set(), implicit=set(), sections=set(),
                                       ids=set(), aliases=set(), notes=[], flags=set()))


def add_link(a, b, typ):
    if a != b:
        links.setdefault((a, b, typ), dict(source=a, target=b, type=typ))


def parse_name(raw):
    raw, flags = raw.strip(), set()
    m = re.fullmatch(r'\{(.*)\}', raw)
    if m:
        raw, flags = m.group(1).strip(), {'ubiquitous'}
    m = re.fullmatch(r'\[(.*)\]', raw)
    if m:
        raw = m.group(1).strip()
    marker = None
    if raw and raw[-1] in MARK:
        marker, raw = MARK[raw[-1]], raw[:-1].strip()
    alias = None
    m = re.fullmatch(r'(.+?)\s*\((.+)\)', raw)  # "Stolpnik (Grgur Brankovic)" -> canonical inner name
    if m:
        alias, raw = m.group(1).strip(), m.group(2).strip()
    return raw, marker, alias, flags


def _prepare_body(body):
    notes = []
    if ';' in body:
        body, *rest = body.split(';')
        notes += [r.strip() for r in rest]
    m = re.search(r'\{([^{}]*)\}\s*$', body)
    if m and not body[:m.start()].rstrip().endswith('>'):
        notes.append(m.group(1).strip())
        body = body[:m.start()]
    body = re.sub(r'\s*&\.\.\.\s*$', '', body)
    return body, notes


def walk_body(body, section, implicit):
    body, _notes = _prepare_body(body)
    pipe = '|' in body
    segs = [s.strip() for s in body.split('|')] if pipe else [body.strip()]
    for seg in segs:
        parts = OP_RE.split(seg)
        steps, ops = parts[0::2], parts[1::2]
        step_names = []
        for st in steps:
            names = []
            for r in ([st] if pipe else st.split(',')):
                if not r.strip():
                    continue
                name, marker, alias, flags = parse_name(r)
                n = get_node(name)
                (n['markers'].add(marker) if marker else n['implicit'].add(implicit))
                n['sections'].add(section)
                n['flags'] |= flags
                if alias:
                    n['aliases'].add(alias)
                names.append(name)
            step_names.append(names)
        if step_names:
            for nm in step_names[0]:
                yield nm
        for i, op in enumerate(ops):
            if op == '->':
                continue
            if i + 1 < len(step_names):
                for nm in step_names[i + 1]:
                    yield nm


def tail_of_body(body, section, implicit):
    read = list(walk_body(body, section, implicit))
    return read[-1] if read else None


def tree_key(id_, mark):
    if not id_ or mark == '*':
        return None
    return f'{id_}{mark}' if mark else id_


def idmap_lookup(prefix, mapping):
    if prefix in mapping:
        return prefix
    for sfx in ('(', '×', '÷', '§'):
        key = f'{prefix}{sfx}'
        if key in mapping:
            return key
    return None


def parent_tree_key(key):
    m = re.match(r'^(\d+(?:\.\d+)*)([÷(×§]?)$', key)
    if not m:
        return None
    parts = m.group(1).split('.')
    suf = m.group(2)
    max_depth = len(parts) - 1 if suf in ('×', '÷', '(', '§') else len(parts)
    for n in range(max_depth, 0, -1):
        hit = idmap_lookup('.'.join(parts[:n]), idmap)
        if hit:
            return hit
    return None


def parse_body(body, section, implicit, uncertain=False):
    notes = []
    if ';' in body:
        body, *rest = body.split(';')
        notes += [r.strip() for r in rest]
    m = re.search(r'\{([^{}]*)\}\s*$', body)
    if m and not body[:m.start()].rstrip().endswith('>'):
        notes.append(m.group(1).strip())
        body = body[:m.start()]
    body = re.sub(r'\s*&\.\.\.\s*$', '', body)
    pipe = '|' in body
    segs = [s.strip() for s in body.split('|')] if pipe else [body.strip()]
    head = None
    for seg in segs:
        parts = OP_RE.split(seg)
        steps, ops = parts[0::2], parts[1::2]
        step_names = []
        for st in steps:
            names = []
            for r in ([st] if pipe else st.split(',')):  # no comma-splitting in | lines ("Muavija, dr Abukabir")
                if not r.strip():
                    continue
                name, marker, alias, flags = parse_name(r)
                n = get_node(name)
                (n['markers'].add(marker) if marker else n['implicit'].add(implicit))
                n['sections'].add(section)
                n['flags'] |= flags
                if alias:
                    n['aliases'].add(alias)
                names.append(name)
            step_names.append(names)
        for i, op in enumerate(ops):
            for a in step_names[i]:
                for b in step_names[i + 1]:
                    add_link(a, b, 'unread' if op == '->' else 'ref')
        if pipe and len(steps) == 1:
            for nm in step_names[0]:
                nodes[nm]['flags'].add('unlinked')
        if head is None and step_names and step_names[0]:
            head = step_names[0][0]
    if head:
        nodes[head]['notes'] += notes
        if uncertain:
            nodes[head]['flags'].add('uncertain')
    return head


def main(src, dst):
    section, implicit = None, None
    for line in open(src, encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        m = SECTION_RE.match(line)
        if m:
            section = implicit = MARK[m.group(1)]
            continue
        m = ANNEX_RE.match(line)
        if m:
            tag = m.group(1)
            get_node(tag)['sections'].add('annex')
            head = parse_body(m.group(2), 'annex', 'annex')
            if head:
                add_link(tag, head, 'contains')
            continue
        uncertain = line.startswith('?')
        if uncertain:
            line = line[1:].strip()
        m = ID_RE.match(line)
        id_, mark, body = (None, '', line)
        if m:
            id_, mark, body = m.group(1), m.group(2), m.group(3)
            if mark == '*':
                id_ = None
        parse_body(body, section, implicit, uncertain)
        key = tree_key(id_, mark)
        tail = tail_of_body(body, section, implicit) if section else None
        if key and tail:
            idmap.setdefault(key, set()).add(tail)
            nodes[tail]['ids'].add(id_)

    for i, names in idmap.items():
        if len(names) > 1:
            print('WARN id used by several entities:', i, names, file=sys.stderr)
        pk = parent_tree_key(i)
        if pk:
            for par in idmap[pk]:
                for ch in names:
                    add_link(par, ch, 'tree')
        elif re.match(r'^\d+\.\d', i):
            print('WARN no parent for', i, file=sys.stderr)

    def bookset(n):
        if re.fullmatch(r'A\d+', n['id']):  # annexes belong to no book
            return set()
        b = {m for m in n['markers'] if m in BOOKS}
        if not n['markers']:
            b = n['implicit'] & BOOKS
        return b

    def group(n):
        if re.fullmatch(r'A\d+', n['id']):
            return 'annex'
        if 'shared' in n['markers']:
            return 'shared'
        b = bookset(n)
        return 'multi' if len(b) > 1 else (next(iter(b)) if b else 'annex')

    deg = Counter()
    for (a, b, _t) in links:
        deg[a] += 1
        deg[b] += 1
    out_nodes = []
    for n in nodes.values():
        out_nodes.append(dict(id=n['id'], group=group(n), books=sorted(bookset(n)),
                              appears_in=sorted(n['sections']), ids=sorted(n['ids']),
                              aliases=sorted(n['aliases']), notes=n['notes'], flags=sorted(n['flags']),
                              degree=deg[n['id']]))
    gmap = {n['id']: n for n in out_nodes}
    out_links = []
    for l in links.values():
        ba, bb = set(gmap[l['source']]['books']), set(gmap[l['target']]['books'])
        out_links.append(dict(l, cross=bool(ba and bb and not (ba & bb))))
    json.dump(dict(nodes=out_nodes, links=out_links), open(dst, 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)

    print('nodes', len(out_nodes), dict(Counter(n['group'] for n in out_nodes)))
    print('links', len(out_links), dict(Counter(l['type'] for l in out_links)))
    refs = [l for l in out_links if l['type'] in ('ref', 'unread')]
    print('cross-book share of ref links: %d/%d' % (sum(l['cross'] for l in refs), len(refs)))
    print('entities in >1 section:', [n['id'] for n in out_nodes if len(set(n['appears_in']) - {'annex'}) > 1])
    print('top degree:', sorted(((n['degree'], n['id']) for n in out_nodes), reverse=True)[:6])


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'notes.txt', sys.argv[2] if len(sys.argv) > 2 else 'graph.json')

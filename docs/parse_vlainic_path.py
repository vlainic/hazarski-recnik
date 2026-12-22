#!/usr/bin/env python3
"""my-path.md -> vlainic-path.json (slot ids for index2Da.html).

usage: python3 parse_vlainic_path.py my-path.md vlainic-path.json

Reads structure.json and links.json from the same directory. When my-path.md
changes, regenerate and commit vlainic-path.json.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

MARK = {'÷': 'christian', '(': 'islamic', '×': 'judaic', '§': 'shared'}
SECTION_RE = re.compile(r'^\w+\s*=\s*([÷(×])\s*$')
ANNEX_RE = re.compile(r'^(A\d+):\s*(.*)$')
INTRO_RE = re.compile(r'^0\)\s*Intro\s*$', re.I)
ID_RE = re.compile(r'^(\d+(?:\.\d+)*)([÷(×§*]?)\)\s*(.*)$')
OP_RE = re.compile(r'\s*(->|>)\s*')

SECTION_BOOK = {'christian': 'crvena', 'islamic': 'zelena', 'judaic': 'zuta'}
APPENDIX_SLUGS = {'appendix_I', 'appendix_II', 'zavrsna_napomena'}

MANUAL_ALIASES = {
    'a1': 'appendix_I',
    'a2': 'appendix_II',
    'cirilo': 'cirilo',
    'kagan': 'kagan',
    'ateh': 'ateh',
    'hazari': 'hazari',
    'hazarska polemika': 'hazarska-polemika',
    'daubmanus': 'daubmanus-joanes',
    'metodije': 'metodije-solunski',
    'lovci snova': 'lovci-snova',
    'mokadasa al safer': 'mokadasa-al-safer',
    'brankovic adam': 'brankovic-avram',
    'sevast nikon': 'sevast-nikon',
    'skila avekrije': 'skila-averkije',
    'stolpnik': 'stolpnik',
    'grgur brankovic': 'stolpnik',
    'celarevo': 'celarevo',
    'suk dr isajlo': 'suk-dr-isajlo',
    'kora farabi ibn': 'kora-farabi',
    'al bekri': 'al-bekri-spanjard',
    'ku': 'ku',
    'ibn hadras': 'ibn-hadras',
    'masudi': 'masudi-jusuf',
    'prstomet': 'prstomet',
    'koen': 'koen-samuel',
    'aksani jabir ibn': 'aksani-jabir-ibn',
    'muavija dr abukabir': 'muavija-dr-abu-kabir',
    'odlomak iz basre': 'odlomak-iz-basre',
    'zidar muzike': 'zidar-muzike',
    'lukarevic efrosinija': 'lukarevic-efrosinija',
    'sabljak pasa': 'mustaj-beg-sabljak',
    'halevi jehuda': 'halevi-jehuda',
    'sangari isak': 'sangari-isak',
    'hazarski cup': 'hazarski-cup',
    'liber cosri': 'liber-kosri',
    'tibon jehida ibn': 'tibon-jehuda-ibn',
    'sulc dr dorota': 'sulc-dr-dorota',
    'veridbeni ugovor koena': 'koen-samuel',
    'teoktist nikoljski': 'appendix_I',
    'mustaj beg sabljak': 'mustaj-beg-sabljak',
}


def norm_key(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.lower()
    s = re.sub(r'[^\w\s]', ' ', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def load_structure_maps(structure):
    title_to_slug = {}
    for book in structure.get('books', []):
        for e in book.get('entries', []):
            ent = e.get('redirect_to_entity') or e.get('entity')
            title_to_slug[norm_key(e['title'])] = ent
            if ent:
                title_to_slug[norm_key(ent.replace('-', ' '))] = ent
    for alias, slug in MANUAL_ALIASES.items():
        title_to_slug[alias] = slug
    title_to_slug[norm_key('intro')] = 'prethodne_napomene'
    return title_to_slug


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
    return slug_set


def build_circular_slots(structure, slug_set):
    slots = []
    slot_ids = set()

    def push(entity, book):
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
            push(e.get('redirect_to_entity') or e.get('entity'), book['key'])
    for k in APPENDIX_SLUGS:
        push(k, 'appendix')
    for sid in slug_set:
        if not any(s['entity'] == sid for s in slots):
            push(sid, 'extra')
    return slots, slot_ids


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
    m = re.fullmatch(r'(.+?)\s*\((.+)\)', raw)
    if m:
        alias, raw = m.group(1).strip(), m.group(2).strip()
    return raw, marker, alias, flags


def ordered_names_from_body(body, pipe=False):
    if ';' in body:
        body = body.split(';', 1)[0]
    m = re.search(r'\{([^{}]*)\}\s*$', body)
    if m and not body[: m.start()].rstrip().endswith('>'):
        body = body[: m.start()]
    body = re.sub(r'\s*&\.\.\.\s*$', '', body)
    pipe = '|' in body
    segs = [s.strip() for s in body.split('|')] if pipe else [body.strip()]
    out = []
    for seg in segs:
        parts = OP_RE.split(seg)
        steps, ops = parts[0::2], parts[1::2]
        step_names = []
        for st in steps:
            names = []
            chunks = [st] if pipe else st.split(',')
            for r in chunks:
                if not r.strip():
                    continue
                name, marker, alias, flags = parse_name(r)
                names.append((name, marker, alias))
            step_names.append(names)
        if step_names:
            for item in step_names[0]:
                out.append(item)
        for i, op in enumerate(ops):
            if op == '->':
                continue
            if i + 1 < len(step_names):
                for item in step_names[i + 1]:
                    out.append(item)
    return out


def resolve_slug(name, alias, title_to_slug, slug_set):
    for candidate in (name, alias):
        if not candidate:
            continue
        key = norm_key(candidate)
        if key in MANUAL_ALIASES:
            slug = MANUAL_ALIASES[key]
        elif key in title_to_slug:
            slug = title_to_slug[key]
        else:
            continue
        if slug and slug in slug_set:
            return slug
        if slug in APPENDIX_SLUGS:
            return slug
    key = norm_key(name)
    if key in title_to_slug:
        slug = title_to_slug[key]
        if slug in slug_set or slug in APPENDIX_SLUGS:
            return slug
    return None


def book_for_slot(slug, marker, implicit):
    if slug in APPENDIX_SLUGS:
        return 'appendix'
    if slug == 'prethodne_napomene':
        return 'intro'
    if marker == 'christian':
        return 'crvena'
    if marker == 'islamic':
        return 'zelena'
    if marker == 'judaic':
        return 'zuta'
    if implicit in SECTION_BOOK:
        return SECTION_BOOK[implicit]
    return 'appendix'


def slot_id_for(slug, marker, implicit, slot_ids):
    book = book_for_slot(slug, marker, implicit)
    sid = f'{slug}@{book}'
    if sid in slot_ids:
        return sid
    for alt in ('crvena', 'zelena', 'zuta', 'intro', 'appendix', 'extra'):
        sid = f'{slug}@{alt}'
        if sid in slot_ids:
            return sid
    return None


def append_slot(path, seen, slug, marker, implicit, slot_ids):
    sid = slot_id_for(slug, marker, implicit, slot_ids)
    if not sid:
        return
    if sid in seen:
        return
    seen.add(sid)
    path.append(sid)


def main(src, dst):
    docs = Path(src).resolve().parent
    structure = json.load(open(docs / 'structure.json', encoding='utf-8'))
    links = json.load(open(docs / 'links.json', encoding='utf-8'))

    title_to_slug = load_structure_maps(structure)
    slug_set = slug_set_from_links(links, structure)
    _slots, slot_ids = build_circular_slots(structure, slug_set)

    path = []
    seen = set()
    section = implicit = None

    for line in open(src, encoding='utf-8'):
        line = line.strip()
        if not line:
            continue
        if INTRO_RE.match(line):
            append_slot(path, seen, 'prethodne_napomene', None, 'christian', slot_ids)
            continue
        m = SECTION_RE.match(line)
        if m:
            implicit = MARK[m.group(1)]
            section = implicit
            continue
        m = ANNEX_RE.match(line)
        if m:
            tag = m.group(1)
            ann_slug = 'appendix_I' if tag == 'A1' else 'appendix_II'
            append_slot(path, seen, ann_slug, None, 'annex', slot_ids)
            section, implicit = 'annex', 'annex'
            for name, marker, alias in ordered_names_from_body(m.group(2)):
                slug = resolve_slug(name, alias, title_to_slug, slug_set)
                if not slug:
                    print('WARN unmapped:', name, file=sys.stderr)
                    continue
                append_slot(path, seen, slug, marker, implicit, slot_ids)
            continue
        uncertain = line.startswith('?')
        if uncertain:
            line = line[1:].strip()
        m = ID_RE.match(line)
        body = line
        if m:
            body = m.group(3)
        if implicit is None:
            continue
        for name, marker, alias in ordered_names_from_body(body):
            slug = resolve_slug(name, alias, title_to_slug, slug_set)
            if not slug:
                print('WARN unmapped:', name, file=sys.stderr)
                continue
            append_slot(path, seen, slug, marker, implicit, slot_ids)

    out = {'slotIds': path}
    json.dump(out, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('slots', len(path), '->', dst, file=sys.stderr)


if __name__ == '__main__':
    main(
        sys.argv[1] if len(sys.argv) > 1 else 'my-path.md',
        sys.argv[2] if len(sys.argv) > 2 else 'vlainic-path.json',
    )
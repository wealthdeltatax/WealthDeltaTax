"""build_parameter_provenance.py (brief 394c): regenerate model-specs/parameter-provenance.csv and .md.

One command: `python3 -I project/tools/build_parameter_provenance.py` (writes both); `--check` prints the files that differ and exits 1.
Read: data/input-register/inputs.json, model/model_v3/levers.json, the pack manifest and files, the source tables of model-specs/inputs.md
(and inputs-added/*.md, first occurrence of a code wins), the curated columns in model-specs/parameter-provenance-curated.csv, and the text
template project/tools/parameter_provenance_template.md. No model is run, no source is re-read.

Derived on every run (a change to a register row, a lever or a pack file changes the table): description, value, unit, low, high, sources, source text and date of a
register row; the status of a register row (marked (J): assumption; no source: not evidenced; else the curated evidence kind, data or literature); the value of a lever;
every pack row from the manifest; the counts and the source table of the md. Curated by hand, in the curated csv: the evidence kind of a register row, the ledger and
lever-register links, a note, and the whole of a lever row except its value. A lever or register row that is not in the curated csv gets empty curated cells
(a lever is then "not evidenced", its link empty), so a new parameter appears in the table at once and the curated csv is where it is classified.
"""
from __future__ import annotations

import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MS = ROOT / 'model-specs'
OUT_CSV, OUT_MD = MS / 'parameter-provenance.csv', MS / 'parameter-provenance.md'
CURATED, TEMPLATE = MS / 'parameter-provenance-curated.csv', ROOT / 'project' / 'tools' / 'parameter_provenance_template.md'
PACK = ROOT / 'data' / 'country-packs' / 'GBR'
INPUTS = ROOT / 'data' / 'input-register' / 'inputs.json'
COLS = 'parameter kind description value unit low high sources source_text date_read status ledger lever_row note tag question'.split()
RANKING = MS / 'parameter-provenance-ranking.csv'
NOT_VALUES = ('schema', 'note', 'pack_mappings')
SRC_FILES = ['inputs.md', 'inputs-added/hh.md', 'inputs-added/hh2.md', 'inputs-added/tax.md', 'inputs-added/wealth.md']
J_NOTE, NOVAL_NOTE = 'register marks it (J); sources are what it rests on', 'no single central value (a text or list row)'


def fmt(v):
    if v is None:
        return ''
    if isinstance(v, (list, dict)):
        return json.dumps(v)
    return f'{v:g}' if isinstance(v, float) else str(v)


def source_tables():
    """{code: (cells, heading date or None)}: the register's source tables, the first table that defines a code."""
    src = {}
    for f in SRC_FILES:
        d = None
        for line in open(MS / f, encoding='utf8'):
            m = re.match(r'(#+) .*accessed (\d{4}-\d\d-\d\d)', line)
            if m:
                d = m.group(2) if len(m.group(1)) >= 4 or 'inputs-added' in f else None
            m = re.match(r'\| ((?:S[A-Z]?|ST|SH|SW|SN)\d+) \| (.*)\|\s*$', line)
            if m and m.group(1) not in src:
                src[m.group(1)] = ([c.strip() for c in m.group(2).split(' | ')], d)
    return src


def source_text(code, src):
    c = src[code][0]
    return f'{code}: {c[0]}' + (f' <{c[1]}>' if len(c) > 1 and c[1].startswith('http') else '')


def source_date(code, src):
    c, d = src[code]
    if len(c) > 1 and re.fullmatch(r'\d{4}-\d\d-\d\d', c[1]):
        return c[1]
    return '' if len(c) > 1 and c[1] == 'held file' else (d or '')


def register_cells():
    """{id: the register row's cells after the id (input, unit, low, central, high, how, source, licence, coverage, in repo, confidence)}: first occurrence wins."""
    cells = {}
    for f in SRC_FILES:
        for line in open(MS / f, encoding='utf8'):
            m = re.match(r'\| (I-[A-Z]+\d+[a-z0-9]*) \| (.*)\|\s*$', line)
            if m and m.group(1) not in cells:
                cells[m.group(1)] = [c.strip() for c in m.group(2).split(' | ')]
    return cells


def sentence(t, n=110):
    t = re.sub(r'^(\*\*)?\(J\)\s*', '', t.replace('`', '')).replace('**', '').strip()
    t = re.split(r'(?<=[.;:])\s', t, maxsplit=1)[0].rstrip('.;:')
    return t if len(t) <= n else t[:n - 1].rstrip() + '…'


def tag_register(r, cells):
    """The tag of a register row that cites no source id (394c): why it has none."""
    how, source = cells[5], cells[6]
    ref = re.match(r'As (I-[A-Z]+\d+[a-z]?)', source) or re.match(r'\**\(J\)\**\s*As (I-[A-Z]+\d+[a-z]?)', how)
    if r['judgement']:
        return f'J, as {ref[1]}' if ref and how.replace('**(J)**', '').strip().startswith('As ') else 'J: ' + sentence(how)
    if ref:
        return f'refers to {ref[1]} (its sources)'
    if source.startswith(('this note', 'My calculation')) or how.startswith('My calculation') or 'my calculation' in how[:60].lower():
        return 'computed in the register, no outside source'
    if re.search(r'`?(papers|research|project|model-specs)/', source):
        return 'repo document or note only, no source id'
    return 'genuinely unsourced'


def curated():
    return {r['parameter']: r for r in csv.DictReader(open(CURATED, encoding='utf8'))}


def build_rows():
    cur, src, rc = curated(), source_tables(), register_cells()
    rows = []
    for r in json.load(open(INPUTS, encoding='utf8'))['inputs']:
        c = cur.get(r['id'], {})
        ids = r['sources']
        if r['judgement']:
            status = 'assumption'
        elif not ids:
            status = 'not evidenced'
        else:
            status = c.get('evidence') or 'data'
        note = c.get('note') or (J_NOTE if r['judgement'] and ids else NOVAL_NOTE if r['central'] is None else '')
        rows.append(dict(parameter=r['id'], kind='register', description=r['input'], value=fmt(r['central']), unit=r['unit'], low=fmt(r['low']), high=fmt(r['high']),
                         sources=';'.join(ids), source_text=' | '.join(source_text(s, src) for s in ids),
                         date_read=max([source_date(s, src) for s in ids] or ['']), status=status, ledger=c.get('ledger', ''), lever_row=c.get('lever_row', ''), note=note,
                         tag='' if ids else tag_register(r, rc[r['id']]), question=c.get('question', '')))
    lv = json.load(open(ROOT / 'model' / 'model_v3' / 'levers.json', encoding='utf8'))
    values = {}
    for k, v in lv.items():
        if k in NOT_VALUES or k.endswith('_note'):
            continue
        if k in ('axes', 'threshold_path'):
            for a, g in v.items():
                if a != 'note':
                    values[f'levers.{k}.{a}' if k == 'threshold_path' else f'levers.axes.{a}'] = fmt(g)
        else:
            values[f'levers.{k}'] = fmt(v)
    order = [p for p in cur if p.startswith('levers.')]
    for p in order + sorted(set(values) - set(order)):
        if p not in values:
            continue
        c = cur.get(p, {})
        rows.append(dict(parameter=p, kind='lever', description=c.get('description', ''), value=values[p], unit='', low='', high='', sources=c.get('sources', ''),
                         source_text=c.get('source_text', ''), date_read=c.get('date_read', ''), status=c.get('status') or 'not evidenced',
                         ledger=c.get('ledger', ''), lever_row=c.get('lever_row', ''), note=c.get('note') or 'no row in lever-register.md names it',
                         tag='' if c.get('sources') else 'lever with no register row' if not c.get('note') or 'no row' in c['note'] else 'lever, judgement constant (lever-register 4)',
                         question=c.get('question', '')))
    man = {d['name']: d for d in json.load(open(PACK / 'manifest.json', encoding='utf8'))['files']}
    for p in sorted(PACK.rglob('*')):
        if not (p.is_file() and p.suffix in ('.csv', '.json') and p.name != 'manifest.json'):
            continue
        rel = str(p.relative_to(PACK))
        d = man.get(rel)
        if d:
            n = d['rows']
            rows.append(dict(parameter=f'pack.GBR.{rel}', kind='pack', description=f"dataset `{d['dataset']}`, {n} rows, licence {d['licence']}, vintage {d['vintage']}", value=str(n), unit='rows', low='', high='',
                             sources='data/country-packs/GBR/manifest.json', source_text=d['source'], date_read=d['retrieved'], status='data', ledger='', lever_row='',
                             note='pack values are as published; the manifest names the source', tag='', question=''))
        else:
            rows.append(dict(parameter=f'pack.GBR.{rel}', kind='pack', description='file in the pack not listed in manifest.json', value='', unit='', low='', high='', sources='',
                             source_text='', date_read='', status='not evidenced', ledger='', lever_row='', note='not named in the manifest', tag='pack file the manifest does not name', question=''))
    return rows


def to_csv(rows):
    o = io.StringIO()
    w = csv.DictWriter(o, fieldnames=COLS, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return o.getvalue()


def cut(t, n):
    return t if len(t) <= n else t[:n - 1].rstrip() + '…'


def to_md(rows):
    src = source_tables()
    n = {k: sum(r['kind'] == k for r in rows) for k in ('register', 'lever', 'pack')}
    kinds = ('data', 'literature', 'assumption', 'not evidenced')
    line = lambda name, rs: f"| {name} | {len(rs)} | " + ' | '.join(str(sum(r['status'] == s for r in rs)) for s in kinds) + ' |'
    groups = [('register inputs', 'register'), ('levers', 'lever'), ('pack files', 'pack')]
    reg = [r for r in rows if r['kind'] == 'register']
    nosrc = [r for r in reg if not r['sources']]
    counts = '| Kind | Rows | data | literature | assumption | not evidenced |\n|---|---|---|---|---|---|\n' + '\n'.join(line(a, [r for r in rows if r['kind'] == k]) for a, k in groups) + '\n' + line('all', rows)
    counts += (f"\n\nOf the {n['register']} register inputs, {len(nosrc)} cite no source: {sum(r['status'] == 'assumption' for r in nosrc)} are marked (J) (judgement, \"assumption\") "
               f"and {sum(r['status'] == 'not evidenced' for r in nosrc)} are \"not evidenced\". {sum(not r['value'] for r in reg)} register rows have no single central value (text or list rows); their value cell is empty.")
    used = sorted({s for r in reg for s in r['sources'].split(';') if s}, key=lambda c: (re.match(r'[A-Z]+', c)[0], int(re.search(r'\d+', c)[0])))
    srows = []
    for c in used:
        cells, d = src[c]
        txt = (cells[0] if len(cells) <= 260 and len(cells[0]) <= 260 else cells[0][:259] + '…') + (f' <{cells[1]}>' if len(cells) > 1 and cells[1].startswith('http') else '')
        lic = cells[2] if len(cells) > 2 else '-'
        srows.append(f"| {c} | {txt} | {source_date(c, src) or '-'} | {lic if len(lic) <= 60 else lic[:59].rstrip() + '…'} |")
    body = []
    for r in rows:
        what = r['description'] if len(r['description']) <= 90 else r['description'][:89].rstrip() + '…'
        body.append('| ' + ' | '.join([r['parameter'], what, r['value'], cut(r['unit'], 40), r['low'], r['high'], r['sources'].replace(';', ', '), r['date_read'], r['status'],
                                       r['ledger'].replace(';', ', '), cut(r['lever_row'], 60)]) + ' |')
    t = TEMPLATE.read_text(encoding='utf8')
    for k, v in (('{{N_REG}}', n['register']), ('{{N_LEV}}', n['lever']), ('{{N_PACK}}', n['pack']), ('{{COUNTS}}', counts), ('{{SOURCES}}', '\n'.join(srows)), ('{{ROWS}}', '\n'.join(body)), ('{{RANKING}}', ranking_md(rows)), ('{{SOURCELESS}}', sourceless_md(rows))):
        t = t.replace(k, str(v))
    return t


def md_cell(t):
    return t.replace('|', '/').replace('\n', ' ')


def ranking_md(rows):
    """The ranking section (394c): the not-evidenced rows in the ranking csv, ranked by the move of political failure where a read gives it; a not-evidenced row missing from the csv is an error."""
    rk = {r['parameter']: r for r in csv.DictReader(open(RANKING, encoding='utf8'))}
    ne = [r['parameter'] for r in rows if r['status'] == 'not evidenced']
    missing = [p for p in ne if p not in rk]
    extra = [p for p in rk if p not in ne]
    if missing or extra:
        raise SystemExit(f'ranking csv out of step with the table: missing {missing}, not not-evidenced any more {extra}')
    num = lambda r: abs(float(r['move_pp'])) if re.fullmatch(r'-?[\d.]+', r['move_pp']) else None
    tiers = [('ranked', lambda r: (0, -(num(r) or 0), r['parameter'])), ('no movement', lambda r: (1, 0, r['parameter'])), ('unranked', lambda r: (2, 0, r['parameter']))]
    out = [f"{len(ne)} not-evidenced rows: {sum(rk[p]['tier'] == 'ranked' for p in ne)} ranked from an existing read, {sum(rk[p]['tier'] == 'no movement' for p in ne)} read as not moving the axes, {sum(rk[p]['tier'] == 'unranked' for p in ne)} unranked with the cheapest run that would rank them."]
    for t, key in tiers:
        rs = sorted((rk[p] for p in ne if rk[p]['tier'] == t), key=key)
        if t == 'unranked':
            out += ['', '### Unranked', '', '| Row | Why no read covers it | Cheapest run that would rank it |', '|---|---|---|'] + [f"| {r['parameter']} | {md_cell(r['measure'])} | {md_cell(r['cheapest_run'])} |" for r in rs]
        else:
            out += ['', f'### {t.capitalize()}' + (' (largest move of political failure first; moves not in percentage points come after the ones that are)' if t == 'ranked' else ''), '', '| Row | Move (points) | What the read shows | Read |', '|---|---|---|---|'] + [f"| {r['parameter']} | {r['move_pp']} | {md_cell(r['measure'])} | {md_cell(r['read'])} |" for r in rs]
    return '\n'.join(out)


def sourceless_md(rows):
    rs = [r for r in rows if not r['sources'] and r['kind'] != 'pack' or r['kind'] == 'pack' and not r['sources']]
    out = [f'{len(rs)} rows cite no source. Each has a tag from the register\'s own text: **J** (judgement, with the register\'s stated reason), **refers to** (the row cites another row\'s sources), **computed in the register**, **repo document or note only** (no source id), a **lever with no register row**, or a **pack file the manifest does not name**. A row that rests on a repo note and could take a source id has a one-line research question.', '',
           '| Row | Kind | Status | Tag | Research question |', '|---|---|---|---|---|']
    out += [f"| {r['parameter']} | {r['kind']} | {r['status']} | {md_cell(r['tag'])} | {md_cell(r['question'])} |" for r in rs]
    return '\n'.join(out)


def main(argv):
    rows = build_rows()
    outs = {OUT_CSV: to_csv(rows), OUT_MD: to_md(rows)}
    if '--check' in argv:
        bad = [str(p.relative_to(ROOT)) for p, t in outs.items() if not p.exists() or p.read_text(encoding='utf8') != t]
        print('differs: ' + ', '.join(bad) if bad else 'parameter provenance table is current')
        return 1 if bad else 0
    for p, t in outs.items():
        p.write_text(t, encoding='utf8')
    print(f'wrote {len(rows)} rows')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

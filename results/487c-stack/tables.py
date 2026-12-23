"""487c: tables.md from rows.csv (the 48 jobs' rows, concatenated).  python -I results/487c-stack/tables.py
A difference is always "with the instrument less without it": add = the arm on the pace-only baseline, leave = the full stack less the stack without it. One seed."""
import csv
from pathlib import Path

HERE = Path(__file__).parent
ROWS = list(csv.DictReader(open(HERE / 'rows.csv')))
GET = {r['cell']: r for r in ROWS}
A7 = ['W0-a-r4.74-l1', 'W1-a-r3.5-l3', 'W2-a-r3.5-l3', 'W3-a-r3.5-l3', 'W5-a-r3.5-l3', 'X5-y30-a', 'X3-a']
B1 = 'W0-b-r4.74-l1'
S8 = A7 + [B1]
CLASSES = ('fast', 'light75')
M = [('tier1_paths_pct', 'tier 1 %', 1), ('tier2_paths_pct', 'tier 2 %', 2), ('shortfall_paths_pct_gt_0p5', 'short >0.5% %', 1), ('unfinished_paths_pct', 'unfinished %', 1), ('retired_year_p50', 'retired P50', 0),
     ('retired_year_p90', 'P90', 0), ('fund_pct_gdp_p50_y100', 'fund y100, % GDP', 0), ('net_tax_pct_gdp_y91_100', 'net tax y91-100, % GDP', 1)]
ACTIONS = sorted({k for r in ROWS for k in r if k.endswith(('_changes', '_reversals'))}) + ['release_years', 'gate_shut_years']
# (instrument, the add-one pair, the leave-one-out pair)
PAIRS = [('R rate', ('P+R', 'P'), ('full', 'full-R')), ('H threshold', ('P+H', 'P'), ('full', 'full-H')), ('L levy', ('P+L', 'P'), ('full', 'full-L')), ('C release', ('P+GC', 'P+G'), ('full', 'full-C')),
         ('G target', ('P+G', 'P'), None), ('G target with C', ('P+GC', 'P'), ('full', 'full-GC'))]


def cell(cls, arm, s, variant=''):
    return GET[f'{cls}:{arm}{":" + variant if variant else ""}|{s}']


def val(r, k):
    v = float(r[k] or 0)
    return v


def fmt(k, v, d):
    if k.startswith('retired_year') and v > 300:
        return '>300'
    return f'{v:.{d}f}'


def diff(k, a, b, d):
    x, y = val(a, k), val(b, k)
    if k.startswith('retired_year') and (x > 300 or y > 300):
        return '0' if x > 300 and y > 300 else f'{fmt(k, y, d)} to {fmt(k, x, d)}'
    v = round(x - y, d)
    return f'{v:+.{d}f}' if v else '0'


def table(head, body):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(x) for x in r) + ' |' for r in body] + ['']


L = ['# 487c tables', '', 'Run 3 of the council design: 1,000 paths, one seed. >300: not retired by year 300 (median or P90). "x to y": the year without and with the instrument, when one is past 300.', '']
L += ['## A. Levels, every arm, the eight scenarios', '']
for s in S8:
    L += [f'### {s}', ''] + table(['class', 'arm'] + [m[1] for m in M], [[c, a] + [fmt(k, val(cell(c, a, s), k), d) for k, _, d in M] for c in CLASSES for a in ('P', 'P+R', 'P+H', 'P+L', 'P+G', 'P+GC', 'full', 'full-R', 'full-H', 'full-L', 'full-C', 'full-GC', 'gate')])
L += ['## B. What each instrument adds, on the baseline and in the full stack (both: with it less without it)', '', 'a: the range over the seven scenarios of situation a; b: its one scenario.', '']
for k, name, d in M:
    body = []
    for cls in CLASSES:
        for inst, add, leave in PAIRS:
            out = [cls, inst]
            for pair in (add, leave):
                if pair is None:
                    out += ['-', '-']
                    continue
                if k.startswith('retired_year'):
                    out += ['; '.join(diff(k, cell(cls, pair[0], s), cell(cls, pair[1], s), d) for s in ('W0-a-r4.74-l1', 'W5-a-r3.5-l3', 'X5-y30-a'))]
                else:
                    v = [val(cell(cls, pair[0], s), k) - val(cell(cls, pair[1], s), k) for s in A7]
                    out += [f'{min(v):+.{d}f} to {max(v):+.{d}f}']
                out += [diff(k, cell(cls, pair[0], B1), cell(cls, pair[1], B1), d)]
            body.append(out)
    note = ' (a: W0, W5, X5 in that order)' if k.startswith('retired_year') else ''
    L += [f'### {name}{note}', ''] + table(['class', 'instrument', 'add, a', 'add, b', 'in full, a', 'in full, b'], body)
L += ['## C. Actions and reversals: mean a path over 300 years, W0-a, W5-a and W0-b in that order', '']
for s in ('W0-a-r4.74-l1', 'W5-a-r3.5-l3', B1):
    L += [f'### {s}', ''] + table(['class', 'arm'] + [a.replace('_', ' ') for a in ACTIONS], [[c, a] + [f'{val(cell(c, a, s), k):.1f}' for k in ACTIONS] for c in CLASSES for a in ('P', 'P+R', 'P+H', 'P+L', 'P+G', 'P+GC', 'full', 'full-GC', 'gate')])
probe = [r for r in ROWS if r['group'] == 'probe']
L += ['## D. Probes of the six interactions (full stack unless named)', '', '### Windows x large x (W0-a-r3.5-l3 has W5-a-r3.5-l3 without its windows)', '']
body = []
for c in CLASSES:
    for x in (5, 10, 30):
        a = cell(c, 'full', 'W0-a-r3.5-l3', f'xmax{x}')
        b = cell(c, 'full', 'W5-a-r3.5-l3') if x == 30 else cell(c, 'full', 'W5-a-r3.5-l3', f'xmax{x}')
        body.append([c, x] + [f'{val(r, k):.{d}f}' for k, _, d in (M[0], M[2], M[3]) for r in (a, b)])
L += table(['class', 'x_max %'] + [f'{n}, {w}' for _, n, _ in (M[0], M[2], M[3]) for w in ('W0', 'W5')], body)
for title, scens, variants in (('Release x reserve floor s (Fast)', ('W0-a-r4.74-l1', B1, 'W2-a-r3.5-l3', 'X5-y30-a'), [('s 6', ''), ('s 3', 's3')]),):
    body = []
    for s in scens:
        for label, v in variants:
            body.append([s, label] + [f'{val(cell("fast", a, s, v), k):.{d}f}' for k, _, d in (M[0], M[2]) for a in ('full', 'full-C')])
    L += [f'### {title}', ''] + table(['scenario', 'floor'] + [f'{n}, {a}' for _, n, _ in (M[0], M[2]) for a in ('full', 'no C')], body)
body = []
for s in ('W0-a-r4.74-l1', B1, 'W2-a-r3.5-l3'):
    for g in (1, 2, 3):
        own = '-l1' in s and g == 1 or '-l3' in s and g == 3
        body.append([s, g] + [f'{val(cell("fast", a, s, "" if own else f"lag{g}"), k):.{d}f}' for k, _, d in (M[2], M[0], M[3]) for a in ('full', 'full-C')])
L += ['### Release x lag (Fast)', ''] + table(['scenario', 'lag'] + [f'{n}, {a}' for _, n, _ in (M[2], M[0], M[3]) for a in ('full', 'no C')], body)
body = []
for c in CLASSES:
    for s in ('W0-a-r4.74-l1', B1, 'W2-a-r3.5-l3', 'X5-y30-a'):
        for label, v in (('41.2', ''), ('46.3', 'foreign46')):
            body.append([c, s, label] + [f'{val(cell(c, a, s, v), k):.{d}f}' for k, _, d in (M[2], M[4], M[6]) for a in ('full', 'full-L')])
L += ['### Levy x native share I-D7j (the levy\'s ribbon)', ''] + table(['class', 'scenario', 'I-D7j %'] + [f'{n}, {a}' for _, n, _ in (M[2], M[4], M[6]) for a in ('full', 'no L')], body)
L += ['## E. Checks', '']
same = lambda a, b: all(a[k] == b[k] for k, _, _ in M)
L += [f'- Fast and Light-75 pace-only arms equal: {sum(same(cell("fast", "P", s), cell("light75", "P", s)) for s in S8)} of 8.',
      f'- Light never releases: P+GC equals P+G in {sum(same(cell("light75", "P+GC", s), cell("light75", "P+G", s)) for s in S8)} of 8, full-C equals full in {sum(same(cell("light75", "full-C", s), cell("light75", "full", s)) for s in S8)} of 8.',
      f'- Stepping: {sorted({r["stepping"] for r in ROWS})}; unsettled paths: {sum(int(r["unsettled_paths"]) for r in ROWS)}.', '']
(HERE / 'tables.md').write_text('\n'.join(L))
print(len(ROWS), 'rows', len(L), 'lines')

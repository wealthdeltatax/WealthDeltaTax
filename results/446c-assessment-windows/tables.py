"""446c: tables from `out/` (cells.csv, meta.json written by run.py). Usage: python -I results/446c-assessment-windows/tables.py out
One table per group of cells (situation, pace, paths, years, council), the arms in rows, the mean over seeds; the columns are the brief's measures and the separating diagnostic, each against A0 (the arm `n1-sync-overlay` of the group):
the refund cash (years 1 to 30, % of GDP, and its change against A0), the peak of the 95th percentile of the yearly refund, the receipts (years 1 to 30, and the change), the accrued unpaid refund liability and the receipts delayed (% of GDP,
year 10 and 100), the open balance at year 100 (billions), the premium paid (percent-of-GDP years to year 100), the breach (`fail_pct`, any year of the horizon), and the PV gap: the PV (s = 0, 1, 2 %, billions, to year 100 and 300) of cash
receipts less refunds against A0's, as a share of A0's, before and after adding the open balance (the in-flight)."""
import csv, json, sys
from collections import defaultdict
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else 'out')
rows = list(csv.DictReader(open(OUT / 'cells.csv')))
meta = json.loads((OUT / 'meta.json').read_text())
num = lambda v: float(v) if v not in ('', None) else None
grp = defaultdict(lambda: defaultdict(list))
for r in rows:
    grp[(r['sit'], r['x'], r['paths'], r['years'], r['council'])][r['arm']].append(r)


def mean(rs, k):
    v = [num(r.get(k)) for r in rs if num(r.get(k)) is not None]
    return sum(v) / len(v) if v else None


def pct(a, b):
    return '' if a is None or not b else f'{100.0 * (a / b - 1.0):+.1f}%'


def f(v, d=3):
    return '' if v is None else f'{v:.{d}g}'


def table(key, arms):
    base = next((v for a, v in arms.items() if a.split('@')[0] == 'n1-sync-overlay'), None)
    b = lambda k: mean(base, k) if base else None
    head = ['arm', 'breach any yr %', 'ref y1-30 % GDP', 'vs A0', 'ref peak p95', 'tax y1-30 % GDP', 'vs A0', 'owed y10', 'owed y100', 'due y10', 'due y100', 'open y100 bn', 'premium y1-100', 'PV100 gap s0', 'PV100+open s0', 'PV100 gap s2', 'PV300 gap s0', 'PV300+open s0']
    out = ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)]
    for a in sorted(arms, key=lambda a: (a.split('@')[0] != 'n1-sync-overlay', a)):
        rs, m = arms[a], (lambda k: mean(arms[a], k))
        gap = lambda y, s, opn=False: pct((m(f'pv{y}_s{s}') or 0) + ((m(f'open_y{y}') or 0) if opn else 0), b(f'pv{y}_s{s}')) if m(f'pv{y}_s{s}') is not None else ''
        cells = [a, f(m('fail_pct')), f(m('ref_pct_y1_30')), pct(m('ref_pct_y1_30'), b('ref_pct_y1_30')), f(m('ref_peak_p95')), f(m('tax_pct_y1_30')), pct(m('tax_pct_y1_30'), b('tax_pct_y1_30')),
                 f(m('owed_pct_y10')), f(m('owed_pct_y100')), f(m('due_pct_y10')), f(m('due_pct_y100')), f(m('open_y100')), f((m('prem_in_100') or 0) + (m('prem_out_100') or 0)),
                 gap(100, 0), gap(100, 0, True), gap(100, 2), gap(300, 0), gap(300, 0, True)]
        out.append('| ' + ' | '.join(cells) + ' |')
    return out


md = ['# 446c assessment windows: tables', '', f"cells {meta['cells']}, dry {meta['dry']}, wall {meta['wall_s']} s, failed {len(meta['failed'])}, equivalence unit {meta['equivalence_ok']}, full-size seconds {meta['full_size_seconds']}", '']
for key in sorted(grp):
    sit, x, paths, years, council = key
    md += [f'## Situation {sit}, pace x {x}, {paths} paths, {years} years, council {council}', ''] + table(key, grp[key]) + ['']
md += ['The PV gap is the PV of cash receipts less refunds against A0, as a share of A0. `+open` adds the balance still open at the year (receipts delayed less refunds owed). A synchronised mix has no settlement before its first window ends.', '']
(OUT / 'tables.md').write_text('\n'.join(md), encoding='utf-8')
print(f'wrote {OUT / "tables.md"}: {len(grp)} groups')

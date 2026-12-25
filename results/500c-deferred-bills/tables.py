"""500c tables from rows.csv (run 51766956381). `--merge DIR` first concatenates the 24 jobs' files (decoded by project/tools/decode_read.py into DIR/<job>/); it computes nothing.
Every figure is the mean over the three seeds of the row's value (a `_p50` is the median over paths; `_bn` is billions of pounds, mean over paths).
  python -I results/500c-deferred-bills/tables.py [--merge DIR]"""
import csv
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('t488', HERE.parent / '488c-confirmation' / 'tables.py')
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)
T.HERE = HERE
COST = ('seconds', 'block_seconds', 'peak_rss_gb')


def check(rows):
    """`annual` cells repeat 505c's (same seeds); `reset-soft5-hard` should equal `reset-soft5-none`. Returns text lines."""
    old = {(r['cell'], r['seed']): r for r in csv.DictReader(open(HERE.parent / '505c-area-rule' / 'rows.csv'))}
    n, bad, cols = 0, 0, set()
    for r in rows:
        case, s = r['cell'].split('|')
        o = old.get((f"{case.removeprefix('annual-')}|{s}", r['seed'])) if case in ('annual-area', 'annual-endpoint') else None
        if o:
            n += 1
            d = [k for k in o if k in r and k not in COST and k != 'cell' and o[k] != r[k]]
            bad += len(d)
            cols |= set(d)
    by = {(r['cell'], r['seed']): r for r in rows}
    hard = [(k, c) for (cell, seed), r in by.items() if cell.startswith('reset-soft5-hard') for k in [cell]
            for c in r if c not in COST and c != 'cell' and r[c] != by[(cell.replace('-hard-', '-none-'), seed)][c]]
    return [f'- Against 505c: {n} cell-seeds compared, {bad} values differ' + (f' (columns: {", ".join(sorted(cols))}).' if bad else '.'),
            f'- `reset-soft5-hard` against `reset-soft5-none`: {len(hard)} values differ.']


def main():
    if '--merge' in sys.argv:
        T.merge(sys.argv[sys.argv.index('--merge') + 1])
    rows = list(csv.DictReader(open(HERE / 'rows.csv')))
    g = {}
    for r in rows:
        g.setdefault(tuple(r['cell'].split('|')), []).append(r)
    assert len(g) == 32 and all(len(v) == 3 for v in g.values()), len(g)
    assert all(r['unsettled_paths'] == '0' for r in rows), 'unsettled'
    v = lambda c, k: sum(float(r[k]) for r in g[c]) / len(g[c])
    f = lambda c, k, d=2: f'{v(c, k):.{d}f}'
    out = ['# 500c tables', '', 'Run 51766956381, mean over 3 seeds of 1,000 paths. Cell = case and assessment rule.', '']
    for s in dict.fromkeys(s for _, s in g):
        cells = [c for c in g if c[1] == s]
        out += [f'## {s}', '', 'Receipts net of refunds, % of GDP a year (M1a, median path), and totals in billions.', '']
        out += T.table(['cell', 'M1a 1-30', '31-100', '101-300', 'receipts 1-30 bn', 'receipts 1-100 bn', 'refunds/tax %'],
                       [[c[0]] + [f(c, f'M1a_mean_{w}_p50') for w in ('y1_30', 'y31_100', 'y101_300')] + [f(c, 'receipts_bn_y1_30', 0), f(c, 'receipts_bn_y1_100', 0),
                        f'{-100 * v(c, "sum_refund_bn_p50") / v(c, "sum_tax_bn_p50"):.1f}'] for c in cells])
        out += ['Outcomes and write-offs (write-offs: billions, years 1 to 100).', '']
        out += T.table(['cell', 'tier 1 %', 'tier 2 %', 'short >0.5% GDP %', 'retired P50', 'unfinished %', 'fund y100 % GDP', 'fund y300', 'floor write-off', 'pension-lien write-off'],
                       [[c[0], f(c, 'tier1_paths_pct', 1), f(c, 'tier2_paths_pct'), f(c, 'shortfall_paths_pct_gt_0p5'), f(c, 'retired_year_p50', 0), f(c, 'unfinished_paths_pct', 1),
                         f(c, 'fund_pct_gdp_p50_y100', 0), f(c, 'fund_pct_gdp_p50_y300', 0), f(c, 'floor_wo_bn_y1_100', 1), f(c, 'lien_wo_bn_y1_100', 1)] for c in cells])
    out += ['## Checks', ''] + check(rows) + ['']
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    main()

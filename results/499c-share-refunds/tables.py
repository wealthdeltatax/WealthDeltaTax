"""499c tables from rows.csv (run 51786244660): python -I results/499c-share-refunds/tables.py  (writes tables.md). Every figure is the mean over the three seeds of the row's value (a `_p50` is the median over paths)."""
import csv
from pathlib import Path

HERE = Path(__file__).parent
W = ('y1_30', 'y31_100', 'y101_300')
U = ('1_30', '31_100', '101_300')
FORMS = ('today', 'units-0', 'units-0p5', 'units-1', 'units-0p5-low')


def table(head, rows):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(r) + ' |' for r in rows] + ['']


def main():
    g = {}
    for r in csv.DictReader(open(HERE / 'rows.csv')):
        g.setdefault(tuple(r['cell'].split('|')), []).append(r)
    v = lambda c, k: sum(float(r[k]) for r in g[c]) / len(g[c])
    cells = [(f, s) for s in sorted({s for _, s in g}) for f in FORMS]
    out = ['# 499c tables', '', 'Run 51786244660, mean over 3 seeds of 1,000 paths, `assessment_rule area`. units-X: share X of route A and B refunds taken in units; `low`: start is the low point.', '']

    def block(title, head, keys, d=2):
        out.extend([f'## {title}', ''] + table(['scenario', 'refunds', *head], [[s, f] + [f'{v((f, s), k):.{d}f}' for k in keys] for f, s in cells]))

    block('Money receipts net of money refunds, % of GDP a year (M1a, median path)', ['years 1-30', '31-100', '101-300'], [f'M1a_mean_{w}_p50' for w in W])
    block('Outcomes', ['tier 1 paths %', 'tier 2 paths %', 'short paths % (>0.1)', 'retired year p50', 'unfinished %', 'fund % GDP y100', 'y300'],
          ['tier1_paths_pct', 'tier2_paths_pct', 'shortfall_paths_pct_gt_0p1', 'retired_year_p50', 'unfinished_paths_pct', 'fund_pct_gdp_p50_y100', 'fund_pct_gdp_p50_y300'])
    block('Units passed to holders, % of GDP, total over the period (mean path)', ['years 1-30', '31-100', '101-300'], [f'unit_issued_{u}_mean' for u in U])
    block('Units paid back as tax, % of GDP, total over the period (mean path)', ['years 1-30', '31-100', '101-300'], [f'unit_paid_{u}_mean' for u in U])
    block('Units held, % of GDP, average over the period (mean path)', ['years 1-30', '31-100', '101-300'], [f'unit_held_{u}_mean' for u in U])
    block('Units held, % of GDP, 95th percentile path', ['years 1-30', '31-100', '101-300'], [f'unit_held_{u}_p95' for u in U])
    block('Held past vesting, % of GDP, years 101-300 (mean path)', ['no wait', '5 years', '10 years'], [f'unit_redeemable{y}_101_300_mean' for y in (0, 5, 10)], 3)
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    main()

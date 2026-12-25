"""503c tables from rows.csv and series.csv.gz (run 51776271559): python -I results/503c-spending-gifts/tables.py  (writes tables.md). Every figure is the mean over the three seeds of the row's value (a `_p50` is the median over paths)."""
import csv
import gzip
from pathlib import Path

HERE = Path(__file__).parent
W = ('y1_30', 'y31_100', 'y101_300')
YEARS = ('30', '100', '300')


def table(head, rows):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(r) + ' |' for r in rows] + ['']


def main():
    g, s = {}, {}
    for r in csv.DictReader(open(HERE / 'rows.csv')):
        g.setdefault(r['cell'], []).append(r)
    for r in csv.DictReader(gzip.open(HERE / 'series.csv.gz', 'rt')):
        s.setdefault((r['cell'], r['year']), []).append(r)
    mean = lambda rows, k: sum(float(r[k]) for r in rows) / len(rows)
    years = sorted({y for _, y in s}, key=int)
    print('series years:', ' '.join(years))
    arms = list(dict.fromkeys(c.split('|')[0].rsplit('-', 1)[0] for c in g))
    f = lambda x, d=2: f'{x:.{d}f}'
    out = ['# 503c tables', '', 'Run 51776271559, mean over 3 seeds of 1,000 paths. Recommended policy. Every arm differs from `control` only in the spending or gift lever.', '']
    for sc in ('W0-a-r4.74-l1', 'W0-b-r4.74-l1'):
        for rule in ('endpoint', 'area'):
            cell = {a: f'{a}-{rule}|{sc}' for a in arms}
            v = lambda a, k: mean(g[cell[a]], k)
            out += [f'## {sc}, {rule} rule', '', '### Receipts net of refunds (M1a, % of GDP a year) and refunds', '']
            out += table(['arm', 'years 1-30', '31-100', '101-300', 'tax over 300 years, % of control', 'refunds / tax %', 'tier 1 %'],
                         [[a] + [f(v(a, f'M1a_mean_{w}_p50')) for w in W] + [f(100 * v(a, 'sum_tax_bn_p50') / v('control', 'sum_tax_bn_p50'), 0),
                          f(-100 * v(a, 'sum_refund_bn_p50') / v(a, 'sum_tax_bn_p50'), 1), f(v(a, 'tier1_paths_pct'), 1)] for a in arms])
            out += ['### Fund, retirement and concentration', '', 'Top shares are of total household wealth, taxed, median path, at years 30, 100 and 300.', '']
            out += table(['arm', 'fund y100 % GDP', 'fund y300', 'retired P50', 'unfinished %', 'short >0.5% GDP %'] + [f'top {t}% y{y}' for t in (1, 10) for y in YEARS],
                         [[a, f(v(a, 'fund_pct_gdp_p50_y100'), 0), f(v(a, 'fund_pct_gdp_p50_y300'), 0), f(v(a, 'retired_year_p50'), 0), f(v(a, 'unfinished_paths_pct'), 1), f(v(a, 'shortfall_paths_pct_gt_0p5'))]
                          + [f(100 * mean(s[cell[a], y], f'top{t}_share_taxed_p50'), 1) if (cell[a], y) in s else '-' for t in (1, 10) for y in YEARS] for a in arms])
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    main()

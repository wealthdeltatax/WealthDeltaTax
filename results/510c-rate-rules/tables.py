"""510c tables from rows.csv and series.csv.gz (run 51911061050): python -I results/510c-rate-rules/tables.py  (writes tables.md). Every figure is the mean over the three seeds of the row's value (a `_p50` is the median over paths)."""
import csv
import gzip
from pathlib import Path

HERE = Path(__file__).parent
W = ('y1_30', 'y31_100', 'y101_300')
FORMS = ('today', 'units', 'lower-sold3', 'lower-never')
RULES = ('endpoint', 'area')


def table(head, rows):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(r) + ' |' for r in rows] + ['']


def main():
    g, s = {}, {}
    for r in csv.DictReader(open(HERE / 'rows.csv')):
        g.setdefault(r['cell'], []).append(r)
    for r in csv.DictReader(gzip.open(HERE / 'series.csv.gz', 'rt')):
        s.setdefault((r['cell'], r['year']), []).append(r)
    mean = lambda rows, k: sum(float(r[k]) for r in rows) / len(rows)
    out = ['# 510c tables', '', 'Run 51911061050, mean over 3 seeds of 1,000 paths. `units`: cap at value received; `lower`: unsold shares at the lower value, sold after 3 years or never. Unit share 0.5 for A and B, start entry.', '']
    for sc in sorted({c.split('|')[1] for c in g}):
        cells = [(r, f, f'{f}-{r}|{sc}') for r in RULES for f in FORMS]
        v = lambda c, k: mean(g[c], k)
        out += [f'## {sc}', '', '### Receipts net of money refunds (M1a, % of GDP a year) and refunds', '']
        out += table(['rule', 'refunds', 'years 1-30', '31-100', '101-300', 'money refunds / tax %', 'tier 1 %', 'tier 2 %'],
                     [[r, f] + [f'{v(c, f"M1a_mean_{w}_p50"):.2f}' for w in W] + [f'{-100 * v(c, "sum_refund_bn_p50") / v(c, "sum_tax_bn_p50"):.1f}', f'{v(c, "tier1_paths_pct"):.1f}', f'{v(c, "tier2_paths_pct"):.1f}'] for r, f, c in cells])
        out += ['### Fund, retirement, units, concentration', '', 'Units held: % of GDP, average over years 101-300, mean path. Top 1% share: taxed, median path.', '']
        out += table(['rule', 'refunds', 'fund y100 % GDP', 'y300', 'retired P50', 'unfinished %', 'short >0.5% GDP %', 'units held', 'top 1% y30', 'y100', 'y300'],
                     [[r, f, f'{v(c, "fund_pct_gdp_p50_y100"):.0f}', f'{v(c, "fund_pct_gdp_p50_y300"):.0f}', f'{v(c, "retired_year_p50"):.0f}', f'{v(c, "unfinished_paths_pct"):.1f}', f'{v(c, "shortfall_paths_pct_gt_0p5"):.2f}',
                       f'{v(c, "unit_held_101_300_mean"):.2f}'] + [f'{100 * mean(s[c, y], "top1_share_taxed_p50"):.1f}' for y in ('30', '100', '300')] for r, f, c in cells])
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    main()

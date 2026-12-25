"""505c tables from rows.csv (run 51670447378): python -I results/505c-area-rule/tables.py  (writes tables.md). Every figure is the mean over the three seeds of the row's value (a `_p50` is the median over paths)."""
import csv
from pathlib import Path

HERE = Path(__file__).parent
W = ('y1_30', 'y31_100', 'y101_300')


def load(name='rows.csv'):
    g = {}
    for r in csv.DictReader(open(HERE / name)):
        g.setdefault(tuple(r['cell'].split('|')), []).append(r)
    return g


def table(head, rows):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(r) + ' |' for r in rows] + ['']


def main():
    g = load()
    v = lambda c, k: sum(float(r[k]) for r in g[c]) / len(g[c])
    f = lambda x, d=2: f'{x:.{d}f}'
    scen = list(dict.fromkeys(s for t, s in g if t == 'endpoint'))
    cells = [(t, s) for s in scen for t in ('endpoint', 'area')]
    out = ['# 505c tables', '', 'Run 51670447378, mean over 3 seeds of 1,000 paths. endpoint / area.', '', '## Receipts net of refunds, % of GDP a year (M1a, median path)', '']
    out += table(['scenario', 'rule', 'years 1-30', '31-100', '101-300', 'refunds / tax over 300 years %', 'heir and death share of tax %'],
                 [[s, t] + [f(v((t, s), f'M1a_mean_{w}_p50')) for w in W] + [f(-100 * v((t, s), 'sum_refund_bn_p50') / v((t, s), 'sum_tax_bn_p50'), 1),
                  f(100 * (v((t, s), 'sum_heir_bn_p50') + v((t, s), 'sum_death_tax_bn_p50')) / v((t, s), 'sum_tax_bn_p50'), 1)] for t, s in cells])
    out += ['## Outcomes', '']
    out += table(['scenario', 'rule', 'tier 1 %', 'tier 2 %', 'short >0.5% GDP %', 'retired P50', 'unfinished %', 'fund y100 % GDP', 'fund y300 % GDP'],
                 [[s, t, f(v((t, s), 'tier1_paths_pct'), 1), f(v((t, s), 'tier2_paths_pct')), f(v((t, s), 'shortfall_paths_pct_gt_0p5')), f(v((t, s), 'retired_year_p50'), 0),
                   f(v((t, s), 'unfinished_paths_pct'), 1), f(v((t, s), 'fund_pct_gdp_p50_y100'), 0), f(v((t, s), 'fund_pct_gdp_p50_y300'), 0)] for t, s in cells])
    bands = ('D4-5', 'D6-7', 'D8-9', 'D10')
    out += ['## Burden by wealth', '', 'Net wealth tax over start-of-year wealth in life, % a year (median path), by wealth band; `rich` is the model burden measure for the rich lines, cumulative over the window (% of mean wealth).', '']
    for s in scen[:2]:
        out += [f'### {s}', '']
        for w in W:
            out += [f'Years {w[1:].replace("_", "-")}', ''] + table(['rule'] + list(bands) + ['rich (window total)'], [[t] + [f(v((t, s), f'eff_rate_inlife_pct_{b}_mean_{w}_p50'), 3) for b in bands]
                                                                     + [f(v((t, s), f'burden_wealth_rich_pct_{w}_p50'), 1)] for t in ('endpoint', 'area')])
    out += ['## Recalibration options under area (none chosen)', '']
    for s in scen[:2]:
        tags = ['endpoint', 'area'] + sorted(t for t, x in g if x == s and t.startswith('area-'))
        out += [f'### {s}', ''] + table(['cell', 'M1a 1-30', '31-100', '101-300'] + [f'{b} 1-30' for b in bands] + ['tier 1 %', 'short %', 'retired P50', 'fund y100'],
            [[t] + [f(v((t, s), f'M1a_mean_{w}_p50')) for w in W] + [f(v((t, s), f'eff_rate_inlife_pct_{b}_mean_y1_30_p50'), 3) for b in bands]
             + [f(v((t, s), 'tier1_paths_pct'), 1), f(v((t, s), 'shortfall_paths_pct_gt_0p5')), f(v((t, s), 'retired_year_p50'), 0), f(v((t, s), 'fund_pct_gdp_p50_y100'), 0)] for t in tags])
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    main()

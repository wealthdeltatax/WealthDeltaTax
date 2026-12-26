"""507c tables from rows.csv (run 51913216655): python -I results/507c-fund-units/tables.py  (writes tables.md). Every figure is the mean over the three seeds of the row's value (a `_p50` is the median over paths, `_p95` the 95th)."""
import csv
from pathlib import Path

HERE = Path(__file__).parent


def main():
    g = {}
    for r in csv.DictReader(open(HERE / 'rows.csv')):
        g.setdefault(tuple(r['cell'].split('|')), []).append(r)
    cells = sorted(g, key=lambda c: c[1])                                             # by scenario; the study's order of cells within it
    out = ['# 507c tables', '', 'Run 51913216655, mean over 3 seeds of 1,000 paths, horizon 300, `assessment_rule area`. Cells are defined in `run.py`; `today` pays refunds in cash and `no-ledger` is 499c\'s units without this ledger.', '']

    def v(c, k, d):
        x = [float(r[k]) for r in g[c] if r.get(k, '') != '']
        return f'{sum(x) / len(x):.{d}f}' if x else '-'

    def block(title, cols, d=2, scale=1):
        head = ['scenario', 'cell', *[h for h, _ in cols]]
        out.extend([f'## {title}', '', '| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)])
        out.extend('| ' + ' | '.join([c[1], c[0], *[v(c, k, d) for _, k in cols]]) + ' |' for c in cells)
        out.append('')

    Y = (10, 30, 100, 300)
    block('Outcomes', [('tier 1 paths %', 'tier1_paths_pct'), ('tier 2 paths %', 'tier2_paths_pct'), ('short paths % (>0.1)', 'shortfall_paths_pct_gt_0p1'), ('retired year p50', 'retired_year_p50'),
                       ('unfinished %', 'unfinished_paths_pct'), ('fund % GDP y100', 'fund_pct_gdp_p50_y100'), ('y300', 'fund_pct_gdp_p50_y300')])
    block('Money receipts net of refunds, % of GDP a year (M1a, median path)', [('years 1-30', 'M1a_mean_y1_30_p50'), ('31-100', 'M1a_mean_y31_100_p50'), ('101-300', 'M1a_mean_y101_300_p50')])
    block("State's share of the units: lowest, and how often it is gone", [('lowest, median path', 'state_share_low_p50'), ('lowest, 5% of paths below', 'state_share_low_p95'), ('paths out of units %', 'paths_out_of_units_pct'),
                                                                        ('paths with an unpriced year %', 'paths_no_price_pct'), ('paths with a deferred redemption %', 'paths_deferred_pct')], 3)
    block('Share of the supply held outside, median path', [(f'y{y}', f'share_out_y{y}_p50') for y in Y], 3)
    block('Share of the supply held outside, 95th percentile', [(f'y{y}', f'share_out_y{y}_p95') for y in Y], 3)
    block('Outside claim, % of GDP, median path', [(f'y{y}', f'claim_gdp_y{y}_p50') for y in Y], 1)
    for k, t in (('money', 'Tax paid in money'), ('issued', 'Units passed to holders'), ('paid', 'Units paid back as tax'), ('redeemed', 'Redemptions paid from L')):
        block(f'{t}, % of GDP in the year, median path', [(f'y{y}', f'{k}_gdp_y{y}_p50') for y in Y], 2)
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    main()

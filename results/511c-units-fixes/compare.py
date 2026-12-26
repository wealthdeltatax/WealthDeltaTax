"""511c: 507c's reported figures before and after, from the two rows.csv files: python -I results/511c-units-fixes/compare.py  (writes compare.md). Mean over the three seeds."""
import csv
from pathlib import Path

HERE = Path(__file__).parent
COLS = (('tier 1 paths %', 'tier1_paths_pct', 2), ('tier 2 paths %', 'tier2_paths_pct', 2), ('short paths % (>0.1)', 'shortfall_paths_pct_gt_0p1', 2), ('retired year p50', 'retired_year_p50', 2),
        ('unfinished %', 'unfinished_paths_pct', 2), ('fund % GDP y100', 'fund_pct_gdp_p50_y100', 1), ('fund % GDP y300', 'fund_pct_gdp_p50_y300', 0), ('money net of refunds y1-30, % GDP', 'M1a_mean_y1_30_p50', 3),
        ('money net of refunds y101-300, % GDP', 'M1a_mean_y101_300_p50', 3), ('outside share y10 p95', 'share_out_y10_p95', 3), ('lowest state share, 5th pct', 'state_share_low_p95', 3),
        ('paths out of units %', 'paths_out_of_units_pct', 3), ('paths with no price %', 'paths_no_price_pct', 3), ('paths deferred %', 'paths_deferred_pct', 3))


def main():
    def read(p):
        g = {}
        for r in csv.DictReader(open(p)):
            g.setdefault(r['cell'], []).append(r)
        return g
    old, new = read(HERE.parent / '507c-fund-units' / 'rows.csv'), read(HERE / 'rows.csv')
    mean = lambda g, c, k: sum(float(r[k]) for r in g[c]) / len(g[c])
    out = ['# 511c compare', '', '507c (run 51913216655) then 511c (run 51948207351): the same cells, seeds and paths; mean over 3 seeds.', '']
    cells = sorted(new, key=lambda c: c.split('|')[::-1])
    out += ['| figure | ' + ' | '.join(f'{c.split("|")[0]} {c.split("|")[1][:4]}' for c in cells) + ' |', '|' + '---|' * (len(cells) + 1)]
    for h, k, d in COLS:
        out.append(f'| {h} | ' + ' | '.join(f'{mean(old, c, k):.{d}f} → {mean(new, c, k):.{d}f}' for c in cells) + ' |')
    (HERE / 'compare.md').write_text('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()

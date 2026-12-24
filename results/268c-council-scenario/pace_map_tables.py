"""356c: builds pace-map.md and pace_map.csv from the map_<sit>_<seed>_<x>.json rows of the `map` stage.
Usage: python -I results/268c-council-scenario/pace_map_tables.py ROWS_DIR OUT_DIR
Nothing is chosen: the old x (23.7 in a, 49.4 in b) and the largest x at which political failure is still under 50, 33 and 25% (mean of the two seeds; failure rises with x) are marked as information only."""
import sys, json, glob, csv, os

rows_dir, out = sys.argv[1], sys.argv[2]
rows = [json.load(open(f)) for f in sorted(glob.glob(f'{rows_dir}/**/map_*.json', recursive=True))]
OLD = {'a': 23.7, 'b': 49.4}
LABEL = {'a': 'a: 1.1% growth, net financial and pension', 'b': 'b: 2.1% growth, all four classes'}
med = lambda d: d['median']
rng = lambda d: None if d['p10'] is None else f"{d['p10']:.0f}-{d['p90']:.0f}"
fmt = lambda v, p=1: '' if v is None else f'{v:.{p}f}'
rp = lambda d: 'never' if d is None else None
pc = lambda v: '' if v is None else f'{100 * v:.1f}'
cols = ['sit', 'x', 'seed', 'paths', 'horizon', 'six_median', 'six_p10', 'six_p90', 'six_never_pct', 'nine_median', 'nine_p10', 'nine_p90', 'nine_never_pct', 'political_failure_pct', 'fund_failure_pct', 'refund_unpaid_pct',
        'gov_share_paths_pct', 'gov_peak_year_median', 'gov_total_pct_gdp_median', 'gov_peak_claim_pct_gdp_median', 'payer_share_y30_median', 'bloc_six_y30_median', 'bloc_nine_y30_median', 'bloc_half_six_y30_median', 'bloc_half_nine_y30_median']


def flat(r):
    g = lambda k: r[k]['median']
    return dict(sit=r['sit'], x=r['x'], seed=r['seed'], paths=r['paths'], horizon=r['horizon'], six_median=g('years_six'), six_p10=r['years_six']['p10'], six_p90=r['years_six']['p90'], six_never_pct=100 * r['never_six'],
                nine_median=g('years_nine'), nine_p10=r['years_nine']['p10'], nine_p90=r['years_nine']['p90'], nine_never_pct=100 * r['never_nine'], political_failure_pct=100 * r['political_failure'],
                fund_failure_pct=100 * r['fund_failure'], refund_unpaid_pct=100 * r['refund_unpaid'], gov_share_paths_pct=100 * r['gov_share_paths'], gov_peak_year_median=g('gov_peak_year'),
                gov_total_pct_gdp_median=g('gov_total_pct_gdp'), gov_peak_claim_pct_gdp_median=g('gov_peak_claim_pct_gdp'), payer_share_y30_median=100 * g('payer_share_y30') if g('payer_share_y30') is not None else None,
                bloc_six_y30_median=g('bloc_share_six_y30'), bloc_nine_y30_median=g('bloc_share_nine_y30'), bloc_half_six_y30_median=g('bloc_half_six_y30'), bloc_half_nine_y30_median=g('bloc_half_nine_y30'))


flat_rows = sorted((flat(r) for r in rows), key=lambda d: (d['sit'], d['x'], d['seed']))
os.makedirs(out, exist_ok=True)
with open(f'{out}/pace_map.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, cols)
    w.writeheader()
    w.writerows(flat_rows)

md = ['# The pace map under the headline setting (356c)', '',
      'Setting: `line_anchor` external, `line_growth` cohort, `promise_regime` backstop (unlimited). Council rule, scenario none, levy 2.82% of GDP, 1,000 paths a seed, seeds 20261118 and 20261125, horizon 300 years.',
      'Years are from the start of replacement; "never" is the share of paths that do not finish within the horizon. Columns are the mean of the two seeds unless a seed is named; `spread` is the gap between the seeds.',
      'The bloc and the payer share are read at year 30 (median over paths). Nothing here is a chosen x.', '']
for sit in ('a', 'b'):
    R = [d for d in flat_rows if d['sit'] == sit]
    xs = sorted({d['x'] for d in R})
    if not xs:
        continue
    md += [f'## Situation {LABEL[sit]}', '',
           '| x | six median (P10-P90) | spread | six never % | nine median (P10-P90) | spread | nine never % | political fail % (diagnostic) | fund fail % (diagnostic) | unpaid refund % | gov draw: paths % | peak yr | total, sum of yearly % GDP | peak claim % GDP | payer share y30 % | bloc six y30 | bloc nine y30 |',
           '|' + '---|' * 17]
    pf = {}
    for x in xs:
        s = [d for d in R if d['x'] == x]
        m = lambda k: None if any(d[k] is None for d in s) else sum(d[k] for d in s) / len(s)
        sp = lambda k: None if any(d[k] is None for d in s) else max(d[k] for d in s) - min(d[k] for d in s)
        pf[x] = m('political_failure_pct')
        nine = lambda m: 'none finish' if m('nine_median') is None else f"{fmt(m('nine_median'))} ({fmt(m('nine_p10'), 0)}-{fmt(m('nine_p90'), 0)})"
        mark = ' (old x)' if abs(x - OLD[sit]) < 1e-9 else ''
        md.append(f"| {x:g}{mark} | {fmt(m('six_median'))} ({fmt(m('six_p10'), 0)}-{fmt(m('six_p90'), 0)}) | {fmt(sp('six_median'))} | {fmt(m('six_never_pct'))} | {nine(m)} | {fmt(sp('nine_median'))} | {fmt(m('nine_never_pct'))} | "
                  f"{fmt(pf[x])} | {fmt(m('fund_failure_pct'))} | {fmt(m('refund_unpaid_pct'))} | {fmt(m('gov_share_paths_pct'))} | {fmt(m('gov_peak_year_median'), 0)} | {fmt(m('gov_total_pct_gdp_median'))} | {fmt(m('gov_peak_claim_pct_gdp_median'))} | "
                  f"{fmt(m('payer_share_y30_median'))} | {fmt(m('bloc_six_y30_median'), 3)} | {fmt(m('bloc_nine_y30_median'), 3)} |")
    def interp(level):
        pts = sorted((x, pf[x]) for x in xs if pf[x] is not None)
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if (y0 - level) * (y1 - level) <= 0 and y0 != y1:
                return x0 + (level - y0) / (y1 - y0) * (x1 - x0)
        return None
    at_old = interp_at = None
    pts = sorted((x, pf[x]) for x in xs if pf[x] is not None)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= OLD[sit] <= x1:
            at_old = y0 + (OLD[sit] - x0) / (x1 - x0) * (y1 - y0)
    md += ['', f'Old x (information only): {OLD[sit]}, not on the grid; political failure there is about ' + (f'{at_old:.0f}%' if at_old is not None else 'n/a') + ' by linear interpolation between its two neighbouring grid points.']
    for lim in (50, 33, 25):
        c = interp(lim)
        ok = [x for x in xs if pf[x] is not None and pf[x] < lim]
        md.append(f'- Largest grid x with political failure under {lim}%: ' + (f'{max(ok):g}' if ok else 'none on the grid') + (f'; linear crossing at x about {c:.1f}' if c is not None else '') + '.')
    md.append('')
md += ['## Reading notes', '',
       '- Failure rises with x in both situations. The seed spread of the median years is at most 1 year for the six and 2 for the nine (8 for the nine at b, x 100, where the nine are bimodal); the political-failure columns are the mean of two 1,000-path seeds.',
       '- "Never" counts a path that does not finish inside 300 years, which includes every path that fails politically before it finishes, so the never-share of the nine rises with x with the failures. The nine median is over the paths that finish, so at the fast paces it is conditional on not failing; at x 5 no path finishes the nine in 300 years.',
       '- Fund failure and unpaid refund are 0 in every row: under the unlimited backstop the government pays what the fund cannot. The cost is the gov-draw columns: share of paths that need it, the median peak year, the sum of the yearly draws in % of GDP (not a stock) and the median peak outstanding claim, over the paths that draw.',
       '- The payer share at year 30 is read in steps of 0.1 (the model counts payers by wealth decile) and does not move with x; the bloc is the M16 share at year 30, which is 0 where no tax is replaced by then.',
       '- Horizon 300 years (as 341c); the committed 100-year solves are not comparable row for row. The old x is not a grid point; the value shown is interpolated.', '']
NO_AXES = "**Failure axes: no axes in this study.** It kept the per-path flags of failure (a political-failure or fund-failure year at 1e-9 of GDP), not each path's maximum gap, years in breach or lowest runway, so the three axes of 382c cannot be printed from its data; the headline run's pages carry them (`results/292c-headline/`). The failure columns below and the largest x under 50, 33 and 25% are numerical diagnostics, not material verdicts, and never a fallback for the axes; \"never\" means not by the horizon."
md.insert(1, '')
md.insert(2, NO_AXES)
open(f'{out}/pace-map.md', 'w').write('\n'.join(md) + '\n')
print('\n'.join(md))
print('CSV', len(flat_rows), 'rows')

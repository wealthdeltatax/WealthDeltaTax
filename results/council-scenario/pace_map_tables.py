"""356c: builds pace-map.md and pace_map.csv from the map_<sit>_<seed>_<x>.json rows of the `map` stage.
Usage: python -I results/council-scenario/pace_map_tables.py ROWS_DIR OUT_DIR
Nothing is chosen: the old x (23.7 in a, 49.4 in b) and the first x at which political failure is under 50, 33 and 25% (mean of the two seeds) are marked as information only."""
import sys, json, glob, csv, os

rows_dir, out = sys.argv[1], sys.argv[2]
rows = [json.load(open(f)) for f in sorted(glob.glob(f'{rows_dir}/**/map_*.json', recursive=True))]
OLD = {'a': 23.7, 'b': 49.4}
LABEL = {'a': 'a: 1.1% growth, net financial and pension', 'b': 'b: 2.1% growth, all four classes'}
med = lambda d: d['median']
rng = lambda d: None if d['p10'] is None else f"{d['p10']:.0f}-{d['p90']:.0f}"
fmt = lambda v, p=1: '' if v is None else f'{v:.{p}f}'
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
           '| x | six median (P10-P90) | spread | six never % | nine median (P10-P90) | spread | nine never % | political fail % | fund fail % | unpaid refund % | gov draw: paths % | peak yr | total % GDP | peak claim % GDP | payer share y30 % | bloc six y30 | bloc nine y30 |',
           '|' + '---|' * 17]
    pf = {}
    for x in xs:
        s = [d for d in R if d['x'] == x]
        m = lambda k: None if any(d[k] is None for d in s) else sum(d[k] for d in s) / len(s)
        sp = lambda k: None if any(d[k] is None for d in s) else max(d[k] for d in s) - min(d[k] for d in s)
        pf[x] = m('political_failure_pct')
        mark = ' (old x)' if abs(x - OLD[sit]) < 1e-9 else ''
        md.append(f"| {x:g}{mark} | {fmt(m('six_median'))} ({fmt(m('six_p10'), 0)}-{fmt(m('six_p90'), 0)}) | {fmt(sp('six_median'))} | {fmt(m('six_never_pct'))} | {fmt(m('nine_median'))} ({fmt(m('nine_p10'), 0)}-{fmt(m('nine_p90'), 0)}) | {fmt(sp('nine_median'))} | {fmt(m('nine_never_pct'))} | "
                  f"{fmt(pf[x])} | {fmt(m('fund_failure_pct'))} | {fmt(m('refund_unpaid_pct'))} | {fmt(m('gov_share_paths_pct'))} | {fmt(m('gov_peak_year_median'), 0)} | {fmt(m('gov_total_pct_gdp_median'))} | {fmt(m('gov_peak_claim_pct_gdp_median'))} | "
                  f"{fmt(m('payer_share_y30_median'))} | {fmt(m('bloc_six_y30_median'), 3)} | {fmt(m('bloc_nine_y30_median'), 3)} |")
    md += ['', f'Old x (information only): {OLD[sit]}. The grid has no row at the old x unless it is listed above; political failure at the nearest grid points brackets it.']
    for lim in (50, 33, 25):
        hit = [x for x in xs if pf[x] is not None and pf[x] < lim]
        first = min(hit) if hit else None
        md.append(f'- First grid x with political failure under {lim}%: ' + (f'{first:g}' if first is not None else 'none on the grid') + '.')
    md.append('')
open(f'{out}/pace-map.md', 'w').write('\n'.join(md) + '\n')
print('\n'.join(md))
print('CSV', len(flat_rows), 'rows')

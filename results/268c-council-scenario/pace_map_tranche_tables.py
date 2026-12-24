"""359c: builds pace-map-tranche.md and pace_map_tranche.csv from the map_<sit>_<seed>_<x>_N<net>.json rows of pace_map_tranche.py. Usage: python -I results/268c-council-scenario/pace_map_tranche_tables.py ROWS_DIR OUT_DIR
One block per situation and N; columns as 356c's `pace-map.md` (the constant 2.82% levy rows are 356c's: results/268c-council-scenario/pace-map.md), values the mean of the two seeds, `spread` the gap between them. Nothing here is a chosen x or N."""
import sys, json, glob, csv, os

rows_dir, out = sys.argv[1], sys.argv[2]
rows = [json.load(open(f)) for f in sorted(glob.glob(f'{rows_dir}/**/map_*_N*.json', recursive=True))]
LABEL = {'a': 'a: 1.1% growth, net financial and pension', 'b': 'b: 2.1% growth, all four classes'}
fmt = lambda v, p=1: '' if v is None else f'{v:.{p}f}'
g = lambda r, k: r[k]['median']
cols = ['sit', 'levy_net', 'x', 'seed', 'paths', 'horizon', 'carry', 'started_pct', 'six_median', 'six_p10', 'six_p90', 'six_never_pct', 'nine_median', 'nine_p10', 'nine_p90', 'nine_never_pct', 'political_failure_pct', 'fund_failure_pct',
        'refund_unpaid_pct', 'gov_share_paths_pct', 'gov_peak_year_median', 'gov_total_pct_gdp_median', 'gov_peak_claim_pct_gdp_median', 'payer_share_y30_median', 'bloc_six_y30_median', 'bloc_nine_y30_median']
flat = [dict(sit=r['sit'], levy_net=r['levy_net'], x=r['x'], seed=r['seed'], paths=r['paths'], horizon=r['horizon'], carry=r['carry'], started_pct=100 * r['started_share'], six_median=g(r, 'years_six'), six_p10=r['years_six']['p10'],
             six_p90=r['years_six']['p90'], six_never_pct=100 * r['never_six'], nine_median=g(r, 'years_nine'), nine_p10=r['years_nine']['p10'], nine_p90=r['years_nine']['p90'], nine_never_pct=100 * r['never_nine'],
             political_failure_pct=100 * r['political_failure'], fund_failure_pct=100 * r['fund_failure'], refund_unpaid_pct=100 * r['refund_unpaid'], gov_share_paths_pct=100 * r['gov_share_paths'],
             gov_peak_year_median=g(r, 'gov_peak_year'), gov_total_pct_gdp_median=g(r, 'gov_total_pct_gdp'), gov_peak_claim_pct_gdp_median=g(r, 'gov_peak_claim_pct_gdp'),
             payer_share_y30_median=None if g(r, 'payer_share_y30') is None else 100 * g(r, 'payer_share_y30'), bloc_six_y30_median=g(r, 'bloc_share_six_y30'), bloc_nine_y30_median=g(r, 'bloc_share_nine_y30')) for r in rows]
flat.sort(key=lambda d: (d['sit'], d['levy_net'], d['x'], d['seed']))
os.makedirs(out, exist_ok=True)
with open(f'{out}/pace_map_tranche.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, cols)
    w.writeheader()
    w.writerows(flat)
md = ['# The pace map under the tranche levy, x by N (359c)', '',
      'Setting: `line_anchor` external, `line_growth` cohort, `promise_regime` backstop (unlimited), tranche levy with net rate N (% of GDP; K = N / 6.09), **`pace_carry` on** (the 350c setting; 356c\'s constant-levy map did not state it and ran with it off), council rule, scenario none, 1,000 paths a seed, seeds 20261118 and 20261125, horizon 300 years.',
      'Years are from the start of replacement; "never" is the share of paths that do not finish within the horizon (it includes paths where the replacement never starts: `started` is the share that do start). Columns are the mean of the two seeds; `spread` is the gap between the seeds.',
      'The bloc and the payer share are read at year 30 (median over paths). The constant 2.82% rows are 356c\'s (`pace-map.md`). Nothing here is a chosen x or N.', '']
for sit in ('a', 'b'):
    for n in sorted({d['levy_net'] for d in flat if d['sit'] == sit}):
        R = [d for d in flat if d['sit'] == sit and d['levy_net'] == n]
        md += [f'## Situation {LABEL[sit]}, tranche N {n:g}', '', '| x | started % | six median (P10-P90) | spread | six never % | nine median (P10-P90) | spread | nine never % | political fail % | fund fail % | unpaid refund % | gov draw: paths % | peak yr | total, sum of yearly % GDP | peak claim % GDP | payer share y30 % | bloc six y30 | bloc nine y30 |',
               '|' + '---|' * 18]
        for x in sorted({d['x'] for d in R}):
            s = [d for d in R if d['x'] == x]
            m = lambda k: None if any(d[k] is None for d in s) else sum(d[k] for d in s) / len(s)
            sp = lambda k: None if any(d[k] is None for d in s) else max(d[k] for d in s) - min(d[k] for d in s)
            nine = 'none finish' if m('nine_median') is None else f"{fmt(m('nine_median'))} ({fmt(m('nine_p10'), 0)}-{fmt(m('nine_p90'), 0)})"
            six = 'none finish' if m('six_median') is None else f"{fmt(m('six_median'))} ({fmt(m('six_p10'), 0)}-{fmt(m('six_p90'), 0)})"
            md.append(f"| {x:g} | {fmt(m('started_pct'))} | {six} | {fmt(sp('six_median'))} | {fmt(m('six_never_pct'))} | {nine} | {fmt(sp('nine_median'))} | {fmt(m('nine_never_pct'))} | {fmt(m('political_failure_pct'))} | {fmt(m('fund_failure_pct'))} | "
                      f"{fmt(m('refund_unpaid_pct'))} | {fmt(m('gov_share_paths_pct'))} | {fmt(m('gov_peak_year_median'), 0)} | {fmt(m('gov_total_pct_gdp_median'))} | {fmt(m('gov_peak_claim_pct_gdp_median'))} | {fmt(m('payer_share_y30_median'))} | {fmt(m('bloc_six_y30_median'), 3)} | {fmt(m('bloc_nine_y30_median'), 3)} |")
        md.append('')
open(f'{out}/pace-map-tranche.md', 'w').write('\n'.join(md) + '\n')
print('\n'.join(md))
print('CSV', len(flat), 'rows')

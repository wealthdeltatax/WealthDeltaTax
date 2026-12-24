"""273c: the tables of the report from crossing.json and the run-5 M4b and M4c cells (nothing is computed here but the layout and the adequacy arithmetic). Run: python -I results/273c-non-payers/tables.py"""
import json, csv, os
D = 'results/273c-non-payers'
d = json.load(open(f'{D}/crossing.json'))
md = [f"# 273c tables (WAS 2020-22 Table 2.11, {d['adults_m']:.2f} m adults, {100 * d['share_above']:.1f}% at or above the household threshold {d['h_star']:.0f}; I-D4b central 52.4%)\n"]
md.append('## 1. Share of year-0 non-payers at or above W_min, by year (and the adults in millions)\n')
yrs = (0, 5, 10, 15, 20, 25, 30)
md.append('| growth | reading | life-cycle weight | ' + ' | '.join(f'y{t}' for t in yrs) + ' |\n|---|---|---|' + '---|' * len(yrs))
for r in d['runs']:
    md.append(f"| {r['case']} | {r['reading']} | {r['life_cycle_weight']:g} | " + ' | '.join(f"{100 * r['years'][str(t)]['cross_share']:.1f}% ({r['years'][str(t)]['cross_m']:.2f})" for t in yrs) + ' |')
md.append('\n## 2. Added base at year 30, as a share of payer wealth (and the tax-weight proxy rate(W) x W, the 217c rate)\n')
md.append('| growth | reading | life-cycle weight | crossers m | added base % | tax-weight proxy % | mean wealth per adult of crossers, gbp |\n|---|---|---|---|---|---|---|')
for r in d['runs']:
    y = r['years']['30']
    md.append(f"| {r['case']} | {r['reading']} | {r['life_cycle_weight']:g} | {y['cross_m']:.2f} | {y['added_base_pct']:.2f} | {y['added_taxweight_pct']:.2f} | {y['mean_wealth_per_adult'] or 0:,.0f} |")
md.append('\n## 3. Added base and proxy by year, net reading (life-cycle weight 0)\n')
md.append('| growth | reading | measure | ' + ' | '.join(f'y{t}' for t in yrs) + ' |\n|---|---|---|' + '---|' * len(yrs))
for r in d['runs']:
    if r['life_cycle_weight'] == 0 and r['case'] != 'g0':
        for k, nm in (('added_base_pct', 'added base %'), ('added_taxweight_pct', 'tax-weight proxy %')):
            md.append(f"| {r['case']} | {r['reading']} | {nm} | " + ' | '.join(f"{r['years'][str(t)][k]:.2f}" for t in yrs) + ' |')
# adequacy: M4c (pounds a month, p10 and p90 of run 5 S_central) and M4b (percent of income)
run = json.load(open('results/181c-final-run/2026-12-03-run5/outputs.json'))['outputs']
g = lambda k, by, h='short': next(c for c in run[k]['cells'] if c['schedule'] == 'S_central' and c['horizon'] == h and list(c['by'].values())[0] == by)
rows = []
md.append('\n## 4. Adequacy: what the tax saving alone does (run 5, S_central, p10 and p90; the model has no central)\n')
md.append('Months to build 1,000 pounds, and the share of the under-1,000 group (taken as uniform from 0 to 1,000) lifted above it within 1, 3 and 5 years, if a share f of the monthly saving is saved.\n')
md.append('| reference worker | M4c pounds a month (p10 / p90) | f | months to 1,000 (p10 / p90 of M4c: p90 first) | lifted in 1 y (p10 / p90) | 3 y | 5 y |\n|---|---|---|---|---|---|---|')
for w in ('p25', 'p50'):
    c = g('OL1', w)
    for f in (0.066, 0.5, 1.0):
        lo, hi = c['p10'], c['p90']
        lift = lambda m, T: min(1.0, m * f * 12 * T / 1000)
        md.append(f"| {w} | {lo:.0f} / {hi:.0f} | {f:g} | {1000 / (hi * f):.1f} / {1000 / (lo * f):.1f} | " + ' | '.join(f"{100 * lift(lo, T):.0f}% / {100 * lift(hi, T):.0f}%" for T in (1, 3, 5)) + ' |')
md.append('\nYears to build three months of income from the saving alone: 3 / (M4b x f) months (M4b, percent of income, p10 / p90):\n')
md.append('| income decile | M4b % (p10 / p90) | f 1.0 | f 0.5 | f 0.066 |\n|---|---|---|---|---|')
for dd in ('overall', 'D1', 'D3', 'D5'):
    c = g('O4b', dd)
    lo, hi = c['p10'], c['p90']
    yrs_ = lambda m, f: 3 / (m / 100 * f) / 12
    md.append(f"| {dd} | {lo:.1f} / {hi:.1f} | " + ' | '.join(f"{yrs_(hi, f):.1f} / {yrs_(lo, f):.1f} years" for f in (1.0, 0.5, 0.066)) + ' |')
open(f'{D}/tables.md', 'w').write('\n'.join(md) + '\n')
print('written tables.md')

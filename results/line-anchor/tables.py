"""341c S1 tables: python results/line-anchor/tables.py DIR  (reads DIR/decompose.json, writes DIR/tables.md)."""
import sys, json

d = json.load(open(f'{sys.argv[1]}/decompose.json'))
pc = lambda v: 'n/a' if v is None else f'{100 * v:.2f}'
o = [f"# 341c S1: the arm's aggregate wealth growth (n = {d['n']}, seed {d['seed']}, commit {d['commit']})", '', 'Points a year unless stated. Untaxed mean-path walk of the lines, weighted by adults and opening wealth.', '']
names = {'start_mix': 'class returns, year-1 weights', 'drift': 'drift of the class weights', 'debt_rule': 'debt rule', 'saving': 'saving (1% of income)', 'accrual': 'pension accrual (5%)', 'yield': '255c reinvested yield'}
S = d['sits']
ok = [s for s in ('raw', 'a', 'b') if 'failed' not in S.get(s, {'failed': 1})]
for s in ('raw', 'a', 'b'):
    if s not in ok:
        o += [f'## {s}: FAILED', '', f"`{S.get(s, {}).get('failed', 'missing')}`", '']
if ok:
    o += ['## All lines, mean of years 1 to 100', '', '| | ' + ' | '.join(ok) + ' |', '|---|' + '---:|' * len(ok)]
    for p in names:
        o.append(f'| {names[p]} | ' + ' | '.join(pc(S[s]['parts_mean'][p]) for s in ok) + ' |')
    o.append('| **sum of the parts (mean of the yearly growth)** | ' + ' | '.join(pc(S[s]['agg_total_mean']) for s in ok) + ' |')
    o.append('| aggregate, 100-year rate | ' + ' | '.join(pc(S[s]['agg_cagr']) for s in ok) + ' |')
    o.append('| GDP per head (the index) | ' + ' | '.join(pc(S[s]['gdp_g']) for s in ok) + ' |')
    o.append('| **aggregate over the index** | ' + ' | '.join(pc(S[s]['agg_cagr_over_index']) for s in ok) + ' |')
    o.append('| anchor over the index | ' + ' | '.join(pc(S[s]['anchor_extra']) for s in ok) + ' |')
    o.append('| **excess over the anchor** | ' + ' | '.join(pc(S[s]['agg_cagr_over_index'] - S[s]['anchor_extra']) for s in ok) + ' |')
    o.append('| identity residual, largest year (points) | ' + ' | '.join(pc(S[s]['identity_resid_max']) for s in ok) + ' |')
    o += ['', '## By year (aggregate, points a year)', '']
    for s in ok:
        o += [f'### {s}', '', '| year | total | ' + ' | '.join(names[p] for p in names) + ' |', '|---:|---:|' + '---:|' * len(names)]
        for y, r in S[s]['parts_year'].items():
            o.append(f"| {y} | {pc(r['total'])} | " + ' | '.join(pc(r[p]) for p in names) + ' |')
        o.append('')
    o += ['## By line group: wealth share and contribution to the aggregate (mean of years 1 to 100)', '']
    for s in ok:
        o += [f'### {s}', '', '| group | wealth share, y1 | wealth share, y100 | own growth, 100-yr | contribution | of which flows (saving + accrual) | of which returns, drift, yield |', '|---|---:|---:|---:|---:|---:|---:|']
        for g, r in S[s]['groups'].items():
            c = r['contribution_mean']
            o.append(f"| {g} | {pc(r['wealth_share_year1'])}% | {pc(r['wealth_share_year100'])}% | {pc(r['cagr'])} | {pc(r['contribution_total'])} | {pc(c['saving'] + c['accrual'])} | {pc(c['start_mix'] + c['drift'] + c['debt_rule'] + c['yield'])} |")
        o.append('')
    o += ['## The kernel run (taxed): the 237c measure, 255c calibration', '', '| | ' + ' | '.join(ok) + ' |', '|---|' + '---:|' * len(ok)]
    for lab, f in (('payer wealth over GDP, growth a year (237c measure)', 'payer_growth_237c'), ('all lines wealth over GDP, same measure', 'all_growth_237c')):
        o.append(f'| {lab} | ' + ' | '.join(pc(S[s]['kernel'][f]) for s in ok) + ' |')
    for lab, f in (('payer wealth over GDP, median, years 1 / 10 / 50 / 100', 'payer_over_gdp_median'), ('all lines wealth over GDP, median, years 1 / 10 / 50 / 100', 'all_over_gdp_median')):
        o.append(f'| {lab} | ' + ' | '.join(' / '.join('n/a' if v is None else f'{v:.2f}' for v in S[s]['kernel'][f]) for s in ok) + ' |')
    o.append('| payers, share of adults, year 1 | ' + ' | '.join(pc(S[s]['kernel']['payer_adults_share_year1']) for s in ok) + ' |')
    o += ['', '## Splitting the excess: the same measure (growth of wealth over GDP a year) four ways', '', '| | ' + ' | '.join(ok) + ' |', '|---|' + '---:|' * len(ok)]
    o.append('| 1. mean-path walk, untaxed, all lines, over the index (log) | ' + ' | '.join(pc(S[s]['agg_log_over_index']) for s in ok) + ' |')
    o.append('| 2. untaxed, every path on its own returns, mean path of the ratio, all lines | ' + ' | '.join(pc(S[s]['free']['all']['growth_meanpath']) for s in ok) + ' |')
    o.append('| 3. untaxed, median over paths (the 237c measure), all lines | ' + ' | '.join(pc(S[s]['free']['all']['growth_median_237c']) for s in ok) + ' |')
    o.append('| 3b. the same, lines D6 and above | ' + ' | '.join(pc(S[s]['free']['d6up']['growth_median_237c']) for s in ok) + ' |')
    o.append('| 4. taxed kernel run, median (the 237c measure), all lines | ' + ' | '.join(pc(S[s]['kernel']['all_growth_237c']) for s in ok) + ' |')
    o.append('| 4b. taxed kernel run, median, payer wealth (255c calibrates this) | ' + ' | '.join(pc(S[s]['kernel']['payer_growth_237c']) for s in ok) + ' |')
    o.append('| anchor | ' + ' | '.join(pc(S[s]['anchor_extra']) for s in ok) + ' |')
    o.append('| volatility (1 less 3 on the same lines, approximately) | ' + ' | '.join(pc(S[s]['agg_log_over_index'] - S[s]['free']['all']['growth_median_237c']) for s in ok) + ' |')
    o.append('| tax (3 less 4) | ' + ' | '.join(pc(S[s]['free']['all']['growth_median_237c'] - S[s]['kernel']['all_growth_237c']) for s in ok) + ' |')
    o.append('')
open(f'{sys.argv[1]}/tables.md', 'w').write('\n'.join(o))
print('\n'.join(o))

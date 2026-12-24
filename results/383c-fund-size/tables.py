"""383c S1: the markdown tables of one job (results/383c-fund-size/run.py output). Usage: python -I results/383c-fund-size/tables.py out"""
import sys, csv, glob

out = sys.argv[1]
f1 = lambda v, d=1: '' if v in ('', None) else f'{float(v):,.{d}f}'
rd = lambda p: list(csv.DictReader(open(p)))
TERMS = ('return', 'receipts', 'refunds_paid', 'costs_paid', 'replacement_paid', 'release_and_repaid', 'cap_cut_and_rebate', 'planned_draw')
md = ['# 383c S1: the decomposition of L (one job)', '',
      'Each decade: the terms are % of the GDP of the year before the decade (year 1: the year-1 GDP); signed (outflows negative); they add to the change in L as % of that GDP; the residual is the identity check. Median-path rows are medians over paths of each term and do not add. The change is in the opening GDP; L close is % of its own year GDP. Pause = share of path-years the council held the cuts.', '']
for p in sorted(glob.glob(f'{out}/crossings_*.csv')):
    tag = p.split('crossings_')[1][:-4]
    md += [f'## Crossings, {tag}', '', '| N | threshold % of GDP | paths crossing | first year P10 | median | P90 | median path first year |', '|---|---|---|---|---|---|---|']
    for r in rd(p):
        md.append(f"| {r['levy']} | {f1(r['threshold_pct_gdp'], 0)} | {f1(100 * float(r['share_of_paths_crossing']))}% | {f1(r['first_year_p10'], 0)} | {f1(r['first_year_median'], 0)} | {f1(r['first_year_p90'], 0)} | {f1(r['median_path_first_year'], 0)} |")
    md.append('')
    for lab in ('median', 'P50', 'P10', 'P90'):
        for n in sorted({r['levy'] for r in rd(p)}):
            rows = [r for r in rd(f'{out}/decade_median_{tag}.csv' if lab == 'median' else f'{out}/decade_paths_{tag}.csv') if r['levy'] == n and (lab == 'median' or r['path'] == lab)]
            if lab in ('P10', 'P90') and n != 'N1':
                continue
            md += [f'### {tag} {n}: {"median over paths (does not add)" if lab == "median" else lab + " path (adds exactly)"}', '', '| decade | L open | return | receipts | refunds | costs | repl paid | release | cap/rebate | planned draw | change | L close | pause | started | residual |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
            for r in rows:
                lo = r['L_open_median'] if lab == 'median' else r['L_open']
                ch = r['change_median'] if lab == 'median' else r['change']
                lc = r['L_close_median'] if lab == 'median' else r['L_close_pct_gdp']
                rs = r['max_abs_residual'] if lab == 'median' else r['residual']
                md.append(f"| {r['decade']} | {f1(lo)} | " + ' | '.join(f1(r[k]) for k in TERMS) + f" | {f1(ch)} | {f1(lc)} | {f1(100 * float(r['paused_share']), 0)}% | {f1(100 * float(r['started_share']), 0)}% | {float(rs):.1e} |")
            md.append('')
for p in sorted(glob.glob(f'{out}/bases_*.csv')):
    tag = p.split('bases_')[1][:-4]
    md += [f'## L against its bases, {tag} (median over the paths that reach the level, or over all paths at the year)', '', '| N | row | paths | year | L % GDP | L % household wealth | L x receipts | L x expenditure | L % UK listed market | payments % receipts |', '|---|---|---|---|---|---|---|---|---|---|']
    for r in rd(p):
        md.append(f"| {r['levy']} | {r['key']} | {f1(r.get('paths_pct'), 0)}% | {f1(r.get('year_median'), 0)} | {f1(r.get('L_pct_gdp'), 0)} | {f1(r.get('L_pct_wealth'), 1)} | {f1(r.get('L_x_receipts'), 1)} | {f1(r.get('L_x_expenditure'), 1)} | {f1(r.get('L_pct_listed'), 0)} | {f1(r.get('payment_pct_receipts'), 1)} |")
    md.append('')
open(f'{out}/tables.md', 'w').write('\n'.join(md) + '\n')
print('\n'.join(md))

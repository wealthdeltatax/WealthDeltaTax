"""398c S1: the markdown tables of one job (results/398c-funding-decomposition/run.py output). Usage: python -I results/398c-funding-decomposition/tables.py out"""
import sys, csv, glob, json

out = sys.argv[1]
f1 = lambda v, d=1: '' if v in ('', None) else f'{float(v):,.{d}f}'
pc = lambda v, d=0: 'n/m' if v in ('', None, 'nan') else f'{100 * float(v):,.{d}f}%'
rd = lambda p: list(csv.DictReader(open(p)))
md = ['# 398c S1: what funds the replaced taxes (one job)', '',
      'Per decade: mean annual M-series as % of GDP (M1a take net of refunds, M1b corporate levy, M1c fund income net of retention, M1d the replaced revenue D, M1 = M1a + M1b + M1c - M1d), the fund return and the running cost; the share of D each source carries (decade sums, GDP weighted); '
      'median over paths (P10 to P90 for the shares), then the P10, P50 and P90 paths by L/GDP at year 100 (exact). `gap` is the share of D not funded (-M1 / D). Residual: the largest |M1a + M1b + M1c - M1d - M1| in % of GDP.', '']
for p in sorted(glob.glob(f'{out}/summary_*.json')):
    tag = p.split('summary_')[1][:-5]
    S = json.load(open(p))
    md += [f'## {tag}: checks', '', f"paths {S['paths']}, horizon {S['horizon']}, solved pace x {f1(S['solved_x'], 2)}; paths with a breach (shortfall above 0.01% of GDP in some year) {pc(S['paths_with_breach_share'], 1)}; sources identity max residual {S['max_abs_resid_sources_pct_gdp']:.2e} % of GDP "
           f"({'ok' if S['sources_identity_ok'] else 'FAILS'}, bound 1e-6); gain reconstruction relative error {S.get('gain_reconstruction_rel_err')}; the 383c stock identity closes to {S['max_abs_resid_383c_pct_gdp']:.2e} % of GDP and M1c re-derives from the stock change and return to {S['max_abs_resid_m1c_pct_gdp']:.2e} ({'ok' if S['stock_identity_ok'] else 'FAILS'}, bound 1e-6).", '']
    md += [f'### {tag}: median over paths', '', '| decade | D | M1a take | M1b levy | M1c fund net | M1 | fund return | cost | share take (P10-P90) | share levy | share fund net | return share | gap | L close P10 / P50 / P90 | resid |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for r in rd(f'{out}/decade_median_{tag}.csv'):
        md.append(f"| {r['decade']} | {f1(r['M1d_median'], 2)} | {f1(r['M1a_median'], 2)} | {f1(r['M1b_median'], 2)} | {f1(r['M1c_median'], 2)} | {f1(r['M1_median'], 2)} | {f1(r['ret_pct_median'], 2)} | {f1(r['cost_pct_median'], 2)} | "
                  f"{pc(r['sh_take_median'])} ({pc(r['sh_take_p10'])}-{pc(r['sh_take_p90'])}) | {pc(r['sh_levy_median'])} | {pc(r['sh_fund_median'])} ({pc(r['sh_fund_p10'])}-{pc(r['sh_fund_p90'])}) | {pc(r['sh_return_median'])} | {pc(r['sh_gap_median'])} | "
                  f"{f1(r['L_close_p10'], 0)} / {f1(r['L_close_median'], 0)} / {f1(r['L_close_p90'], 0)} | {float(r['max_abs_resid_sources']):.1e} |")
    md.append('')
    P = rd(f'{out}/decade_paths_{tag}.csv')
    for lab in ('P10', 'P50', 'P90'):
        md += [f'### {tag}: the {lab} path (exact)', '', '| decade | D | take | levy | fund net | fund return | cost | share take | share levy | share fund net | gap | L close % GDP | check |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
        for r in [q for q in P if q['path'] == lab]:
            md.append(f"| {r['decade']} | {f1(r['M1d'], 2)} | {f1(r['M1a'], 2)} | {f1(r['M1b'], 2)} | {f1(r['M1c'], 2)} | {f1(r['ret_pct'], 2)} | {f1(r['cost_pct'], 2)} | {pc(r['sh_take'])} | {pc(r['sh_levy'])} | {pc(r['sh_fund'])} | {pc(r['sh_gap'])} | {f1(r['L_close_pct_gdp'], 0)} | {r['share_sum_check'] or ''} |")
        md.append('')
    md += [f'### {tag}: test 1, the take against private wealth (median over paths, by window)', '', '| window | take M1a % GDP | payer wealth / GDP (F1) | avg rate on gains (F2) | gain / wealth (F3) | net settlement (F4) | net rate on gains F2 x F4 | adults paying % | levy M1b | D |', '|---|---|---|---|---|---|---|---|---|---|']
    for r in S['test1_take_by_window']:
        md.append(f"| {r['window']} | {f1(r['M1a'], 2)} | {f1(r['F1'], 3)} | {f1(r['F2'], 4)} | {f1(r['gain_over_wealth'], 4)} | {f1(r['F4'], 3)} | {f1(r['net_rate'], 5)} | {f1(r['payers_pct'], 1)} | {f1(r['M1b'], 2)} | {f1(r['M1d'], 2)} |")
    md += ['', f'### {tag}: test 2, the steady-state identity L/GDP = (D - take) / (r - g), take = M1a + M1b, ten years ending at the year', '', '| year | identity defined | L actual median | L identity median | paths with L at or above (the identity with the take M1a alone: median, share) | breach paths: share below the identity (median L / identity) | no-breach paths: share below (median L / identity) |', '|---|---|---|---|---|---|---|']
    for r in S['test2_identity']:
        md.append(f"| {r['year']} | {pc(r['identity_defined_share'])} | {f1(r['L_actual_median'], 0)} | {f1(r['L_identity_median'], 0)} | {pc(r['share_L_at_or_above_identity'])} (take only: {f1(r['L_identity_take_only_median'], 0)}, {pc(r['share_L_at_or_above_identity_take_only'])}) | {r['breach_paths']} paths: {pc(r['breach_share_L_below_identity'])} ({f1(r['breach_L_actual_median'], 0)} / {f1(r['breach_L_identity_median'], 0)}) | {r['no_breach_paths']} paths: {pc(r['no_breach_share_L_below_identity'])} ({f1(r['no_breach_L_actual_median'], 0)} / {f1(r['no_breach_L_identity_median'], 0)}) |")
    md += ['', f'### {tag}: test 3, the share of D the fund return carries (five years ending at the year)', '', '| year | return share of D P10 | median | P90 | fund net (M1c) share | take share | levy share | D % GDP |', '|---|---|---|---|---|---|---|---|']
    for r in S['test3_return_share_of_D']:
        md.append(f"| {r['year']} | {pc(r['sh_return_p10'])} | {pc(r['sh_return_median'])} | {pc(r['sh_return_p90'])} | {pc(r['sh_fund_net_median'])} | {pc(r['sh_take_median'])} | {pc(r['sh_levy_median'])} | {f1(r['D_pct_gdp_median'], 2)} |")
    md.append('')
open(f'{out}/tables.md', 'w').write('\n'.join(md) + '\n')
print('\n'.join(md))

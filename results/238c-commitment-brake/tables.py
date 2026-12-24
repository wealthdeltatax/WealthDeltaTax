"""238c: the tables of `report.md` and `brake_table.csv` from `brake_results.json`. Run from the repo root: python -I results/238c-commitment-brake/tables.py"""
import json, csv
d = json.load(open('results/238c-commitment-brake/brake_results.json')); R = d['results']; rules = list(d['rules']); XS = (1, 2, 5, 10)
med = lambda t: '-' if t['p10_p50_p90'] is None else f"{t['p10_p50_p90'][1]:.0f}" + (f" ({t['never_share']:.1%} never)" if t['never_share'] else '')
rows = []
for x in XS:
    for r in rules:
        m, m0 = R[f'{r}/x{x}']['measures'], R[f'none/x{x}']['measures']
        rows.append(dict(x=x, rule=r, political_success=round(m['political_success'], 3), d_success_pts=round(100 * (m['political_success'] - m0['political_success']), 1), fund_failure=round(m['fund_failure'], 3),
                         T_six_0_5_median=m['T_six_0.5']['p10_p50_p90'][1] if m['T_six_0.5']['p10_p50_p90'] else '', T_six_0_5_never=round(m['T_six_0.5']['never_share'], 3),
                         T_six_0_9_median=m['T_six_0.9']['p10_p50_p90'][1] if m['T_six_0.9']['p10_p50_p90'] else '', T_six_0_9_never=round(m['T_six_0.9']['never_share'], 3),
                         replaced_six_y100=round(m['phi_six_end'], 3), replaced_all_y100=round(m['phi_all_end'], 3), d_replaced_six_pts=round(100 * (m['phi_six_end'] - m0['phi_six_end']), 1), d_replaced_all_pts=round(100 * (m['phi_all_end'] - m0['phi_all_end']), 1),
                         paused_years=round(m['paused_years_mean'], 1), shortfall_pct_gdp_years=round(m['shortfall_pct_gdp_years_mean'], 1), reversals=round(m['reversals_mean'], 2), gap_pause_years=round(m['gap_years_mean'], 1)))
w = csv.DictWriter(open('results/238c-commitment-brake/brake_table.csv', 'w', newline=''), rows[0].keys()); w.writeheader(); w.writerows(rows)
out = []
for x in XS:
    out.append(f'\n**x = {x}% at E0**\n\n| rule | political success | change (pts) | fund failure | T(six, 0.5) median | T(six, 0.9) median | replaced, six, yr 100 | replaced, all, yr 100 | paused years | shortfall (% GDP-years) | reversals |\n|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|')
    for r in rules:
        m, q = R[f'{r}/x{x}']['measures'], next(z for z in rows if z['x'] == x and z['rule'] == r)
        out.append(f"| {r} | {m['political_success']:.1%} | {q['d_success_pts']:+.1f} | {m['fund_failure']:.1%} | {med(m['T_six_0.5'])} | {med(m['T_six_0.9'])} | {m['phi_six_end']:.3f} | {m['phi_all_end']:.3f} | {m['paused_years_mean']:.1f} | {m['shortfall_pct_gdp_years_mean']:.1f} | {m['reversals_mean']:.2f} |")
out.append('\n**Political success by x (the boundary grid)**\n\n| rule | ' + ' | '.join(f'x{x}' for x in d['xs']) + ' | boundary x at 75% |\n|---|' + '--:|' * (len(d['xs']) + 1))
for r in rules:
    out.append(f'| {r} | ' + ' | '.join(f"{R[f'{r}/x{x}']['measures']['political_success']:.0%}" for x in d['xs']) + f" | {d['boundary_x_at_75'][r]} |")
open('results/238c-commitment-brake/tables.md', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))

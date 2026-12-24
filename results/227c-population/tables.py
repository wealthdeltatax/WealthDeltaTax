"""227c tables from results.json (python -I results/227c-population/tables.py > results/227c-population/tables.md)."""
import json
D = json.load(open('results/227c-population/results.json'))['results']
CASES = [('base', 'base (population as held)'), ('uniform_x2', 'case 1: x2, pack scaled, Rich List fixed'), ('uniform_x2_list_scaled', 'case 1: x2, pack and Rich List scaled'),
         ('uniform_x1.25_list_scaled', 'case 1: x1.25, pack and Rich List scaled'), ('control_adults_only_+25%', 'control: +25% zero-wealth adults at once, no other change'),
         ('zero_wealth_low_25y', 'case 3 bound: low, 25 y (+4.8% adults)'), ('zero_wealth_principal_25y', 'case 3 bound: principal, 25 y (+10.4%)'), ('zero_wealth_high_25y', 'case 3 bound: high, 25 y (+20.6%)'),
         ('zero_wealth_low_50y', 'case 3 bound: low, 50 y (+9.5%)'), ('zero_wealth_principal_50y', 'case 3 bound: principal, 50 y (+20.9%)'), ('zero_wealth_high_50y', 'case 3 bound: high, 50 y (+41.2%)')]
def med(m, k):
    v = m[k]['p10_p50_p90']; return '-' if v is None else f"{v[1]:g}"
def cell(m, k): return f"{med(m, k)} ({100 * m[k]['never_share']:.1f}%)"
print('Cells: median year over paths that reach it (share that never reach it by year 100). old = legacy arm, new = household arm (`median_mid`). Failure shares in percent of paths; the 75% line needs political failure <= 25%.\n')
for arm, name in (('legacy', 'old (legacy arm)'), ('household', 'new (household arm)')):
    print(f'### {name}\n')
    print('| case | T six 0.5 | T six 0.9 | T all 0.9 | fill yr (median) | fund fail % | political fail % | paused yrs (mean) | L backstop draw (GBP bn, mean) | S at yr 50 (GBP bn) | S per adult yr 50 (GBP) |')
    print('|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|')
    for k, lab in CASES:
        r = D[arm][k]; m, e = r['measures'], r['extra']
        print(f"| {lab} | {cell(m, 'T_six_0.5')} | {cell(m, 'T_six_0.9')} | {cell(m, 'T_all_0.9')} | {med(m, 'fill')} | {100 * m['fund_failure_share']:.1f} | {100 * m['political_failure_share']:.1f} | {m['paused_years_mean']:.2f} | {m['l_backstop_draw_mean']:.2f} | {e['S_bn_y50']:,.0f} | {e['S_gbp_per_adult_y50']:,.0f} |")
    print()
print('### Largest change from base in any measure\n')
print('| arm | case | largest aggregate change (relative, GBP bn amounts divided by f) | in | largest per-path array change | in |')
print('|---|---|--:|---|--:|---|')
for arm in D:
    for k, lab in CASES[1:]:
        r = D[arm][k]; a, p = r['max_change_aggregate'], r['max_change_per_path']
        print(f"| {arm} | {lab} | {a['value']:.3g} | {a['measure']} | {p['value']:.3g} | {p['array']} |")

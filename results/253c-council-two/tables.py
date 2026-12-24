"""253c: the tables of the report from `results.json` (no model run): python -I results/253c-council-two/tables.py [DIR]. Writes `tables.md` and `table_all.csv` in DIR."""
import sys, json, csv
D = sys.argv[1] if len(sys.argv) > 1 else 'results/253c-council-two'
J = json.load(open(f'{D}/results.json'))
R, XS, SS = J['results'], J['xs'], J['ss']
DEC = list(range(10, 101, 10))
pc = lambda v: '–' if v is None else f'{100 * v:.0f}%'
f1 = lambda v: '–' if v is None else f'{v:.1f}'
f2 = lambda v: '–' if v is None else f'{v:.2f}'
rng = lambda v, d=2: '–' if v is None or v[1] is None else f'{v[1]:.{d}f} ({v[0]:.{d}f} to {v[2]:.{d}f})'
cases = list(dict.fromkeys(v['case'] for v in R.values()))
get = lambda c, s, x, a='none': R.get(f'{c}/s{s}/x{x}/{a}', {}).get('measures')


def table(head, rows):
    return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '|'.join(['---'] * len(head)) + '|'] + ['| ' + ' | '.join(str(c) for c in r) + ' |' for r in rows]) + '\n'


def row(c, s, x, a='none'):
    m = get(c, s, x, a)
    if m is None:
        return None
    ru = m['rule']
    floor = ru.get('mu_floor_ever') if c == 'G5' else (ru['hard_ever'] if c == 'G3' else (ru['release_ever'] if c.startswith('G4') else ru['g_zero_ever']))
    return [x, c, pc(m['political_success']), pc(m['fund_failure_share']), *[pc(m['phi6_year_mean'][t]) for t in ('30', '50', '100')], f2(m['area_ratio'][1]), pc(1 - m['started_share']),
            f"{f1(m['years_to_complete_six'][1])} ({pc(m['six_complete_share'])} complete; sched {m['schedule_years_to_complete_six']:.0f})", f1(m['deferral_years'][1]), f1(m['deferral_size_steps'][1]), f2(m['reversals_per_path_mean']),
            f2(m['L_over_Lstar_decades']['50'][1]), f2(m['L_over_Lstar_decades']['100'][1]), pc(m['L_zero_year100_share']), pc(floor)]


HEAD = ['x', 'case', 'political success', 'fund failure', 'six replaced yr 30 (mean)', 'yr 50', 'yr 100', 'area vs schedule (median)', 'never started', 'years to complete the six (median)', 'deferred years (median)',
        'deferred size, steps (median)', 'reversals per path', 'L/L* yr 50', 'L/L* yr 100', 'L = 0 yr 100', 'paths at the rule floor / hardened / released']
out = []
ck = J['checks']
if ck:
    out.append('## Checks\n\n' + table(['check', 'result'], [
        ['P0 at s 50 against the stored 247c point: per-path fields differing (of %d), by x' % ck['equality_247c_s50_fields_compared_per_x'], ', '.join(f'x {k[1:]}: {v}' for k, v in ck['equality_247c_s50_fields_differing_by_x'].items())],
        ['  aggregate measures differing, by x', ', '.join(f'x {k[1:]}: {len(v) or "none"}' for k, v in ck['equality_247c_s50_aggregate_measures_differing_by_x'].items())],
        ['P0 at s 85 against a stored point', ck['equality_247c_s85']],
        ['P0 at s 0, x 5 against the stored 217c point: fields differing (paths per field)', json.dumps(ck.get('equality_217c_s0_x5_fields_differing'))],
        ['constant mu 0.5 against the halved schedule: fields differing (of %d)' % ck['constant_mu_half_fields_compared'], ck['constant_mu_half_vs_halved_schedule_differences']],
        ['truncated run (40 rows) against the full run, years 1 to 39: arrays differing', ck['truncated_rows_differences']],
        ['each rule set never to bind against P0 at x 5: fields differing', json.dumps(ck['neutral_rule_differences_vs_P0_at_x5'])],
        ['rate-function calls of a length not a multiple of the paths', ck['odd_rate_calls_total']],
        ['G5: cells (year, path) where the final run\'s own L does not give back the multiplier path', sum(v['measures'].get('fixed_point_differences', 0) for v in R.values())]]))
for s in SS:
    out.append(f'## s = {s}%: the cases, no adverse scenario\n\n' + table(HEAD, [r for x in XS for c in cases if (r := row(c, s, x))]))
    out.append(f'75% boundary (largest x with political success of 75% or more, interpolated over x of {XS}): ' + ', '.join(f"{c}: {J['boundary_x_at_75'].get(f'{c}/s{s}', '–')}" for c in cases) + '\n')
    for a, lab in (('A1', 'A1 wealth growth zero in years 30 to 49'), ('A2', 'A2 a 30% valuation fall in year 40')):
        out.append(f'## s = {s}%, adverse scenario {lab}\n\n' + table(HEAD, [r for x in XS for c in cases if (r := row(c, s, x, a))]))
    for x in (3, 5, 8):
        rows = []
        for c in cases:
            m = get(c, s, x)
            if m:
                rows.append([c] + [f"{m['L_over_Lstar_decades'][str(t)][1]:.2f} ({m['L_over_Lstar_decades'][str(t)][0]:.2f} to {m['L_over_Lstar_decades'][str(t)][2]:.2f}) z{100 * m['L_zero_share_decades'][str(t)]:.0f}%" for t in DEC])
        out.append(f'**s = {s}%, x = {x}%: L over L* by year, median (P10 to P90), z = share of paths with L at zero**\n\n' + table(['case'] + [str(t) for t in DEC], rows))
        rows = [[c] + [rng(get(c, s, x)['L_pct_gdp_decades'][str(t)]) for t in DEC] for c in cases if get(c, s, x)]
        out.append(f'**s = {s}%, x = {x}%: L as % of GDP, median (P10 to P90)**\n\n' + table(['case'] + [str(t) for t in DEC], rows))
rows = []
for s in SS:
    for x in (3, 5, 8):
        for c in cases:
            m = get(c, s, x)
            if m:
                rows.append([s, x, c, rng(m['refunds_due_pct_gdp_years'], 1), rng(m['refunds_paid_pct_gdp_years'], 1), f1(m['refund_unpaid_years'][1])] + [f"{m['P14_' + n][4]:.2f} / {m['P14_' + n][1]:.2f}" for n in ('unmet_years', 'unmet_share', 'unmet_pct_gdp_years', 'first_unmet_year', 'unmet_last30_share')])
out.append('## Refunds due and paid (% of GDP-years; due includes carried unpaid balances) and the P14 measures (median over failing paths / over all paths)\n\n' + table(
    ['s', 'x', 'case', 'refunds due', 'refunds paid', 'years with unpaid refunds', 'P14a unmet years', 'P14b unmet share', 'P14c shortfall, % GDP-years', 'P14d first unmet year', 'P14d share of last 30 years'], rows))
rows = [[s, c, m['seconds']] for s in SS for c in cases if (m := get(c, s, 5))]
open(f'{D}/tables.md', 'w').write('\n'.join(out))
with open(f'{D}/table_all.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['case', 's', 'x', 'adverse', 'political_success', 'fund_failure', 'never_started', 'phi6_mean_y30', 'phi6_mean_y50', 'phi6_mean_y100', 'area_ratio_median', 'years_to_complete_six_median', 'six_complete_share',
                'deferral_years_median', 'deferral_size_median', 'reversals_per_path', 'reversal_share_paths', 'L_over_Lstar_y50', 'L_over_Lstar_y100', 'L_zero_y100', 'refunds_due_median', 'refunds_paid_median'] + [f'L_over_Lstar_med_y{t}' for t in DEC] + [f'L_zero_share_y{t}' for t in DEC])
    for v in R.values():
        m = v['measures']
        w.writerow([v['case'], v['s'], v['x'], v['adv'], m['political_success'], m['fund_failure_share'], 1 - m['started_share'], *[m['phi6_year_mean'][t] for t in ('30', '50', '100')], m['area_ratio'][1], m['years_to_complete_six'][1], m['six_complete_share'],
                    m['deferral_years'][1], m['deferral_size_steps'][1], m['reversals_per_path_mean'], m['reversal_share_paths'], m['L_over_Lstar_decades']['50'][1], m['L_over_Lstar_decades']['100'][1], m['L_zero_year100_share'],
                    m['refunds_due_pct_gdp_years'][1], m['refunds_paid_pct_gdp_years'][1], *[m['L_over_Lstar_decades'][str(t)][1] for t in DEC], *[m['L_zero_share_decades'][str(t)] for t in DEC]])
print('wrote', f'{D}/tables.md', f'{D}/table_all.csv')

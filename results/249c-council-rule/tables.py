"""249c: the tables of the report from `results.json` and `series.npz` (no model run): python -I results/249c-council-rule/tables.py [DIR]. Writes `tables.md` and `table_all.csv` in DIR."""
import sys, json, csv, os
import numpy as np

D = sys.argv[1] if len(sys.argv) > 1 else 'results/249c-council-rule'
J = json.load(open(f'{D}/results.json'))
R, XS = J['results'], J['xs']
DEC = list(range(10, 101, 10))
f2 = lambda v: '–' if v is None else f'{v:.2f}'
pc = lambda v: f'{100 * v:.0f}%'


def m(case, x):
    return R[f'{case}/x{x}']['measures']


def med(v):
    return None if v is None else v[1]


def fmt_rng(v, d=0):
    return '–' if v is None else f'{v[1]:.{d}f} ({v[0]:.{d}f} to {v[2]:.{d}f})'


def table(head, rows):
    return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '|'.join(['---'] * len(head)) + '|'] + ['| ' + ' | '.join(str(c) for c in r) + ' |' for r in rows]) + '\n'


cases = list(dict.fromkeys(v['case'] for v in R.values()))
B = [c for c in cases if c.startswith('B_')]
C = [c for c in cases if c.startswith('C_')]
C2 = [c for c in cases if c.startswith('C2_')]
out = []
ck = J['checks']
out.append('## Checks\n\n' + table(['check', 'result'], [
    ['no rule, full rate against the stored 217c point: per-path fields differing (of %d), by x' % ck['equality_217c_fields_compared_per_x'], ', '.join(f'x {k[1:]}: {v}' for k, v in ck['equality_217c_fields_differing_by_x'].items())],
    ['  paths differing, by field', json.dumps(ck['equality_217c_paths_differing_by_x_and_field']['x5'])],
    ['  aggregate measures differing, by x', ', '.join(f'x {k[1:]}: {v or "none"}' for k, v in ck['equality_217c_aggregate_measures_differing_by_x'].items())],
    ['a constant multiplier of 0.5 against the schedule with tau_0 and tau_m halved: fields differing (of %d)' % ck['constant_mu_half_fields_compared'], ck['constant_mu_half_vs_halved_schedule_differences']],
    ['a truncated run (40 rows) against the full run, years 1 to 39 (waterfall record and M1a): arrays differing', ck['truncated_rows_differences']],
    ['rate-function calls whose length was not a multiple of the paths', ck['odd_rate_calls_total']],
    ['rate rule: cells (year, path) where the final run\'s own L does not give back the multiplier path (all 20 runs)', sum(R[f'{c}/x{x}']['measures']['fixed_point_differences'] for c in C for x in XS)]]))

out.append('## The fill and the start, base (full-rate start, no rule)\n\n' + table(
    ['x, % a year', 'S and L both full, year: median (P10 to P90)', 'never', 'first replacement step, year: median', 'six taxes half replaced (year)', 'six taxes 90% replaced (year)', 'all nine 90% replaced: share of paths that never reach it'],
    [[x, fmt_rng(m('base', x)['fill']['p10_p50_p90']), pc(m('base', x)['fill']['never_share']), f2(med(m('base', x)['start']['p10_p50_p90'])), fmt_rng(m('base', x)['T_six_0.5']['p10_p50_p90']), fmt_rng(m('base', x)['T_six_0.9']['p10_p50_p90']),
      pc(m('base', x)['T_all_0.9']['never_share'])] for x in XS]))


def outcome_rows(cs, with_mu=False):
    rows = []
    for x in XS:
        for c in cs:
            mm = m(c, x)
            r = [x, c, pc(mm['political_success']), pc(mm['fund_failure_share']), f2(med(mm['T_six_0.5']['p10_p50_p90'])), f2(med(mm['T_six_0.9']['p10_p50_p90'])), pc(mm['L_zero_year100_share']), pc(mm['L_zero_ever_share'])]
            if with_mu:
                if 'mu' in mm:
                    r += [f2(mm['mu']['end_median']), pc(mm['mu']['floor_ever']), pc(mm['mu']['cap_ever'])]
                elif 'xm' in mm:
                    r += [f2(mm['xm']['end_median']) + ' (pace)', pc(mm['xm']['zero_year100_share']) + ' at 0 in yr 100', f"max {mm['xm']['max']:.1f}"]
                else:
                    r += ['1', '–', '–']
            rows.append(r)
    return rows


def bnd(c):
    return J['boundary_x_at_75'][c]


head = ['x', 'case', 'political success', 'fund failure', 'T(six, 0.5) yr', 'T(six, 0.9) yr', 'L = 0 in year 100', 'L = 0 in some year']
out.append('## B, a phased start of the wealth tax rate (multiplier r(t) from r0 to 1 over N years)\n\n' + table(head, outcome_rows(['base'] + B)) +
           '\nThe 75% boundary (largest x with political success of 75% or more, interpolated over x of 1, 2, 3, 5, 10): ' + ', '.join(f'{c}: {bnd(c)}' for c in ['base'] + B) + '\n')
out.append('## C, the rate rule (mu scaled by d when L is above (1 + a) L* or below p L* for k = 3 years running)\n\n' + table(head + ['mu in year 100, median', 'paths that hit the floor 0.25', 'paths that hit the cap 1.11'], outcome_rows(['base'] + C, True)) +
           '\nThe 75% boundary: ' + ', '.join(f'{c}: {bnd(c)}' for c in ['base'] + C) + '\n')
out.append('## C2, the rule on the pace x (xm scaled by d, floor 0)\n\n' + table(head + ['xm in year 100, median', 'xm at floor', 'xm max'], outcome_rows(['base'] + C2, True)) +
           '\nThe 75% boundary: ' + ', '.join(f'{c}: {bnd(c)}' for c in ['base'] + C2) + '\n')


def decade_tables(x):
    s = []
    for key, lab, fn in (('L_over_Lstar_decades', 'L over L*: median (P10 to P90)', lambda v: f'{v[1]:.2f} ({v[0]:.2f} to {v[2]:.2f})'), ('L_zero_share_decades', 'share of paths with L at zero', pc),
                         ('M1a_pct_gdp_decades', 'individual WDT net of refunds, % of GDP: median (P10 to P90)', lambda v: f'{v[1]:.2f} ({v[0]:.2f} to {v[2]:.2f})')):
        rows = [[c] + [fn(m(c, x)[key][str(t)]) for t in DEC] for c in ['base'] + B + C + C2]
        s.append(f'**x = {x}%: {lab}, by year**\n\n' + table(['case'] + [str(t) for t in DEC], rows))
    rows = [[c] + [f"{m(c, x)['mu']['decades'][str(t)][1]:.2f} ({m(c, x)['mu']['decades'][str(t)][0]:.2f} to {m(c, x)['mu']['decades'][str(t)][2]:.2f})" for t in DEC] for c in C]
    s.append(f'**x = {x}%: the multiplier mu: median (P10 to P90), by year**\n\n' + table(['case'] + [str(t) for t in DEC], rows))
    rows = [[c] + [f"{m(c, x)['xm']['decades'][str(t)][1]:.2f} ({m(c, x)['xm']['decades'][str(t)][0]:.2f} to {m(c, x)['xm']['decades'][str(t)][2]:.2f})" for t in DEC] for c in C2]
    s.append(f'**x = {x}%: the pace multiplier xm: median (P10 to P90), by year**\n\n' + table(['case'] + [str(t) for t in DEC], rows))
    return '\n'.join(s)


out.append('## By decade\n\n' + '\n'.join(decade_tables(x) for x in (1, 2, 5, 10)))
P14 = ['unmet_years', 'unmet_share', 'unmet_pct_gdp_years', 'first_unmet_year', 'unmet_last30_share']
rows = []
for x in (2, 5):
    for c in ['base'] + B + C + C2:
        mm = m(c, x)
        rows.append([x, c] + [f"{mm['P14_' + n][4]:.2f} / {mm['P14_' + n][1]:.2f}" for n in P14])
out.append('## The P14 measures (240c): median over failing paths / median over all paths\n\n' + table(['x', 'case', 'P14a unmet years', 'P14b unmet share', 'P14c shortfall, % of GDP-years', 'P14d first unmet year (all: NaN)', 'P14d share of last 30 years'], rows))
open(f'{D}/tables.md', 'w').write('\n'.join(out))
with open(f'{D}/table_all.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['case', 'x', 'political_success', 'fund_failure', 'fill_p10', 'fill_p50', 'fill_p90', 'start_p50', 'T_six_0.5_p50', 'T_six_0.5_never', 'T_six_0.9_p50', 'T_six_0.9_never', 'L_zero_year100', 'L_zero_ever',
                'mu_or_xm_end_median', 'mu_floor_ever', 'mu_cap_ever'] + [f'L_over_Lstar_med_y{t}' for t in DEC] + [f'L_zero_share_y{t}' for t in DEC] + [f'M1a_med_y{t}' for t in DEC] + [f'mu_med_y{t}' for t in DEC] +
               [f'P14_{n}_{k}' for n in P14 for k in ('failing_p50', 'all_p50')])
    for k, v in R.items():
        mm = v['measures']
        fl = mm['fill']['p10_p50_p90'] or [None] * 3
        mu = mm.get('mu')
        w.writerow([v['case'], v['x'], mm['political_success'], mm['fund_failure_share'], *fl, med(mm['start']['p10_p50_p90']), med(mm['T_six_0.5']['p10_p50_p90']), mm['T_six_0.5']['never_share'], med(mm['T_six_0.9']['p10_p50_p90']), mm['T_six_0.9']['never_share'],
                    mm['L_zero_year100_share'], mm['L_zero_ever_share'], (mu or mm.get('xm') or {}).get('end_median'), mu and mu['floor_ever'], mu and mu['cap_ever'],
                    *[mm['L_over_Lstar_decades'][str(t)][1] for t in DEC], *[mm['L_zero_share_decades'][str(t)] for t in DEC], *[mm['M1a_pct_gdp_decades'][str(t)][1] for t in DEC],
                    *[(mu['decades'][str(t)][1] if mu else None) for t in DEC], *[z for n in P14 for z in (mm['P14_' + n][4], mm['P14_' + n][1])]])
print('wrote', f'{D}/tables.md', f'{D}/table_all.csv')

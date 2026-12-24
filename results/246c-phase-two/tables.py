"""246c tables from the saved outputs (no model run). Run from the repo root:  python -I results/246c-phase-two/tables.py
Writes under results/246c-phase-two/: by_case_x.csv (every case and x), base_point.csv (x 5%: D, receipts, net M1, L by year), boundary.csv, equality.json."""
import json, csv
import numpy as np

D = 'results/246c-phase-two'
P = json.load(open(f'{D}/phase_two_points.json'))
Z = np.load(f'{D}/phase_two_series.npz')
LABEL = {c: v['label'] for c, v in P['cases'].items()}
XS = P['xs']
K = lambda x: f'x{x}_n3_E0_p0.75_o20'
R = lambda c, x: P['results'][f'{c}/{K(x)}']['measures']
YRS = (10, 25, 50, 100)
LINE = 0.75


def boundary(xs, succ):
    """The x at which political success crosses 75% (linear between grid points): bracket and interpolation; '>max' if it never crosses."""
    if succ[0] < LINE:
        return None, f'<{xs[0]}', None
    for i in range(1, len(xs)):
        if succ[i] < LINE:
            return (xs[i - 1], xs[i]), round(xs[i - 1] + (succ[i - 1] - LINE) / (succ[i - 1] - succ[i]) * (xs[i] - xs[i - 1]), 2), None
    return None, f'>{xs[-1]}', None


def main():
    rows = []
    for c in LABEL:
        for x in XS:
            m, e = R(c, x), R(c, x)['extra']
            t6 = lambda q: m[f'T_six_{q}']
            rows.append(dict(case=c, label=LABEL[c], x=x, political_success=round(1 - m['political_failure_share'], 4), fund_failure=m['fund_failure_share'], l_backstop_share=m['l_backstop_share'],
                             unmet_years_failing_p10=m['P14']['unmet_years'][3], unmet_years_failing_med=m['P14']['unmet_years'][4], unmet_years_failing_p90=m['P14']['unmet_years'][5],
                             unmet_share_pct_failing_med=round(100 * m['P14']['unmet_share'][4], 3), unmet_share_pct_all_mean_of_med=round(100 * m['P14']['unmet_share'][1], 3),
                             unmet_pct_gdp_years_failing_med=round(m['P14']['unmet_pct_gdp_years'][4], 2), first_unmet_year_failing_med=m['P14']['first_unmet_year'][4],
                             last30_share_pct_failing_med=round(100 * m['P14']['unmet_last30_share'][4], 1), no_commitment_share=m['P14']['no_commitment_share'],
                             T_six_0p5_med=(t6('0.5')['p10_p50_p90'] or [None] * 3)[1], T_six_0p5_never=t6('0.5')['never_share'], T_six_0p9_med=(t6('0.9')['p10_p50_p90'] or [None] * 3)[1], T_six_0p9_never=t6('0.9')['never_share'],
                             nine_replaced_end_pct=round(100 * e['phi_all_end_mean'], 1), six_replaced_end_pct=round(100 * e['phi_six_end_mean'], 1), phase_two_replaced_end_pct=round(100 * e['phi_p2_end_mean'], 1),
                             phase_two_never_opens_share=(e['p2_first_year']['never_share']), phase_two_first_year_med=(e['p2_first_year']['p10_p50_p90'] or [None] * 3)[1],
                             m1_negative_never_share=e['m1_first_neg_year']['never_share'], m1_first_negative_year_med=(e['m1_first_neg_year']['p10_p50_p90'] or [None] * 3)[1],
                             L_zero_after_fill_ever_share=round(e['L_zero_after_fill_ever_share'], 3), L_zero_at_year100_share=e['L_zero_share_by_decade_end'][9]))
    with open(f'{D}/by_case_x.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader(), w.writerows(rows)

    bt = []
    for c in LABEL:
        succ = [1 - R(c, x)['political_failure_share'] for x in XS]
        br, interp, _ = boundary(XS, succ)
        bt.append(dict(case=c, label=LABEL[c], **{f'success_x{x}': round(s, 3) for x, s in zip(XS, succ)}, bracket=None if br is None else f'{br[0]} to {br[1]}', boundary_x_linear=interp))
    with open(f'{D}/boundary.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(bt[0]))
        w.writeheader(), w.writerows(bt)

    base = []
    for c in LABEL:
        for x in XS:
            kk = f'{c}/{K(x)}'
            for n in ('D_pct_gdp', 'M1a', 'M1b', 'M1c', 'M1', 'L_pct_gdp', 'S_pct_gdp', 'L_zero_share'):
                q = Z[f'q/{kk}/{n}']
                row = dict(case=c, x=x, series=n)
                for y in YRS:
                    row |= ({f'y{y}': round(float(q[y - 1]), 3)} if n == 'L_zero_share' else {f'y{y}_p10': round(float(q[0, y - 1]), 3), f'y{y}_med': round(float(q[1, y - 1]), 3), f'y{y}_p90': round(float(q[2, y - 1]), 3)})
                if n != 'L_zero_share':
                    row |= {f'dec{d + 1}_med': round(float(np.mean(q[1, d * 10:(d + 1) * 10])), 3) for d in range(10)}
                else:
                    row |= {f'dec{d + 1}_end': round(float(q[d * 10 + 9]), 3) for d in range(10)}
                base.append(row)
    keys = []
    [keys.append(k) for r in base for k in r if k not in keys]
    with open(f'{D}/series_by_case_x.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=keys, restval='')
        w.writeheader(), w.writerows(base)

    for r in bt:
        print(r['label'], [r[f'success_x{x}'] for x in XS], r['bracket'], r['boundary_x_linear'])


main()

"""237c tables from the saved run outputs (no model run). Run from the repo root:  python -I results/237c-wealth-growth/tables.py
Writes under results/237c-wealth-growth/: boundary.csv, base_point.csv, wealth_by_decade.csv, l_by_growth.csv, equality.json."""
import json, csv
import numpy as np

D = 'results/237c-wealth-growth'
CASES = ['flat', 'g0.3', 'match25', 'g0.7', 'central', 'g1.6', 'high']              # by realised growth; match25 is the 0.5% case (all-class gain calibrated to the 25% yield route's growth)
LABEL = {'flat': 'flat', 'g0.3': '0.3%', 'match25': '0.5%', 'g0.7': '0.7%', 'central': '1.1% (central)', 'g1.6': '1.6%', 'high': '2.1% (high)'}
ROUTES = ['yield10', 'match10', 'yield25', 'match25']
K = lambda x: f'x{x}_n3_E0_p0.75_o20'
YRS = (10, 25, 50, 100)
LINE = 0.25                                                                         # the 75% political line: failure share at most 25%


def pts(c):
    return json.load(open(f'{D}/{c}_points.json'))


def ser(c):
    return np.load(f'{D}/{c}_series.npz')


def boundary(fail):
    """(last x that passes, first x that fails, linear interpolation of the 25% crossing) of failure shares at x 1 to 10; None where every x passes (or fails)."""
    ok = [f <= LINE for f in fail]
    if all(ok):
        return 10, None, None
    if not ok[0]:
        return None, 1, None
    i = ok.index(False)
    a, b = fail[i - 1], fail[i]
    return i, i + 1, i + (LINE - a) / (b - a)


def main():
    P = {c: pts(c) for c in set(CASES) | set(ROUTES) | {'high_fundmoves'}}
    rows = []
    for c in CASES + [r for r in ROUTES if r not in CASES] + ['high_fundmoves']:
        f = [P[c]['points'][K(x)]['measures']['political_failure_share'] for x in range(1, 11)]
        last, first, interp = boundary(f)
        rows.append(dict(case=LABEL.get(c, c), key=c, extra_gain_pp=round(P[c]['extra_gain_all_classes_or_fin_pension']['extra_gain_pp'], 3), realised_growth_pct=round(100 * P[c]['realised_median_growth_payer_wealth_over_gdp'], 3),
                         **{f'fail_x{x}': f[x - 1] for x in range(1, 11)}, last_x_passing=last, first_x_failing=first, boundary_x_interpolated=None if interp is None else round(interp, 2)))
    with open(f'{D}/boundary.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader(), w.writerows(rows)

    out = []
    for c in CASES:
        z, m = ser(c), P[c]['points'][K(5)]['measures']
        full = lambda n: z[f'full/{K(5)}/{n}']
        row = dict(case=LABEL[c], political_failure=m['political_failure_share'], fund_failure=m['fund_failure_share'], paused_paths=m['paused_paths_share'], l_backstop_share=m['l_backstop_share'])
        for n in ('M1', 'M1a', 'D_pct_gdp', 'S_pct_gdp', 'L_pct_gdp', 'refunds_due', 'payer_wealth_over_gdp'):
            v = full(n)
            for y in YRS:
                row[f'{n}_y{y}_median'] = round(float(np.median(v[y - 1])), 3)
        L = full('L_pct_gdp')
        for y in YRS:
            row[f'L_zero_share_y{y}'] = round(float((L[y - 1] < 1e-6).mean()), 3)
        pos = np.cumsum(L > 1e-6, axis=0) > 0                                         # years from the path's first positive L on (L starts empty before the fill)
        row['L_zero_after_first_positive_any_year_share'] = round(float(((L < 1e-6) & pos).any(axis=0).mean()), 3)
        row['L_zero_path_years_share_after_first_positive'] = round(float(((L < 1e-6) & pos).sum() / pos.sum()), 4)
        out.append(row)
    with open(f'{D}/base_point.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]))
        w.writeheader(), w.writerows(out)

    dec = []
    for c in CASES:
        z = ser(c)
        for n in ('payer_wealth_over_gdp', 'all_wealth_over_gdp'):
            v = z[f'full/{K(5)}/{n}']
            dec.append(dict(case=LABEL[c], series=n, **{f'dec{d + 1}': round(float(np.median(v[d * 10:(d + 1) * 10])), 3) for d in range(10)}))
    with open(f'{D}/wealth_by_decade.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(dec[0]))
        w.writeheader(), w.writerows(dec)

    flat, old = ser('flat'), np.load('results/217c-screening/household_2_X_series.npz')
    sd = {}
    for pre in ('q', 'mean'):                                                       # the same summary arrays in both files (quantiles (3, 100), means (100,)), float32
        ks = [k for k in flat.files if k.startswith(pre + '/') and k in old.files]
        sd[pre] = dict(compared=len(ks), identical=sum(bool(np.array_equal(flat[k], old[k], equal_nan=True)) for k in ks), not_in_old=len([k for k in flat.files if k.startswith(pre + '/') and k not in old.files]))
    po, pf = np.load('results/217c-screening/household_2_X_paths.npz'), np.load(f'{D}/flat_paths.npz')
    kp = [k for k in pf.files if k in po.files]
    sd['paths'] = dict(compared=len(kp), identical=sum(bool(np.array_equal(pf[k], po[k], equal_nan=True)) for k in kp), not_in_old=len([k for k in pf.files if k not in po.files]))
    ptsold = json.load(open('results/217c-screening/household_2_X_points.json'))['points']
    md = sum(1 for x in range(1, 11) for k, v in P['flat']['points'][K(x)]['measures'].items() if v != ptsold[K(x)]['measures'].get(k))
    nm = sum(len(P['flat']['points'][K(x)]['measures']) for x in range(1, 11))
    json.dump(dict(headline_measures_compared=nm, headline_measures_differing=md, **sd), open(f'{D}/equality.json', 'w'), indent=1)
    print('measures differing', md, 'of', nm, sd)


main()

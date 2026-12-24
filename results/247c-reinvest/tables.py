"""247c tables from the saved run outputs (no model run). Run from the repo root:  python -I results/247c-reinvest/tables.py
Writes under results/247c-reinvest/: summary.csv (one row per s), boundary.csv (failure and fund failure by x), wealth_by_decade.csv, measures_by_decade.csv, p14.csv, factors_by_decade.csv (all s), equality.json."""
import json, csv, os
import numpy as np

D = 'results/247c-reinvest'
SS = list(range(0, 101, 10))
K = lambda x: f'x{x}_n3_E0_p0.75_o20'
LINE = 0.25                                                                         # the 75% political line: failure share at most 25%
CENTRAL, HIGH = 1.1, 2.1                                                            # 236r / 237c targets, % a year of payer wealth over GDP
YRS = (10, 25, 50, 100)


def pts(s, tag=''):
    return json.load(open(f'{D}/s{s}{tag}_points.json'))


def ser(s, tag=''):
    return np.load(f'{D}/s{s}{tag}_series.npz')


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


def write(name, rows):
    with open(f'{D}/{name}', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader(), w.writerows(rows)


def main():
    P = {s: pts(s) for s in SS}
    summ, bnd, wdec, mdec, p14 = [], [], [], [], []
    for s in SS:
        d, m5 = P[s], P[s]['points'][K(5)]
        f = [d['points'][K(x)]['measures']['political_failure_share'] for x in range(1, 11)]
        ff = [d['points'][K(x)]['measures']['fund_failure_share'] for x in range(1, 11)]
        last, first, interp = boundary(f)
        g = 100 * d['realised_median_growth_payer_wealth_over_gdp']
        z = ser(s)
        full = lambda n, x=5: z[f'full/{K(x)}/{n}']
        L = full('L_pct_gdp')
        pos = np.cumsum(L > 1e-6, axis=0) > 0                                       # years from the path's first positive L on (L starts empty before the fill)
        ever = float(((L < 1e-6) & pos).any(axis=0).mean())
        summ.append(dict(s_pct=s, extra_gain_pp=round(d['extra_gain_pp'], 4), realised_growth_pct=round(g, 3), vs_central_1_1_pp=round(g - CENTRAL, 3), vs_high_2_1_pp=round(g - HIGH, 3), payer_wealth_over_gdp_dec1=round(float(np.median(full('payer_wealth_over_gdp')[:10])), 2),
                         payer_wealth_over_gdp_dec10=round(float(np.median(full('payer_wealth_over_gdp')[90:])), 2), last_x_passing=last, first_x_failing=first, boundary_x_interpolated=None if interp is None else round(interp, 2),
                         political_success_x1=round(1 - f[0], 3), political_success_x2=round(1 - f[1], 3), political_success_x3=round(1 - f[2], 3), political_success_x5=round(1 - f[4], 3), political_success_x10=round(1 - f[9], 3),
                         fund_failure_x5=ff[4], fund_failure_x10=ff[9], L_empties_after_fill_share_x5=round(ever, 3), L_zero_share_y100_x5=round(float((L[99] < 1e-6).mean()), 3), L_median_y100_pct_gdp_x5=round(float(np.median(L[99])), 1),
                         M1a_median_y100_x5=round(float(np.median(full('M1a')[99])), 2), M1_median_y100_x5=round(float(np.median(full('M1')[99])), 2)))
        bnd.append(dict(s_pct=s, **{f'fail_x{x}': f[x - 1] for x in range(1, 11)}, **{f'fund_fail_x{x}': ff[x - 1] for x in range(1, 11)}))
        for n in ('payer_wealth_over_gdp', 'all_wealth_over_gdp'):
            v = full(n)
            wdec.append(dict(s_pct=s, series=n, **{f'dec{k + 1}': round(float(np.median(v[k * 10:(k + 1) * 10])), 3) for k in range(10)}))
        for n in ('M1a', 'M1', 'D_pct_gdp', 'refunds_paid', 'L_pct_gdp'):
            v = full(n)
            for stat, q in (('p10', 10), ('median', 50), ('p90', 90)):
                mdec.append(dict(s_pct=s, series=n, stat=stat + '_of_path_decade_mean', **{f'dec{k + 1}': round(float(np.percentile(v[k * 10:(k + 1) * 10].mean(axis=0), q)), 3) for k in range(10)}))
        mdec.append(dict(s_pct=s, series='L_pct_gdp', stat='share_of_paths_at_zero_in_decade_last_year', **{f'dec{k + 1}': round(float((L[k * 10 + 9] < 1e-6).mean()), 3) for k in range(10)}))
        for x in (1, 2, 3, 5, 10):
            p = d['points'][K(x)]['p14']
            for n in ('P14a_unmet_years', 'P14b_unmet_share', 'P14c_cum_shortfall_pct_gdp_years', 'P14d_first_unmet_year', 'P14d_share_last30_unmet'):
                for grp in ('failing', 'all'):
                    p14.append(dict(s_pct=s, x=x, measure=n, group=grp, p10=p[n][grp][0], median=p[n][grp][1], p90=p[n][grp][2], never_share=p['never_share']))
    write('summary.csv', summ), write('boundary.csv', bnd), write('wealth_by_decade.csv', wdec), write('measures_by_decade.csv', mdec), write('p14.csv', p14)
    fac = []
    for s in SS:
        with open(f'{D}/s{s}_factors.csv') as fh:
            fac += list(csv.DictReader(fh))
    write('factors_by_decade.csv', fac)

    # the fund's safe return moving with the gain (s = 100 only)
    if os.path.exists(f'{D}/s100_fundmoves_points.json'):
        fm, hd = pts(100, '_fundmoves'), P[100]
        write('fundmoves_s100.csv', [dict(case=c, **{f'fail_x{x}': q['points'][K(x)]['measures']['political_failure_share'] for x in range(1, 11)}, fund_fail_x10=q['points'][K(10)]['measures']['fund_failure_share'])
                                     for c, q in (('safe return held', hd), ('safe return moves', fm))])

    # equality of s = 0 with 217c (the saved screening run): headline measures, the shared summary series and the per-path arrays
    s0, old = ser(0), np.load('results/217c-screening/household_2_X_series.npz')
    sd = {}
    for pre in ('q', 'mean'):                                                       # the same summary arrays in both files (quantiles (3, 100), means (100,)), float32
        ks = [k for k in s0.files if k.startswith(pre + '/') and k in old.files]
        sd[pre] = dict(compared=len(ks), identical=sum(bool(np.array_equal(s0[k], old[k], equal_nan=True)) for k in ks), not_in_old=len([k for k in s0.files if k.startswith(pre + '/') and k not in old.files]))
    po, pf = np.load('results/217c-screening/household_2_X_paths.npz'), np.load(f'{D}/s0_paths.npz')
    kp = [k for k in pf.files if k in po.files]
    sd['paths'] = dict(compared=len(kp), identical=sum(bool(np.array_equal(pf[k], po[k], equal_nan=True)) for k in kp), not_in_old=len([k for k in pf.files if k not in po.files]))
    ptsold = json.load(open('results/217c-screening/household_2_X_points.json'))['points']
    md = sum(1 for x in range(1, 11) for k, v in P[0]['points'][K(x)]['measures'].items() if v != ptsold[K(x)]['measures'].get(k))
    nm = sum(len(P[0]['points'][K(x)]['measures']) for x in range(1, 11))
    json.dump(dict(headline_measures_compared=nm, headline_measures_differing=md, **sd), open(f'{D}/equality.json', 'w'), indent=1)
    print('s=0 vs 217c: measures differing', md, 'of', nm, sd)


main()

"""251c tables from the saved outputs of run.py (no model run). Run from the repo root:  python -I results/251c-headline-cases/tables.py [DIR]   (DIR holds headline_points.json, headline_paths.npz, headline_series.npz, headline_factors.csv, solve.json)
Writes under DIR: by_s_x.csv (every case and x: success and fund failure with Wilson 95%, seeds, fill year, P14), boundary.csv (x* per case, pooled with a path bootstrap, per seed, PCHIP check, years to replace), growth.csv, series_by_decade.csv,
comparison_247c.csv, equality.json, quotable.csv, tables.md. Compares with `results/247c-reinvest/` (247c, 200 paths) and `results/239c-boundary/` (239c, 1,000 paths, s = 0)."""
import sys, json, csv, os
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.stats import binomtest

D = sys.argv[1] if len(sys.argv) > 1 else 'results/251c-headline-cases'
d = json.load(open(f'{D}/headline_points.json'))
M, PTS = d['meta'], d['points']
P, Z = np.load(f'{D}/headline_paths.npz'), np.load(f'{D}/headline_series.npz')
SOLVE = json.load(open(f'{D}/solve.json')) if os.path.exists(f'{D}/solve.json') else {}
SEEDS, XS, NP = M['seeds'], M['xs'], M['paths']
SV = sorted({v['s'] for v in PTS.values()})
LINE, Zc, B = 0.75, 1.959964, 4000
TARGET = {50: (0.011, 0.0106), 85: (0.021, 0.0212)}                      # the 237c / 236r targets, and the figures in the brief (1.06 and 2.12)
rng = np.random.default_rng(251)
K = lambda x: f'x{x:g}_n3_E0_p0.75_o20'
G = lambda s, sd, x: f's{s:g}/s{sd}/{K(x)}'
L = []


def wilson(k, n):
    p = k / n
    den = 1 + Zc * Zc / n
    c = (p + Zc * Zc / (2 * n)) / den
    h = Zc * np.sqrt(p * (1 - p) / n + Zc * Zc / (4 * n * n)) / den
    return p, c - h, c + h


def arr(s, sd, x, name):
    return P[f'{G(s, sd, x)}/{name}']


def succ(s, sd, x):
    return arr(s, sd, x, 'political_n') == 0


def cross(xs, v, level=LINE):
    for i in range(len(xs) - 1):
        if v[i] >= level > v[i + 1]:
            return xs[i] + (xs[i + 1] - xs[i]) * (v[i] - level) / (v[i] - v[i + 1])
    return np.nan if v[0] >= level else float('-inf')                    # nan: never crosses up to the last x; -inf: already below at the first x


def cross_pchip(xs, v, level=LINE):
    f = PchipInterpolator(xs, v)
    g = np.linspace(xs[0], xs[-1], 20001)
    w = f(g)
    i = np.nonzero((w[:-1] >= level) & (w[1:] < level))[0]
    return float(g[i[0]]) if len(i) else np.nan


def q3(v):
    return [float(t) for t in np.percentile(v, [10, 50, 90])] if len(v) else [None] * 3


xs = np.array(XS, float)
rows, res = [], {}
for s in SV:
    S = {sd: np.array([succ(s, sd, x) for x in XS]) for sd in SEEDS}      # (x, paths) per seed, aligned by path across x
    for i, x in enumerate(XS):
        ks = [int(S[sd][i].sum()) for sd in SEEDS]
        n = NP * len(SEEDS)
        p, lo, hi = wilson(sum(ks), n)
        ff = sum(int(arr(s, sd, x, 'fund_fail').sum()) for sd in SEEDS)
        pf, flo, fhi = wilson(ff, n)
        cat = lambda name: np.concatenate([arr(s, sd, x, name) for sd in SEEDS])
        fail = cat('p14_unmet_years') > 0
        fill = cat('fill')
        pr = dict(s=s, x=x, success=round(p, 4), success_lo=round(lo, 4), success_hi=round(hi, 4), **{f'success_seed{j + 1}': round(k / NP, 4) for j, k in enumerate(ks)}, fund_failure=round(pf, 4), fund_lo=round(flo, 4), fund_hi=round(fhi, 4),
                  fill_year_p10_med_p90='/'.join(f'{v:g}' for v in q3(fill[fill > 0])), failing_share=round(float(fail.mean()), 4))
        for nm, lab in (('p14_unmet_years', 'P14a_unmet_years'), ('p14_unmet_share', 'P14b_unmet_share'), ('p14_cum_shortfall', 'P14c_cum_shortfall_pct_gdp_years'), ('p14_first_unmet', 'P14d_first_unmet_year'), ('p14_last30_unmet', 'P14d_share_last30_unmet')):
            v = cat(nm)
            pr[lab + '_failing_p10_med_p90'] = '/'.join('-' if t is None else f'{t:.4g}' for t in q3(v[fail]))
        rows.append(pr)
    res[s] = dict(success=np.array([[S[sd][i].mean() for i in range(len(XS))] for sd in SEEDS]), S=S)
with open(f'{D}/by_s_x.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader(), w.writerows(rows)

# ---- boundary: linear crossing of the pooled share, path bootstrap (paths resampled within each seed, jointly across x), per seed, PCHIP check
bt = {}
for s in SV:
    S = res[s]['S']
    pooled = res[s]['success'].mean(axis=0)
    xp, xpc = cross(xs, pooled), cross_pchip(xs, pooled) if np.isfinite(cross(xs, pooled)) else np.nan
    boots = []
    for _ in range(B):
        ms = [S[sd][:, rng.integers(0, NP, NP)].mean(axis=1) for sd in SEEDS]
        boots.append(cross(xs, np.mean(ms, axis=0)))
    boots = np.array(boots)
    ok = np.isfinite(boots)
    ci = np.nanpercentile(boots[ok], (2.5, 97.5)) if ok.any() else (np.nan, np.nan)
    sx = {sd: cross(xs, res[s]['success'][j]) for j, sd in enumerate(SEEDS)}
    bt[s] = dict(s=s, boundary_x=round(float(xp), 3), ci_lo=round(float(ci[0]), 3), ci_hi=round(float(ci[1]), 3), resamples_crossing=int(ok.sum()), of=B, se=round(float(np.nanstd(boots[ok])), 3) if ok.any() else None,
                 pchip=round(float(xpc), 3), **{f'seed{j + 1}': round(float(v), 3) for j, v in enumerate(sx.values())}, years_to_replace_a_tax=round(100.0 / xp, 1) if np.isfinite(xp) and xp > 0 else None,
                 years_to_replace_ci=f'{100.0 / ci[1]:.1f} to {100.0 / ci[0]:.1f}' if ok.any() else None)
with open(f'{D}/boundary.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(next(iter(bt.values()))))
    w.writeheader(), w.writerows(bt.values())

# ---- realised growth of payer wealth over GDP (x 5%; x does not touch wealth)
gr = []
for s in SV:
    g = np.concatenate([arr(s, sd, 5, 'growth_ln_ratio_over_90') for sd in SEEDS])
    g = g[np.isfinite(g)]
    ps = [float(np.nanmedian(arr(s, sd, 5, 'growth_ln_ratio_over_90'))) for sd in SEEDS]
    t = TARGET.get(int(s), (None, None))
    gr.append(dict(s=s, extra_gain_pp=round(100 * s / 100 * M['regime_yield'], 4), growth_median_pct=round(100 * float(np.median(g)), 4), growth_mean_pct=round(100 * float(g.mean()), 4), growth_p10_pct=round(100 * float(np.percentile(g, 10)), 3),
                   growth_p90_pct=round(100 * float(np.percentile(g, 90)), 3), **{f'median_seed{j + 1}': round(100 * v, 4) for j, v in enumerate(ps)}, target_pct=None if t[0] is None else round(100 * t[0], 2),
                   miss_pp=None if t[0] is None else round(100 * (float(np.median(g)) - t[0]), 4), paths_used=int(len(g)), of=NP * len(SEEDS)))
with open(f'{D}/growth.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(gr[0]))
    w.writeheader(), w.writerows(gr)

# ---- series by decade (mean over seeds of the per-seed p10, median, p90 by year, then the decade's mean) and the share at zero
SER = ('L_pct_gdp', 'L_over_Lstar', 'M1a', 'D_pct_gdp', 'M1', 'M1b', 'M1c', 'S_pct_gdp')
srows = []
for s in SV:
    for x in (3, 5, 10):
        if x not in XS:
            continue
        for nm in SER + ('L_zero_flag',):
            q = np.mean([Z[f'q/{G(s, sd, x)}/{nm}'] for sd in SEEDS], axis=0)
            row = dict(s=s, x=x, series=nm)
            for dd in range(10):
                if nm == 'L_zero_flag':
                    row[f'dec{dd + 1}_end'] = round(float(q[dd * 10 + 9]), 4)
                else:
                    row |= {f'dec{dd + 1}_p10': round(float(np.nanmean(q[0, dd * 10:dd * 10 + 10])), 3), f'dec{dd + 1}_med': round(float(np.nanmean(q[1, dd * 10:dd * 10 + 10])), 3), f'dec{dd + 1}_p90': round(float(np.nanmean(q[2, dd * 10:dd * 10 + 10])), 3)}
            srows.append(row)
keys = []
[keys.append(k) for r in srows for k in r if k not in keys]
with open(f'{D}/series_by_decade.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=keys, restval='')
    w.writeheader(), w.writerows(srows)

# ---- equality of s = 0 with the 239c 1,000-path run (E0, the x values in common, the three seeds)
eq = dict(points=0, measures_differ=0, per_path_arrays=0, per_path_differ=0, series=0, series_differ=0, detail=[])
if os.path.exists('results/239c-boundary/boundary_points.json') and 0 in SV:
    bp = json.load(open('results/239c-boundary/boundary_points.json'))['points']
    BP, BZ = np.load('results/239c-boundary/boundary_paths.npz'), np.load('results/239c-boundary/boundary_series.npz')
    for sd in SEEDS:
        for x in XS:
            k = f's{sd}/{K(x)}'
            if k not in bp:
                continue
            eq['points'] += 1
            if json.dumps(PTS[G(0, sd, x)]['measures']) != json.dumps(bp[k]['measures']):
                eq['measures_differ'] += 1
                eq['detail'].append(f'measures {k}')
            for nm in [f[len(k) + 1:] for f in BP.files if f.startswith(k + '/')]:
                eq['per_path_arrays'] += 1
                if f'{G(0, sd, x)}/{nm}' not in P.files or not np.array_equal(P[f'{G(0, sd, x)}/{nm}'], BP[f'{k}/{nm}']):
                    eq['per_path_differ'] += 1
                    eq['detail'].append(f'path {k}/{nm}')
            for nm in [f[len(k) + 1:] for f in BZ.files if f.startswith(k + '/')]:
                a = f'q/{G(0, sd, x)}/{nm}'
                if a not in Z.files:
                    continue                                              # the 231c series are not rerun here
                eq['series'] += 1
                if not np.array_equal(Z[a], BZ[f'{k}/{nm}'], equal_nan=True):
                    eq['series_differ'] += 1
                    eq['detail'].append(f'series {k}/{nm}')
    eq['detail'] = eq['detail'][:40]
json.dump(eq, open(f'{D}/equality.json', 'w'), indent=1)

# ---- comparison with 247c (200 paths, seed 20261118): success at the integer x, and the boundary; s = 85 interpolated between s 80 and s 90
cmp_rows = []
old = {}
if os.path.exists('results/247c-reinvest/boundary.csv'):
    for r in csv.DictReader(open('results/247c-reinvest/boundary.csv')):
        old[int(r['s_pct'])] = {x: 1 - float(r[f'fail_x{x}']) for x in range(1, 11)}
    old[85] = {x: (old[80][x] + old[90][x]) / 2 for x in range(1, 11)}
    old_is = {0: 'measured', 50: 'measured', 85: 'interpolated (mean of s 80 and 90)'}
    for s in (0, 50, 85):
        if s not in SV:
            continue
        for x in range(1, 11):
            if x not in XS:
                continue
            k = sum(int(succ(s, sd, x).sum()) for sd in SEEDS)
            n = NP * len(SEEDS)
            p = k / n
            o = old[s][x]
            pv = binomtest(int(round(o * 200)), 200, min(max(p, 1e-9), 1 - 1e-9)).pvalue if old_is[s] == 'measured' else None
            cmp_rows.append(dict(s=s, x=x, success_247c_200=round(o, 4), how=old_is[s], success_1000x3=round(p, 4), diff_points=round(100 * (o - p), 2), binom_p=None if pv is None else round(pv, 3), agrees=None if pv is None else bool(pv >= 0.05)))
    with open(f'{D}/comparison_247c.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(cmp_rows[0]))
        w.writeheader(), w.writerows(cmp_rows)

# ---- the quotable table (50% and 85%)
Fq = {}
for s in SV:
    r5 = next(r for r in rows if r['s'] == s and r['x'] == 5)
    g = next(r for r in gr if r['s'] == s)
    b = bt[s]
    z5 = np.mean([Z[f'q/{G(s, sd, 5)}/L_zero_flag'] for sd in SEEDS], axis=0)
    zz = lambda nm, dd: float(np.nanmean([np.nanmean(Z[f'q/{G(s, sd, 5)}/{nm}'][1, dd * 10:dd * 10 + 10]) for sd in SEEDS]))
    Fq[s] = dict(case=f'{s:g}% of the yield reinvested', growth_median_pct=g['growth_median_pct'], growth_mean_pct=g['growth_mean_pct'], boundary_x_pct=b['boundary_x'], boundary_95=f"{b['ci_lo']} to {b['ci_hi']}", years_to_replace_at_boundary=b['years_to_replace_a_tax'],
                 success_x5_pct=round(100 * r5['success'], 1), success_x5_95=f"{100 * r5['success_lo']:.1f} to {100 * r5['success_hi']:.1f}", fund_failure_x5_pct=round(100 * r5['fund_failure'], 2), fund_failure_x5_95=f"{100 * r5['fund_lo']:.2f} to {100 * r5['fund_hi']:.2f}",
                 L_zero_share_year100_x5_pct=round(100 * float(z5[99]), 1), L_over_Lstar_median_dec1_dec5_dec10_x5='/'.join(f'{zz("L_over_Lstar", dd):.2f}' for dd in (0, 4, 9)), fill_year_x5=r5['fill_year_p10_med_p90'])
with open(f'{D}/quotable.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(next(iter(Fq.values()))))
    w.writeheader(), w.writerows(Fq.values())

# ---- tables.md
L += ['# 251c tables (generated by tables.py; do not edit)', '', f"Household arm, E0, n 3, p 0.75, o 20 bp, the 217c schedule, {NP} paths per seed, seeds {SEEDS}, cases s = {', '.join(f'{v:g}' for v in SV)}% of the regime yield reinvested. Commit `{M['commit']}`.", '',
      '## Political success (pooled 3 seeds, Wilson 95%) and fund failure, by x', '', '| s % | x % | success % (95%) | seeds 1 / 2 / 3 | fund failure % (95%) | fill year (p10/med/p90) |', '|--:|--:|--:|--:|--:|--:|']
for r in rows:
    L.append(f"| {r['s']:g} | {r['x']:g} | {100 * r['success']:.1f} ({100 * r['success_lo']:.1f} to {100 * r['success_hi']:.1f}) | {100 * r['success_seed1']:.1f} / {100 * r['success_seed2']:.1f} / {100 * r['success_seed3']:.1f} | {100 * r['fund_failure']:.2f} ({100 * r['fund_lo']:.2f} to {100 * r['fund_hi']:.2f}) | {r['fill_year_p10_med_p90']} |")
L += ['', '## Boundary x (the 75% line)', '', '| s % | x* % pooled | 95% (path bootstrap) | seeds 1 / 2 / 3 | PCHIP | years to replace a tax at x* (95%) |', '|--:|--:|--:|--:|--:|--:|']
for s, b in bt.items():
    L.append(f"| {s:g} | {b['boundary_x']} | {b['ci_lo']} to {b['ci_hi']} ({b['resamples_crossing']} of {b['of']} cross) | {b['seed1']} / {b['seed2']} / {b['seed3']} | {b['pchip']} | {b['years_to_replace_a_tax']} ({b['years_to_replace_ci']}) |")
L += ['', '## Realised growth of payer wealth over GDP (a year, x 5%)', '', '| s % | extra gain pp | median % | mean % | p10 to p90 % | seeds 1 / 2 / 3 median % | target % (brief) | miss pp | paths used |', '|--:|--:|--:|--:|--:|--:|--:|--:|--:|']
for g in gr:
    L.append(f"| {g['s']:g} | {g['extra_gain_pp']} | {g['growth_median_pct']} | {g['growth_mean_pct']} | {g['growth_p10_pct']} to {g['growth_p90_pct']} | {g['median_seed1']} / {g['median_seed2']} / {g['median_seed3']} | {g['target_pct']} ({'1.06' if g['s'] == 50 else '2.12' if g['s'] == 85 else '-'}) | {g['miss_pp']} | {g['paths_used']} of {g['of']} |")
if SOLVE:
    L += ['', '## The s that hits each target (secant, seed 1, x 5%, ' + f"{NP} paths)", '', '| target % | s % | growth at that s % | growth at the case s % | miss at the case s (pp) |', '|--:|--:|--:|--:|--:|']
    for k, v in SOLVE.items():
        if k != 'added_cases':
            L.append(f"| {100 * v['target']:.2f} | {v['s_solved_pct']:.2f} | {100 * v['growth_at_solved']:.4f} | {100 * v['growth_at_s']:.4f} | {100 * v['miss_at_s']:+.4f} |")
    if SOLVE.get('added_cases'):
        L.append(f"\nCases added because the miss exceeds 0.1 points: s = {SOLVE['added_cases']}.")
L += ['', '## Equality of s = 0 with the 239c 1,000-path run', '', f"Points compared {eq['points']} (E0, three seeds, the x values in common): headline measures differing {eq['measures_differ']}; per-path arrays {eq['per_path_arrays']} compared, {eq['per_path_differ']} differ; series (p10, median, p90) {eq['series']} compared, {eq['series_differ']} differ."]
if cmp_rows:
    L += ['', '## 247c (200 paths, one seed) against 1,000 paths x 3 seeds: political success', '', '| s % | x % | 247c | how | 1,000 x 3 | diff pts | binomial p | agrees |', '|--:|--:|--:|---|--:|--:|--:|---|']
    for r in cmp_rows:
        L.append(f"| {r['s']} | {r['x']} | {100 * r['success_247c_200']:.1f} | {r['how']} | {100 * r['success_1000x3']:.1f} | {r['diff_points']} | {r['binom_p']} | {r['agrees']} |")
L += ['', '## The quotable table', '', '| Case | growth median % (mean) | boundary x % (95%) | years to replace at x* | success at x 5% (95%) | fund failure at x 5% (95%) | L at zero, year 100, x 5% | L over L* decade 1 / 5 / 10 (x 5%) |', '|---|--:|--:|--:|--:|--:|--:|--:|']
for s, q in Fq.items():
    L.append(f"| {q['case']} | {q['growth_median_pct']} ({q['growth_mean_pct']}) | {q['boundary_x_pct']} ({q['boundary_95']}) | {q['years_to_replace_at_boundary']} | {q['success_x5_pct']} ({q['success_x5_95']}) | {q['fund_failure_x5_pct']} ({q['fund_failure_x5_95']}) | {q['L_zero_share_year100_x5_pct']}% | {q['L_over_Lstar_median_dec1_dec5_dec10_x5']} |")
open(f'{D}/tables.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))

"""266c tables from `results.json` (no model run). Run from the repo root:  python -I results/266c-retirement-order/tables.py [DIR]
Writes under DIR: boundary.csv (the 75% boundary x per variant and growth with a paired path bootstrap 95% interval, 200 paths; and 1,000 paths for the extreme orders), success_curves.csv, table_all.csv (one row per run, no per-path arrays: success with Wilson 95%, fund failure,
D path, phi6 at years 30, 50, 100 and the years to complete the six as p10, median, mean, p90 and the never share), breakeven.csv (the boundary against the extra growth gamma; the gamma an order needs to reach the ascending boundary), tables.md."""
import sys, json, csv
import numpy as np

D = sys.argv[1] if len(sys.argv) > 1 else 'results/266c-retirement-order'
d = json.load(open(f'{D}/results.json'))
R, LAB, Z, B = d['results'], d['reinvestment']['labels'], 1.959964, 1000
codes, variants, gammas = d['codes'], d['variants'], d['gammas']
rng = np.random.default_rng(266)


def wilson(p, n):
    den = 1 + Z * Z / n
    c = (p + Z * Z / (2 * n)) / den
    h = Z * np.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / den
    return round(c - h, 4), round(c + h, 4)


def bnd(xs, sc, level=0.75):
    for i in range(1, len(xs)):
        if sc[i] < level <= sc[i - 1]:
            return xs[i - 1] + (sc[i - 1] - level) / (sc[i - 1] - sc[i]) * (xs[i] - xs[i - 1])
    return -1.0 if sc[0] < level else np.inf          # -1: already below at the lowest x; inf: above at the highest


def get(n, c, x, g, paths):
    r = R.get(f'{n}/c{c}/x{x}/g{g}/n{paths}')
    return None if r is None else r['measures']


def curve(n, c, paths, g=0.0, xs=None):
    xs = xs or sorted({r['x'] for r in R.values() if r['case'] == n and r['code'] == c and r['gamma'] == g and r['paths'] == paths})
    ms = [get(n, c, x, g, paths) for x in xs]
    if not xs or any(m is None for m in ms):
        return [], None
    return xs, np.array([m['ro']['success_paths'] for m in ms], float)           # (X, P)


def fmt(v):
    return 'above grid' if v == np.inf else ('below grid' if v == -1.0 else f'{v:.2f}')


def boot(xs, S, idx):
    return bnd(xs, S[:, idx].mean(axis=1))


def interval(xs, S, other=None):
    P = S.shape[1]
    out = []
    for _ in range(B):
        i = rng.integers(0, P, P)
        out.append(boot(xs, S, i) if other is None else (lambda a, b: a - b if np.isfinite(a) and np.isfinite(b) and a >= 0 and b >= 0 else np.nan)(boot(xs, S, i), boot(other[0], other[1], i)))
    a = np.array(out, float)
    a = a[np.isfinite(a)]
    return (None, None, 0.0) if len(a) < 0.5 * B else (float(np.percentile(a, 2.5)), float(np.percentile(a, 97.5)), float(len(a) / B))


rows_b, rows_s = [], []
BND = {}
for c in codes:
    for n in variants:
        for paths in (d['paths_small'], d['paths_big']):
            xs, S = curve(n, c, paths)
            if S is None or (paths == d['paths_big'] and len(xs) < 3):
                continue
            b = bnd(xs, S.mean(axis=1))
            lo, hi, ok = interval(xs, S)
            BND[(n, c, paths)] = (b, xs, S)
            rows_b.append(dict(code=c, reinvestment=LAB[str(c)], variant=n, paths=paths, boundary_x=fmt(b), lo95=None if lo is None else round(lo, 2), hi95=None if hi is None else round(hi, 2), share_of_resamples_with_a_boundary=round(ok, 2),
                               years_to_complete_six_at_boundary=None if not np.isfinite(b) or b <= 0 else round((6.0 / b * 100 if n.startswith(('S-', 'six-S-')) else 100.0 / b), 1)))
            for x, s in zip(xs, S.mean(axis=1)):
                lo_, hi_ = wilson(float(s), S.shape[1])
                rows_s.append(dict(code=c, variant=n, paths=paths, x=x, success=round(float(s), 4), lo=lo_, hi=hi_))
with open(f'{D}/boundary.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows_b[0])); w.writeheader(); w.writerows(rows_b)
with open(f'{D}/success_curves.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows_s[0])); w.writeheader(); w.writerows(rows_s)

# the gap of each sequential order to the ascending one, with a paired bootstrap interval
gaps = []
for c in codes:
    for paths in (d['paths_small'], d['paths_big']):
        for pre in ('S-', 'six-S-'):
          if (pre + 'asc', c, paths) not in BND:
            continue
          ba, xa, Sa = BND[(pre + 'asc', c, paths)]
          for n in variants:
            if n == pre + 'asc' or not n.startswith(pre) or (n, c, paths) not in BND:
                continue
            bj, xj, Sj = BND[(n, c, paths)]
            if xj != xa:
                continue
            lo, hi, ok = interval(xj, Sj, other=(xa, Sa))
            gaps.append(dict(code=c, paths=paths, variant=n, boundary=fmt(bj), asc_boundary=fmt(ba), gap=None if not (np.isfinite(bj) and np.isfinite(ba)) else round(bj - ba, 2), lo95=None if lo is None else round(lo, 2), hi95=None if hi is None else round(hi, 2)))

# break-even growth: the boundary against gamma and the gamma an order needs to reach the ascending boundary
be_rows, slopes = [], {}
for c in codes:
    asc0 = BND.get(('S-asc', c, d['paths_small']))
    for n in ['par'] + [v for v in variants if v.startswith('S-')]:
        pts = []
        for g in [0.0] + gammas:
            xs, S = curve(n, c, d['paths_small'], g)
            if S is not None:
                pts.append((g, xs, S))
        if len(pts) < 2:
            continue
        xw = pts[1][1]
        b0 = BND.get((n, c, d['paths_small']))
        s0 = b0[2][[b0[1].index(x) for x in xw]] if b0 and all(x in b0[1] for x in xw) else None
        bs = [bnd(xw, s0.mean(axis=1))] if s0 is not None else [np.nan]
        for g, xs, S in pts[1:]:
            bs.append(bnd(xs, S.mean(axis=1)))
        gl = [p[0] for p in pts]
        ref = bnd(asc0[1], asc0[2].mean(axis=1)) if asc0 else np.nan
        need = None
        if n.startswith('S-') and np.isfinite(ref) and np.isfinite(bs[0]):
            if bs[0] >= ref - 1e-9:
                need = 'none needed (better or equal by %.2f)' % (bs[0] - ref)
            else:
                need = '>%.2f' % gl[-1]
                for i in range(1, len(gl)):
                    if np.isfinite(bs[i]) and bs[i] >= ref:
                        lo_b, hi_b = bs[i - 1], bs[i]
                        need = f'{gl[i - 1] + (ref - lo_b) / (hi_b - lo_b) * (gl[i] - gl[i - 1]):.3f}' if np.isfinite(lo_b) and hi_b > lo_b else f'{gl[i]:.3f}'
                        break
        if np.isfinite(bs[0]) and len(bs) > 1 and np.isfinite(bs[1]):
            slopes[(n, c)] = (bs[1] - bs[0]) / gl[1]
        be_rows.append(dict(code=c, variant=n, window_x=xw, gammas_pp=gl, boundary_by_gamma=[None if not np.isfinite(v) else round(float(v), 2) for v in bs], boundary_asc_gamma0=None if not np.isfinite(ref) else round(float(ref), 2), gamma_needed_to_reach_ascending_pp=need))
if be_rows:
    with open(f'{D}/breakeven.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(be_rows[0])); w.writeheader(); w.writerows(be_rows)

r1 = lambda v: None if v is None else round(v, 3)
P4 = lambda v: [None] * 4 if v is None else [r1(z) for z in v]
rows = []
for k, r in sorted(R.items(), key=lambda kv: (kv[1]['paths'], kv[1]['code'], kv[1]['case'], kv[1]['gamma'], kv[1]['x'])):
    m, n = r['measures'], r['paths']
    lo, hi = wilson(m['political_success'], n)
    o = m['ro']
    rows.append(dict(variant=r['case'], code=r['code'], x=r['x'], gamma_pp=r['gamma'], paths=n, success=round(m['political_success'], 4), success_lo=lo, success_hi=hi, fund_failure_pct=round(100 * m['fund_failure_share'], 2),
                     D_pct_gdp_year30_p10_med_mean_p90=P4(o['D_pct_gdp']['30']), D_pct_gdp_year50_p10_med_mean_p90=P4(o['D_pct_gdp']['50']), D_pct_gdp_year100_p10_med_mean_p90=P4(o['D_pct_gdp']['100']),
                     phi6_y30_p10_med_mean_p90=P4(o['phi6']['30']), phi6_y50_p10_med_mean_p90=P4(o['phi6']['50']), phi6_y100_p10_med_mean_p90=P4(o['phi6']['100']), phi9_y50_mean=r1(o['phi9']['50'][2]), phi9_y100_mean=r1(o['phi9']['100'][2]),
                     years_to_complete_six_p10_med_mean_p90=P4(o['years_to_complete_six_pmmp']), six_never_share=round(o['six_never_share'], 3), reversals_per_path=round(m['reversals_per_path_mean'], 3),
                     L_zero_ever_share=round(m['L_zero_ever_share'], 3), growth_pct=round(m['growth_pct_a_year'], 3)))
with open(f'{D}/table_all.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

L = ['# 266c retirement-order tables (generated by tables.py; do not edit)', '', f"Commit `{d['commit']}`; {d['paths_small']} paths (stage 1 and the growth runs) and {d['paths_big']} paths (the extreme orders at the three x nearest each boundary); seed {d['seed']}; scenario none. Reinvestment: "
     + '; '.join(f"code {c} = {LAB[str(c)]}, s = {v:.2f}%" for c, v in d['reinvestment']['s_pct'].items()) + '.', '', f"Checks: {json.dumps(d['checks'])}", '', f"Growth patch check: {json.dumps(d['gain_check'])}", '',
     '## Boundary x at the 75% line (95% paired bootstrap interval); years the six take at that x', '', '| code | variant | paths | boundary x % | 95% interval | six done in (years) |', '|--:|---|--:|--:|--:|--:|']
for r_ in rows_b:
    L.append(f"| {r_['code']} | {r_['variant']} | {r_['paths']} | {r_['boundary_x']} | {r_['lo95']} to {r_['hi95']} | {r_['years_to_complete_six_at_boundary']} |")
L += ['', '## Gap of each one-at-a-time order to the ascending order (boundary x, paired bootstrap 95% interval)', '', '| code | paths | order | boundary | ascending | gap | 95% interval |', '|--:|--:|---|--:|--:|--:|--:|']
for g_ in gaps:
    L.append(f"| {g_['code']} | {g_['paths']} | {g_['variant']} | {g_['boundary']} | {g_['asc_boundary']} | {g_['gap']} | {g_['lo95']} to {g_['hi95']} |")
L += ['', '## Break-even growth: the boundary against the extra growth gamma (pp a year when all six are retired; gain = gamma x the share of the six retired); and the gamma an order needs to reach the ascending boundary', '', '| code | variant | x window | gamma pp | boundary x | gamma needed (pp) |', '|--:|---|---|---|---|---|']
for r_ in be_rows:
    L.append(f"| {r_['code']} | {r_['variant']} | {r_['window_x']} | {r_['gammas_pp']} | {r_['boundary_by_gamma']} | {r_['gamma_needed_to_reach_ascending_pp']} |")
L += ['', 'Boundary shift per +0.1 pp of growth (x points): ' + '; '.join(f"{n} code {c}: {s * 0.1:+.2f}" for (n, c), s in slopes.items())]
L += ['', '## Success by x (stage 1, 200 paths)', '', 'See `success_curves.csv`.', '', '## Every run', '', 'See `table_all.csv`.']
open(f'{D}/tables.md', 'w').write('\n'.join(L) + '\n')
print(f'{len(rows)} rows, {len(rows_b)} boundaries')

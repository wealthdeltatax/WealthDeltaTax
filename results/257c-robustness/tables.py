"""257c tables from the saved outputs of rob.py and rob_council.py (no model run). Run from the repo root:  python -I results/257c-robustness/tables.py DIR [--out OUT]
DIR holds one folder per item as the Actions artifacts unpack: item1/ item5/ item6a/ item6b/ (the headline-corrected files: headline_points.json, headline_paths.npz, headline_series.npz, headline_factors.csv, solve.json) and item2/ item3/ (council_item2.json, council_item3.json).
The committed 255c files are the comparison: `results/255c-headline-corrected/` (boundary.csv, solve.json) and `results/255c-council-corrected/results.json` (seed 20261118 at 1,000 paths for P0 and G1). The committed item 4 files are `results/257c-robustness/item4_*.json`.
Writes under OUT (default DIR): tables.md and the csv files named in it."""
import sys, os, json, csv, glob, argparse
import numpy as np
ap = argparse.ArgumentParser()
ap.add_argument('dir')
ap.add_argument('--out', default='')
A = ap.parse_args()
D, OUT = A.dir, A.out or A.dir
os.makedirs(OUT, exist_ok=True)
Z95, LINE, NB = 1.959964, 0.75, 4000
rng = np.random.default_rng(257)
MD = []


def md(s=''):
    MD.append(s)


def wilson(k, n):
    p = k / n
    den = 1 + Z95 ** 2 / n
    c = (p + Z95 ** 2 / (2 * n)) / den
    h = Z95 * np.sqrt(p * (1 - p) / n + Z95 ** 2 / (4 * n * n)) / den
    return p, c - h, c + h


def cross(xs, v, level=LINE):
    for i in range(len(xs) - 1):
        if v[i] >= level > v[i + 1]:
            return xs[i] + (xs[i + 1] - xs[i]) * (v[i] - level) / (v[i] - v[i + 1])
    return np.nan if v[0] >= level else float('-inf')                    # nan: never crosses up to the last x; -inf: already below at the first x


def fmt(v, d=2):
    return 'none up to the last x' if v is not None and isinstance(v, float) and np.isnan(v) else ('below the line at the first x' if v == float('-inf') else f'{v:.{d}f}')


def wcsv(name, rows):
    if rows:
        with open(f'{OUT}/{name}', 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(dict.fromkeys(k for r in rows for k in r)))
            w.writeheader(), w.writerows(rows)


# ---------------------------------------------------------------------------------------------------------------------------------------------------------------- headline-style outputs (items 1, 5, 6)
def headline(d):
    pts = json.load(open(f'{d}/headline_points.json'))
    P = np.load(f'{d}/headline_paths.npz')
    Zs = np.load(f'{d}/headline_series.npz')
    M, PT = pts['meta'], pts['points']
    seeds, xs, npaths = M['seeds'], M['xs'], M['paths']
    G = lambda s, sd, x: f's{s}/s{sd}/x{x}_n3_E0_p0.75_o20'
    out = dict(meta=M, solve=json.load(open(f'{d}/solve.json')) if os.path.exists(f'{d}/solve.json') else {}, cases={})
    codes = sorted({v['s'] for v in PT.values()})
    for c in codes:
        succ = {sd: np.array([P[f'{G(c, sd, x)}/political_n'] == 0 for x in xs]) for sd in seeds}          # (x, paths) per seed, aligned by path across x
        n = npaths * len(seeds)
        by_x = []
        for i, x in enumerate(xs):
            k = sum(int(succ[sd][i].sum()) for sd in seeds)
            p, lo, hi = wilson(k, n)
            ff = sum(int(P[f'{G(c, sd, x)}/fund_fail'].sum()) for sd in seeds)
            pf, flo, fhi = wilson(ff, n)
            by_x.append(dict(x=x, success=p, lo=lo, hi=hi, fund_failure=pf, f_lo=flo, f_hi=fhi, per_seed=[float(succ[sd][i].mean()) for sd in seeds]))
        xa = np.array(xs, float)
        pooled = np.mean([[succ[sd][i].mean() for i in range(len(xs))] for sd in seeds], axis=0)
        bx = cross(xa, pooled)
        boots = []
        for _ in range(NB):
            ms = [succ[sd][:, rng.integers(0, npaths, npaths)].mean(axis=1) for sd in seeds]
            boots.append(cross(xa, np.mean(ms, axis=0)))
        boots = np.array(boots, float)
        ok = np.isfinite(boots)
        ci = tuple(np.nanpercentile(boots[ok], (2.5, 97.5))) if ok.any() else (np.nan, np.nan)
        per_seed = [cross(xa, np.array([succ[sd][i].mean() for i in range(len(xs))])) for sd in seeds]
        # L at zero in year 100, share of paths (the flag series is the mean over paths by year); averaged over seeds
        lz = {x: float(np.mean([Zs[f'q/{G(c, sd, x)}/L_zero_flag'][99] for sd in seeds])) for x in xs if f'q/{G(c, seeds[0], x)}/L_zero_flag' in Zs.files}
        grow = np.concatenate([P[f'{G(c, sd, 5)}/growth_ln_ratio_over_90'] for sd in seeds if f'{G(c, sd, 5)}/growth_ln_ratio_over_90' in P.files]) if any(f'{G(c, sd, 5)}/growth_ln_ratio_over_90' in P.files for sd in seeds) else np.array([])
        grow = grow[np.isfinite(grow)]
        out['cases'][c] = dict(label=M['cases'][str(c)]['label'], param=M['cases'][str(c)]['param'], kind=M['cases'][str(c)]['kind'], by_x=by_x, boundary=float(bx), ci=[float(ci[0]), float(ci[1])], resamples_crossing=int(ok.sum()), per_seed_boundary=[float(v) for v in per_seed],
                               L_zero_year100=lz, growth_median_pct=None if not len(grow) else 100 * float(np.median(grow)), n=n, seeds=seeds, xs=xs)
    fr = os.path.join(d, 'headline_factors.csv')
    out['factors'] = list(csv.DictReader(open(fr))) if os.path.exists(fr) else []
    return out


def rows_by_x(tag, h):
    rows = []
    for c, v in h['cases'].items():
        for b in v['by_x']:
            rows.append(dict(item=tag, case=c, label=v['label'], param=v['param'], x=b['x'], success_pct=round(100 * b['success'], 2), lo=round(100 * b['lo'], 2), hi=round(100 * b['hi'], 2), fund_failure_pct=round(100 * b['fund_failure'], 2),
                             L_zero_year100_pct=None if b['x'] not in v['L_zero_year100'] else round(100 * v['L_zero_year100'][b['x']], 2), **{f'seed{j + 1}': round(100 * s, 2) for j, s in enumerate(b['per_seed'])}))
    return rows


low_b = {int(r['s']): r for r in csv.DictReader(open('results/255c-headline-corrected/boundary.csv'))}
low_solve = json.load(open('results/255c-headline-corrected/solve.json'))
prev = json.load(open('results/255c-council-corrected/results.json'))

# ---------------------------------------------------------------------------------------------------------------------------------------------------------------- item 1: the high reading next to the low one
H1 = headline(f'{D}/item1') if os.path.exists(f'{D}/item1/headline_points.json') else None
if H1:
    wcsv('item1_by_x.csv', rows_by_x('item1_high', H1))
    md('## Item 1: the overlap reading, low (share 0.1333, 255c) against high (share 1.0, 254c)\n')
    md('| growth | reading | s (% of the yield) | realised growth, 3 seeds, x 5% (miss) | boundary x* (95%, path bootstrap) | seeds 1 / 2 / 3 | success at x 5% (95%) | fund failure at x 5% | share at L zero in year 100, x 5% |')
    md('|---|---|--:|--:|--:|--:|--:|--:|--:|')
    tgt = {1: 1.1, 2: 2.1}
    summ = []
    for c in (1, 2):
        lr = low_b.get(c)
        ls = low_solve[str(c)]['param'] if str(c) in low_solve else None
        if lr:
            md(f"| {tgt[c]}% | low | {ls:.2f} | see 255c | {float(lr['boundary_x']):.2f} ({float(lr['ci_lo']):.2f} to {float(lr['ci_hi']):.2f}) | {float(lr['seed1']):.2f} / {float(lr['seed2']):.2f} / {float(lr['seed3']):.2f} | | | |")
        v = H1['cases'].get(c)
        if v:
            b5 = [b for b in v['by_x'] if b['x'] == 5]
            b5 = b5[0] if b5 else None
            g = v['growth_median_pct']
            md(f"| {tgt[c]}% | high | {v['param']:.2f} | {'n/a' if g is None else f'{g:.3f}% ({g - tgt[c]:+.3f} pp)'} | {fmt(v['boundary'])} ({fmt(v['ci'][0])} to {fmt(v['ci'][1])}) | {' / '.join(fmt(s) for s in v['per_seed_boundary'])} | "
               + (f"{100 * b5['success']:.1f}% ({100 * b5['lo']:.1f} to {100 * b5['hi']:.1f}) | {100 * b5['fund_failure']:.2f}% | {100 * v['L_zero_year100'].get(5, float('nan')):.1f}% |" if b5 else ' | | |'))
            summ.append(dict(growth=tgt[c], s_low=ls, s_high=v['param'], boundary_low=None if not lr else float(lr['boundary_x']), boundary_high=v['boundary'], ci_high=v['ci']))
    wcsv('item1_summary.csv', summ)
    md()

# ---------------------------------------------------------------------------------------------------------------------------------------------------------------- council items 2 and 3
SEED1 = 20261118
R = {}                                                                                                      # (rule, code, x, scenario, seed) -> measures
for k, v in prev['results'].items():
    if k.endswith('n1000'):
        R[(v['case'], v['code'], v['x'], v['adv'], SEED1)] = v['measures']
for it in (2, 3):
    f = f'{D}/item{it}/council_item{it}.json'
    if os.path.exists(f):
        for k, v in json.load(open(f))['results'].items():
            R[(v['case'], v['code'], v['x'], v['adv'], v['seed'])] = v['measures']
SEEDS = (20261118, 20261125, 20261202)
SCEN = ('none', 'A1', 'A2')
GR = {1: '1.1%', 2: '2.1%'}
NEARX = {1: (2, 3, 4), 2: (4, 5, 6)}


def pooled(rule, c, x, adv, key='political_success'):
    ks, ns, per = 0, 0, []
    for sd in SEEDS:
        m = R.get((rule, c, x, adv, sd))
        if m is None:
            continue
        v = m[key] if key in m else m['graceful'][key]
        per.append(v)
        ks += int(round(v * 1000))
        ns += 1000
    return (ks, ns, per)


crow = []
for c in (1, 2):
    for rule in ('P0', 'G1', 'G2k3', 'G3'):
        for x in sorted({k[2] for k in R if k[0] == rule and k[1] == c}):
            for adv in SCEN:
                ks, ns, per = pooled(rule, c, x, adv)
                if not ns:
                    continue
                p, lo, hi = wilson(ks, ns)
                ks2, ns2, per2 = pooled(rule, c, x, adv, 'fund_failure_share')
                lz = pooled(rule, c, x, adv, 'share_L_zero_from_year30')[2]
                crow.append(dict(growth=GR[c], rule=rule, x=x, scenario=adv, seeds=len(per), success_pct=round(100 * p, 2), lo=round(100 * lo, 2), hi=round(100 * hi, 2), **{f'success_seed{j + 1}': round(100 * v, 1) for j, v in enumerate(per)},
                                 fund_failure_pct=round(100 * ks2 / ns2, 2), L_zero_from_year30_pct=round(100 * float(np.mean(lz)), 1)))
wcsv('council_pooled.csv', crow)
if crow:
    md('## Items 2 and 3: the council on three seeds (1,000 paths each, pooled 3,000), Wilson 95%\n')
    md('Seed 20261118 is the 255c run (P0 and G1 from its `results.json`; G2 and G3 from item 3); seeds 20261125 and 20261202 are new. s as 255c (low reading).\n')
    md('| growth | x | rule | none | A1 | A2 | success by seed, none | fund failure % none / A1 / A2 |')
    md('|---|--:|---|---|---|---|---|---|')
    for c in (1, 2):
        for x in sorted({r['x'] for r in crow if r['growth'] == GR[c]}):
            for rule in ('P0', 'G1', 'G2k3', 'G3'):
                rr = {r['scenario']: r for r in crow if r['growth'] == GR[c] and r['x'] == x and r['rule'] == rule}
                if len(rr) == 3:
                    md(f"| {GR[c]} | {x} | {rule} | " + ' | '.join(f"{rr[a]['success_pct']:.1f} ({rr[a]['lo']:.1f} to {rr[a]['hi']:.1f})" for a in SCEN) + f" | {' / '.join(str(rr['none'].get(f'success_seed{j}', '')) for j in (1, 2, 3))} | "
                       + ' / '.join(f"{rr[a]['fund_failure_pct']:.1f}" for a in SCEN) + ' |')
    md()
    # G1 against P0, every (growth, x, scenario): per seed difference, the count of pairs in favour
    pairs = []
    for c in (1, 2):
        for x in NEARX[c]:
            for adv in SCEN:
                for sd in SEEDS:
                    a, b = R.get(('G1', c, x, adv, sd)), R.get(('P0', c, x, adv, sd))
                    if a and b:
                        pairs.append(dict(growth=GR[c], x=x, scenario=adv, seed=sd, G1=round(100 * a['political_success'], 1), P0=round(100 * b['political_success'], 1), diff=round(100 * (a['political_success'] - b['political_success']), 1)))
    wcsv('g1_vs_p0_pairs.csv', pairs)
    if pairs:
        d = np.array([p['diff'] for p in pairs])
        md(f"G1 against P0 on the same paths (growth x x x scenario x seed, {len(pairs)} pairs): G1 higher in {int((d > 0).sum())}, equal in {int((d == 0).sum())}, lower in {int((d < 0).sum())}; difference {d.min():.1f} to {d.max():.1f} points, median {np.median(d):.1f}.\n")
        md('| growth | x | scenario | G1 minus P0 by seed (points) | pooled P0 | pooled G1 |')
        md('|---|--:|---|---|--:|--:|')
        for c in (1, 2):
            for x in NEARX[c]:
                for adv in SCEN:
                    dd = [p['diff'] for p in pairs if p['growth'] == GR[c] and p['x'] == x and p['scenario'] == adv]
                    p0, g1 = pooled('P0', c, x, adv), pooled('G1', c, x, adv)
                    if dd and p0[1] and g1[1]:
                        md(f"| {GR[c]} | {x} | {adv} | {' / '.join(f'{v:+.1f}' for v in dd)} | {100 * p0[0] / p0[1]:.1f} | {100 * g1[0] / g1[1]:.1f} |")
        md()
    # G2 and G3 against P0 on the same paths (item 3)
    g23 = []
    for c, x in ((1, 3), (2, 5)):
        for adv in SCEN:
            for rule in ('G2k3', 'G3'):
                for sd in SEEDS:
                    a, b = R.get((rule, c, x, adv, sd)), R.get(('P0', c, x, adv, sd))
                    if a and b:
                        g23.append(dict(growth=GR[c], x=x, scenario=adv, rule=rule, seed=sd, rule_success=round(100 * a['political_success'], 1), P0=round(100 * b['political_success'], 1), diff=round(100 * (a['political_success'] - b['political_success']), 1)))
    wcsv('g23_vs_p0_pairs.csv', g23)
    if g23:
        md('G2 (k 3) and G3 against P0 at 1,000 paths (the x nearest each boundary), difference in success points by seed:\n')
        md('| growth | x | scenario | rule | by seed | mean | pooled rule | pooled P0 |')
        md('|---|--:|---|---|---|--:|--:|--:|')
        for c, x in ((1, 3), (2, 5)):
            for adv in SCEN:
                for rule in ('G2k3', 'G3'):
                    dd = [p['diff'] for p in g23 if p['growth'] == GR[c] and p['x'] == x and p['scenario'] == adv and p['rule'] == rule]
                    pr, p0 = pooled(rule, c, x, adv), pooled('P0', c, x, adv)
                    if dd and pr[1]:
                        md(f"| {GR[c]} | {x} | {adv} | {rule} | {' / '.join(f'{v:+.1f}' for v in dd)} | {np.mean(dd):+.1f} | {100 * pr[0] / pr[1]:.1f} | {100 * p0[0] / p0[1]:.1f} |")
        md()

# ---------------------------------------------------------------------------------------------------------------------------------------------------------------- item 4
f4 = sorted(glob.glob('results/257c-robustness/item4_*.json')) + sorted(glob.glob(f'{D}/item4*/*.json'))
if f4:
    md('## Item 4: the P0 s = 0 run against the stored 217c run (200 paths, seed 20261118, x 5%)\n')
    md('| file | commit | fields compared | fields differing | path index | stored | now | largest relative difference |')
    md('|---|---|--:|--:|---|---|---|--:|')
    for f in f4:
        d = json.load(open(f))
        if not d['differing']:
            md(f"| {os.path.basename(f)} | {d['commit']} | {d['fields_compared']} | 0 | | | | |")
        for k, v in d['differing'].items():
            md(f"| {os.path.basename(f)} | {d['commit']} | {d['fields_compared']} | {d['n_fields_differing']} ({k}) | {v['index'][0][0]} | {v['stored'][0]:.6g} | {v['now'][0]:.6g} | {v['max_rel']:.2e} |")
    md()

# ---------------------------------------------------------------------------------------------------------------------------------------------------------------- item 5
H5 = headline(f'{D}/item5') if os.path.exists(f'{D}/item5/headline_points.json') else None
if H5:
    wcsv('item5_by_x.csv', rows_by_x('item5', H5))
    v = H5['cases'][4]
    md(f"## Item 5: all four classes at 2.1% (extra gain {100 * v['param']:.3f} pp), x 5 and 10 to 30, 3 seeds x 1,000 paths\n")
    md('| x | success % (95%) | fund failure % | share at L zero in year 100 | by seed |')
    md('|--:|--:|--:|--:|---|')
    for b in v['by_x']:
        md(f"| {b['x']} | {100 * b['success']:.1f} ({100 * b['lo']:.1f} to {100 * b['hi']:.1f}) | {100 * b['fund_failure']:.2f} | {100 * v['L_zero_year100'].get(b['x'], float('nan')):.1f}% | {' / '.join(f'{100 * s:.1f}' for s in b['per_seed'])} |")
    md(f"\nBoundary x* at the 75% line on the grid 10 to 30: {fmt(v['boundary'])}. (The 255c run had 97.9% at x 10.)\n")
    fr = [r for r in H5['factors'] if r['stat'] == 'pooled' and r['x'] == '5']
    if fr:
        md('Rate trace and factors by decade for this case at x 5% (seed 1; M1a does not depend on x): average rate on gains F2, rate weighted by wealth, F4 net settlement\n')
        md('| decade | M1a % GDP | F1 payer W/GDP | F2 avg rate on gains | wtau over wbase | F4 net settlement |')
        md('|--:|--:|--:|--:|--:|--:|')
        for r in fr:
            md(f"| {r['decade']} | {float(r['M1a_pct_gdp']):.2f} | {float(r['F1_wealth_over_gdp']):.2f} | {float(r['F2_avg_rate_on_gains']):.3f} | {float(r['wtau_over_wbase']):.3f} | {float(r['F4_net_settlement']):.2f} |")
        md()

# ---------------------------------------------------------------------------------------------------------------------------------------------------------------- item 6
H6 = {c: headline(f'{D}/item6{t}') for c, t in ((1, 'a'), (2, 'b')) if os.path.exists(f'{D}/item6{t}/headline_points.json')}
if H6:
    md('## Item 6: ten independent chunks of 1,000 paths (10,000 paths, seeds 20261118 + 7k), x* - 0.5, x*, x* + 0.5\n')
    md('| growth | x | success % (95%) | fund failure % | by chunk (min to max) |')
    md('|---|--:|--:|--:|---|')
    rows6, sm6 = [], []
    for c, h in H6.items():
        v = h['cases'][c]
        wcsv(f'item6_case{c}_by_x.csv', rows_by_x(f'item6_case{c}', h))
        for b in v['by_x']:
            ps = b['per_seed']
            md(f"| {GR[c]} | {b['x']} | {100 * b['success']:.1f} ({100 * b['lo']:.1f} to {100 * b['hi']:.1f}) | {100 * b['fund_failure']:.2f} | {100 * min(ps):.1f} to {100 * max(ps):.1f} |")
        ref = low_b[c]
        mid = [v['by_x'][len(v['by_x']) // 2]]                        # the grid is x* - 0.5, x*, x* + 0.5 around the 255c boundary
        sm6.append(dict(growth=GR[c], boundary_10k=v['boundary'], ci_10k=v['ci'], per_chunk=v['per_seed_boundary'], boundary_3seed=float(ref['boundary_x']), ci_3seed=[float(ref['ci_lo']), float(ref['ci_hi'])],
                        success_at_255c_boundary=None if not mid else mid[0]['success'], success_lo=None if not mid else mid[0]['lo'], success_hi=None if not mid else mid[0]['hi']))
    md()
    md('| growth | boundary x*, 10,000 paths (95%, path bootstrap) | chunks (range) | 255c boundary, 3,000 paths (95%) | success at the 255c x* (Wilson 95%) |')
    md('|---|--:|---|--:|--:|')
    for r in sm6:
        pc = [t for t in r['per_chunk'] if np.isfinite(t)]
        md(f"| {r['growth']} | {fmt(r['boundary_10k'])} ({fmt(r['ci_10k'][0])} to {fmt(r['ci_10k'][1])}) | {min(pc):.2f} to {max(pc):.2f} | {r['boundary_3seed']:.2f} ({r['ci_3seed'][0]:.2f} to {r['ci_3seed'][1]:.2f}) | "
           + ('' if r['success_at_255c_boundary'] is None else f"{100 * r['success_at_255c_boundary']:.1f}% ({100 * r['success_lo']:.1f} to {100 * r['success_hi']:.1f})") + ' |')
    wcsv('item6_summary.csv', [dict(growth=r['growth'], boundary_10k=r['boundary_10k'], ci_lo=r['ci_10k'][0], ci_hi=r['ci_10k'][1], boundary_3seed=r['boundary_3seed'], success_at_255c_boundary=r['success_at_255c_boundary']) for r in sm6])
    md()

open(f'{OUT}/tables.md', 'w').write('\n'.join(MD) + '\n')
print('\n'.join(MD))

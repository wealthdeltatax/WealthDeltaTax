"""268c: join the chunks of the full run and write the tables. Run from the repo root: python -I results/268c-council-scenario/merge.py DIR [--smoke]
Writes into DIR: stats_full.csv and stats_side.csv (every measure: share or p10, median, mean, p90 over paths), welfare.json (271c's priced comparison at each case's revenue level), council_<sit>.json (the full-run record of a situation) and tables.md."""
import sys, json, glob, csv, importlib.util
import numpy as np

D = sys.argv[1]
SMOKE = '--smoke' in sys.argv
CASES = ('council', 'P0', 'G1', 'P0par')
ADVS = ('none', 'A1', 'A2', 'A3', 'A4')
SIDE = ('council', 'no_g1', 'no_hold', 'parallel_order', 'no_phase_two', 'levy_0', 'levy_4')
SHARES = ('political_failure', 'fund_failure', 'started')               # yes/no per path: a share with its Wilson interval, not a distribution
TIMES = ('years_six', 'years_nine', 'calendar_year_six', 'calendar_year_nine', 'P14_first_unmet_year')      # nan = never: statistics over the paths that reach, with the never share
SIT = {'a': '1.1% growth, net financial and pension', 'b': '2.1% growth, all four classes'}
FIELDS = ('sit', 'case', 'scenario', 'measure', 'decade_end_year', 'n_paths', 'share', 'share_lo', 'share_hi', 'p10', 'median', 'mean', 'p90', 'never_share')


def wilson(p, n):
    z = 1.959964
    c, h = (p + z * z / (2 * n)) / (1 + z * z / n), z / (1 + z * z / n) * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return float(c - h), float(c + h)


def stats(sit, case, adv, name, v):
    rows = []
    parts = [(None, v)] if v.ndim == 1 else [(10 * (d + 1), v[d]) for d in range(v.shape[0])]
    for dec, a in parts:
        a = np.asarray(a, float)
        r = dict(sit=sit, case=case, scenario=adv, measure=name, decade_end_year=dec, n_paths=len(a))
        ok = a[np.isfinite(a)]
        if name in SHARES:
            p = float(a.mean())
            r.update(share=p, share_lo=wilson(p, len(a))[0], share_hi=wilson(p, len(a))[1])
        elif len(ok):
            r.update(p10=float(np.percentile(ok, 10)), median=float(np.median(ok)), mean=float(ok.mean()), p90=float(np.percentile(ok, 90)))
        if name not in SHARES:
            r['never_share'] = float(1 - len(ok) / len(a))             # for a non-time measure: the share of paths where it is not defined
        rows.append(r)
    return rows


def load(files):
    got = {}
    for f in files:
        z = np.load(f)
        for k in z.files:
            got.setdefault(tuple(k.split('|')), []).append(z[k])
    return {k: np.concatenate(v, axis=-1) for k, v in got.items()}


def write(name, rows):
    with open(f'{D}/{name}', 'w', newline='') as f:
        w = csv.DictWriter(f, FIELDS)
        w.writeheader()
        w.writerows([{k: (float(f'{v:.5g}') if isinstance(v, float) else v) for k, v in r.items()} for r in rows])


def welfare_module():
    argv, sys.argv = sys.argv, ['x']
    sp = importlib.util.spec_from_file_location('risk', 'results/271c-welfare-risk/risk.py')
    m = importlib.util.module_from_spec(sp)
    sys.modules['risk'] = m
    sp.loader.exec_module(m)
    sys.argv = argv
    return m


def welfare(R_, sit, rho):
    """271c's one-asset comparison at the revenue level `rho` (receipts as a share of wealth a year): certainty-equivalent wealth against no tax, basis points, at each price of risk."""
    wfr = R_.wfr
    ci = {'a': 1, 'b': 2}[sit]
    m = list(wfr.cases(rho).values())[ci]
    R = wfr.draw('ln', m, R_.SIGMA, 1500 if SMOKE else 20000, np.random.default_rng(100 + ci))
    cen = wfr.ce(wfr.simulate(R, 'none', 0.0)[0], 2.0)
    out = {}
    for th in R_.HEAD:
        o, _ = R_.one(R, m, rho, th)
        out[str(th)] = {s: (float(1e4 * (wfr.ce(v['W'], 2.0) / cen - 1.0)) if 'W' in v else None) for s, v in o.items()}
    return out


def f4(r, d=1):
    if r is None or r.get('mean') in (None, ''):
        return 'never'
    s = ' / '.join(f'{r[k]:.{d}f}' for k in ('p10', 'median', 'mean', 'p90'))
    return s + (f' (never {100 * r["never_share"]:.0f}%)' if r.get('never_share') else '')


def main():
    sits = [s for s in SIT if glob.glob(f'{D}/full_{s}_*.npz')]
    full, side, solves = [], [], {}
    for f in sorted(glob.glob(f'{D}/solve_*.json')):
        j = json.load(open(f))
        solves[f'{j["sit"]}_{j["seed"]}'] = j
    risk = welfare_module()
    wel, records = {}, {}
    for sit in sits:
        files = sorted(glob.glob(f'{D}/full_{sit}_*.npz'))
        metas = [json.load(open(f[:-4] + '.json')) for f in files]
        P = sum(m['paths'][1] - m['paths'][0] for m in metas)
        assert SMOKE or (P == 10_000 and [m['chunk'] for m in metas] == list(range(10))), f'situation {sit}: {P} paths in chunks {[m["chunk"] for m in metas]}'
        assert len({m['x'] for m in metas}) == 1
        data = load(files)
        rows = [r for (case, adv, name), v in data.items() for r in stats(sit, case, adv, name, v)]
        full += rows
        wel[sit] = {}
        for case in CASES:
            rho = float(np.median(data[case, 'none', 'revenue_pct_wealth'])) / 100.0
            wel[sit][case] = dict(revenue_share_of_wealth=rho, cew_bp=welfare(risk, sit, rho) if rho > 0 else None)
        records[sit] = dict(label=SIT[sit], paths=P, x=metas[0]['x'], x_parallel_for_P0par=metas[0]['x'] / 6, seed=metas[0]['seed'], commit=sorted({m['commit'] for m in metas}), solve=solves.get(f'{sit}_20261118'),
                            solve_second_seed=solves.get(f'{sit}_20261125'), welfare=wel[sit], stats=rows)
        if glob.glob(f'{D}/side_{sit}.npz'):
            side += [r for (case, adv, name), v in load([f'{D}/side_{sit}.npz']).items() for r in stats(sit, case, adv, name, v)]
    write('stats_full.csv', full)
    write('stats_side.csv', side)
    json.dump(wel, open(f'{D}/welfare.json', 'w'), indent=1)
    for sit, rec in records.items():
        json.dump(rec, open(f'{D}/council_{sit}.json', 'w'))
    tables(sits, full, side, solves, wel, records)


def tables(sits, full, side, solves, wel, records):
    key = lambda rows: {(r['sit'], r['case'], r['scenario'], r['measure'], r['decade_end_year']): r for r in rows}
    F, S = key(full), key(side)
    pct = lambda r: f'{100 * r["share"]:.1f}'
    L = ['# 268c tables (generated by merge.py; do not edit)', '', 'Distributions are p10 / median / mean / p90 over paths. Success and failure are shares of paths (a yes or no per path has no distribution).', '', '## 1. The pace', '',
         '| situation | seed | status | x* | x used | 95% interval | resamples above grid |', '|---|--:|---|--:|--:|---|--:|']
    for k, j in solves.items():
        L.append(f'| {j["sit"]} | {j["seed"]} | {j["status"]} | {j["x_star"] if j["x_star"] is None else round(j["x_star"], 2)} | {j["x_used"]} | {j["interval95"]} | {j["share_of_resamples_above_grid"]:.3f} |')
    for k, j in solves.items():
        L.append(f'- curve {k}: ' + ', '.join(f'x {c["x"]:g}: {100 * c["success"]:.1f}%' for c in j['curve']))
    for sit in sits:
        rec = records[sit]
        L += ['', f'## 2{sit}. Situation {sit}: {SIT[sit]} ({rec["paths"]} paths, x {rec["x"]:g}, commit {rec["commit"]})', '', '### Success and failure, %, with 95% interval', '', '| case | scenario | political success | fund failure |', '|---|---|---|---|']
        for case in CASES:
            for adv in ADVS:
                a, b = F[sit, case, adv, 'political_failure', None], F[sit, case, adv, 'fund_failure', None]
                L.append(f'| {case} | {adv} | {100 * (1 - a["share"]):.1f} ({100 * (1 - a["share_hi"]):.1f} to {100 * (1 - a["share_lo"]):.1f}) | {pct(b)} ({100 * b["share_lo"]:.1f} to {100 * b["share_hi"]:.1f}) |')
        L += ['', '### One-number-per-path measures, base scenario', '', '| measure | ' + ' | '.join(CASES) + ' |', '|---|' + '---|' * len(CASES)]
        names = [r['measure'] for r in full if (r['sit'], r['case'], r['scenario']) == (sit, 'council', 'none') and r['decade_end_year'] is None and r['measure'] not in SHARES and not r['measure'].startswith('M4')]
        for n in names:
            L.append(f'| {n} | ' + ' | '.join(f4(F.get((sit, c, 'none', n, None)), 3 if 'share' in n else 2) for c in CASES) + ' |')
        L += ['', '### Council by scenario', '', '| measure | ' + ' | '.join(ADVS) + ' |', '|---|' + '---|' * len(ADVS)]
        for n, dec in (('years_six', None), ('years_nine', None), ('P14_unmet_years', None), ('P14_unmet_share', None), ('replaced_six', 30), ('replaced_six', 100), ('L_pct_gdp', 100), ('median_payer_short', None)):
            L.append(f'| {n}{"" if dec is None else f" year {dec}"} | ' + ' | '.join(f4(F.get((sit, 'council', a, n, dec)), 3 if 'replaced' in n or 'share' in n else 2) for a in ADVS) + ' |')
        by_dec = list(dict.fromkeys(r['measure'] for r in full if r['sit'] == sit and r['decade_end_year'] is not None))
        for n in by_dec:
            L += ['', f'### {n} by decade, base scenario', '', '| year | ' + ' | '.join(CASES) + ' |', '|--:|' + '---|' * len(CASES)]
            for dec in range(10, 101, 10):
                L.append(f'| {dec} | ' + ' | '.join(f4(F.get((sit, c, 'none', n, dec)), 3 if n.startswith(('replaced', 'median_payer', 'M2', 'hold')) else 2) for c in CASES) + ' |')
        L += ['', "### Non-payers' saving from retired taxes (273c), council, base scenario: M4b % of income (D1 to D7), M4c pounds a month (percentiles)", '', '| measure | p10 / median / mean / p90 |', '|---|---|']
        L += [f'| {r["measure"]} | {f4(r, 2)} |' for r in full if (r['sit'], r['case'], r['scenario']) == (sit, 'council', 'none') and r['measure'].startswith('M4')]
        L += ['', '### Taxpayer welfare at priced risk (271c): certainty-equivalent wealth against no tax, basis points, at price of risk 0 / 0.2 / 0.5 / 1. One-asset model at the case\'s median revenue level, not a path distribution', '', '| case | revenue % of wealth a year | system | 0 | 0.2 | 0.5 | 1 |', '|---|--:|---|--:|--:|--:|--:|']
        for c in CASES:
            w = wel[sit][c]
            if w['cew_bp']:
                for s in w['cew_bp']['0.0']:
                    L.append(f'| {c} | {100 * w["revenue_share_of_wealth"]:.3f} | {s} | ' + ' | '.join('none' if w['cew_bp'][t][s] is None else f'{w["cew_bp"][t][s]:.0f}' for t in w['cew_bp']) + ' |')
        if (sit, 'council', 'none', 'political_failure', None) in S:
            L += ['', '### One lever removed at a time, and the levy (first 1,000 paths, same x; parallel_order runs at x / 6)', '', '| case | scenario | success % | fund failure % | years six, median | years nine, never % | replaced six, year 30, mean | D % GDP year 100, median | median payer % of wealth, mean |', '|---|---|--:|--:|--:|--:|--:|--:|--:|']
            for c in SIDE:
                for a in ('none', 'A3'):
                    g = lambda n, d=None: S[sit, c, a, n, d]
                    num = lambda r, k, d=2: 'never' if r.get(k) is None else f'{r[k]:.{d}f}'
                    L.append(f'| {c} | {a} | {100 * (1 - g("political_failure")["share"]):.1f} | {pct(g("fund_failure"))} | {num(g("years_six"), "median", 0)} | {100 * g("years_nine")["never_share"]:.0f} | {num(g("replaced_six", 30), "mean", 3)} | {num(g("D_pct_gdp", 100), "median")} | {num(g("median_payer_short"), "mean", 3)} |')
    open(f'{D}/tables.md', 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[:20]))


main()

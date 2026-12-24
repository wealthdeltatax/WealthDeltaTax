"""336c S2: the fund cap (levers `fund_cap`, `cap_release`; model-specs/fund-cap.md). c in {off, 2, 3, 5, 10} x L*, both uses, situations a and b, 200 paths x seeds 20261118, 20261125, 20261201, 300 years.
Base cell: 299c's (the 268c council, scenario none, tranche levy at net 1% of GDP, fixed threshold GBP 150,000, x solved, cost rule own, no opening reserve, promise floor off). `off` is the neutral cell, run once per (sit, seed).
Per run: when the cap first binds, years to replace the six and the nine, gross and net WDT (net = M1a less the rebate) by window, unpaid refunds with 310c's severity, political failures, the fund as % of GDP at years 50, 100, 150, 300
and the median yearly series (for the chart). Writes runs.jsonl and meta.json. Run (Actions only):
NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/207c-fund-cap/run.py --workers N --out DIR   (--smoke: 20 paths, 120 years, one seed)."""
import sys, os, json, time, argparse, importlib.util, multiprocessing as mp, subprocess
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()
_argv = sys.argv
sys.argv = ['x', '--workers', '1', '--stage', 'smoke']        # 299c's driver parses its own arguments at import; its stages sit under __main__ and do not run
_s = importlib.util.spec_from_file_location('pd299', 'results/299c-phased-design/run.py')
PD = importlib.util.module_from_spec(_s)
sys.modules['pd299'] = PD
_s.loader.exec_module(PD)
sys.argv = _argv
import numpy as np
from model_v3.runner import out_revenue as ov

lt, cs = PD.lt, PD.cs
SM = ARGS.smoke
SEEDS = (20261118,) if SM else (20261118, 20261125, 20261201)
N_PATHS, H = (20, 120) if SM else (200, 300)
CONFIGS = [('off', None)] + [(u, c) for u in ('replace', 'rebate') for c in (2, 3, 5, 10)]
YEARS = (50, 100, 150, 300)


def commit():
    try:
        return subprocess.check_output(['git', 'rev-parse', '--short=8', 'HEAD'], text=True).strip()
    except Exception:
        return 'unknown'


def run_one(sit, seed, use, c):
    ctx, th, gr, gd = cs.context(seed, cs.N_ALL)
    cs.sw.SEED = seed
    cs.set_sit(sit, ctx)
    spec = dict(levy='tranche', K=PD.NET_BASE / PD.NET_PER_K)
    x = PD.x_solved(sit, spec['K'])
    ctx = replace(ctx, levy=lt.levy_cfg(spec), fcap=None if c is None else dict(multiple=float(c), use=use))
    raw = cs.ct.core(ctx, lt.theta_for(spec, th), gr[:H, :N_PATHS], gd[:H, :N_PATHS], x, rows=H, council=dict(cs.COUNCIL), spec=dict(cs.sw.SPEC, ratio=PD.RATIO(PD.END_GBP)))
    return raw, cs.ct.HOOK[0], x


def med(v):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return float(np.median(v)) if v.size else None


def years(phi, start):
    full = phi >= 1.0 - 1e-9
    has = full.any(axis=0) & (start > 0)
    return np.where(has, full.argmax(axis=0) + 1 - start + 1, np.nan)


def one(job):
    sit, seed, use, c = job
    t0 = time.time()
    raw, hk, x = run_one(sit, seed, use, c)
    r, f = raw.r, raw.r['fund']
    gdp = np.asarray(r['gdp'], float)
    zero = np.zeros_like(gdp)
    back, cut = 100 * np.asarray(f.get('rebate', zero)) / gdp, 100 * np.asarray(f.get('cap_cut', zero)) / gdp
    gross = 100.0 * (np.asarray(r['wdt_bn']) - np.asarray(raw.run['refund'])) / gdp
    wdt = np.asarray(r['M1a'])
    stock = np.asarray(r['S_gdp'])
    bound = np.asarray(f.get('cap_bound_year', np.zeros(gdp.shape[1], int)))
    ry = np.asarray(f['refund_unpaid_year'])
    close = np.vstack([np.zeros((1, gdp.shape[1])), (f['unpaid'] - f['carried_paid'])[:-1]])
    cprev = np.vstack([np.zeros((1, gdp.shape[1])), f['cost_unpaid'][:-1]])
    new = np.maximum(f['unpaid'] - close, 0.0) + np.maximum(f['cost_unpaid'] - cprev, 0.0)
    sev = ov._severity(f, gdp, new)
    bad = ry > 0
    start = np.asarray(hk.start_year)
    y6, y9 = years(hk.phi_group(hk.names[:6]), start), years(hk.phi_group(None), start)
    window = {str(y): {k: med(v[y - 10:y].mean(axis=0)) for k, v in (('gross', gross), ('wdt', wdt), ('net', wdt - back), ('rebate', back), ('cap_cut', cut))} for y in YEARS if y <= H}
    fund = {str(y): [float(v) for v in np.percentile(stock[y - 1], (10, 50, 90))] for y in YEARS if y <= H}
    L, Lt = np.asarray(f['L'], float), np.asarray(f['L_target'], float)
    row = dict(brief='336c', commit=commit(), sit=sit, seed=seed, use=use, c=c, x=x, n=int(ry.size), bound_share=float((bound > 0).mean()), bound_year_median=med(np.where(bound > 0, bound, np.nan)),
               y6_median=med(y6), y9_median=med(y9), never6=float(np.isnan(y6).mean()), never9=float(np.isnan(y9).mean()), window=window, fund=fund,
               net_mean=med((wdt - back).mean(axis=0)), rebate_mean=med(back.mean(axis=0)), L_over_target_end=med(L[-1] / np.where(Lt[-1] > 0, Lt[-1], np.nan)),
               refund_fail=int(bad.sum()), severity={k: ({'median': float(np.median(v[bad])), 'max': float(v[bad].max())} if bad.any() else None) for k, v in sev.items() if k.startswith('refund')},
               political=int((np.asarray(f['political_n']) > 0).sum()), series=dict(fund=[float(f'{v:.4g}') for v in np.median(stock, axis=1)], net=[float(f'{v:.4g}') for v in np.median(wdt - back, axis=1)]),
               seconds=round(time.time() - t0, 1))
    print('done', sit, seed, use, c, f"{row['seconds']} s", flush=True)
    return row


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    cs.ARGS.horizon = H
    cs.CTX.clear()
    for s in SEEDS:
        cs.context(s, cs.N_ALL)                                       # drawn before the fork: each worker inherits it
    jobs = [(sit, s, u, c) for s in SEEDS for sit in ('a', 'b') for u, c in CONFIGS]
    t0 = time.time()
    with mp.get_context('fork').Pool(max(1, min(ARGS.workers, len(jobs))), maxtasksperchild=3) as p:
        rows = p.map(one, jobs, chunksize=1)
    with open(f'{ARGS.out}/runs.jsonl', 'w') as fh:
        for r in rows:
            fh.write(json.dumps(r) + '\n')
    json.dump(dict(brief='336c', commit=commit(), paths=N_PATHS, horizon=H, seeds=SEEDS, configs=CONFIGS, jobs=len(jobs), wall_s=round(time.time() - t0)), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

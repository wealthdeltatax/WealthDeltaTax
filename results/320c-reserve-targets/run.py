"""320c S1: the reserve targets as the council's pace lever (model-specs/reserve-targets.md). n in {0.5, 1, 2, 3, 5} (L* = max(3 A, n (D + Delta)), row I-D8l), p in {0.5, 0.75, 0.9, 1} (the pause at p L*, I-D8q), s in {1, 3, 6} (S* = s A, I-D8f),
A from the receipts (A2, the register's central) or tied to GDP (lever `reserve_unit_gdp`), both situations, the 268c council, 200 paths x seeds 20261118, 20261125, 20261201, 300 years.
Base cell: 299c's with the tranche levy at N 3 (net 3% of GDP), the corporate levy constant (default), fixed threshold, x solved for it, cost rule government (the lever file's defaults: share 1, 10 years, floor 0, cooperates), the 313c promise floor on at c = 2
(313c found no c that holds where c = 0 fails; 2 is its grid top, the one that costs the pace least), no opening reserve. The GDP-tied A is g percent of GDP with g calibrated per (situation, seed) on the base cell: the median over paths of the mean over years 1 to 50 of A2 / GDP.
Per run: years to replace the six and the nine from the start year (median over finished paths, share never finished), political failures, paths with an unpaid refund and with an unpaid cost, the reserve S + L as % of GDP (median over paths of the mean over years), L* as % of GDP,
the share of started years paused. Writes runs.jsonl and meta.json. Run (Actions only):
NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/320c-reserve-targets/run.py --workers N --out DIR   (--smoke: 20 paths, 120 years, one seed, three cells)."""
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
NET = 3.0
COVER, FALL = 2.0, 0.3
GOV = dict(share=1.0, years=10, floor=0.0, cooperates=True)                  # levers.json: gov_cost_*
BASE = dict(n=3.0, p=0.75, s=3.0, a='receipts')
NS, PS, SS, AS = (0.5, 1.0, 2.0, 3.0, 5.0), (0.5, 0.75, 0.9, 1.0), (1.0, 3.0, 6.0), ('receipts', 'gdp')
CELLS = [dict(n=n, p=p, s=s, a=a) for n in NS for p in PS for s in SS for a in AS]
if SM:
    CELLS = [BASE, dict(BASE, n=1.0), dict(BASE, a='gdp')]
GUARD_S = 330 * 60                                                           # no job starts after 330 minutes (recorded as skipped)
T0 = time.time()


class _Rows:
    """Stands in for `fund_switches` inside council_two.core only: adds EXTRA to the fund rows (I-D8f, the short reserve multiple s). Every other attribute is the module's."""
    EXTRA = {}

    def __init__(self, mod):
        self._m = mod

    def __getattr__(self, k):
        return getattr(self._m, k)

    def setting(self, mode='off', replacement=(), rows=None):
        return self._m.setting(mode, replacement, {**(rows or {}), **self.EXTRA})


cs.ct.fs = _Rows(cs.ct.fs)


def commit():
    try:
        return subprocess.check_output(['git', 'rev-parse', '--short=8', 'HEAD'], text=True).strip()
    except Exception:
        return 'unknown'


def run_one(sit, seed, cell, g):
    ctx, th, gr, gd = cs.context(seed, cs.N_ALL)
    cs.sw.SEED = seed
    cs.set_sit(sit, ctx)
    spec = dict(levy='tranche', K=NET / PD.NET_PER_K)
    x = PD.x_solved(sit, spec['K'])
    ctx = replace(ctx, levy=lt.levy_cfg(spec), gov=GOV, promise=dict(cover=COVER, fall=FALL), runit=g if cell['a'] == 'gdp' else None)
    _Rows.EXTRA = {'I-D8f': cell['s']}
    try:
        raw = cs.ct.core(ctx, lt.theta_for(spec, th), gr[:H, :N_PATHS], gd[:H, :N_PATHS], x, rows=H, council=dict(cs.COUNCIL), n=cell['n'], p=cell['p'], spec=dict(cs.sw.SPEC, ratio=PD.RATIO(PD.END_GBP)))
    finally:
        _Rows.EXTRA = {}
    return raw, cs.ct.HOOK[0], x


def med(v):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return float(np.median(v)) if v.size else None


def years(phi, start):
    full = phi >= 1.0 - 1e-9
    has = full.any(axis=0) & (start > 0)
    return np.where(has, full.argmax(axis=0) + 1 - start + 1, np.nan)


def calibrate(sit, seed):
    """g: the percent of GDP the receipts' A averages over years 1 to 50 (median over paths) on the base cell."""
    raw, hk, x = run_one(sit, seed, BASE, None)
    A, gdp = np.asarray(raw.r['fund']['A'], float), np.asarray(raw.r['gdp'], float)
    return float(np.median((100.0 * A / gdp)[:50].mean(axis=0)))


def one(job):
    sit, seed, cell, g = job
    if time.time() - T0 > GUARD_S:
        return dict(sit=sit, seed=seed, **cell, skipped=True)
    t0 = time.time()
    raw, hk, x = run_one(sit, seed, cell, g)
    f, gdp = raw.r['fund'], np.asarray(raw.r['gdp'], float)
    ry, cy, pn = np.asarray(f['refund_unpaid_year']), np.asarray(f['cost_unpaid_year']), np.asarray(f['political_n'])
    close = np.vstack([np.zeros((1, gdp.shape[1])), (f['unpaid'] - f['carried_paid'])[:-1]])
    cprev = np.vstack([np.zeros((1, gdp.shape[1])), f['cost_unpaid'][:-1]])
    new = np.maximum(f['unpaid'] - close, 0.0) + np.maximum(f['cost_unpaid'] - cprev, 0.0)
    sev = ov._severity(f, gdp, new)
    bad = ry > 0
    start = np.asarray(hk.start_year)
    y6, y9 = years(hk.phi_group(hk.names[:6]), start), years(hk.phi_group(None), start)
    res, lt_ = 100 * np.asarray(f['S'], float) / gdp, 100 * np.asarray(f['L_target'], float) / gdp
    run_y = np.asarray(hk.STARTED).sum(axis=0)
    paused = (np.asarray(hk.PAUSED) & np.asarray(hk.STARTED)).sum(axis=0)
    return dict(sit=sit, seed=seed, **cell, g=g, x=x, n_paths=int(ry.size), y6_median=med(y6), y9_median=med(y9), never6=float(np.isnan(y6).mean()), never9=float(np.isnan(y9).mean()),
                political=int((pn > 0).sum()), refund_fail=int(bad.sum()), cost_fail=int((cy > 0).sum()),
                severity={k: ({'median': float(np.median(v[bad])), 'max': float(v[bad].max())} if bad.any() else None) for k, v in sev.items() if k.startswith('refund')},
                reserve_mean_pct_gdp=med(res.mean(axis=0)), reserve_max_pct_gdp=med(res.max(axis=0)), Lstar_mean_pct_gdp=med(lt_.mean(axis=0)), started=float((start > 0).mean()),
                paused_share=med(np.where(run_y > 0, paused / np.maximum(run_y, 1), np.nan)), seconds=round(time.time() - t0, 1), brief='320c', commit=commit())


if __name__ == '__main__':
    os.makedirs(ARGS.out, exist_ok=True)
    G = {(sit, seed): calibrate(sit, seed) for seed in SEEDS for sit in 'ab'}
    print('g (percent of GDP):', G, flush=True)
    jobs = [(sit, seed, cell, G[sit, seed]) for seed in SEEDS for sit in 'ab' for cell in CELLS]
    with mp.Pool(ARGS.workers) as pool, open(f'{ARGS.out}/runs.jsonl', 'w') as fh:
        for r in pool.imap(one, jobs):
            fh.write(json.dumps(r) + '\n')
            fh.flush()
    json.dump(dict(brief='320c', commit=commit(), paths=N_PATHS, horizon=H, seeds=SEEDS, base=BASE, grid=dict(n=NS, p=PS, s=SS, a=AS), cover=COVER, gov=GOV, net=NET, g={f'{k[0]}_{k[1]}': v for k, v in G.items()}, jobs=len(jobs),
                   wall_s=round(time.time() - T0)), open(f'{ARGS.out}/meta.json', 'w'), indent=1)

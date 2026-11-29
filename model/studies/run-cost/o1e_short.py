#!/usr/bin/env python3
"""o1e_short.py -- brief 195c: an O1e evaluation needs the short window of M1 only. Does a walk truncated to the years that window uses give the same bytes, and how much faster is it?

    python -I model/studies/run-cost/o1e_short.py --paths 250 --out results/195c-evidence/identity-250.json

The short window of a path is the years fill + 1 .. fill + h (the reserve fills in year `fill`; h = I-D14e), 17 to 21 of the 100 years at the final-size inputs. The household walk runs forward and
nothing after the window feeds back into M1, so `core_run` on the first Y rows of the paths gives the same M1 in those years. Y is a guess (30, then 60, then all 100): the guess stands only if every
path has filled and its window ends by Y; otherwise the next Y. Compared with the full evaluation (`R.make_ev(heads=True)`) bit for bit over the schedules, the real 200 draws and the mean return."""
from __future__ import annotations
import os
os.environ.setdefault('NPY_DISABLE_CPU_FEATURES', 'X86_V4')
import argparse, json, sys, time, types
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'model'))
import numpy as np
from model_v3 import run
from model_v3.core import returns as rt, revenue as rv
from model_v3.runner import runner as R

STEPS = (30, 60)


def short_m1(ctx, theta, spec, g, gdp_g, tally=None):
    """The per-path short-window M1 of `R.evaluate(..., heads=True)`, from a walk of Y years, Y the first of STEPS (then T) that holds every path's window."""
    env = R.env_of(ctx, theta)
    gdp_g = R.fsw.gdp(ctx.arm, theta, g, gdp_g, env.rng)
    for Y in (*STEPS, R.T):
        raw = R.core_run(ctx, theta, spec, g[:Y], gdp_g[:Y])
        if Y == R.T or (raw.ok.all() and (raw.hi['short'] <= Y).all()): break
    if tally is not None: tally.append(Y)
    return np.where(raw.ok, rv.window_mean(raw.r['M1'], raw.r['gdp'], raw.lo['short'], raw.hi['short']), np.nan)


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--paths', type=int, default=250); p.add_argument('--draws', default='0,25,50,75,100,125,150,175'); p.add_argument('--means', default='0,2.5,5,7.5,11,13.3,15')
    p.add_argument('--specs', default='S_low,S_central,S_high'); p.add_argument('--out', required=True); a = p.parse_args()
    ns = types.SimpleNamespace(size='final', arm='household', point=None, paths=None, o1e_draws=None, seed=run.SEED)
    g = run.setup(ns); ctx = run.arm_ctx(g, g.pts[0], market=True)
    SPECS = dict(S_low=dict(tau_0=0.04, tau_m=0.5, k_ln=0.5, ratio=1.0), S_central=dict(tau_0=0.04, tau_m=0.7, k_ln=1.0, ratio=1.0), S_high=dict(tau_0=0.04, tau_m=0.9, k_ln=2.0, ratio=0.25),
                 weak=dict(tau_0=0.01, tau_m=0.05, k_ln=0.5, ratio=1.0), none=dict(tau_0=0.001, tau_m=0.002, k_ln=0.5, ratio=1.0))   # weak, none: a reserve that fills late or never, to exercise the larger Y
    draws = R.draw_theta(rt.streams(ns.seed)['level2_draws'], ctx, ctx.tier1, g.n2)
    eps = rt.streams(ns.seed)['tornado_crn'].standard_normal((R.T, g.n2p))[:, :a.paths]
    ev = R.make_ev(ctx, eps, heads=True); rows, tally = [], []
    for s in a.specs.split(','):
        for j in map(int, a.draws.split(',')):
            over = {i: float(v[j]) for i, v in draws.items() if i != R.RET['mean']}
            for m in map(float, a.means.split(',')):
                th = {**ctx.centre, **over, R.RET['mean']: m}; gg = R.paths(eps, th[R.RET['mean']], th[R.RET['sd']], th[R.RET['phi']])
                t0 = time.perf_counter(); full = ev(SPECS[s], {**over, R.RET['mean']: m})['M1']['short']; tf = time.perf_counter() - t0
                tally.clear(); t0 = time.perf_counter(); sh = short_m1(ctx, th, SPECS[s], gg, np.full(gg.shape, ctx.gdp_g), tally); ts = time.perf_counter() - t0
                rows.append(dict(spec=s, draw=j, mean=m, identical=bool(np.array_equal(full, sh, equal_nan=True)), Y=tally[-1], full_s=round(tf, 3), short_s=round(ts, 3), h=int(th['I-D14e']), unfilled=int(np.isnan(full).sum())))
                print(rows[-1], flush=True)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True); Path(a.out).write_text(json.dumps(dict(paths=a.paths, rows=rows), indent=1))
    r = rows; print('identical', sum(x['identical'] for x in r), 'of', len(r), '; Y used', {y: sum(x['Y'] == y for x in r) for y in sorted({x['Y'] for x in r})}, '; time full', round(sum(x['full_s'] for x in r), 1), 'short', round(sum(x['short_s'] for x in r), 1))

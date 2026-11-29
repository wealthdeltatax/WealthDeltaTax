"""195c (a): the sampling noise of an O1e root against the paths per draw. S_low, a few draws, independent innovation blocks (fresh seeds, not the run's), roots at tol 1e-2 by the truncated evaluator (byte-identical to the full one)."""
import argparse, json, time, types
import numpy as np
from model_v3 import run
from model_v3.core import returns as rt
from model_v3.runner import runner as R, sweeps as S

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--paths', default='100,250,500,1000'); p.add_argument('--draws', default='0,60,120'); p.add_argument('--reps', type=int, default=6); p.add_argument('--out', required=True); a = p.parse_args()
    ns = types.SimpleNamespace(size='final', arm='household', point=None, paths=None, o1e_draws=None, seed=run.SEED)
    g = run.setup(ns); ctx = run.arm_ctx(g, g.pts[0], market=True)
    spec = dict(tau_0=0.04, tau_m=0.5, k_ln=0.5, ratio=1.0)
    draws = R.draw_theta(rt.streams(ns.seed)['level2_draws'], ctx, ctx.tier1, g.n2); rows = []
    for j in map(int, a.draws.split(',')):
        over = {i: float(v[j]) for i, v in draws.items() if i != R.RET['mean']}
        for P in map(int, a.paths.split(',')):
            for r in range(a.reps):
                eps = np.random.default_rng([195, j, P, r]).standard_normal((R.T, P)); ev = R.make_ev(ctx, eps, m1=True)
                t0 = time.perf_counter(); root = S.breakeven(lambda m: S._mean(ev(spec, {**over, R.RET['mean']: m})['M1']['short']), 0.0, 15.0, g.tol); rows.append(dict(draw=j, paths=P, rep=r, root=root, s=round(time.perf_counter() - t0, 2)))
                print(rows[-1], flush=True)
    json.dump(rows, open(a.out, 'w'), indent=1)

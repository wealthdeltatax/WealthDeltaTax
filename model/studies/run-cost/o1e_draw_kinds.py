#!/usr/bin/env python3
"""o1e_draw_kinds.py -- brief 201c: which O1e draws of the final run bracket a root? For each schedule and draw the short-window M1 at the two ends of the bisection (mean 0 and 15, as `breakeven` evaluates them first), at final-size settings (1,000 paths per draw, 200 draws, seed 20261118, the median_mid point under the market fund). A draw whose ends have opposite signs costs 13 evaluations in the run; one that does not costs 2.
    python -I model/studies/run-cost/o1e_draw_kinds.py --named results/194c-evidence/named-final.json --out FILE.jsonl --schedule S_low [--a 0 --b 200]   (resumable)"""
import argparse, json, sys, time, types
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'model'))
from model_v3 import numerics  # noqa: F401,E402
import numpy as np  # noqa: E402
from model_v3 import run  # noqa: E402
from model_v3.core import returns as rt  # noqa: E402
from model_v3.runner import runner as R, sweeps as S  # noqa: E402

p = argparse.ArgumentParser(); p.add_argument('--named', required=True); p.add_argument('--out', required=True); p.add_argument('--schedule', required=True)
p.add_argument('--a', type=int, default=0); p.add_argument('--b', type=int, default=200); p.add_argument('--seed', type=int, default=20261118); a = p.parse_args()
spec = json.loads(Path(a.named).read_text())['named'][a.schedule]
g = run.setup(types.SimpleNamespace(size='final', paths=None, o1e_draws=200, arm='household', point=['median_mid']))
draws = R.draw_theta(rt.streams(a.seed)['level2_draws'], g.ctx, g.ctx.tier1, g.n2)
eps = rt.streams(a.seed)['tornado_crn'].standard_normal((R.T, g.n2p))
evm = R.make_ev(run.arm_ctx(g, g.pts[0], market=True), eps, m1=True)
out = Path(a.out); done = {json.loads(l)['j'] for l in out.read_text().splitlines()} if out.exists() else set()
for j in range(a.a, a.b):
    if j in done: continue
    t = time.perf_counter(); over = {i: float(v[j]) for i, v in draws.items() if i != R.RET['mean']}
    f = [float(S._mean(evm(spec, {**over, R.RET['mean']: m})['M1']['short'])) for m in (0.0, 15.0)]
    with out.open('a') as h: h.write(json.dumps(dict(schedule=a.schedule, j=j, f0=f[0], f15=f[1], root=bool(np.isfinite(f).all() and f[0] * f[1] <= 0), sec=round(time.perf_counter() - t, 2))) + '\n')

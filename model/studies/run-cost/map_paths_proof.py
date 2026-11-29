#!/usr/bin/env python3
"""map_paths_proof.py -- brief 197c: the feasibility map on 2 paths, repeated, against the map on all n2p paths.

    python -I model/studies/run-cost/map_paths_proof.py --size smoke|quick|final [--workers 1] --out FILE

For the size's n2p and its 27 grid points: the map with `S.feasibility(make_ev(eps))` (every path evaluated) and with `S.map_ev(make_ev(eps[:, :2]), make_ev(eps), n2p)` (2 paths, repeated), the points compared leaf by leaf
(dtype, shape, bytes) and the named schedules compared, wall seconds of each. Numerics X86_V4 as the run sets it."""
from __future__ import annotations
import os
os.environ.setdefault('NPY_DISABLE_CPU_FEATURES', 'X86_V4')
import argparse, json, sys, time, types
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'model'))
from model_v3 import run
from model_v3.core import returns as rt
from model_v3.runner import runner as R, sweeps as S


def leaves(x, path=()):
    if isinstance(x, dict):
        for k in x: yield from leaves(x[k], path + (repr(k),))
    elif isinstance(x, (list, tuple)):
        for i, v in enumerate(x): yield from leaves(v, path + (str(i),))
    else: yield path, x


def same(a, b):
    la, lb = list(leaves(a)), list(leaves(b))
    bad = [p for (p, x), (q, y) in zip(la, lb) if p != q or (np.asarray(x).dtype != np.asarray(y).dtype or np.asarray(x).shape != np.asarray(y).shape or np.asarray(x).tobytes() != np.asarray(y).tobytes())]
    return len(la) == len(lb), len(la), bad[:5]


p = argparse.ArgumentParser(); p.add_argument('--size', default='quick'); p.add_argument('--out', required=True); p.add_argument('--workers', type=int, default=1); a = p.parse_args()
ns = types.SimpleNamespace(size=a.size, arm='household', point=None, paths=None, o1e_draws=None, seed=run.SEED)
g = run.setup(ns); st = rt.streams(ns.seed); c0 = run.arm_ctx(g, g.pts[0]); grid = S.grid(g.lv)
eps = st['tornado_crn'].standard_normal((R.T, g.n2p))
t = time.time(); full, _ = S.feasibility(R.make_ev(c0, eps, only=('sweeps',)), grid, workers=a.workers); t_full = time.time() - t
t = time.time(); fast, _ = S.feasibility(S.map_ev(R.make_ev(c0, eps[:, :2], only=('sweeps',)), R.make_ev(c0, eps, only=('sweeps',)), g.n2p), grid, workers=a.workers); t_fast = time.time() - t
ok, n, bad = same(full, fast); rule = g.man['feasibility']
nf, nq = S.choose(full, rule), S.choose(fast, rule)
res = dict(size=a.size, n2p=g.n2p, grid_points=len(grid), workers=a.workers, cpu_count=os.cpu_count(), numerics=os.environ['NPY_DISABLE_CPU_FEATURES'], seconds_full=round(t_full, 1), seconds_two_paths=round(t_fast, 1),
           ratio=round(t_full / t_fast, 2), points_identical=ok, leaves=n, differing=bad, named_identical=nf == nq, named=nq)
Path(a.out).write_text(json.dumps(res, indent=1, default=float)); print(json.dumps({k: v for k, v in res.items() if k != 'named'}))

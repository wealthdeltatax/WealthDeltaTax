#!/usr/bin/env python3
"""named_specs.py -- brief 191c: which named schedules are the same spec? Runs the plan's feasibility map as run.py does and prints the feasible points and the named specs.

    python -I model/studies/run-cost/named_specs.py --size smoke|quick|final --out FILE"""
from __future__ import annotations
import os
os.environ.setdefault('NPY_DISABLE_CPU_FEATURES', 'X86_V4')
import argparse, json, sys, types
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'model'))
from model_v3 import run
from model_v3.core import returns as rt
from model_v3.runner import runner as R, sweeps as S

p = argparse.ArgumentParser(); p.add_argument('--size', default='quick'); p.add_argument('--out', required=True); p.add_argument('--workers', type=int, default=1); a = p.parse_args()
ns = types.SimpleNamespace(size=a.size, arm='household', point=None, paths=None, o1e_draws=None, seed=run.SEED)
g = run.setup(ns); st = rt.streams(ns.seed); c0 = run.arm_ctx(g, g.pts[0])
eps = st['tornado_crn'].standard_normal((R.T, g.n2p))
fmap, _ = S.feasibility(S.map_ev(R.make_ev(c0, eps[:, :2], only=('sweeps',)), R.make_ev(c0, eps, only=('sweeps',)), g.n2p), S.grid(g.lv), workers=a.workers)   # as run.py's plan (197c)
rule = g.man['feasibility']; named = S.choose(fmap, rule)
ok = [pt for pt in fmap if pt['F1']['short'] >= rule['closure_share_pct'] and pt['M2']['short'] <= rule['m2_cap_pct_per_year'] and pt['M4a']['short'] >= rule['m4a_floor_pct']]
row = lambda pt: dict(spec=pt['spec'], F1=pt['F1']['short'], M2=pt['M2']['short'], M4a=pt['M4a']['short'])
out = dict(size=a.size, n2p=g.n2p, grid_points=len(fmap), feasible=[row(pt) for pt in ok], named=named, rule=rule,
           same={f'{x}=={y}': named[x] == named[y] for x, y in (('S_low', 'S_central'), ('S_central', 'S_high'), ('S_low', 'S_high'))} if named else None)
Path(a.out).write_text(json.dumps(out, indent=1, default=float)); print(json.dumps(dict(size=a.size, grid=len(fmap), feasible=len(ok), named=named, same=out['same']), default=float))

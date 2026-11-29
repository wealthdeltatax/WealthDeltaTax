#!/usr/bin/env python3
"""support_noise.py -- brief 196c: how do the support group's outputs (O7, OD1, OW2) change with the path count of a chunk, across seeds? Measurement only; no model change.

    python -I model/studies/run-cost/support_noise.py run --plan PLAN.json --out DIR [--points median_mid,max_mid] [--schedules S_central] [--seeds 5] [--counts 50,100,200,500,1000]   (resumable: DIR/records-<points>.jsonl)
    python -I model/studies/run-cost/support_noise.py analyse --out DIR

`run`: for each grid point, schedule and seed (the C1 seeds 20261118...), draw 1,000 AR return paths as level 1 does (`rt.streams(seed)['level1_paths']`), then run the support group alone (`evaluate(only=('support',))`, as 193c's level 1 does) on the first k paths for each count k, and record every leaf
of O7, OD1 and OW2 (`out_support.cells`). O7 and OW2 are one value per chunk and OD1 a mean and P10/P90 over the chunk's paths, so a count k is a chunk of k paths; the paths are independent, so the first k are a k-path run. `analyse`: per leaf the standard deviation across seeds at each count and its ratio to the sd at 1,000
(Monte Carlo law: sqrt(1000/k)), the share of the k-path results within the C1 limit rule q x sd(1000) of the 1,000-path mean (q = 4.613, the 99th percentile of the range of 5 draws), and the worst leaf."""
import argparse, json, sys, time, types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'model'))
from model_v3 import numerics  # noqa: F401,E402  (before any numpy import)
import numpy as np  # noqa: E402
from model_v3 import run  # noqa: E402
from model_v3.core import returns as rt  # noqa: E402
from model_v3.out import split as sp  # noqa: E402
from model_v3.runner import runner as R  # noqa: E402

SEEDS, COUNTS, Q, IDS = (20261118, 20261119, 20261120, 20261121, 20261122, 20261123, 20261124, 20261125, 20261126, 20261127), (50, 100, 200, 500, 1000), 4.6126, ('O7', 'OD1', 'OW2')
SUPPORT = next(m for m in R.GROUPS if m.NAME == 'support')


def leaves(e):
    c = SUPPORT.cells(e)
    return {f'{o}|{k[1]}|{k[2]}|{i}': float(x) for o in IDS for k, v in c[o].items() for i, x in enumerate(np.asarray(v, float).ravel()[:3] if o != 'OW2' else [np.nanmean(v)])}   # OW2's cell is one value per chunk repeated over the chunk's paths (`one` in out_support): its mean


def go(a):
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    named = run.named_of(sp.loads(Path(a.plan).read_bytes()))
    g = run.setup(types.SimpleNamespace(size='quick', paths=None, o1e_draws=None, arm='household', point=None))
    f = out / f"records-{a.points.replace(',', '+')}-{a.schedules.replace(',', '+')}.jsonl"
    done = {tuple(json.loads(l)[x] for x in ('point', 'schedule', 'seed', 'n')) for l in f.read_text().splitlines()} if f.exists() else set()
    for pt in a.points.split(','):
        cp = run.arm_ctx(g, pt); th = cp.centre
        for seed in SEEDS[:a.seeds]:
            rng = rt.streams(seed)['level1_paths']; sd = rng.bit_generator.seed_seq
            gall = rt.ar1_paths(rng, th[R.RET['mean']], th[R.RET['sd']], th[R.RET['phi']], R.T, max(COUNTS))
            for s in a.schedules.split(','):
                for n in [int(x) for x in a.counts.split(',')]:
                    if (pt, s, seed, n) in done: continue
                    gk, t = gall[:, :n], time.perf_counter()
                    e = R.evaluate(cp, th, named[s], gk, np.full(gk.shape, cp.gdp_g), seq=sd, key=(0,), only=('support',))['support']
                    with f.open('a') as h: h.write(json.dumps(dict(point=pt, schedule=s, seed=seed, n=n, sec=round(time.perf_counter() - t, 2), leaves=leaves(e))) + '\n')


def analyse(a):
    R_ = [json.loads(l) for p in sorted(Path(a.out).glob('records-*.jsonl')) for l in p.read_text().splitlines()]
    cases = sorted({(r['point'], r['schedule']) for r in R_}); counts = sorted({r['n'] for r in R_}); top = max(counts)
    per, pooled = {}, {}   # per (point, schedule, id, n); pooled over every case and leaf of (id, statistic, n)
    for (pt, s) in cases:
        ref = [r for r in R_ if (r['point'], r['schedule'], r['n']) == (pt, s, top)]
        for n in counts:
            sel = [r for r in R_ if (r['point'], r['schedule'], r['n']) == (pt, s, n)]
            for k in R_[0]['leaves']:
                o, stat = k.split('|')[0], k.rsplit('|', 1)[1]
                v, w = np.array([r['leaves'][k] for r in sel], float), np.array([r['leaves'][k] for r in ref], float)
                if len(w) < 2 or len(v) < 2 or np.isnan(v).any() or np.isnan(w).any() or w.std(ddof=1) == 0: continue
                lim, ratio, inside = Q * w.std(ddof=1), v.std(ddof=1) / w.std(ddof=1), int((np.abs(v - w.mean()) <= Q * w.std(ddof=1)).sum())
                for d, key in ((per, (pt, s, o, n)), (pooled, (o, stat, n))):
                    x = d.setdefault(key, dict(inside=0, tot=0, ratios=[], sec=[])); x['inside'] += inside; x['tot'] += len(v); x['ratios'].append(ratio)
    for (pt, s, n), g in {(pt, s, n): [r['sec'] for r in R_ if (r['point'], r['schedule'], r['n']) == (pt, s, n)] for (pt, s) in cases for n in counts}.items():
        for key in [k for k in per if k[:2] == (pt, s) and k[3] == n]: per[key]['sec'] = g
    L = ['# 196c study tables (generated by `support_noise.py analyse`)', '', f'Records: {len(R_)} evaluations, cases (point, schedule): {len(cases)}, seeds per case: {len({r["seed"] for r in R_})}. Limit rule: q x sd(1000 paths), q = {Q}. `inside` = share of k-path results within q x sd(1000) of the 1,000-path mean; `ratio` = sd across seeds at k over sd at 1,000 (Monte Carlo law: sqrt(1000/k)).', '',
         '## Pooled over every case and leaf, by id and statistic (index 0 = point or mean, 1 = P10 or lower edge, 2 = P90 or upper edge)', '', '| id | stat | paths | leaves | inside | median ratio | 90th pct ratio | sqrt(1000/k) |', '|---|---:|---:|---:|---:|---:|---:|---:|']
    for (o, st, n), x in sorted(pooled.items()): L.append(f"| {o} | {st} | {n} | {len(x['ratios'])} | {x['inside'] / x['tot']:.3f} | {np.median(x['ratios']):.2f} | {np.percentile(x['ratios'], 90):.2f} | {np.sqrt(top / n):.2f} |")
    L += ['', '## By case and id (pooled over leaves)', '', '| point | schedule | id | paths | inside | median ratio | s per evaluation |', '|---|---|---|---:|---:|---:|---:|']
    for (pt, s, o, n), x in sorted(per.items()): L.append(f"| {pt} | {s} | {o} | {n} | {x['inside'] / x['tot']:.3f} | {np.median(x['ratios']):.2f} | {np.mean(x['sec']):.1f} |")
    (Path(a.out) / 'support-noise-tables.md').write_text('\n'.join(L) + '\n'); print('\n'.join(L))


if __name__ == '__main__':
    p = argparse.ArgumentParser(); sub = p.add_subparsers(dest='cmd', required=True)
    r = sub.add_parser('run'); r.add_argument('--plan', required=True); r.add_argument('--out', required=True); r.add_argument('--points', default='median_mid,max_mid,median_low,min_mid,median_high')
    r.add_argument('--schedules', default='S_central'); r.add_argument('--seeds', type=int, default=5); r.add_argument('--counts', default=','.join(map(str, COUNTS)))
    an = sub.add_parser('analyse'); an.add_argument('--out', required=True)
    a = p.parse_args(); go(a) if a.cmd == 'run' else analyse(a)

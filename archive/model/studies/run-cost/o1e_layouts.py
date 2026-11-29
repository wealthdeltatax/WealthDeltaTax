#!/usr/bin/env python3
"""o1e_layouts.py -- brief 201c: simulate the wall time of the split run for different O1e batch layouts.
    python -I model/studies/run-cost/o1e_layouts.py --kinds 'FILES.jsonl ...' [--trials 20000] [--slow 1.5] [--points-scale 1.0]
Cost model (written before the measurement of the draw kinds): a draw whose short-window M1 has opposite signs at mean 0 and 15 costs 13 evaluations (2 ends and 11 bisection steps to tol 1e-2), any other draw costs 2. A batch job runs its draws on 4 workers (`--workers 4`): its time is a fixed set-up OH plus the makespan of the draws' costs (greedy, in draw order) times the evaluation time E, times the chip factor of the runner it drew.
Calibration (181c record, old code: 100-year walk): the fastest S_high batch (25 draws x 2 evaluations, 14 per worker) took 263 s and the fastest all-root S_low batch (91 per worker) 1,119 s, so OH = 100 s and E(old) = 11.6 s on the fastest chip; 195c made an evaluation 3.5x cheaper.
Chips (199c): EPYC 7763 is `slow` x the 9V74 (1.5), 9V74 1.0, Xeon 6975P-C 0.85, EPYC 9V45 0.67, Xeon 8573C 1.0 (assumed); drawn with the frequencies seen in 16 jobs (31%, 38%, 12.5%, 6%, 6%). The jobs of the run: plan, 5 points (fixed times of the 181c record), o1e-point, the batches, merge; at most 20 jobs run at once (the free plan), started in the order points, o1e-point, batches."""
import argparse, json, heapq
import numpy as np

OH, E_OLD_FAST, CUT = 100.0, 11.6, 3.5
CHIPS = [(0.31, 'slow'), (0.38, 1.0), (0.125, 0.85), (0.0625, 0.67), (0.0625, 1.0)]
POINTS = [1431.0, 1582.0, 1675.0, 1689.0, 1935.0]   # job seconds of the 181c record (chips included); PLAN, MERGE likewise
PLAN, MERGE = 202.0, 21.0


def makespan(costs, w=4):
    f = [0.0] * w; heapq.heapify(f)
    for c in costs: heapq.heappush(f, heapq.heappop(f) + c)
    return max(f)


def batch_evals(kinds, sched, a, b):
    return makespan([13 if kinds[sched][j] else 2 for j in range(a, b)])


def layouts(kinds, n=200):
    out = {}
    def uni(sz): return [(s, a, min(a + sz, n)) for s in kinds for a in range(0, n, sz)]
    out['current: 25 per batch, 24 batches'] = uni(25); out['--batch 50: 12 batches'] = uni(50); out['--batch 13: 45 batches'] = uni(13); out['--batch 10: 60 batches'] = uni(10)
    # cost-weighted (a per-schedule batch size: needs the author's ruling, it changes the unit list): batches of about equal expected evaluations per worker
    for target in (60, 91):
        L = []
        for s in kinds:
            a = 0
            while a < n:
                b = a + 1
                while b < n and batch_evals(kinds, s, a, b + 1) <= target: b += 1
                L.append((s, a, b)); a = b
        out[f'weighted: at most {target} evaluations per worker ({len(L)} batches)'] = L
    return out


def simulate(kinds, units, e, trials, slow, pts_scale, rng, conc=20):
    ev = np.array([batch_evals(kinds, s, a, b) for s, a, b in units]) * e
    pt_job = np.array(POINTS) * pts_scale
    w = np.array([p for p, _ in CHIPS]); w /= w.sum(); fac = lambda x: slow if x == 'slow' else x
    f = np.array([fac(c) for _, c in CHIPS]); res = []
    for _ in range(trials):
        chip = lambda k: f[rng.choice(len(f), size=k, p=w)]
        jobs = np.concatenate([pt_job, [(OH + 13 * e) * chip(1)[0]], (OH + ev) * chip(len(ev))])   # points, o1e-point, batches
        free = [0.0] * conc; heapq.heapify(free); end = 0.0
        for d in jobs:
            t = heapq.heappop(free) + d; heapq.heappush(free, t); end = max(end, t)
        res.append(PLAN + end + MERGE)
    r = np.array(res); return r.mean(), np.percentile(r, 50), np.percentile(r, 95), r.max()


def main():
    p = argparse.ArgumentParser(); p.add_argument('--kinds', required=True); p.add_argument('--trials', type=int, default=4000); p.add_argument('--slow', type=float, default=1.5); p.add_argument('--points-scale', type=float, default=1.0); a = p.parse_args()
    kinds = {}
    for f in a.kinds.split():
        for l in open(f):
            x = json.loads(l); kinds.setdefault(x['schedule'], {})[x['j']] = x['root']
    kinds = {s: [d[j] for j in range(200)] for s, d in kinds.items()}
    print('brackets per schedule:', {s: int(sum(v)) for s, v in kinds.items()}, 'of 200')
    rng = np.random.default_rng(201)
    print(f'| layout | jobs | longest batch (fast chip, s) | wall mean (min) | median | 95th pct | worst |'); print('|---|---:|---:|---:|---:|---:|---:|')
    for cut, label in ((1.0, 'old code (181c)'), (CUT, 'with 195c')):
        e = E_OLD_FAST / cut * 1.0 / 0.67   # to the 9V74 baseline: the fastest chip is 0.67 of it
        for name, units in layouts(kinds).items():
            m, md, p95, mx = simulate(kinds, units, e, a.trials, a.slow, a.points_scale, rng)
            lb = max(batch_evals(kinds, s, x, y) for s, x, y in units) * e * 0.67 + OH
            print(f'| {label}: {name} | {len(units) + 7} | {lb:.0f} | {m / 60:.1f} | {md / 60:.1f} | {p95 / 60:.1f} | {mx / 60:.1f} |')


if __name__ == '__main__': main()

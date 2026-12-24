"""239c: locate the political-success boundary (the 75% line) in x, household arm, 1,000 paths, three seeds. EXPLORATORY, like 217c: one schedule, `median_mid`, no model change.
Every point calls `core_run` exactly as `results/217c-screening/sweep.py` does (imported unchanged; only its seed global is set). The household arm, n 3, p 0.75, o 20 bp, the 217c schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5).
Points per seed: E0 at x = 1, 1.5, 2, 2.5, 3, 3.5, 4, 5, 10 and E1 (the limit case) at x = 1, 1.5, 2. Seeds: 20261118 (the 217c seed), 20261125, 20261202 (independent: SeedSequence(seed).spawn).
Writes under --out: `boundary_points.json` (settings, aggregate measures, seconds per point and per seed), `boundary_paths.npz` (per-path records, reduced set KEEP, float32), `boundary_series.npz`
(`s<seed>/<point>/<name>`: (3, 100) p10, median, p90 by year for the 217c, 231c and 233c series; the three flag shares (100,); `scalar/...` the 233c first-event scalars; `full/...` the thinned per-path series of one point).
`--repro` instead reruns the 217c household points (200 paths, seed 20261118, E0, x in 1, 2, 3, 4, 5, 10) and counts differences against `results/217c-screening/household_2_X_points.json`: the wiring check.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/239c-boundary/boundary.py [--workers 2] [--paths 1000] [--repro]"""
import sys, json, time, argparse, importlib.util, subprocess, multiprocessing as mp
sys.path.insert(0, 'model'); sys.path.insert(0, 'results/217c-screening')
_argv, sys.argv = sys.argv, ['x', '--arm', 'household']


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); sys.modules[name] = m; s.loader.exec_module(m); return m


sw = _load('sw', 'results/217c-screening/sweep.py'); s2 = _load('s2', 'results/217c-screening/sweep_series2.py'); s3 = _load('s3', 'results/217c-screening/sweep_series3.py')
sys.argv = _argv
from dataclasses import replace
import numpy as np
from model_v3.runner import runner as R, fund_switches as fs

SEEDS = (20261118, 20261125, 20261202)
XS_E0 = (1, 1.5, 2, 2.5, 3, 3.5, 4, 5, 10)
XS_E1 = (1, 1.5, 2)
FULL_POINT, FULL_THIN = (2.5, 0), 10                    # the one point whose per-path series are kept, every FULL_THIN-th path (seed 1 only)
KEEP = ('political_n', 'political_year', 'fund_fail', 'refund_unpaid_year', 'cost_unpaid_year', 'insolvent_year', 'l_backstop_n', 's_zero_after_refunds_year', 'fill', 's_fill', 'l_fill', 'paused_years', 'longest_pause', 'start_year',
        'phi_six_end', 'phi_all_end', 'cap_violations', 'unmet', 'unpaid') + tuple(f'T_{g}_{q:g}' for g in sw.GROUPS for q in sw.QS)
ap = argparse.ArgumentParser(); ap.add_argument('--workers', type=int, default=2); ap.add_argument('--paths', type=int, default=1000); ap.add_argument('--out', default='results/239c-boundary'); ap.add_argument('--repro', action='store_true')
CTX, SEED = None, None


def pts(repro):
    if repro:
        return [dict(x=x, n=3, case=0, p=0.75, o=20.0) for x in (1, 2, 3, 4, 5, 10)]
    return [dict(x=x, n=3, case=c, p=0.75, o=20.0) for c, xs in ((0, XS_E0), (1, XS_E1)) for x in xs]


def one(pt):
    ctx, th, gr, gd = CTX
    rows = {'I-D8o': pt['x'] / 100.0, 'I-D8l': float(pt['n']), 'I-D8s': pt['case'], 'I-D8q': pt['p'], 'I-D8m': pt['o']}
    t0 = time.time()
    raw = R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, rows)), th, sw.SPEC, gr, gd, full=True)
    rec = sw.per_path(raw.r)
    meas = sw.agg(rec)
    ser = sw.series(raw, gr)
    ns2, has2, ident = s2.new_series(raw, ctx)
    ns3, sc3, _ = s3.series3(raw, gr)
    q = {n: np.percentile(v, (10, 50, 90), axis=1).astype(np.float32) for n, v in ser.items()}
    q |= {n: s2.quant(v) for n, v in ns2.items()}
    q['cover_n'] = has2.mean(axis=1).astype(np.float32)
    q |= {n: (v.mean(axis=1).astype(np.float32) if n.endswith('_flag') else s3.quant(v)) for n, v in ns3.items()}
    full = None
    if (pt['x'], pt['case']) == FULL_POINT and SEED == SEEDS[0]:
        full = {n: v[:, ::FULL_THIN] for n, v in {**ser, **ns2, **ns3}.items()}
    return sw.key(pt), pt, {k: rec[k] for k in KEEP}, meas, round(time.time() - t0, 2), q, sc3, full, ident


if __name__ == '__main__':
    a = ap.parse_args(_argv[1:])
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    T0, points, paths, series, secs = time.time(), {}, {}, {}, {}
    seeds = SEEDS[:1] if a.repro else SEEDS
    for sd in seeds:
        SEED = sw.SEED = sd
        t0 = time.time()
        CTX = sw.setup('household', 200 if a.repro else a.paths)
        t_setup = time.time() - t0
        t0 = time.time()
        P = pts(a.repro)
        if a.workers > 1:
            with mp.get_context('fork').Pool(a.workers) as pool:
                res = pool.map(one, P, chunksize=1)
        else:
            res = [one(p) for p in P]
        secs[sd] = dict(setup=round(t_setup, 1), points=round(time.time() - t0, 1), per_point={k: s for k, _, _, _, s, _, _, _, _ in res}, identity_max_abs=max(i for *_, i in res))
        for k, pt, keep, meas, s, q, sc3, full, ident in res:
            g = f's{sd}/{k}'
            points[g] = dict(seed=sd, settings=pt, measures=meas, seconds=s)
            paths |= {f'{g}/{n}': v.astype(np.float32) for n, v in keep.items()}
            series |= {f'{g}/{n}': v for n, v in q.items()}
            series |= {f'scalar/{g}/{n}': v for n, v in sc3.items()}
            if full:
                series |= {f'full/{g}/{n}': np.asarray(v, np.float32) for n, v in full.items()}
            if a.repro:
                old = json.load(open('results/217c-screening/household_2_X_points.json'))['points'][k]['measures']
                points[g]['differs_from_217c'] = int(json.dumps(meas) != json.dumps(old))
        print(f'seed {sd}: {len(res)} points, setup {t_setup:.0f} s, points {secs[sd]["points"]:.0f} s', flush=True)
    meta = dict(commit=commit, paths=200 if a.repro else a.paths, seeds=list(seeds), arm='household', point=sw.POINT, schedule=sw.SPEC, taxes=sw.TAXES, workers=a.workers, seconds_total=round(time.time() - T0, 1),
                seconds_by_seed=secs, numpy=np.__version__, npy_disable_cpu_features=__import__('os').environ.get('NPY_DISABLE_CPU_FEATURES'), full_point=dict(x=FULL_POINT[0], case=FULL_POINT[1], every=FULL_THIN, seed=SEEDS[0]))
    tag = 'repro217' if a.repro else 'boundary'
    json.dump(dict(meta=meta, points=points), open(f'{a.out}/{tag}_points.json', 'w'), indent=1)
    if not a.repro:
        np.savez_compressed(f'{a.out}/boundary_paths.npz', **paths)
        np.savez_compressed(f'{a.out}/boundary_series.npz', **series)
    else:
        print('differences from 217c:', sum(p['differs_from_217c'] for p in points.values()), 'of', len(points))
    print(f'{tag}: {len(points)} points, {time.time() - T0:.0f} s')

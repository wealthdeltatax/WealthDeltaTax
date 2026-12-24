"""260c: how long until all nine taxes are replaced, and how high must the schedule be to go faster. ANALYSIS ONLY: nothing under `model/` changes.
Reuses the 251c/255c harness (`results/251c-headline-cases/run.py` imported: the 247c override and its household setup; `results/255c-headline-corrected/corr.py`: the 254c corrected reinvestment) and the 246c wiring of the replacement rule
(`R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, rows)), th, spec, gr, gd, full=True)` with rows I-D8o x, I-D8p m). The schedule (`spec`: tau_0, tau_m, k_ln, ratio) is a free argument of `core_run`, so the sweep needs no model change.
Household arm, `median_mid`, n 3, p 0.75, o 20 bp, E0, tau_m 0.9, k_ln 1. Growth cases (g): 0 none; 1 and 2 net financial and pension at 1.1% and 2.1% (the corrected total share s of 254c and 255c); 3 and 4 all four classes at 1.1% and 2.1% (237c/252c);
the parameters are read from `results/255c-headline-corrected/solve.json` (solved at the 217c schedule: the realised growth of every point is recorded, a stronger schedule lowers it a little).
Stages (--stage, default all):
  A  the 217c schedule (tau_0 0.04, ratio 0.5), x of 2, 3, 5, 10 by m of 0.1, 0.2, 0.5, 1.0, five growth cases, --paths (1,000), three seeds. T(six), T(nine) at 0.5, 0.9, 1.0, the never-share, the mean over the paths that reach, realised M2 and M2b by decade.
  B  the relaxed-schedule sweep: tau_0 in 0.04, 0.06, 0.08, 0.10 by ratio in 0.15, 0.25, 0.5, 1.0 (0.1 is not buildable, see --ratios), the same x, m and growth cases, --sweep-paths (200), seed 1: the same measures and M2, M2b and the median payer's burden at the short window.
  C  the inverse problem, confirmed at --paths and three seeds: for each target (six in 20 years; nine in 50, 75, 100) and growth case, the lowest-M2 point of B that meets it at 75% success (`winners`), and the next point down in M2 that does not.
  D  the feasibility map (OF1: `sweeps.feasibility`, fixed gains, 2 paths repeated) over the lever grid and the sweep's schedules, and the named schedules under the M2 cap at 2, 3, 4, 5, 6, 8 (`sweeps.choose`).
Writes under --out: `nine_points.json`, `nine_paths.npz` (stages A and C per-path T and failure flags, float32), `feasibility.json`.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/260c-nine-taxes/run.py [--paths 1000] [--sweep-paths 200] [--workers 4] [--out DIR] [--stage all|A|B|C|D] [--seeds 0,1,2]"""
import sys, json, time, argparse, subprocess, os, types, importlib.util, multiprocessing as mp
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=1000)
ap.add_argument('--sweep-paths', type=int, default=200)
ap.add_argument('--workers', type=int, default=2)
ap.add_argument('--out', default='results/260c-nine-taxes')
ap.add_argument('--stage', default='all')
ap.add_argument('--seeds', default='0,1,2')
ap.add_argument('--xs', default='2,3,5,10')
ap.add_argument('--ms', default='0.1,0.2,0.5,1.0')
ap.add_argument('--growth', default='0,1,2,3,4')
ap.add_argument('--tau0', default='0.04,0.06,0.08,0.10')
ap.add_argument('--ratios', default='0.15,0.25,0.5,1.0')   # 0.1 cannot be built: W_min 0.03 m is below decile D3 (0.038 m), which has no income or liquid-asset source (study run 47292378877, stage B, BaseError)
A = ap.parse_args()
_argv, sys.argv = sys.argv, ['x']


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


H = _load('hc', 'results/251c-headline-cases/run.py')
C = _load('corr', 'results/255c-headline-corrected/corr.py')
sys.argv = _argv
import numpy as np
from model_v3.core import base as bs
from model_v3.core import burden as bd
from model_v3 import run as RUN
from model_v3.core import returns as rt
from model_v3.runner import sweeps as S

RV, SW = H.RV, H.SW
R, fs, replace = RV.R, RV.fs, RV.replace
SEEDS = H.SEEDS
CLS4 = ('property', 'net_financial', 'physical', 'pension')
LABEL = {0: 'no extra gain', 1: 'net financial and pension, 1.1%', 2: 'net financial and pension, 2.1%', 3: 'all four classes, 1.1%', 4: 'all four classes, 2.1%'}
SOLVE = {int(k): v for k, v in json.load(open('results/255c-headline-corrected/solve.json')).items()}
TARGETS = (('six', 20), ('all', 50), ('all', 75), ('all', 100))       # T(group, 1.0) at most this many years
SPEC0 = dict(tau_0=0.04, tau_m=0.9, k_ln=1.0, ratio=0.5)
TAU0 = [float(v) for v in A.tau0.split(',')]
RATIOS = [float(v) for v in A.ratios.split(',')]
XS = [float(v) if '.' in v else int(v) for v in A.xs.split(',')]
MS = [float(v) for v in A.ms.split(',')]
GS = [int(v) for v in A.growth.split(',')]


def set_growth(g):
    RV.DELTA.clear()
    C.set_s(0.0, RV.CTX[0])
    if g in (1, 2):
        C.set_s(SOLVE[g]['param'], RV.CTX[0])
    elif g in (3, 4):
        RV.DELTA.update({k: SOLVE[g]['param'] for k in CLS4})


def wmedian(v, w, m):
    """(P,) weighted median over the first axis of v (N, P), weights w (N, P), mask m (N, P); nan where nothing is in the mask."""
    v = np.where(m, v, np.inf)
    o = np.argsort(v, axis=0)
    vs, ws = np.take_along_axis(v, o, 0), np.take_along_axis(np.where(m, w, 0.0), o, 0)
    cw = np.cumsum(ws, axis=0)
    tot = cw[-1]
    i = (cw >= 0.5 * tot[None, :]).argmax(axis=0)
    out = vs[i, np.arange(v.shape[1])]
    return np.where(tot > 0, out, np.nan)


def q4(a):
    a = np.asarray(a, float)
    a = a[np.isfinite(a)]
    return None if not len(a) else dict(mean=float(a.mean()), p10=float(np.percentile(a, 10)), p50=float(np.percentile(a, 50)), p90=float(np.percentile(a, 90)), n=int(len(a)))


def burden(raw, median_payer=True):
    fl, P = raw.fl, raw.fl['net'].shape[2]
    out = dict(M2_dec=[], M2b_dec=[])
    for d in range(10):
        lo, hi = np.full(P, 10 * d + 1), np.full(P, 10 * d + 10)
        out['M2_dec'].append(q4(bd.m2(fl, lo, hi)['overall']))
        out['M2b_dec'].append(q4(bd.m2b(fl, lo, hi)['overall']['mean']))
    gate = lambda v: np.where(raw.ok, v, np.nan)
    out['M2_short'] = q4(gate(bd.m2(fl, raw.lo['short'], raw.hi['short'])['overall']))
    out['M2b_short'] = q4(gate(bd.m2b(fl, raw.lo['short'], raw.hi['short'])['overall']['mean']))
    if median_payer:
        net = bd._net(fl, True)
        T, n, _ = net.shape
        m = bd._window(T, raw.lo['short'], raw.hi['short'], P)[:, None, :] & (net > 0) & (fl['w0'] > 0)
        r = np.where(fl['w0'] > 0, net / np.where(fl['w0'] > 0, fl['w0'], 1.0), 0.0)
        w = np.broadcast_to(fl['wt'][None, :, None], net.shape)
        out['median_payer_short'] = q4(gate(100.0 * wmedian(r.reshape(T * n, P), w.reshape(T * n, P), m.reshape(T * n, P))))   # percent of wealth a year, in life
    return out


def one(task):
    seed, g, tau0, ratio, x, m, keep = task
    set_growth(g)
    ctx, th, gr, gd = RV.CTX
    spec = dict(SPEC0, tau_0=tau0, ratio=ratio)
    rows = {'I-D8o': x / 100.0, 'I-D8l': 3.0, 'I-D8s': 0, 'I-D8q': 0.75, 'I-D8m': 20.0, 'I-D8p': m}
    t0 = time.time()
    raw = R.core_run(replace(ctx, fund=fs.setting('waterfall', SW.TAXES, rows)), th, spec, gr, gd, full=True)
    rec = SW.per_path(raw.r)
    meas = SW.agg(rec)
    T = {f'{g_}_{q:g}': np.asarray(rec[f'T_{g_}_{q:g}'], float) for g_ in SW.GROUPS for q in SW.QS}
    meas['T_mean_reach'] = {k: (float(t[t > 0].mean()) if (t > 0).any() else None) for k, t in T.items()}
    meas['T_within'] = {f'{g_}_{n}': float(((T[f'{g_}_1']) > 0).__and__(T[f'{g_}_1'] <= n).mean()) for g_, n in TARGETS}      # share of paths with the group fully replaced within n years
    meas['burden'] = burden(raw, median_payer=True)
    meas['growth'] = C.growth(raw)
    fp, fa = RV.wealth_series(raw)                                            # payer and all-line wealth over GDP, median over paths of each decade's mean
    meas['wealth'] = dict(payer=[float(np.median(fp[10 * d:10 * d + 10].mean(axis=0))) for d in range(10)], all=[float(np.median(fa[10 * d:10 * d + 10].mean(axis=0))) for d in range(10)])
    pol, ff = np.asarray(rec['political_n']) > 0, np.asarray(rec['fund_fail']) > 0
    paths = dict(political_fail=pol.astype(np.float32), fund_fail=ff.astype(np.float32), **{f'T_{k}': v.astype(np.float32) for k, v in T.items()}) if keep else None
    return dict(seed=seed, g=g, tau0=tau0, ratio=ratio, x=x, m=m, meas=meas, paths=paths, seconds=round(time.time() - t0, 2))


def key(r):
    return f"{r['g']}/s{r['seed']}/t{r['tau0']:g}_r{r['ratio']:g}/x{r['x']:g}_m{r['m']:g}"


def success(meas):
    return 1.0 - meas['political_failure_share']


def winners(B):
    """The inverse problem on the sweep (stage B, seed 1): for each growth case and target, the point with the lowest mean M2 (short window) among those at 75% political success and at least half of the paths within the target
    years; and the point with the highest M2 among those that fail it, as the next one down. Returns {(g, group, n): (key of the winner or None)}."""
    out = {}
    for g in GS:
        for grp, n in TARGETS:
            ok = [(v['burden']['M2_short']['mean'] if v['burden']['M2_short'] else 1e9, k) for k, v in B.items() if v['g'] == g and success(v) >= 0.75 and v['T_within'][f'{grp}_{n}'] >= 0.5]
            out[(g, grp, n)] = min(ok)[1] if ok else None
    return out


def feas():
    a = types.SimpleNamespace(size='rough', arm='household', point=[SW.POINT], paths=A.sweep_paths, o1e_draws=0, fund='off', replacement='')
    g = RUN.setup(a)
    c0 = RUN.arm_ctx(g, g.pts[0], paths=False)
    eps = rt.streams(SEEDS[0])['tornado_crn'].standard_normal((R.T, g.n2p))
    specs = list(S.grid(g.lv))
    for t0 in TAU0:
        for r in RATIOS:
            sp = dict(tau_0=t0, tau_m=0.9, k_ln=1.0, ratio=r)
            if not any(all(abs(float(s[k]) - float(sp[k])) < 1e-12 for k in sp) for s in specs):
                specs.append(sp)
    pts, _ = S.feasibility(S.map_ev(R.make_ev(c0, eps[:, :2], only=('sweeps',)), R.make_ev(c0, eps, only=('sweeps',)), g.n2p), specs, workers=A.workers)
    rule = dict(g.man['feasibility'])
    rows = [dict(spec=p['spec'], schedule_grid=p['schedule_grid'], w_min=p['w_min'], F1=p['F1'], M2=p['M2'], M4a=p['M4a']) for p in pts]
    caps = {}
    for cap in (2, 3, 4, 5, 6, 8):
        r2 = dict(rule, m2_cap_pct_per_year=float(cap))
        q = S.under(pts, 0.0, 0.0)
        ok = [p for p in q if p['M2']['short'] <= cap and p['M4a']['short'] >= r2['m4a_floor_pct']]
        feasible = [p for p in ok if p['F1']['short'] >= r2['closure_share_pct']]
        named = S.choose(q, r2)
        caps[cap] = dict(inside_cap_and_floor=len(ok), feasible_n=len(feasible), feasible=[p['spec'] for p in feasible], named=named)
    return dict(rule=rule, n_specs=len(specs), points=rows, caps=caps)


def run_tasks(tasks, label):
    t0 = time.time()
    if A.workers > 1:
        with mp.get_context('fork').Pool(A.workers) as pool:
            res = pool.map(one, tasks, chunksize=1)
    else:
        res = [one(t) for t in tasks]
    print(f'{label}: {len(res)} points, {time.time() - t0:.0f} s', flush=True)
    return res


def main():
    T0 = time.time()
    st = A.stage.split(',') if A.stage != 'all' else ['A', 'B', 'C', 'D']
    seeds = [SEEDS[int(i)] for i in A.seeds.split(',')]
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    os.makedirs(A.out, exist_ok=True)
    RV.ARGS.out, RV.ARGS.fund_moves = A.out, False
    RV.ARGS.paths = 2
    _c = SW.setup('household', 2)[0]
    for r in RATIOS:   # fail at once, not after stage A
        bs.build_base(_c.pack, _c.reg, r)
    pts, paths, win = {'A': {}, 'B': {}, 'C': {}}, {}, {}
    if 'A' in st:
        for sd in seeds:
            RV.sw.SEED = SW.SEED = sd
            RV.ARGS.paths = A.paths
            RV.CTX = SW.setup('household', A.paths)
            res = run_tasks([(sd, g, SPEC0['tau_0'], SPEC0['ratio'], x, m, True) for g in GS for x in XS for m in MS], f'A seed {sd}')
            for r in res:
                pts['A'][key(r)] = dict(seed=r['seed'], g=r['g'], tau0=r['tau0'], ratio=r['ratio'], x=r['x'], m=r['m'], seconds=r['seconds'], **r['meas'])
                paths |= {f"A/{key(r)}/{n}": v for n, v in r['paths'].items()}
    if 'B' in st or 'C' in st:
        sd = seeds[0]
        RV.sw.SEED = SW.SEED = sd
        RV.ARGS.paths = A.sweep_paths
        RV.CTX = SW.setup('household', A.sweep_paths)
        if 'B' in st:
            res = run_tasks([(sd, g, t0, r, x, m, False) for g in GS for t0 in TAU0 for r in RATIOS for x in XS for m in MS], 'B sweep')
            for r in res:
                pts['B'][key(r)] = dict(seed=r['seed'], g=r['g'], tau0=r['tau0'], ratio=r['ratio'], x=r['x'], m=r['m'], seconds=r['seconds'], **r['meas'])
    if 'C' in st and pts['B']:
        win = winners(pts['B'])
        need = {}
        for kk, k in win.items():
            if k:
                v = pts['B'][k]
                need[(v['g'], v['tau0'], v['ratio'], v['x'], v['m'])] = k
        print(f'C: {len(need)} distinct winners', flush=True)
        for sd in seeds:
            RV.sw.SEED = SW.SEED = sd
            RV.ARGS.paths = A.paths
            RV.CTX = SW.setup('household', A.paths)
            res = run_tasks([(sd, g, t0, r, x, m, True) for (g, t0, r, x, m) in need], f'C seed {sd}')
            for r in res:
                pts['C'][key(r)] = dict(seed=r['seed'], g=r['g'], tau0=r['tau0'], ratio=r['ratio'], x=r['x'], m=r['m'], seconds=r['seconds'], **r['meas'])
                paths |= {f"C/{key(r)}/{n}": v for n, v in r['paths'].items()}
    fe = feas() if 'D' in st else None
    meta = dict(commit=commit, stage=st, paths=A.paths, sweep_paths=A.sweep_paths, seeds=seeds, xs=XS, ms=MS, growth=GS, tau0=TAU0, ratios=RATIOS, spec0=SPEC0, targets=TARGETS, workers=A.workers, seconds_total=round(time.time() - T0, 1),
                numpy=np.__version__, npy_disable_cpu_features=os.environ.get('NPY_DISABLE_CPU_FEATURES'), growth_cases={g: dict(label=LABEL[g], param=SOLVE.get(g, {}).get('param')) for g in GS}, share_of_saving_that_is_yield=C.MODE['share'])
    json.dump(dict(meta=meta, points=pts, winners={f'{g}/{grp}/{n}': k for (g, grp, n), k in win.items()}), open(f'{A.out}/nine_points.json', 'w'), indent=1, default=float)
    if paths:
        np.savez_compressed(f'{A.out}/nine_paths.npz', **paths)
    if fe:
        json.dump(fe, open(f'{A.out}/feasibility.json', 'w'), indent=1, default=float)
    print(f'nine-taxes: {sum(len(v) for v in pts.values())} points, {time.time() - T0:.0f} s', flush=True)


if __name__ == '__main__':
    main()

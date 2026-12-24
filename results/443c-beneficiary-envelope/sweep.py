"""444c S2: the beneficiary envelope sweep. ANALYSIS ONLY: nothing under model/ changes, no default or register row moves. Grid and rulings: `grid.md` and the guru's Q1 to Q10 in the brief.
A cell (rho, level, shape, x, situation) is run twice and the two are overlaid (Q1):
  fund    the full model, 436c's base (proactive council at lag 1, `pension_gain_lien` on, tranche levy N1, uncapped fund), 1,000 paths a seed, three seeds, the rate schedule patched in (`sc.rate_function`, as 443c's walk does; not a lever),
          the threshold every adult (434c), `retired_share` rho (the cap on phi for the last three), the fund's mean return as 436c's `SHIFT`: breach against the promised rho, the refund promise, the fund, the combined-funding condition.
  block   the household arm's walk (443c's `council_walk`) at the same cell, 200 paths a seed (as 434c), three seeds: the yearly block of the individual, its four time measures at lines 0.3, 0.4, 0.5, the materiality cuts, the
          refunds-floored variant beside the headline (G12). Shared across the returns (the fund return acts on the funding side only).
  rfund   the R arm, on its own grid, never inside the core one: `fund` with the required taxes' ramp (410c's wrapper on `replacement.factor`), labelled the behavioural-feedback hypothesis (OA-20261218-06).
Levels: receipts targets 5, 8, 12% of GDP at rho = 1 in situation a (434c's `solve`, `solve.json`), then held as rho falls; the fourth level is 1.5 times the 12% scale ("beyond the receipts peak in a; cap lifted", cap 5).
  python -I results/443c-beneficiary-envelope/sweep.py --solve [--smoke]               the three scales of each shape (434c's solve, situation a, seed 1, 200 paths); writes solve.json
  python -I results/443c-beneficiary-envelope/sweep.py --plan [--rets 4.74]            print the cells and the counts
  python -I results/443c-beneficiary-envelope/sweep.py --check [--smoke]               rho = 1 reproduces 443c's check (79.93%) and 436c's stored base; the walk's PHI is the full model's (council off)
  python -I results/443c-beneficiary-envelope/sweep.py --time                          one cell-seed of each kind at the size of the study, timed
  python -I results/443c-beneficiary-envelope/sweep.py --kind fund|block|rfund --part 0 --parts 12 --workers N --rets 4.74 --out DIR [--smoke]
  python -I results/443c-beneficiary-envelope/sweep.py --merge FOLDER --rets 4.74 --out DIR"""
import argparse
import csv
import glob
import gzip
import importlib.util
import json
import multiprocessing as mp
import os
import resource
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ap = argparse.ArgumentParser()
ap.add_argument('--kind', choices=('fund', 'block', 'rfund'))
ap.add_argument('--part', type=int, default=0)
ap.add_argument('--parts', type=int, default=1)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--rets', default='4.74')
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--solve', action='store_true')
ap.add_argument('--plan', action='store_true')
ap.add_argument('--check', action='store_true')
ap.add_argument('--check1', action='store_true')
ap.add_argument('--jobs-file', default='', help='fund: run only these cells (a json list of [rho, level, shape, x, situation, seed]) at --rets; 449c re-runs the I1 failures with it')
ap.add_argument('--time', action='store_true')
ap.add_argument('--merge', default='')
ap.add_argument('--s2', action='store_true', help='stage 2 sensitivities on s2_cells.json: ONS pairing, threshold sigma, H = 300 (444c S4)')
ap.add_argument('--ownb', action='store_true', help="situation b's own rate scales (solved in b) against the a-solved ones, the block only (444c S4)")
ap.add_argument('--out', default='out')
ARGS = ap.parse_known_args()[0]                                    # known only: the test file imports this module under pytest

SITS, SEEDS = ('a', 'b'), (20261118, 20261125, 20261201)
XS = (10, 34, 70)
RHOS = (0.0, 0.2, 0.4, 0.6, 0.8, 1.0)
SHAPES = ('proportional', 'council_logistic')
TARGETS = (5.0, 8.0, 12.0)                                         # receipts, % of GDP, at rho = 1 in situation a
LEVELS = ('L5', 'L8', 'L12', 'Lb')
BEYOND = 1.5                                                       # Lb = 1.5 x the scale of L12 (Q2)
CAPS = dict(L5=1.0, L8=1.0, L12=1.0, Lb=5.0)                       # the rate cap on the life assessment, as 434c's main grid; Lb lifts it (labelled above 100%)
RETS_ALL = (3.5, 4.74, 5.5)
BASE_RET = 4.74
RS = (0, 25, 50, 75)                                               # R, percent of D (the R arm)
R_N = 20                                                           # R's ramp, years (435c)
PATHS_FUND, PATHS_BLOCK, H_FUND = (50, 20, 120) if ARGS.smoke else (1000, 200, 300)
LINES = (0.3, 0.4, 0.5)
SERIES_YEARS = (1, 5, 10, 20, 30, 40, 50, 60, 75, 100)
SOLVE = ROOT / 'results' / '443c-beneficiary-envelope' / 'solve.json'
SMOKE_SCALES = dict(proportional=dict(zip(TARGETS, (0.02, 0.04, 0.08))), council_logistic=dict(zip(TARGETS, (0.5, 1.0, 2.0))))      # placeholders for a smoke run only
COST = dict(fund=53.0, block=10.0, rfund=53.0)                     # core-seconds a cell-seed (436c run 50243709275; 443c --cost, extrapolated): replaced by the dry run's timing


def rets():
    return tuple(float(r) for r in ARGS.rets.split(',')) if ARGS.rets != 'all' else RETS_ALL


# ───────────────────────── the cells ─────────────────────────

def scales():
    """{shape: {target: scale}} from solve.json (the solved scales); a smoke run without the file uses placeholders."""
    if SOLVE.exists():
        d = json.load(open(SOLVE))
        return {s: {float(t): v['scale'] for t, v in d[s].items() if t != 'peak'} for s in d if s in SHAPES}
    if ARGS.smoke or ARGS.time or 'pytest' in sys.modules:
        return SMOKE_SCALES
    sys.exit('solve.json is missing: run --solve first')


def cell_rate(shape, level, sit):
    """The rate cell 443c's `council_walk` takes: the shape's function times the level's scale, capped. The scale is situation a's (the levels name rates, Q2), the same in b."""
    sc = scales()[shape]
    s = BEYOND * sc[12.0] if level == 'Lb' else sc[float(level[1:])]
    if sit == 'b' and OWN:
        s = OWN[shape][level]                                          # --ownb: the scale solved on situation b's own receipts
    return dict(sit=sit, shape=shape, tau_0=0.04, k=1.0, scale=float(s), cap=CAPS[level])


def cells():
    return [(r, lv, sh, x, st) for r in RHOS for lv in LEVELS for sh in SHAPES for x in XS for st in SITS]


def fund_jobs(rs=None, kind='fund'):
    if kind == 'rfund':
        return [(r, lv, sh, 34, st, ret, sd, R) for r in (0.4, 0.8, 1.0) for lv in ('L8', 'L12') for sh in ('council_logistic',) for st in SITS for ret in (3.5, 4.74) for R in RS for sd in SEEDS]
    return [(r, lv, sh, x, st, ret, sd) for (r, lv, sh, x, st) in cells() for ret in (rs or rets()) for sd in SEEDS]


def block_jobs():
    return cells()


def plan():
    nf, nb, nr = len(fund_jobs()), len(block_jobs()), len(fund_jobs(kind='rfund'))
    core = nf * COST['fund'] + nb * 3 * COST['block'] + nr * COST['rfund']
    print(f'cells {len(cells())}: rho {len(RHOS)} x level {len(LEVELS)} x shape {len(SHAPES)} x x {len(XS)} x situation {len(SITS)}')
    print(f'fund cell-seeds at return {rets()}: {nf}; block cells: {nb} (x 3 seeds); R arm cell-seeds: {nr}')
    print(f'estimated {core / 3600:.1f} core-hours (fund {COST["fund"]} s, block {COST["block"]} s a seed, R {COST["rfund"]} s)')
    return core


# ───────────────────────── loading ─────────────────────────

def load_module(name, path, argv=('x',)):
    old, sys.argv = sys.argv, list(argv)
    try:
        s = importlib.util.spec_from_file_location(name, ROOT / path)
        m = importlib.util.module_from_spec(s)
        sys.modules[name] = m
        s.loader.exec_module(m)
    finally:
        sys.argv = old
    return m


FR = [None]
B = [None]


def block_mod():
    """443c's driver (the walk, the block series, the constants); it loads 434c's."""
    if B[0] is None:
        sys.path.insert(0, str(ROOT / 'model'))
        B[0] = load_module('be443', 'results/443c-beneficiary-envelope/run.py')
    return B[0]


def fund_mod():
    """436c's driver with the base cell's machinery; its paths and years set before its `load`."""
    if FR[0] is None:
        sys.path.insert(0, str(ROOT / 'model'))
        FR[0] = load_module('fr436', 'results/436c-fund-rules/run.py')
        FR[0].PATHS, FR[0].H = PATHS_FUND, H_FUND
        FR[0].load()
        patch_r()
    return FR[0]


REQ = [None]


def patch_r():
    """410c's wrapper on `replacement.factor`: the nine's receipts times G(t) = 1 - R/100 min(i / N, 1) while REQ[0] = (R, N) is set. Nothing when REQ[0] is None."""
    from model_v3.core import replacement as rpm
    import numpy as np
    if getattr(rpm.factor, 'r444', False):
        return
    orig = rpm.factor

    def factor(gdp, e, ramp):
        F = orig(gdp, e, ramp)
        if REQ[0] is None:
            return F
        R, N = REQ[0]
        G = 1.0 - R / 100.0 * np.minimum(np.arange(gdp.shape[0]) / float(N), 1.0)
        if (G == 1.0).all():
            return F
        G = np.ones_like(np.asarray(gdp, float)) * G[:, None]
        return G if F is None else G * F
    factor.r444 = True
    rpm.factor = factor


class rate_patched:
    """The cell's rate in force in the model's schedule (`sc.rate_function`), as 443c's `council_walk` does; the same function for the walk and the funding run."""

    def __init__(self, cell):
        W = block_mod().W
        self.rate = W.rate_of(W.shape_f(cell['shape'], 0.0, cell['tau_0'], cell['k']), cell['scale'], cell['cap'])

    def __enter__(self):
        from model_v3.core import schedule as sc
        self.sc, self.old = sc, sc.rate_function
        sc.rate_function = lambda *a, **k: self.rate
        return self

    def __exit__(self, *e):
        self.sc.rate_function = self.old


# ───────────────────────── solve ─────────────────────────

CAP = {}
OWN = {}


def capture(sit, seed, paths):
    """A situation's capture and household constants, kept for the jobs of one process (at most the two situations and three seeds)."""
    k = (sit, seed, paths)
    if k not in CAP:
        B_ = block_mod()
        S = B_.W.capture(sit, seed, paths)
        HH = B_.W.household(S)
        CAP[k] = (S, HH, B_.inc_by_tax(S))
        while len(CAP) > 6:
            CAP.pop(next(iter(CAP)))
    return CAP[k]


def solve():
    """434c's `solve` for each shape: the smallest scale whose receipts reach each target (rho = 1, situation a, first seed, cap 1.0), on the first seed's capture."""
    W = block_mod().W
    S, HH, _ = capture('a', SEEDS[0], PATHS_BLOCK)
    out = {}
    for shape in SHAPES:
        f = W.shape_f(shape, 0.0, 0.04, 1.0)
        res, seen = W.solve(lambda s: W.receipts(S, W.walk(S, W.rate_of(f, s, 1.0))), TARGETS, W.grid_of(shape, 1.0))
        out[shape] = {str(t): dict(scale=float(r['scale']), got=float(r['got']), reached=bool(r['reached'])) for t, r in res.items()}
        out[shape]['peak'] = dict(scale=float(max(seen, key=seen.get)), got=float(max(seen.values())))
        print(shape, json.dumps(out[shape]), flush=True)
    meta = dict(paths=PATHS_BLOCK, seed=SEEDS[0], situation='a', cap=1.0, smoke=ARGS.smoke)
    p = Path(ARGS.out)
    p.mkdir(parents=True, exist_ok=True)
    json.dump(dict(out, meta=meta), open(p / 'solve.json', 'w'), indent=1)
    return out


# ───────────────────────── fund ─────────────────────────

def fund_cell(job):
    rho, lv, sh, x, sit, ret, seed = job[:7]
    R = job[7] if len(job) > 7 else 0
    fr = fund_mod()
    CS, AR = fr.CS, fr.AR
    t0 = time.time()
    rc = cell_rate(sh, lv, sit)
    AR.EXTRA.clear()
    AR.EXTRA.update(pglien=True, arch=None, **({} if rho >= 1.0 else dict(order=dict(retired_share=float(rho)))))
    fr.SHIFT[0] = (ret - fr.MEAN) / 100.0
    REQ[0] = (float(R), R_N) if R else None
    try:
        with rate_patched(rc):
            q = CS.sa.shape('rule', 'logistic_ln', end=float(block_mod().W.ALL_END))
            CS.sa.set_sched(q)
            _, adv, eff = CS.SCEN_BY['none']
            c = CS.hr.cell(sit, x=float(x), levy='N1', end=float(block_mod().W.ALL_END), thr=None, adv=adv, eff=dict(eff))
            with block_mod().W.heir_cap(1.0):
                raw, hk, ctx0, th2 = CS.run_built(c, CS.control_of(dict(CS.DEFAULT, x=float(x))), seed, PATHS_FUND)
    finally:
        fr.SHIFT[0], REQ[0] = 0.0, None
        AR.EXTRA.clear()
    row = dict(rho=rho, level=lv, shape=sh, x=x, situation=sit, ret=ret, seed=seed, R=R, scale=rc['scale'], cap=rc['cap'], paths=PATHS_FUND, **AR.measure(raw, hk, 'none', c['seed_pct']), **fr.extra(raw, hk, ret, c['seed_pct']),
               wall_s=round(time.time() - t0, 1), rss_mb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024)
    row['phi3_end_mean'] = float(hk.PHI[-1, 6:].mean()) if hk.PHI.shape[1] > 6 else ''
    print('done fund', job, row['wall_s'], 's', row['rss_mb'], 'MB', flush=True)
    return row


# ───────────────────────── block ─────────────────────────

def _q(v, q):
    v = v[~__import__('numpy').isnan(v)]
    return float(__import__('numpy').percentile(v, q)) if v.size else ''


def block_cell(job):
    """One cell, three seeds (200 paths each): the block series, the measures per path, the floored variant, the materiality cuts. Returns (summary row, per-path rows, series)."""
    import numpy as np
    rho, lv, sh, x, sit = job
    B_ = block_mod()
    from model_v3.core import support as su
    t0 = time.time()
    rc = cell_rate(sh, lv, sit)
    seeds = SEEDS[:1] if ARGS.smoke else SEEDS
    ser = {k: [] for k in ('share', 'share_hh', 'floor', 'gain_mean', 'mat')}
    pp, per_seed, ph = [], [], []
    tm = {l: {k: [] for k in ('first', 'stay', 'f_below', 'f_after', 's_max', 'reached')} for l in LINES}
    tf = {k: [] for k in ('first', 'reached')}
    mt = {c: [] for c in B_.CUTS}
    gq = []
    for sd in seeds:
        S, HH, inc = capture(sit, sd, PATHS_BLOCK)
        bill, phi, inc_, _ = B_.council_walk(S, HH, rc, sd, PATHS_BLOCK, float(x), rho=None if rho >= 1.0 else float(rho))
        bs = B_.block_series(bill, phi, inc, HH, HH.J['independent'])
        fl = B_.block_series(bill, phi, inc, HH, HH.J['independent'], floor=True)
        s = bs['series']
        ser['share'].append(s['share'].mean(axis=1))
        ser['share_hh'].append(s['share_hh'].mean(axis=1))
        ser['floor'].append(fl['series']['share'].mean(axis=1))
        ser['gain_mean'].append(np.nanmean(s['gain_mean'], axis=1))
        ser['mat'].append(s['mat'].mean(axis=2))
        gq.append(np.nanmean(s['gain_q'], axis=2))
        ph.append(phi[:, 6:].mean(axis=(1, 2)) if phi.shape[1] > 6 else np.zeros(phi.shape[0]))
        for l in LINES:
            for k in tm[l]:
                tm[l][k].append(np.asarray(bs['times'][l][k]))
        for k in tf:
            tf[k].append(np.asarray(fl['times'][0.5][k]))
        T = s['share'].shape[0]
        for i, c in enumerate(B_.CUTS):
            mt[c].append(su.time_measures(s['mat'][i], (0.5,))[0.5]['first'])
        per_seed.append(dict(y30=float(s['share'][29].mean()) if T > 29 else None, y100=float(s['share'][T - 1].mean()), first05=_q(np.asarray(bs['times'][0.5]['first'], float)[np.asarray(bs['times'][0.5]['reached'])], 50)))
        for l in LINES:
            for i in range(PATHS_BLOCK):
                t = bs['times'][l]
                pp.append(dict(rho=rho, level=lv, shape=sh, x=x, situation=sit, seed=sd, path=i, line=l, first=int(t['first'][i]), stay=int(t['stay'][i]), f_below=round(float(t['f_below'][i]), 4),
                               f_after='' if np.isnan(t['f_after'][i]) else round(float(t['f_after'][i]), 4), s_max='' if np.isnan(t['s_max'][i]) else int(t['s_max'][i])))
    cat = lambda a: np.concatenate(a)
    T = ser['share'][0].shape[0]
    m = lambda k: np.mean(ser[k], axis=0)
    yr = lambda a, y: float(a[min(y, T) - 1])
    row = dict(rho=rho, level=lv, shape=sh, x=x, situation=sit, scale=rc['scale'], cap=rc['cap'], paths=PATHS_BLOCK, seeds=len(seeds), years=T)
    for y in SERIES_YEARS:
        row[f'block_y{y}'], row[f'block_hh_y{y}'], row[f'floor_y{y}'] = yr(m('share'), y), yr(m('share_hh'), y), yr(m('floor'), y)
    row['floor_max_diff_pts'] = float(100 * np.abs(m('share') - m('floor')).max())
    row['floor_years_differ'] = int((100 * np.abs(m('share') - m('floor')) > 0.5).sum())
    for l in LINES:
        t = {k: cat(tm[l][k]) for k in tm[l]}
        r = t['reached'].astype(bool)
        st = t['stay'] > 0
        row.update({f'l{int(100 * l)}_reached_pct': 100 * float(r.mean()), f'l{int(100 * l)}_never_stays_pct': 100 * float((~st).mean()),
                    f'l{int(100 * l)}_first_p10': _q(t['first'][r].astype(float), 10), f'l{int(100 * l)}_first_p50': _q(t['first'][r].astype(float), 50), f'l{int(100 * l)}_first_p90': _q(t['first'][r].astype(float), 90),
                    f'l{int(100 * l)}_stay_p10': _q(t['stay'][st].astype(float), 10), f'l{int(100 * l)}_stay_p50': _q(t['stay'][st].astype(float), 50), f'l{int(100 * l)}_stay_p90': _q(t['stay'][st].astype(float), 90),
                    f'l{int(100 * l)}_f_below_mean': float(t['f_below'].mean()), f'l{int(100 * l)}_f_after_mean': float(np.nanmean(t['f_after'])) if np.isfinite(t['f_after']).any() else '',
                    f'l{int(100 * l)}_s_max_p50': _q(t['s_max'].astype(float), 50), f'l{int(100 * l)}_s_max_p90': _q(t['s_max'].astype(float), 90)})
    ff, fr_ = cat(tf['first']), cat(tf['reached']).astype(bool)
    hf, hr_ = cat(tm[0.5]['first']), cat(tm[0.5]['reached']).astype(bool)
    row.update(floor_l50_reached_pct=100 * float(fr_.mean()), floor_l50_first_p50=_q(ff[fr_].astype(float), 50), floor_l50_paths_first_differs_pct=100 * float((ff != hf).mean()))
    for i, c in enumerate(B_.CUTS):
        f_ = cat(mt[c])
        row[f'mat{int(c)}_y{T}'] = float(m('mat')[i, T - 1])
        row[f'mat{int(c)}_l50_reached_pct'] = 100 * float((f_ > 0).mean())
        row[f'mat{int(c)}_l50_first_p50'] = _q(f_[f_ > 0].astype(float), 50)
    g = np.mean(gq, axis=0)
    row.update(gain_mean_y30=yr(m('gain_mean'), 30), gain_mean_y100=yr(m('gain_mean'), 100), gain_p10_y100=float(g[0, T - 1]), gain_p50_y100=float(g[1, T - 1]), gain_p90_y100=float(g[2, T - 1]),
               phi3_y100=float(np.mean(ph, axis=0)[min(100, len(ph[0])) - 1]), block_y100_by_seed=json.dumps([p['y100'] for p in per_seed]), first05_p50_by_seed=json.dumps([p['first05'] for p in per_seed]),
               wall_s=round(time.time() - t0, 1), rss_mb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024)
    series = dict(key=[rho, lv, sh, x, sit], share=np.round(m('share'), 4).tolist(), share_hh=np.round(m('share_hh'), 4).tolist(), floor=np.round(m('floor'), 4).tolist(), mat=np.round(m('mat'), 4).tolist())
    print('done block', job, row['wall_s'], 's', row['rss_mb'], 'MB', flush=True)
    return row, pp, series



# ───────────────────────── S4: b's own scales and the stage 2 sensitivities ─────────────────────────

def solve_b():
    """`solve` on situation b (rho = 1, first seed, cap 1.0): the scales that give the same receipts targets on b's own receipts."""
    W = block_mod().W
    S, HH, _ = capture('b', SEEDS[0], PATHS_BLOCK)
    out = {}
    for shape in SHAPES:
        f = W.shape_f(shape, 0.0, 0.04, 1.0)
        res, seen = W.solve(lambda s: W.receipts(S, W.walk(S, W.rate_of(f, s, 1.0))), TARGETS, W.grid_of(shape, 1.0))
        out[shape] = {str(t): dict(scale=float(r['scale']), got=float(r['got']), reached=bool(r['reached'])) for t, r in res.items()}
        out[shape]['peak'] = dict(scale=float(max(seen, key=seen.get)), got=float(max(seen.values())))
        print('b', shape, json.dumps(out[shape]), flush=True)
    return out


def ownb():
    out = Path(ARGS.out)
    out.mkdir(parents=True, exist_ok=True)
    sb = solve_b()
    json.dump(sb, open(out / 'solve_b.json', 'w'), indent=1)
    for shape in SHAPES:
        OWN[shape] = {f'L{int(float(t))}': sb[shape][t]['scale'] for t in sb[shape] if t != 'peak'}
    jobs = [(r, lv, sh, x, 'b') for r in (0.0, 1.0) for lv in ('L5', 'L8', 'L12') for sh in SHAPES for x in (10, 34)]
    if ARGS.smoke:
        jobs = jobs[:1]
    res = [block_cell(j) for j in jobs]
    write([r[0] for r in res], out / 'ownb.csv')


def s2_measures(bs, base, variant, seed):
    import numpy as np
    sh = bs['series']['share']
    T = sh.shape[0]
    m = sh.mean(axis=1)
    row = dict(base, seed=seed, variant=variant, years=T)
    for y in (1, 10, 30, 50, 100, 200, 300):
        row[f'block_y{y}'] = float(m[min(y, T) - 1]) if y <= T or y == 300 else ''          # y300 is the last year the walk keeps (299: the horizon year is dropped, G2)
    for l in LINES:
        t = bs['times'][l]
        r, st, k = np.asarray(t['reached'], bool), np.asarray(t['stay']) > 0, int(100 * l)
        row.update({f'l{k}_reached_pct': 100 * float(r.mean()), f'l{k}_never_stays_pct': 100 * float((~st).mean()), f'l{k}_first_p50': _q(np.asarray(t['first'], float)[r], 50),
                    f'l{k}_stay_p50': _q(np.asarray(t['stay'], float)[st], 50), f'l{k}_f_below_mean': float(np.asarray(t['f_below']).mean())})
    return row


def s2_cell(job):
    """One stage 2 cell: per seed, the H = 100 walk read under the independent weights (the reference), the ONS table, and the threshold raise at three sigma; and the H = 300 walk under the independent weights."""
    import numpy as np
    B_ = block_mod()
    from model_v3.core import burden as bd
    W = B_.W
    rho, lv, sh, x, sit = job
    rc = cell_rate(sh, lv, sit)
    base = dict(rho=rho, level=lv, shape=sh, x=x, situation=sit, scale=rc['scale'])
    rows = []
    sched = dict(income_tax=([12570.0, 50270.0, 125140.0], [0.2, 0.4, 0.45], [1, 1, 1]), nics=([12570.0, 50270.0], [0.08, 0.02], [1, 0]))      # the UK schedule as DATA of this study (the model names no tax)
    for sd in (SEEDS[:1] if ARGS.smoke else SEEDS):
        S, HH, inc = capture(sit, sd, PATHS_BLOCK)
        bill, phi, _, _ = B_.council_walk(S, HH, rc, sd, PATHS_BLOCK, float(x), rho=None if rho >= 1.0 else float(rho))
        J = HH.J['independent']
        rows.append(s2_measures(B_.block_series(bill, phi, inc, HH, J), base, 'independent_h100', sd))
        rows.append(s2_measures(B_.block_series(bill, phi, inc, HH, HH.J['ons']), base, 'ons_h100', sd))
        kt = [list(S.raw.order).index(n) for n in ('income_tax', 'nics')]
        mean = HH.inc_d / HH.aph.mean()
        for sg in (0.4, 0.6, 0.8):
            curves = {k: bd.threshold_curve(inc[k], mean, sg, *sched[n]) for k, n in zip(kt, ('income_tax', 'nics'))}
            rows.append(s2_measures(B_.block_series(bill, phi, inc, HH, J, curves), base, f'threshold_sigma{sg}_h100', sd))
        old, W.PATH_YEARS = W.PATH_YEARS, 301
        try:
            bill3, phi3, _, _ = B_.council_walk(S, HH, rc, sd, PATHS_BLOCK, float(x), rho=None if rho >= 1.0 else float(rho))
        finally:
            W.PATH_YEARS = old
        rows.append(s2_measures(B_.block_series(bill3, phi3, inc, HH, J), base, 'independent_h300', sd))
        print('done s2', job, sd, flush=True)
    return rows


def s2():
    out = Path(ARGS.out)
    out.mkdir(parents=True, exist_ok=True)
    cl = json.load(open(ROOT / 'results' / '443c-beneficiary-envelope' / 's2_cells.json'))
    jobs = [tuple(c) for c in cl['h300'] + cl['under_half']]
    jobs = [(float(r), lv, sh, int(x), st) for r, lv, sh, x, st in jobs]
    mine = jobs[:1] if ARGS.smoke else jobs[ARGS.part::ARGS.parts]
    rows = []
    for j in mine:
        try:
            rows += s2_cell(j)
        except Exception as e:
            rows.append(dict(rho=j[0], level=j[1], shape=j[2], x=j[3], situation=j[4], variant='failed', why=repr(e)[:200]))
    write(rows, out / 's2.csv')


# ───────────────────────── checks ─────────────────────────

def check():
    """(1) rho = 1 reproduces 443c's check (the headline cell's block, 79.93%); (2) the funding cell at the base reproduces 436c's stored base; (3) the walk's PHI is the full model's, under the same rate, council off."""
    import numpy as np
    ok = True
    B_ = block_mod()
    fr = fund_mod()          # check 2 runs first: 443c's `checks` leaves the model's state changed (its funding numbers differ after it)
    row = fr.cell(('uncapped', 'a', 34, BASE_RET, SEEDS[0]))
    ref = next(r for r in csv.DictReader(open(ROOT / 'results/436c-fund-rules/runs.csv', newline='')) if (r['setting'], r['situation'], int(r['x']), float(r['R']), int(r['seed'])) == ('uncapped', 'a', 34, BASE_RET, SEEDS[0]))
    skip = {'wall_s', 'rss_mb', 'paths', 'setting', 'situation', 'x', 'R', 'seed'}
    same = lambda a, b: ((float(a) == float(b)) or (float(a) != float(a) and float(b) != float(b))) if all(_f(v) for v in (a, b)) else str(a) == str(b)
    bad = [k for k in ref if k not in skip and k in row and not same(row[k], ref[k])]
    n = sum(1 for k in ref if k not in skip and k in row)
    print(f'check 2: 436c base {n} fields compared, {len(bad)} differ {bad[:5]}')
    if not ARGS.smoke:
        ok &= (not bad and n >= 100)
    import subprocess
    r1 = subprocess.run([sys.executable, '-I', str(Path(__file__).resolve()), '--check1'] + (['--smoke'] if ARGS.smoke else []), capture_output=True, text=True)      # its own process: it and check 2 change each other's model state
    print(r1.stdout.strip().splitlines()[-1] if r1.stdout.strip() else r1.stderr[-300:])
    ok &= r1.returncode == 0
    # check 3: the walk's retired path is the full model's, council off, at one cell and rho 0.5
    rc = cell_rate('council_logistic', 'L8', 'a')
    S, HH, inc = capture('a', SEEDS[0], PATHS_BLOCK)
    _, phi, _, _ = B_.council_walk(S, HH, rc, SEEDS[0], PATHS_BLOCK, 34.0, rho=0.5)
    CS, AR = fr.CS, fr.AR
    AR.EXTRA.clear()
    AR.EXTRA.update(pglien=True, arch=None, order=dict(retired_share=0.5))
    old = fr.PATHS
    try:
        with rate_patched(rc):
            CS.sa.set_sched(CS.sa.shape('rule', 'logistic_ln', end=float(B_.W.ALL_END)))
            _, adv, eff = CS.SCEN_BY['none']
            c = CS.hr.cell('a', x=34.0, levy='N1', end=float(B_.W.ALL_END), thr=None, adv=adv, eff=dict(eff))
            with B_.W.heir_cap(1.0):
                raw, hk, _, _ = CS.run_built(c, None, SEEDS[0], PATHS_BLOCK)
    finally:
        AR.EXTRA.clear()
        fr.PATHS = old
    p2 = np.asarray(hk.PHI, float)
    T = min(phi.shape[0], p2.shape[0])
    d = float(np.abs(phi[:T] - p2[:T]).max())
    print(f'check 3: the walk PHI against the full model PHI (council off, rho 0.5, {PATHS_BLOCK} paths, {T} years): max abs difference {d:.3g}')
    ok &= d < 1e-9
    print('CHECKS', 'PASS' if ok else 'FAIL')
    if not ok:
        sys.exit(1)


def _f(v):
    try:
        float(v)
        return True
    except (TypeError, ValueError):
        return False


# ───────────────────────── runs ─────────────────────────

def write(rows, path):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


def timing():
    """One cell-seed of each kind at the size of the study, timed (the dry run's report)."""
    t = {}
    for name, fn, job in (('fund', fund_cell, (0.6, 'L8', 'council_logistic', 34, 'a', BASE_RET, SEEDS[0])), ('block', block_cell, (0.6, 'L8', 'council_logistic', 34, 'a'))):
        t0 = time.time()
        fn(job)
        t[name] = round(time.time() - t0, 1)
        print(f'TIMING {name}: {t[name]} s (a block job is three seeds)', flush=True)
    return t


def safe_fund(job):
    """A cell the model cannot run is written with its reason, never dropped (a failed cell is a finding, and one job's csv is not lost)."""
    try:
        return fund_cell(job)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return dict(rho=job[0], level=job[1], shape=job[2], x=job[3], situation=job[4], ret=job[5], seed=job[6], R=job[7] if len(job) > 7 else 0, status='failed', why=repr(e)[:300])


def main():
    if ARGS.plan:
        plan()
        return
    if ARGS.solve:
        solve()
        return
    if ARGS.check1:
        res, out = block_mod().checks(20)
        c1 = any('79.93%' in line for line in out) and res
        print('check 1: 443c checks pass and the headline cell block is 79.93%:', bool(c1))
        sys.exit(0 if c1 else 1)
    if ARGS.check:
        check()
        return
    if ARGS.time:
        timing()
        return
    out = Path(ARGS.out)
    out.mkdir(parents=True, exist_ok=True)
    if ARGS.merge:
        merge(Path(ARGS.merge), out)
        return
    if ARGS.ownb:
        ownb()
        return
    if ARGS.s2:
        s2()
        return
    if ARGS.kind in ('fund', 'rfund'):
        todo = fund_jobs(kind=ARGS.kind)
        if ARGS.jobs_file:
            todo = [(a, b, c, d, e, rt, sd) for (a, b, c, d, e, sd) in json.load(open(ARGS.jobs_file)) for rt in rets()]
        mine = todo[ARGS.part::ARGS.parts][:2] if ARGS.smoke else todo[ARGS.part::ARGS.parts]
        if ARGS.smoke:
            mine = [(0.6, 'L8', 'council_logistic', 34, 'a', BASE_RET, SEEDS[0], 25 if ARGS.kind == 'rfund' else 0), (1.0, 'L5', 'proportional', 10, 'b', BASE_RET, SEEDS[0], 0)][:2]
            mine = [m[:7] if ARGS.kind == 'fund' else m for m in mine]
        if ARGS.workers > 1:
            with mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=8) as pool:
                rows = pool.map(safe_fund, mine, chunksize=1)
        else:
            rows = [safe_fund(j) for j in mine]
        write(rows, out / f'{ARGS.kind}.csv')
        return
    todo = block_jobs()
    mine = [(0.6, 'L8', 'council_logistic', 34, 'a'), (1.0, 'L5', 'proportional', 10, 'b')] if ARGS.smoke else todo[ARGS.part::ARGS.parts]
    mine = sorted(mine, key=lambda j: (j[4], j[3]))          # a process keeps one situation's captures at a time
    res = [block_cell(j) for j in mine]          # a block failure stops the job: it is a code error, not a model finding
    write([r[0] for r in res], out / 'block.csv')
    paths = [p for r in res for p in r[1]]
    with gzip.open(out / 'paths.csv.gz', 'wt', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(paths[0]))
        w.writeheader()
        w.writerows(paths)
    json.dump([r[2] for r in res], open(out / 'series.json', 'w'))


def expected_rows(kind):
    return {'fund': len(fund_jobs()), 'rfund': len(fund_jobs(kind='rfund')), 'block': len(block_jobs())}[kind]


def merge(src, out):
    meta = dict(brief='444c', paths_fund=1000, paths_block=200, seeds=SEEDS, xs=XS, rhos=RHOS, levels=LEVELS, shapes=SHAPES, rets=list(rets()), scales=scales(), beyond=BEYOND, caps=CAPS, rs=RS)
    for kind in ('fund', 'rfund', 'block', 's2'):
        files = sorted(glob.glob(f'{src}/*/{kind}.csv'))
        if not files:
            continue
        rows = [r for f in files for r in csv.DictReader(open(f, newline=''))]
        if kind in ('fund', 'block') or (kind == 'rfund' and ARGS.rets != '4.74'):
            want = expected_rows(kind)
            if len(rows) != want:
                sys.exit(f'merge {kind}: {len(rows)} rows, {want} expected')
        write(rows, out / f'{kind}.csv')
        meta[f'rows_{kind}'] = len(rows)
    paths, series = [], []
    for f in sorted(glob.glob(f'{src}/*/paths.csv.gz')):
        with gzip.open(f, 'rt', newline='') as fh:
            paths += list(csv.DictReader(fh))
    for f in sorted(glob.glob(f'{src}/*/series.json')):
        series += json.load(open(f))
    if paths:
        with gzip.open(out / 'paths.csv.gz', 'wt', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(paths[0]))
            w.writeheader()
            w.writerows(paths)
        json.dump(series, open(out / 'series.json', 'w'))
        meta['rows_paths'] = len(paths)
    json.dump(meta, open(out / 'meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

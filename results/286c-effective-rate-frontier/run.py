"""286c: how far does a higher net effective rate on taxpayers speed the replacement of the nine? ANALYSIS ONLY: nothing under `model/` changes; the 268c driver (`results/268c-council-scenario/run.py`) is loaded as is.
The 268c council (G1, the 256c hold on the 272c D5_n10_m8 detector, the 266c order one tax at a time, smallest receipts first), situations a and b as in 268c, the first N of the 10,000 paths drawn at seed 20261118, scenario none.
Three things are added to 268c, all by arguments or run-time stand-ins (the 277c pattern), none by an edit:
  rate     lam, a multiplier on every rate of the schedule (259c: T = lam x tau(W / W_min) G; `council_two.core`'s `mu`, constant in time and over paths), is solved until the mean wealth-tax equivalent M2 of the short window is the target
           (1.0, 1.5, 2.0, 3.0, 4.0, 5.0 % of wealth); the shape tau_0 0.04, tau_m 0.9, k_ln 1 held, ratio 0.5 and also 0.25 and 1.0. Calibrated per situation and ratio on the calibration paths (M2 does not depend on the levy: the levy is exogenous
           to the households, 094r). A first version of this driver scaled tau_0 alone (run 47646448617): M2 is not monotone in tau_0 (a floor near 1.3, no schedule above about 4.8), so it could not set M2; `s1-tau0-route/` keeps its calibration.
  levy     `credited` (284c: `core/levy.py`, tau 4% of the market-cap gain, net of the inside holders' credit, zero in loss years) at the central tau, NOT scaled with the rate (the levy design is 284c and 285c);
           `constant` (the register's I-D7a 2.82% of GDP, 268c's levy) for comparison, at ratio 0.5 only. The credited route is `replace(ctx, levy={'tau': TAU_LEVY})` passed to `core_run` by a stand-in for `council_two.R`.
  phase two  I-D8p, the phase-two multiplier m: the parallel pace of 277c (the register's 0.1 divided by the six phase-one taxes), and m 0.5 and 1.0 (step m x a year).
Stages (from the repo root, NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/286c-effective-rate-frontier/run.py STAGE ..., on Actions only):
  checks   the neutral check: the 217c schedule (lam 1) with the constant levy reproduces 268c's success and fund failure on the same 1,000 paths (a at x 23.7, b at x 49.4); the same with `mu` an array of ones (the hook changes nothing);
           the credited levy's net mean is near 284c's 0.144% of GDP. A miss writes checks.json and stops the run.
  calib    lam for each (situation, ratio, target M2) on CALIB_PATHS paths: calib.json
  grid     every (situation, ratio, levy, target, phase-two pace) at every x of 268c's grid, GRID_PATHS paths: cells.jsonl (one row per cell, written as it finishes) and grid.json (the run record)
  all      checks, calib, grid (the study run)
  stage2   the cells of stage2_cells.json (written by stage 1: the three x nearest each 75% boundary, lam as calibrated) at STAGE2_PATHS paths by three seeds (SEED, SEED+1, SEED+2): cells2.jsonl, one row per cell and seed, and grid2.json
--smoke cuts the paths to 40 and the grids, to test the code."""
import sys, json, time, argparse, importlib.util, os, subprocess, multiprocessing as mp

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('stage', choices=('checks', 'calib', 'grid', 'all', 'stage2'))
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--expect-reproduction', action=argparse.BooleanOptionalAction, default=True, help='370c (gates inventory G22): on (the default), a mismatch with a stored number of an earlier brief stops the run, as before; off (--no-expect-reproduction), the difference is printed and the run goes on. In-run identities (a lever at 0 equals the default, and similar) always stop.')
ARGS = ap.parse_args()


def repro_stop(msg):
    """370c: a stored number of an earlier brief that this run does not reproduce. Stops the run only while --expect-reproduction is on (the default); otherwise prints the difference and returns. Identity checks never call this."""
    if ARGS.expect_reproduction:
        sys.exit(msg)
    print('REPRODUCTION DIFFERENCE (--no-expect-reproduction: the run goes on):', msg, flush=True)


if __name__ == '__main__':                                                         # not when another study loads this file
    print('370c: reproduction of stored numbers is', 'EXPECTED (a difference stops the run)' if ARGS.expect_reproduction else 'NOT EXPECTED (--no-expect-reproduction: a difference is printed and the run goes on)', flush=True)
_argv, sys.argv = sys.argv, ['x', 'checks'] + (['--smoke'] if ARGS.smoke else [])


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


cs = _load('run268', 'results/268c-council-scenario/run.py')
sys.argv = _argv
import numpy as np
from dataclasses import replace
from model_v3.core import burden as bd

ct, sw = cs.ct, cs.sw
SEED = 20261118
SM = ARGS.smoke
CALIB_PATHS = 40 if SM else 200
GRID_PATHS = 40 if SM else 200
STAGE2_PATHS = 40 if SM else 1_000
SEEDS = tuple(SEED + i for i in range(3))
CHECK_PATHS = 40 if SM else 1_000
TARGETS = (1.5, 3.0) if SM else (1.0, 1.5, 2.0, 3.0, 4.0, 5.0)                 # mean M2 in the short window, % of wealth a year (the brief lists six; its acceptance line says five)
RATIOS = (0.5, 1.0) if SM else (0.5, 0.25, 1.0)
XGRID = (10, 40) if SM else cs.GRID                                              # 268c's grid of x
P2 = ('par', 'm0.5', 'm1.0')
LEVIES = ('credited', 'constant')
TAU_LEVY = 0.04                                                                  # the central tau_0 of the levy (284c); the schedule's own tau_0 is scaled, the levy's is not
N_ONE = len(cs.ASC)                                                              # the six phase-one taxes
CALIB_X = 10.0                                                                   # the pace of the calibration runs: M2 of the short window does not depend on it to the precision wanted
LAM0 = 1.5                                                                       # M2 of the 217c schedule is about 1.5 (268c: 1.45 to 1.82), the first guess of lam is target / LAM0
TOL_M2 = 0.01                                                                    # relative: a calibration inside this is converged
SPEC0 = dict(cs.sw.SPEC)                                                         # the 217c schedule: tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5
STORED = {'a': dict(x=23.7, political_failure=0.236, fund_failure=0.002), 'b': dict(x=49.4, political_failure=0.193, fund_failure=0.0)}   # 268c stats_side.csv, council, none, 1,000 paths (3 decimals)
LEVY_NET_284C = 0.144                                                            # 284c size report: the mean net credited levy, % of GDP, first 1,000 paths


class _Rows:
    """Stands in for `fund_switches` inside council_two.core only: adds EXTRA to the fund rows (I-D8p, the phase-two multiplier). Every other attribute is the module's (277c)."""
    EXTRA = {}

    def __init__(self, mod):
        self._m = mod

    def __getattr__(self, k):
        return getattr(self._m, k)

    def setting(self, mode='off', replacement=(), rows=None):
        return self._m.setting(mode, replacement, {**(rows or {}), **self.EXTRA})


class _Runner:
    """Stands in for the runner module inside council_two.core only: `core_run` gets the credited levy in the run's context when LEVY['cfg'] is set; nothing else changes."""
    LEVY = {'cfg': None}

    def __init__(self, mod):
        self._m = mod

    def __getattr__(self, k):
        return getattr(self._m, k)

    def core_run(self, ctx, *a, **k):
        cfg = _Runner.LEVY['cfg']
        return self._m.core_run(ctx if cfg is None else replace(ctx, levy=cfg), *a, **k)


ct.fs = _Rows(ct.fs)
ct.R = _Runner(ct.R)


def p2_value(mode, ctx):
    """The I-D8p override for a phase-two pace."""
    if mode == 'par':
        return float(ctx.reg['I-D8p'].central) / N_ONE
    return float(mode[1:])


def spec_for(ratio):
    return dict(SPEC0, ratio=float(ratio))


def core(sit, n_paths, council, x, spec, levy, p2=None, lam=1.0, force_mu=False, seed=None):
    """One run on the first n_paths of the 10,000 drawn; levy 'credited' or 'constant'; p2 'par', 'm0.5', 'm1.0' or None (the register's I-D8p); lam the rate multiplier (1 passes no `mu`, as 268c, unless force_mu).
    `council_two`'s rate hook skips a call whose length is not a multiple of the paths and counts it in ODD: a count above 0 with lam not 1 means the multiplier was not applied, and the run raises."""
    ctx, th, gr, gd = cs.context(SEED if seed is None else seed, cs.N_ALL)
    cs.set_sit(sit, ctx)
    _Runner.LEVY['cfg'] = dict(tau=TAU_LEVY) if levy == 'credited' else None
    _Rows.EXTRA = {} if p2 is None else {'I-D8p': p2_value(p2, ctx)}
    mu = np.full((ct.T, n_paths), float(lam)) if (lam != 1.0 or force_mu) else None
    ct.ODD[0] = 0
    try:
        raw = ct.core(ctx, {**th, 'I-D7a': cs.LEVY}, gr[:, :n_paths], gd[:, :n_paths], x, council=dict(council), mu=mu, adv=None, spec=spec)
    finally:
        _Rows.EXTRA = {}
        _Runner.LEVY['cfg'] = None
    if mu is not None and ct.ODD[0]:
        raise RuntimeError(f'the rate multiplier was not applied in {ct.ODD[0]} calls (length not a multiple of the paths)')
    return raw, ct.HOOK[0]


def commit():
    return subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()


def pool_map(fn, jobs, unordered=False):
    if ARGS.workers > 1 and len(jobs) > 1:
        with mp.get_context('fork').Pool(ARGS.workers) as p:
            it = p.imap_unordered(fn, jobs, chunksize=1) if unordered else p.map(fn, jobs, chunksize=1)
            for r in it:
                yield r
    else:
        for j in jobs:
            yield fn(j)


def nm(v, f):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return float(f(v)) if v.size else None


def metrics(raw, hk):
    """Per-cell scalars: outcomes of the run and the burden of the short window (M2, M2b, the median payer, M2 by the top bands)."""
    r = raw.r
    rec = sw.per_path(r)
    pf, ff = np.asarray(rec['political_n']) > 0, np.asarray(rec['fund_fail']) > 0
    start = hk.start_year

    def years(phi):
        full = phi >= 1.0 - 1e-9
        has = full.any(axis=0) & (start > 0)
        return np.where(has, full.argmax(axis=0) + 1 - start + 1, np.nan)

    y6, y9 = years(hk.phi_group(hk.names[:6])), years(hk.phi_group(None))
    six_never, nine_never = ~np.isfinite(y6), ~np.isfinite(y9)
    fl, ok, P = raw.fl, raw.ok, len(pf)
    lo, hi = raw.lo['short'], raw.hi['short']
    gate = lambda v: np.where(ok, v, np.nan)
    m2 = bd.m2(fl, lo, hi)
    p75 = lambda y: (lambda v: None if not np.isfinite(v) else float(v))(np.percentile(np.where(np.isfinite(y), y, np.inf), 75, method='higher'))   # the 75th percentile over all paths, a path that never finishes counting as infinite: "within Y years in 75% of paths" is p75 <= Y
    out = dict(n_paths=int(P), success=float(1 - pf.mean()), political_failure=float(pf.mean()), fund_failure=float(ff.mean()), started=float((start > 0).mean()),
               six_never=float(six_never.mean()), nine_never=float(nine_never.mean()),
               six_done_nine_never=float((~six_never & nine_never).mean()),               # phase two binds
               years_six_median=nm(y6, np.median), years_nine_median=nm(y9, np.median), years_six_p75_all=p75(y6), years_nine_p75_all=p75(y9),
               years_nine_p10=nm(y9, lambda v: np.percentile(v, 10)), years_nine_p90=nm(y9, lambda v: np.percentile(v, 90)),
               M2_short=nm(gate(m2['overall']), np.mean), M2_D8_9=nm(gate(m2['D8_9']), np.mean), M2_D10=nm(gate(m2['D10']), np.mean),
               M2b_short=nm(gate(bd.m2b(fl, lo, hi)['overall']['mean']), np.mean),
               median_payer_p50=nm(gate(cs.median_payer(fl, lo, hi)), np.median), median_payer_mean=nm(gate(cs.median_payer(fl, lo, hi)), np.mean),
               growth_pct=float(100 * cs.C.growth(raw)))
    m1b = r.get('M1b')
    out['levy_net_mean_pct_gdp'] = None if m1b is None else float(np.asarray(m1b, float).mean())
    return out


# ---- the neutral check ------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def checks():
    res, bad = {}, []
    for sit, st in STORED.items():                                                # lam 1: the 217c schedule, the constant levy, 268c's x: the same paths, the same rule, so the same numbers
        raw, hk = core(sit, CHECK_PATHS, cs.COUNCIL, st['x'], spec_for(SPEC0['ratio']), 'constant')
        m = metrics(raw, hk)
        res[f'neutral_{sit}'] = dict(x=st['x'], stored_political_failure=st['political_failure'], stored_fund_failure=st['fund_failure'], political_failure=m['political_failure'], fund_failure=m['fund_failure'],
                                     ok=bool(abs(m['political_failure'] - st['political_failure']) < 6e-4 and abs(m['fund_failure'] - st['fund_failure']) < 6e-4))
        print('check', sit, res[f'neutral_{sit}'], flush=True)
        if not res[f'neutral_{sit}']['ok']:
            bad.append(f'neutral_{sit}')
    raw, hk = core('a', CHECK_PATHS, cs.COUNCIL, STORED['a']['x'], spec_for(SPEC0['ratio']), 'constant', force_mu=True)      # the hook with lam 1 changes nothing
    m = metrics(raw, hk)
    res['mu_ones_a'] = dict(x=STORED['a']['x'], political_failure=m['political_failure'], fund_failure=m['fund_failure'], same_as_neutral=bool(m['political_failure'] == res['neutral_a']['political_failure'] and m['fund_failure'] == res['neutral_a']['fund_failure']))
    print('check mu_ones_a', res['mu_ones_a'], flush=True)
    if not res['mu_ones_a']['same_as_neutral']:
        bad.append('mu_ones_a')
    raw, hk = core('a', CHECK_PATHS, cs.COUNCIL, STORED['a']['x'], spec_for(SPEC0['ratio']), 'credited')
    m = metrics(raw, hk)
    lv = m['levy_net_mean_pct_gdp']
    res['credited_a'] = dict(x=STORED['a']['x'], levy_net_mean_pct_gdp=lv, stored_284c=LEVY_NET_284C, success=m['success'], fund_failure=m['fund_failure'],
                             ok=bool(lv is not None and abs(lv - LEVY_NET_284C) < 0.03))
    print('check credited_a', res['credited_a'], flush=True)
    if not res['credited_a']['ok']:
        bad.append('credited_a')
    res['commit'], res['paths'], res['stop'] = commit(), CHECK_PATHS, bad
    json.dump(res, open(f'{ARGS.out}/checks.json', 'w'), indent=1)
    inv, rep = [b for b in bad if b == 'mu_ones_a'], [b for b in bad if b != 'mu_ones_a']          # mu_ones_a is an in-run identity (the hook with lam 1 changes nothing); the others compare with the stored values of 268c and 284c
    if not SM and inv:
        sys.exit(f'286c check: {inv} fail an in-run identity; stop (see checks.json)')
    if not SM and rep:
        repro_stop(f'286c check: {rep} do not reproduce the stored values (see checks.json)')


# ---- calibration of the rate ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def _calib(job):
    sit, ratio, target = job
    t0, lam, hist = time.time(), target / LAM0, []
    try:
        for it in range(8):
            raw, hk = core(sit, CALIB_PATHS, cs.COUNCIL, CALIB_X, spec_for(ratio), 'constant', lam=lam)
            m2 = metrics(raw, hk)['M2_short']
            hist.append((lam, m2))
            if m2 is None or not np.isfinite(m2) or m2 <= 0:
                raise ValueError(f'M2 not finite at lam {lam:.4f}')
            if abs(m2 - target) <= TOL_M2 * target:
                break
            lam = lam * target / m2                                              # M2 is close to proportional to lam: the fixed-point step
        status = 'converged' if abs(hist[-1][1] - target) <= TOL_M2 * target else 'not_converged'
        res = dict(sit=sit, ratio=ratio, target=target, lam=float(hist[-1][0]), M2=float(hist[-1][1]), iterations=len(hist), status=status, history=[[float(a), None if b is None else float(b)] for a, b in hist])
    except Exception as e:                                                      # a multiplier that cannot be built is a result, not a crash
        res = dict(sit=sit, ratio=ratio, target=target, lam=None, M2=None, iterations=len(hist), status='unbuildable', error=f'{type(e).__name__}: {str(e)[:200]}',
                   history=[[float(a), None if b is None else float(b)] for a, b in hist])
    res['wall_s'] = round(time.time() - t0)
    print('calib', sit, ratio, target, res['status'], res.get('lam'), res.get('M2'), flush=True)
    return res


def calib():
    cs.context(SEED, cs.N_ALL)                                                   # build the draw once, before the fork
    jobs = [(s, r, t) for s in cs.SIT for r in RATIOS for t in TARGETS]
    out = {f'{r["sit"]}|{r["ratio"]}|{r["target"]}': r for r in pool_map(_calib, jobs)}
    json.dump(out, open(f'{ARGS.out}/calib.json', 'w'), indent=1)
    return out


# ---- the grid ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def _cell(job):
    sit, ratio, levy, target, p2, x, lam = job
    t0 = time.time()
    row = dict(sit=sit, ratio=ratio, levy=levy, target_M2=target, p2=p2, x=float(x), lam=lam)
    try:
        raw, hk = core(sit, GRID_PATHS, cs.COUNCIL, float(x), spec_for(ratio), levy, p2, lam=lam)
        row.update(metrics(raw, hk))
        row['error'] = None
    except Exception as e:
        row['error'] = f'{type(e).__name__}: {str(e)[:200]}'
    row['wall_s'] = round(time.time() - t0, 1)
    print('cell', sit, ratio, levy, target, p2, f'x {x:g}', 'success', row.get('success'), row['error'] or '', flush=True)
    return row


def grid(cal):
    ctx = cs.context(SEED, cs.N_ALL)[0]
    jobs, skipped = [], []
    for sit in cs.SIT:
        for ratio in RATIOS:
            for target in TARGETS:
                c = cal.get(f'{sit}|{ratio}|{target}')
                if c is None or c['lam'] is None:
                    skipped.append(f'{sit}|{ratio}|{target}')
                    continue
                for levy in LEVIES:
                    if levy == 'constant' and ratio != 0.5:
                        continue
                    for p2 in P2:
                        for x in XGRID:
                            jobs.append((sit, ratio, levy, target, p2, x, c['lam']))
    t0, n = time.time(), 0
    with open(f'{ARGS.out}/cells.jsonl', 'w') as f:
        for row in pool_map(_cell, jobs, unordered=True):
            f.write(json.dumps(row) + '\n')
            f.flush()
            n += 1
    json.dump(dict(brief='286c', commit=commit(), seed=SEED, paths=[0, GRID_PATHS], draw=cs.N_ALL, targets=list(TARGETS), ratios=list(RATIOS), x_grid=list(XGRID), phase_two=list(P2), levies=list(LEVIES),
                   tau_levy=TAU_LEVY, shape=SPEC0, calib_paths=CALIB_PATHS, calib_x=CALIB_X, cells=n, skipped_unbuildable=skipped, phase_two_values={p: p2_value(p, ctx) for p in P2},
                   situations=list(cs.SIT), wall_s=round(time.time() - t0)), open(f'{ARGS.out}/grid.json', 'w'), indent=1)


# ---- stage 2 ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def _cell2(job):
    sit, ratio, levy, target, p2, x, lam, seed = job
    t0 = time.time()
    row = dict(sit=sit, ratio=ratio, levy=levy, target_M2=target, p2=p2, x=float(x), lam=lam, seed=seed)
    try:
        raw, hk = core(sit, STAGE2_PATHS, cs.COUNCIL, float(x), spec_for(ratio), levy, p2, lam=lam, seed=seed)
        row.update(metrics(raw, hk))
        row['error'] = None
    except Exception as e:
        row['error'] = f'{type(e).__name__}: {str(e)[:200]}'
    row['wall_s'] = round(time.time() - t0, 1)
    print('cell2', sit, ratio, levy, target, p2, f'x {x:g}', 'seed', seed, 'success', row.get('success'), row['error'] or '', flush=True)
    return row


def stage2():
    here = os.path.dirname(os.path.abspath(__file__))
    sets = json.load(open(os.path.join(here, 'stage2_cells.json')))
    for sd in SEEDS:
        cs.context(sd, cs.N_ALL)                                                 # the draws, before the fork
    jobs = [(c['sit'], c['ratio'], c['levy'], c['target_M2'], c['p2'], x, c['lam'], sd) for c in sets for x in c['x'] for sd in SEEDS]
    t0, n = time.time(), 0
    with open(f'{ARGS.out}/cells2.jsonl', 'w') as f:
        for row in pool_map(_cell2, jobs, unordered=True):
            f.write(json.dumps(row) + '\n')
            f.flush()
            n += 1
    json.dump(dict(brief='286c', stage=2, commit=commit(), seeds=list(SEEDS), paths=[0, STAGE2_PATHS], draw=cs.N_ALL, cell_sets=len(sets), cells=n, tau_levy=TAU_LEVY, shape=SPEC0,
                   stage1_input='results/286c-effective-rate-frontier/stage2_cells.json (stage 1, run 47648930696, commit 320b221)', wall_s=round(time.time() - t0)), open(f'{ARGS.out}/grid2.json', 'w'), indent=1)


if __name__ == '__main__':
    os.makedirs(ARGS.out, exist_ok=True)
    cal = None
    if ARGS.stage == 'stage2':
        stage2()
        sys.exit(0)
    if ARGS.stage in ('checks', 'all'):
        checks()
    if ARGS.stage in ('calib', 'grid', 'all'):
        cal = calib() if ARGS.stage in ('calib', 'all') else json.load(open(f'{ARGS.out}/calib.json'))
    if ARGS.stage in ('grid', 'all'):
        grid(cal)

"""306c: what sets the pace of replacement, and which levers shorten it. ANALYSIS ONLY: nothing under `model/` changes.
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/306c-pace-of-replacement/run.py all --workers 4 --out out    (--smoke: tiny sizes)

Base cell: the 268c council (G1 plus the 256c stall hold with the 272c D5 detector, ascending order), household arm, the constant levy of 2.82% of GDP, 268c's own pace x_used (23.7 a, 49.4 b),
central schedule, end threshold ratio 0.5 (GBP 150,000), scenario none, situations a and b, 300 years (295c's `horizon_years` route: the first 100 rows are the 100-year paths).
Every cell: three seeds (20261118, 20261125, 20261201) of 200 paths. Per cell and seed the record holds the per-path arrays the tables read (years to replace the six and the nine from the start year and as a
calendar year, never = null; political and fund failure; paused years; the relief R = M1a + M1b + M1c and the take M1a + M1b against the revenue to replace, by decade) -> cells.jsonl.
Stages:
  neutral  (first, forked) the base cell at horizon 100 on the first 1,000 paths against 268c's stored counts (political 236 and 2 fund failures in a; 193 and 0 in b); a difference stops the run
  all      base, then one lever at a time (pace x, levy, schedule ceiling of 294c, threshold, asset return, running cost `o`), then the combination grid (x x ceiling x levy)
Levers (each changes one thing about the base cell):
  x       pace 10, 20, 40, 80 (and 100 in the combination grid)
  levy    tranche net N 0, 1, 2, 3 (K = N / 6.09, 301c) instead of the constant 2.82
  ceil    294c's ceiling schedules at tau_m 1.0, 1.25 and 1.5 (stored `ceiling2.csv`: tau_0, threshold ratio, k_ln; tau_m above 1 as tau_m 1 with tau_0 / tau_m and a constant mu = tau_m, as 294c)
  thr     the end threshold ratio 0.25, 1.0, 2.0 and 299c's two extreme descending paths (GBP 10m over 100 years and GBP 1m over 20 years, log-linear)
  ret     the drawn asset returns shifted by -1 and +1 percentage point a year (wealth and fund; the register's mean is not changed)
  cost    the fund's running cost `o` 0 and 40 basis points (20 is the base); 304c's rule is not on main and is not built here
"""
import sys, os, json, time, argparse, csv, importlib.util, multiprocessing as mp, subprocess
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('stage', choices=('all',))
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
_argv = sys.argv
sys.argv = ['x', '--stage', 'checks']


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


lt = _load('lt306', 'results/293c-corporate-levy-tranche/run.py')                     # 293c's driver (tranche levy), which loads 268c's
cs = lt.m
sys.argv = _argv
import numpy as np

ct, sw = cs.ct, cs.sw
SM = ARGS.smoke
H = 120 if SM else 300
N_PATHS = 20 if SM else 200
SEEDS = (20261118,) if SM else (20261118, 20261125, 20261201)
XU = {'a': 23.7, 'b': 49.4}                                                       # 268c's x_used (results/268c-council-scenario/solve_{a,b}_20261118.json)
NET_PER_K = 6.09                                                                  # 293c's mean unit levy: net levy = K x 6.09 % of GDP
SPEC0 = dict(sw.SPEC)
END_GBP, HOUSE = 150_000.0, 300_000.0
STORED = {'a': (236, 2), 'b': (193, 0)}                                           # 268c's first 1,000 paths at x_used, scenario none: (political failures, fund failures)
CEIL = {}                                                                         # (sit, tau_m) -> (tau_0, ratio, k_ln), from 294c's stored ceilings
for f_, tm_keys in (('results/294c-relaxed-cap/stage2-run47671677247/ceiling2.csv', (1.0,)), ('results/294c-relaxed-cap/stage3-run47700724647/b/ceiling2.csv', (1.25, 1.5))):
    for r_ in csv.DictReader(open(f_)):
        if round(float(r_['tau_m']), 2) in tm_keys:
            CEIL[r_['sit'], round(float(r_['tau_m']), 2)] = (float(r_['tau_0']), float(r_['ratio']), float(r_['k_ln']))


def thr_path(start_gbp, years):
    return dict(path='descending', w_start=start_gbp / END_GBP, years=years, shape='log_linear')


def cell(sit, lever='base', val=None, **kw):
    """A cell: the base with the changes in kw (x, levy_N, ceil, ratio, thr, dret, o)."""
    c = dict(sit=sit, lever=lever, val=val, x=XU[sit], levy_N=None, ceil=None, ratio=None, thr=None, dret=0.0, o=20.0)
    c.update(kw)
    return c


def cells():
    out = []
    for sit in ('a', 'b'):
        out.append(cell(sit))
        for x in ((10, 40) if SM else (10, 20, 40, 80)):
            out.append(cell(sit, 'x', x, x=float(x)))
        for n in ((0, 3) if SM else (0, 1, 2, 3)):
            out.append(cell(sit, 'levy', n, levy_N=float(n)))
        for tm in ((1.25,) if SM else (1.0, 1.25, 1.5)):
            out.append(cell(sit, 'ceil', tm, ceil=tm))
        for r in ((0.25,) if SM else (0.25, 1.0, 2.0)):
            out.append(cell(sit, 'thr', f'end {r * HOUSE / 1000:g}k', ratio=r))
        for nm, st, yr in ((('w1m_n20', 1e6, 20),) if SM else (('w10m_n100', 10e6, 100), ('w1m_n20', 1e6, 20))):
            out.append(cell(sit, 'thr', nm, thr=thr_path(st, yr)))
        for d in ((1.0,) if SM else (-1.0, 1.0)):
            out.append(cell(sit, 'ret', d, dret=d))
        for o in ((0.0,) if SM else (0.0, 40.0)):
            out.append(cell(sit, 'cost', o, o=o))
        for x in ((40,) if SM else (40, 80, 100)):                                # the combination grid
            for ce in (None, 1.25):
                for ln in (None, 3.0):
                    out.append(cell(sit, 'combo', f'x{x}|{"ceil1.25" if ce else "base"}|{"N3" if ln else "const"}', x=float(x), ceil=ce, levy_N=ln))
    return out


def build_spec(c):
    """(spec, mu) of the cell's schedule: the central one, a changed end-threshold ratio, or 294c's ceiling (tau_m above 1: tau_m 1, tau_0 / tau_m and the constant mu = tau_m)."""
    if c['ceil']:
        t0, ra, k = CEIL[c['sit'], round(c['ceil'], 2)]
        tm = float(c['ceil'])
        return (dict(SPEC0, tau_0=t0, tau_m=tm, ratio=ra, k_ln=k), None) if tm <= 1.0 + 1e-12 else (dict(SPEC0, tau_0=t0 / tm, tau_m=1.0, ratio=ra, k_ln=k), tm)
    if c['ratio']:
        return dict(SPEC0, ratio=float(c['ratio'])), None
    return None, None


def run_cell(c, seed, n=N_PATHS, horizon=None):
    """One council run on the first n of the 10,000 paths of `seed`. Returns (raw, hook)."""
    hz = horizon or H
    ctx0, th, gr, gd = cs.context(seed, cs.N_ALL)
    cs.set_sit(c['sit'], ctx0)
    gr_, gd_ = gr[:hz, :n] + c['dret'] / 100.0, gd[:hz, :n]
    kw = {}
    if c['levy_N'] is None:
        th2, ctx = {**th, 'I-D7a': cs.LEVY}, ctx0
    else:
        ls = dict(levy='tranche', K=c['levy_N'] / NET_PER_K)
        th2, ctx = lt.theta_for(ls, th), replace(ctx0, levy=lt.levy_cfg(ls))
    if c['thr']:
        ctx = replace(ctx, thr=c['thr'])
    spec, mu = build_spec(c)
    if spec is not None:
        kw['spec'] = spec
    if mu is not None:
        kw['mu'] = np.full((hz, n), float(mu))
    ct.ODD[0] = 0
    raw = ct.core(ctx, th2, gr_, gd_, c['x'], rows=hz, council=dict(cs.COUNCIL), adv=None, o=c['o'], **kw)
    if mu is not None and ct.ODD[0]:
        raise RuntimeError(f'the rate multiplier was not applied in {ct.ODD[0]} calls')
    return raw, ct.HOOK[0]


def dec(a):
    """(years, P) -> (years // 10, P) decade means."""
    a = np.asarray(a, float)
    k = a.shape[0] // 10
    return a[:k * 10].reshape(k, 10, -1).mean(axis=1)


def jl(v):
    v = np.asarray(v, float)
    return [None if not np.isfinite(z) else round(float(z), 4) for z in v]


def record(raw, hk, c, seed):
    """The per-path arrays of one run (lists of P)."""
    r, f, run = raw.r, raw.r['fund'], raw.run
    gdp = np.asarray(r['gdp'])
    start = np.asarray(hk.start_year)
    six, nine = hk.phi_group(hk.names[:6]), hk.phi_group(None)

    def years(phi):
        full = phi >= 1.0 - 1e-9
        has = full.any(axis=0) & (start > 0)
        t = full.argmax(axis=0) + 1
        return np.where(has, t - start + 1, np.nan), np.where(has, t, np.nan)

    y6, c6 = years(six)
    y9, c9 = years(nine)
    take = np.asarray(r['M1a']) + np.asarray(r['M1b'])
    relief = take + np.asarray(r['M1c'])
    r6, r9 = float(hk.pct[:6].sum()), float(hk.pct.sum())
    wf = np.asarray(run['wbase']) / gdp                                           # payers' wealth over GDP, (T, P)
    a, b = wf[:3].mean(axis=0), wf[-10:].mean(axis=0)
    ok = (a > 0) & (b > 0)
    pol, fund = np.asarray(f['political_n']), np.asarray(f['insolvent_year'])
    paused = (np.asarray(hk.PAUSED) & np.asarray(hk.STARTED)).sum(axis=0)
    held = (np.asarray(hk.ACT, bool) & np.asarray(hk.STARTED)).sum(axis=0) if hasattr(hk, 'ACT') else np.zeros_like(paused)      # years the council's stall hold (256c) is active after the start
    rec = dict(cell=c, seed=seed, n=int(gdp.shape[1]), rows=int(gdp.shape[0]), R6=r6, R9=r9,
               y6=jl(y6), c6=jl(c6), y9=jl(y9), c9=jl(c9), start=jl(start), pol_years=jl(pol), insolvent=jl(fund), paused=jl(paused), held=jl(held), x=float(c['x']),
               relief_max6=jl(dec(relief).max(axis=0) / r6), relief_max9=jl(dec(relief).max(axis=0) / r9), take_max6=jl(dec(take).max(axis=0) / r6), take_max9=jl(dec(take).max(axis=0) / r9),
               relief_last=jl(dec(relief)[-1]), take_last=jl(dec(take)[-1]), wf_growth_pct=jl(np.where(ok, 100 * ((np.where(ok, b, 1) / np.where(ok, a, 1)) ** (1.0 / (wf.shape[0] - 6.5)) - 1), np.nan)),
               replaced_six_end=jl(six[-1]), replaced_nine_end=jl(nine[-1]),
               gdp_growth_pct=float(100 * (np.mean(gdp[-1] / gdp[0]) ** (1.0 / (gdp.shape[0] - 1)) - 1)))
    return rec


def commit():
    try:
        return subprocess.check_output(['git', 'rev-parse', '--short=8', 'HEAD'], text=True).strip()
    except Exception:
        return 'unknown'


def job(item):
    c, seed = item
    t0 = time.time()
    try:
        raw, hk = run_cell(c, seed)
        rec = record(raw, hk, c, seed)
        rec['seconds'] = round(time.time() - t0, 1)
    except Exception as e:                                                       # a cell the base cannot build is recorded, not hidden
        import traceback
        rec = dict(cell=c, seed=seed, error=f'{type(e).__name__}: {str(e)[:300]}', trace=traceback.format_exc()[-600:])
        print('FAILED', c['sit'], c['lever'], c['val'], repr(e)[:200], flush=True)
    else:
        print('done', c['sit'], c['lever'], c['val'], seed, rec['seconds'], 's', flush=True)
    return rec


def neutral(out):
    """Base cell, horizon 100, first 1,000 paths, against 268c's stored counts. Runs in a child process (the draw is cached by horizon)."""
    cs.ARGS.horizon = 100
    res = {}
    for sit in ('a', 'b'):
        c = cell(sit)
        raw, hk = run_cell(c, 20261118, n=200 if SM else 1000, horizon=100)
        pol = int((np.asarray(raw.r['fund']['political_n']) > 0).sum())
        ff = int((np.asarray(sw.per_path(raw.r)['fund_fail']) > 0).sum())
        res[sit] = dict(political=pol, fund=ff, stored=STORED[sit], same=(pol, ff) == STORED[sit])
    json.dump(res, open(f'{out}/neutral.json', 'w'), indent=1)
    return res


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    t0 = time.time()
    p = mp.get_context('fork').Pool(1)
    res = p.apply(neutral, (ARGS.out,))
    p.close()
    print('neutral', res, flush=True)
    if not SM and not all(v['same'] for v in res.values()):
        repro_stop(f'306c: the base cell at 100 years does not reproduce 268c ({res})')
    cs.ARGS.horizon = H
    cs.CTX.clear()
    for sd in SEEDS:
        cs.context(sd, cs.N_ALL)                                                 # draw before the fork: workers share the pages
    items = [(c, sd) for c in cells() for sd in SEEDS]
    n = 0
    with mp.get_context('fork').Pool(max(1, ARGS.workers)) as pool, open(f'{ARGS.out}/cells.jsonl', 'w') as fh:
        for rec in pool.imap_unordered(job, items):
            fh.write(json.dumps(rec) + '\n')
            fh.flush()
            n += 1
    json.dump(dict(brief='306c', commit=commit(), seeds=list(SEEDS), paths=N_PATHS, horizon=H, cells=len(items), x_used=XU, ceil={f'{k[0]}|{k[1]}': v for k, v in CEIL.items()}, wall_s=round(time.time() - t0)),
              open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

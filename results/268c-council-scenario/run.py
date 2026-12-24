"""268c: the hypothetical governing council, combined test. ANALYSIS ONLY: nothing under `model/` changes.
The council: pace governor G1 plus the 256c stall hold (new steps held, target n 3 -> 4) with the 272c detector D5_n10_m8 (8 of the last 10 yearly five-year wealth-growth readings below 0.5%); the 266c order (one tax of the six at a time,
smallest receipts first, a step of x % of that tax's original receipts a year); phase two as now (parallel, m 0.1 x); levy 2.82% of GDP (register I-D7a) from year 1; no rate trim, no re-entry valve, lien settlement as now.
Because one tax moves at a time, x is NOT comparable with the x of the model's parallel rule: six taxes take 600 / x years scheduled, against 100 / x. `P0par` is the model's parallel passive rule at x / 6 (the same scheduled time for the six).
Situations: a 1.1% growth, net financial and pension reinvestment (255c, s 68.64%); b 2.1% growth, all four classes (255c code 4, +3.509 pp on every class; author 2026-12-05, the brief's "s about 98.2%" belongs to the other reading).
Household arm, `median_mid`, 217c schedule, n 3, p 0.75, o 20 bp, E0, seed 20261118. Paths are the first N of the 10,000 drawn at the seed, so every 1,000-path run is a subset of the full run's paths.
Stages (run from the repo root, NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/268c-council-scenario/run.py STAGE ...):
  checks              equality with the stored 266c and 272c rows (200 paths) and chunked = unchunked
  solve --sit a       the largest x with 75% political success under the council rule, scenario none, 1,000 paths (--seed for the second seed set), with a path bootstrap interval
  full  --sit a --chunk k   1,000 of the 10,000 paths: council, P0, G1, P0par in the scenarios none, A1 to A4 (needs solve_a_<seed>.json in --out)
  side  --sit a       1,000 paths: one lever removed at a time (none and A3), the levy at 0, 2.82 and 4% of GDP
  map   --sit a --seed S [--x X]   356c: the pace map, one row per x of the grid (or the one --x), 1,000 paths, scenario none, council rule; the row is printed as `ROW {json}` and written to map_<sit>_<seed>_<x>.json. Run it with the three
                      headline levers (--anchor external --lines cohort --promise backstop) and --horizon 300; the levers are off by default, so every other stage is byte for byte what it was
Merge and tables: merge.py. --smoke cuts the paths to 40 and the grid, to test the code."""
import sys, json, time, argparse, importlib.util, os, subprocess, multiprocessing as mp

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('stage', choices=('checks', 'solve', 'full', 'side', 'map'))
ap.add_argument('--sit', choices=('a', 'b'), default='a')
ap.add_argument('--chunk', type=int, default=0)
ap.add_argument('--seed', type=int, default=20261118)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--horizon', type=int, default=100, help='295c: years of every run, 100 (today) to 300; the first 100 rows of the paths are the 100-year paths')
ap.add_argument('--anchor', choices=('arm', 'external'), default='arm', help='356c, lever line_anchor (341c): arm = the arm\'s own line growth (default), external = the GDP index plus the situation\'s points')
ap.add_argument('--lines', choices=('persons', 'cohort'), default='persons', help='356c, lever line_growth (341c): persons (default) or cohort')
ap.add_argument('--promise', choices=('rule', 'backstop'), default='rule', help='356c, lever promise_regime (339c): rule (default) or the unlimited backstop')
ap.add_argument('--x', type=float, default=None, help='map stage: one x instead of the grid')
ARGS = ap.parse_args()
_argv, sys.argv = sys.argv, ['x']


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


st = _load('st', 'results/256c-council-stall/stall.py')                     # one copy only: it loads the 253c driver (council hook) and the 254c reinvestment wrapper, and patches in A3 and A4
sys.argv = _argv
import numpy as np
from dataclasses import replace
from model_v3.core import burden as bd, support as su, waterfall as wf
from model_v3.runner import runner as R

ct, C, sw, s4 = st.ct, st.C, st.ct.sw, st.ct.s4
TOL, T = ct.TOL, ct.T
SEED2 = 20261125
N_ALL, CHUNK = (40, 20) if ARGS.smoke else (10_000, 1_000)
N_SIDE = 40 if ARGS.smoke else 1_000
LINE = 0.75
GRID = (10, 40) if ARGS.smoke else (5, 10, 15, 20, 25, 30, 40, 60, 100)
ADVS = ('none', 'A1', 'A2', 'A3', 'A4')
ASC = ['iht', 'stamp_duties', 'cgt', 'business_rates', 'council_tax', 'corporation_tax']        # 266c: smallest receipts first
SIT = {'a': dict(label='1.1% growth, net financial and pension', fp=68.63866446927624, all=0.0, target=0.011, welfare='g11'),
       'b': dict(label='2.1% growth, all four classes', fp=0.0, all=0.03508876695613294, target=0.021, welfare='g21')}
CLS4 = ('property', 'net_financial', 'physical', 'pension')
HOLD = dict(lo=0.0, hi=0.0, run=3, nraise=1.0)                          # the 256c hold and n raise; the flag comes from the detector (272c S1X)
DET = dict(n=10, m=8, lo=0.005)                                         # D5_n10_m8
G1 = ct.G1C
COUNCIL = dict(g1=G1, s1=HOLD, det=DET, order=ASC)
LEVY = 2.82
IT_PCT = 10.6                                                           # income tax receipts, % of GDP, year 1 (the model pack, 260c)
DEC = tuple(range(10, 101, 10))
# case: (council settings, x divisor, levy)
CASES = {'council': (COUNCIL, 1, LEVY), 'P0': (dict(order=ASC), 1, LEVY), 'G1': (dict(g1=G1, order=ASC), 1, LEVY), 'P0par': ({}, 6, LEVY)}
SIDE = {'council': (COUNCIL, 1, LEVY),
        'no_g1': (dict(s1=HOLD, det=DET, order=ASC), 1, LEVY),
        'no_hold': (dict(g1=G1, order=ASC), 1, LEVY),
        'parallel_order': (dict(g1=G1, s1=HOLD, det=DET), 6, LEVY),
        'no_phase_two': (dict(COUNCIL, six_only=True), 1, LEVY),
        'levy_0': (COUNCIL, 1, 0.0),
        'levy_4': (COUNCIL, 1, 4.0)}


class Scenario(st.Stall):
    """The 256c stall council with the 266c order (`ro.Ordered`, one-at-a-time branch) and the 272c D5 detector (`detect.Detect`). No __init__: `Stall.__init__` reads its caller's frame."""
    row_by_row = True      # 491c, as Stall

    def _open(self, phi):
        op = super()._open(phi)
        n1 = self.spec['n_one']
        if self.cfg.get('six_only'):
            op = op.copy()
            op[n1:] = False
        order = self.cfg.get('order')
        if not order:
            return op
        out, taken = op.copy(), np.zeros(op.shape[1], bool)
        for n in order:
            i = self.names.index(n)
            out[i] = op[i] & ~taken
            taken |= op[i]
        return out

    def _detect(self, t):
        d = self.cfg.get('det')
        if d is None:
            return super()._detect(t)
        if '_gs' not in self.__dict__:                                  # five-year growth of R (three-year means), each year's value set in that year (491c: R fills row by row)
            self._gs = np.full(self.R.shape, np.nan)
        if t >= 7:
            a, b = self.R[t - 2:t + 1].mean(axis=0), self.R[t - 7:t - 4].mean(axis=0)
            ok = (a > 0) & (b > 0)
            self._gs[t] = np.where(ok, np.log(np.where(ok, a, 1.0) / np.where(ok, b, 1.0)) / 5, np.nan)
        win = self._gs[max(0, t - d['n'] + 1):t + 1]
        cnt = np.where(np.isnan(win), False, win < d['lo']).sum(axis=0)
        self.stall1 = self.sig5 = (cnt >= d['m']) & (t + 1 >= d['n'])


st.Stall = Scenario                                                     # patched2 puts `st.Stall` in the model's place for the run

CTX = {}
TRANCHE = None        # 359c: set by results/268c-council-scenario/pace_map_tranche.py: dict(levy=ctx levy config, theta=function th -> th, net=N, carry=bool); None (the default): the constant levy, every other stage as it was


def context(seed, n_draw):
    if (seed, n_draw) not in CTX:
        sw.SEED = seed
        CTX[seed, n_draw] = ctx4 = sw.setup('household', n_draw)
        if ARGS.horizon != 100:                                         # 295c: the same stream, longer: its first 100 rows are the 100-year paths (the AR(1) draws year by year)
            c, th = ctx4[0], ctx4[1]
            gr = sw.rt.ar1_paths(sw.rt.streams(seed)['tornado_crn'], th[sw.R.RET['mean']], th[sw.R.RET['sd']], th[sw.R.RET['phi']], ARGS.horizon, n_draw)
            CTX[seed, n_draw] = (c, th, gr, np.full(gr.shape, c.gdp_g))
        C.MODE['y'] = float(CTX[seed, n_draw][0].arm['inputs']['yreg']['mid'])
    return CTX[seed, n_draw]


def set_sit(sit, ctx):
    ct.DELTA.clear()
    C.set_s(SIT[sit]['fp'], ctx)
    if SIT[sit]['all']:
        ct.DELTA.update({k: SIT[sit]['all'] for k in CLS4})


def headline(sit, ctx):
    """356c: the three levers of the headline setting, set from the command line (341c line_anchor, line_growth; 339c promise_regime). All three at their defaults: ctx comes back unchanged (the committed solves reproduce)."""
    if (ARGS.anchor, ARGS.lines, ARGS.promise) == ('arm', 'persons', 'rule'):
        return ctx
    return replace(ctx, anchor=None if ARGS.anchor == 'arm' else SIT[sit]['target'], lines=ARGS.lines, regime=wf.regime({'promise_regime': ARGS.promise}))


def core(sit, a, b, council, x, adv='none', levy=LEVY, seed=20261118, n_draw=None):
    """One run on the paths a to b - 1 of the draw."""
    ctx, th, gr, gd = context(seed, n_draw or N_ALL)
    set_sit(sit, ctx)
    ctx = headline(sit, ctx)
    if TRANCHE:
        ctx, th, council = replace(ctx, levy=TRANCHE['levy']), TRANCHE['theta'](th), dict(council, carry=True) if TRANCHE['carry'] else council
    raw = ct.core(ctx, th if TRANCHE else {**th, 'I-D7a': levy}, gr[:, a:b], gd[:, a:b], x, rows=ARGS.horizon, council=dict(council), adv=None if adv == 'none' else adv)
    return raw, ct.HOOK[0]


def wmedian(v, w, m):
    """Weighted median over the first axis (260c); nan where nothing is in the mask."""
    v = np.where(m, v, np.inf)
    o = np.argsort(v, axis=0)
    vs, ws = np.take_along_axis(v, o, 0), np.take_along_axis(np.where(m, w, 0.0), o, 0)
    cw = np.cumsum(ws, axis=0)
    i = (cw >= 0.5 * cw[-1][None, :]).argmax(axis=0)
    return np.where(cw[-1] > 0, vs[i, np.arange(v.shape[1])], np.nan)


def median_payer(fl, lo, hi):
    """The median payer's net WDT in life as % of start-of-year wealth over the window, per path (260c)."""
    net = bd._net(fl, True)
    Tn, n, P = net.shape
    m = bd._window(Tn, lo, hi, P)[:, None, :] & (net > 0) & (fl['w0'] > 0)
    r = np.where(fl['w0'] > 0, net / np.where(fl['w0'] > 0, fl['w0'], 1.0), 0.0)
    w = np.broadcast_to(fl['wt'][None, :, None], net.shape)
    return 100.0 * wmedian(r.reshape(Tn * n, P), w.reshape(Tn * n, P), m.reshape(Tn * n, P))


def collect(raw, hk, ctx):
    """Per-path arrays of one run: (P,) or (10, P) by decade. L, L/L*, replaced shares and D are year-end values at years 10 to 100; receipts and burdens are over the decade ending there."""
    r, f = raw.r, raw.r['fund']
    rec = sw.per_path(r)
    ns, fail, _, _ = s4.size4(raw)
    L, Lt, gdp = np.asarray(f['L']), np.asarray(f['L_target']), np.asarray(r['gdp'])
    P = L.shape[1]
    idx = [d - 1 for d in DEC]
    six = hk.names[:6]
    phi6, phi9 = hk.phi_group(six), hk.phi_group(None)
    start = hk.start_year

    def years(phi, from_start):
        full = phi >= 1.0 - 1e-9
        has = full.any(axis=0) & (start > 0)
        t = full.argmax(axis=0) + 1
        return np.where(has, t - start + 1 if from_start else t, np.nan)

    dmean = lambda a: np.stack([np.asarray(a)[d - 10:d].mean(axis=0) for d in DEC])
    out = dict(political_failure=np.asarray(rec['political_n']) > 0, fund_failure=rec['fund_fail'] > 0, started=start > 0,
               years_six=years(phi6, True), years_nine=years(phi9, True), calendar_year_six=years(phi6, False), calendar_year_nine=years(phi9, False),
               L_pct_gdp=(100.0 * L / gdp)[idx], L_over_Lstar=np.where(Lt > TOL, L / np.where(Lt > TOL, Lt, 1.0), np.nan)[idx],
               replaced_six=phi6[idx], replaced_nine=phi9[idx], D_pct_gdp=np.asarray(r['M1d'])[idx], receipts_pct_gdp=dmean(r['M1a']),
               receipts_x_income_tax=dmean(r['M1a']) / IT_PCT, replaced_x_income_tax=dmean(r['M1d']) / IT_PCT,
               hold_share=hk.ACT.mean(axis=0))
    for k in s4.NAMES:
        out['P14_' + k] = np.where(fail, ns[k], np.nan) if k == 'first_unmet_year' else ns[k]
    fl, ok = raw.fl, raw.ok
    for k, v in (('M2', []), ('M2b', []), ('median_payer', [])):
        out[k] = v
    for d in DEC:
        lo, hi = np.full(P, d - 9), np.full(P, d)
        out['M2'].append(bd.m2(fl, lo, hi)['overall'])
        out['M2b'].append(bd.m2b(fl, lo, hi)['overall']['mean'])
        out['median_payer'].append(median_payer(fl, lo, hi))
    for k in ('M2', 'M2b', 'median_payer'):
        out[k] = np.stack(out[k])
    gate = lambda v: np.where(ok, v, np.nan)
    out['M2_short'] = gate(bd.m2(fl, raw.lo['short'], raw.hi['short'])['overall'])
    out['M2b_short'] = gate(bd.m2b(fl, raw.lo['short'], raw.hi['short'])['overall']['mean'])
    out['median_payer_short'] = gate(median_payer(fl, raw.lo['short'], raw.hi['short']))
    bill, income = raw.base.income_deciles['total_tax'], raw.base.income_deciles['gross_income']          # 273c: the non-payers' saving from retired taxes (M4b by decile D1 to D7, M4c pounds a month)
    for yr in (30, 50, 100):
        m4 = bd.m4(r['P5'], np.full(P, yr), raw.inc, bill, income)['M4b']
        for i, dec in enumerate(bd.DECILES[:7]):
            out[f'M4b_y{yr}_{dec}'] = m4[dec]
        for p, v in bd.m4c(m4, income).items():
            out[f'M4c_y{yr}_{p}'] = v
    rw = np.asarray(r['M1a']) / (np.asarray(raw.run['wbase']) / gdp)       # receipts as % of payer wealth: the revenue level of 271c (m2_proxy's definition)
    out['revenue_pct_wealth'] = rw.mean(axis=0)
    wg = np.asarray(raw.run['wbase']) / gdp
    a, b = wg[:10].mean(axis=0), wg[-10:].mean(axis=0)
    out['wealth_growth_pct'] = 100.0 * np.where((a > 0) & (b > 0), np.log(np.where(b > 0, b, 1.0) / np.where(a > 0, a, 1.0)) / (len(wg) - 10.0), np.nan)
    return {k: np.asarray(v, np.float32) for k, v in out.items()}


def pool(fn, jobs):
    if ARGS.workers > 1 and len(jobs) > 1:
        with mp.get_context('fork').Pool(ARGS.workers) as p:
            return p.map(fn, jobs, chunksize=1)
    return [fn(j) for j in jobs]


# ---- the pace solve ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def _ok_at(job):
    sit, x, seed, case = job
    cfg, div, levy = SIDE[case]
    raw, _ = core(sit, 0, N_SIDE, cfg, x / div, levy=levy, seed=seed)
    ok = np.asarray(raw.r['fund']['political_n']) == 0
    print('solve', sit, case, 'x', x, 'success', float(ok.mean()), flush=True)
    return x, ok


def crossing(xs, succ):
    """The first x at which success falls under the line, linear between grid points; None below the grid, inf above it."""
    if succ[0] < LINE:
        return None
    for i in range(1, len(xs)):
        if succ[i] < LINE:
            return xs[i - 1] + (succ[i - 1] - LINE) / (succ[i - 1] - succ[i]) * (xs[i] - xs[i - 1])
    return float('inf')


def solve():
    sit, seed = ARGS.sit, ARGS.seed
    context(seed, N_ALL)
    got = dict(pool(_ok_at, [(sit, x, seed, 'council') for x in GRID]))
    for _ in range(0 if ARGS.smoke else 3):                              # refine around the crossing
        xs = sorted(got)
        c = crossing(xs, [got[x].mean() for x in xs])
        if c is None or not np.isfinite(c) or round(c, 1) in got:
            break
        got.update(pool(_ok_at, [(sit, round(c, 1), seed, 'council')]))
    xs = sorted(got)
    M = np.stack([got[x] for x in xs])
    succ = M.mean(axis=1)
    c = crossing(xs, succ)
    rng = np.random.default_rng(1)
    boot = []
    for _ in range(1000):
        i = rng.integers(0, M.shape[1], M.shape[1])
        v = crossing(xs, M[:, i].mean(axis=1))
        boot.append(0.0 if v is None else v)
    lo, hi = np.percentile(boot, (2.5, 97.5), method='nearest')
    if c is None:
        status, x_use = 'below_grid', xs[0]
    elif not np.isfinite(c):
        status, x_use = 'above_grid', xs[-1]
    else:
        status = 'solved'
        x_use = float(np.floor(c * 10) / 10)                            # the largest tenth at or under the crossing
    fin = lambda v: None if not np.isfinite(v) else float(v)
    res = dict(sit=sit, seed=seed, paths=M.shape[1], status=status, x_star=None if c is None or not np.isfinite(c) else float(c), x_used=float(x_use), interval95=[fin(lo), fin(hi)],
               share_of_resamples_above_grid=float(np.mean(~np.isfinite(boot))), curve=[dict(x=float(x), success=float(s)) for x, s in zip(xs, succ)])
    json.dump(res, open(f'{ARGS.out}/solve_{sit}_{seed}.json', 'w'), indent=1)
    print(json.dumps(res), flush=True)


# ---- the full run and the side runs ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def x_used():
    return json.load(open(f'{ARGS.out}/solve_{ARGS.sit}_20261118.json'))['x_used']


def _run(job):
    tag, sit, a, b, cfg, x, adv, levy = job
    t0 = time.time()
    raw, hk = core(sit, a, b, cfg, x, adv, levy)
    res = collect(raw, hk, context(20261118, N_ALL)[0])
    print('done', tag, f'x {x:g}', adv, f'{time.time() - t0:.0f} s', flush=True)
    return tag, adv, res


def save(jobs, name, meta):
    res = pool(_run, jobs)
    np.savez_compressed(f'{ARGS.out}/{name}.npz', **{f'{tag}|{adv}|{k}': v for tag, adv, d in res for k, v in d.items()})
    meta['commit'] = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    json.dump(meta, open(f'{ARGS.out}/{name}.json', 'w'))


def full():
    sit, k = ARGS.sit, ARGS.chunk
    a, b, x = k * CHUNK, (k + 1) * CHUNK, x_used()
    context(20261118, N_ALL)
    jobs = [(c, sit, a, b, cfg, x / div, adv, levy) for c, (cfg, div, levy) in CASES.items() for adv in ADVS]
    save(jobs, f'full_{sit}_{k:02d}', dict(sit=sit, chunk=k, paths=[a, b], x=x, seed=20261118))


def side():
    sit, x = ARGS.sit, x_used()
    context(20261118, N_ALL)
    jobs = [(c, sit, 0, N_SIDE, cfg, x / div, adv, levy) for c, (cfg, div, levy) in SIDE.items() for adv in ('none', 'A3')]
    save(jobs, f'side_{sit}', dict(sit=sit, paths=[0, N_SIDE], x=x, seed=20261118))


# ---- 356c: the pace map ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
YR = 30                                                                  # the payer share and the bloc are read at year 30


def _q(v):
    v = np.asarray(v, float)
    f = v[np.isfinite(v)]
    return dict(median=float(np.median(f)), p10=float(np.percentile(f, 10)), p90=float(np.percentile(f, 90))) if f.size else dict(median=None, p10=None, p90=None)


def map_row(sit, seed, x):
    t0 = time.time()
    raw, hk = core(sit, 0, N_SIDE, COUNCIL, x, 'none', seed=seed)
    ctx, th = context(seed, N_ALL)[:2]
    r, f = raw.r, raw.r['fund']
    rec = sw.per_path(r)
    gdp, P = np.asarray(r['gdp'], float), np.asarray(f['L']).shape[1]
    start = hk.start_year

    def years(phi):
        full = phi >= 1.0 - 1e-9
        return np.where(full.any(axis=0) & (start > 0), full.argmax(axis=0) + 1 - start + 1, np.nan)

    row = dict(sit=sit, seed=seed, x=float(x), paths=int(P), horizon=int(ARGS.horizon), anchor=ARGS.anchor, lines=ARGS.lines, promise=ARGS.promise)
    for tag, phi in (('six', hk.phi_group(hk.names[:6])), ('nine', hk.phi_group(None))):
        y = years(phi)
        row[f'years_{tag}'] = _q(y)
        row[f'never_{tag}'] = float(np.mean(~np.isfinite(y)))
    row['political_failure'] = float((np.asarray(rec['political_n']) > 0).mean())
    row['fund_failure'] = float((rec['fund_fail'] > 0).mean())
    row['refund_unpaid'] = float((np.asarray(f['refund_unpaid_year']) > 0).any(axis=0).mean()) if np.asarray(f['refund_unpaid_year']).ndim == 2 else float((np.asarray(f['refund_unpaid_year']) > 0).mean())
    d, debt = (100 * np.asarray(f[k], float) / gdp for k in ('gov_draw', 'gov_debt'))
    hit = (np.asarray(f['gov_draw']) > 1e-12).any(axis=0)
    row['gov_share_paths'] = float(hit.mean())
    row['gov_peak_year'] = _q((d.argmax(axis=0) + 1)[hit]) if hit.any() else _q([])
    row['gov_total_pct_gdp'] = _q(d.sum(axis=0)[hit]) if hit.any() else _q([])
    row['gov_peak_claim_pct_gdp'] = _q(debt.max(axis=0)[hit]) if hit.any() else _q([])
    row['payer_share_y30'] = _q(np.asarray(raw.run['payers'], float)[YR - 1] / float(raw.run['adults_k']))
    base, fl = raw.base, raw.fl                                          # the bloc at year 30 (M16, as results/296c-beneficiary-bloc/run.py), the first YR rows only
    k = len(fl['wt']) // len(base.labels)
    hw = np.tile(base.households_k, k)
    hw = hw / hw.sum()
    pgbp = np.tile(base.adults_k / base.households_k, k)
    net = bd._net(fl, True)
    bill, income = base.income_deciles['total_tax'], base.income_deciles['gross_income']
    inc = bd.incidence(R.patched(ctx, th), list(hk.names), ctx.mp['parts'], ctx.mp['payer_taxes'])
    p0 = fl['payer0'][:YR] if np.ndim(fl['payer0']) >= 2 else fl['payer0']
    for tag, sl in (('six', slice(0, 6)), ('nine', slice(0, len(hk.names)))):
        parts = []
        for a in range(0, P, 100):
            w = 1e6 * net[:YR, :, a:a + 100] * pgbp[None, :, None] / fl['idx'][:YR, None, a:a + 100]
            parts.append(su.bloc(hk.PHI[:YR, sl, a:a + 100], inc[sl], bill, income, w, hw, p0))
        for key in ('share', 'half'):
            row[f'bloc_{key}_{tag}_y30'] = _q(np.concatenate([q[key] for q in parts], axis=1)[YR - 1])
    if TRANCHE:                                                          # 359c: the levy of the row, the pace carry, and the share of paths where the replacement ever starts
        row.update(levy='tranche', levy_net=TRANCHE['net'], carry=TRANCHE['carry'], started_share=float((start > 0).mean()))
    row['seconds'] = round(time.time() - t0)
    print('ROW', json.dumps(row), flush=True)
    return row


def map_stage():
    xs = [ARGS.x] if ARGS.x is not None else list(GRID)
    context(ARGS.seed, N_ALL)
    for x in xs:
        row = map_row(ARGS.sit, ARGS.seed, x)
        json.dump(row, open(f'{ARGS.out}/map_{ARGS.sit}_{ARGS.seed}_{x:g}.json', 'w'))


# ---- checks ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def checks():
    """1: the composed class gives the stored 272c D5_n10_m8 row (parallel, x 3, 1.1%) and the stored 266c rows (S-asc and par, no council); 2: two chunks equal one run; 3: realised growth of both situations."""
    out = {}
    set_n = 200
    d5 = dict(g1=G1, s1=HOLD, det=DET)
    for name, cfg, x in (('272c_D5_n10_m8_a_x3', d5, 3), ('266c_S-asc_a_x15', dict(order=ASC), 15), ('266c_par_a_x3', {}, 3)):
        raw, hk = core('a', 0, set_n, cfg, x, n_draw=set_n)
        c = collect(raw, hk, None)
        y = c['years_six']
        out[name] = dict(success=float(1 - c['political_failure'].mean()), fund_failure=float(c['fund_failure'].mean()), years_six_median=float(np.nanmedian(y)) if np.isfinite(y).any() else None,
                         phi6_y30_mean=float(c['replaced_six'][2].mean()), phi6_y30_median=float(np.median(c['replaced_six'][2])))
        print('check', name, out[name], flush=True)
    whole = collect(*core('a', 0, set_n, COUNCIL, 15, n_draw=set_n), None)
    parts = [collect(*core('a', i, i + set_n // 2, COUNCIL, 15, n_draw=set_n), None) for i in (0, set_n // 2)]
    diff = {k: float(np.nanmax(np.abs(v - np.concatenate([p[k] for p in parts], axis=-1)), initial=0.0)) for k, v in whole.items()}
    # Paths are not independent of their batch: the household walk has batch-wide branches (`if np.any(...)`), so a path's late-year receipts can differ with the other paths in the run. Report what that moves.
    join = {k: np.concatenate([p[k] for p in parts], axis=-1) for k in whole}
    out['chunked_vs_whole_paths_differing_over_1e-3'] = {k: int((np.abs(np.nan_to_num(v) - np.nan_to_num(join[k])) > 1e-3).reshape(-1, set_n).any(axis=0).sum()) for k, v in whole.items()
                                                         if np.nanmax(np.abs(v - join[k]), initial=0.0) > 1e-3}
    st4 = lambda v: np.array([np.nanpercentile(v, 10, axis=-1), np.nanmedian(v, axis=-1), np.nanmean(v, axis=-1), np.nanpercentile(v, 90, axis=-1)])
    out['chunked_vs_whole_max_abs_diff_of_p10_median_mean_p90'] = {k: float(np.nanmax(np.abs(st4(whole[k]) - st4(join[k])), initial=0.0)) for k in out['chunked_vs_whole_paths_differing_over_1e-3']}
    out['chunked_vs_whole_outcome_fields_differing'] = sum(int(not np.array_equal(whole[k], join[k], equal_nan=True)) for k in ('political_failure', 'fund_failure', 'years_six', 'years_nine', 'replaced_six', 'replaced_nine', 'D_pct_gdp', 'P14_unmet_years'))
    if not ARGS.smoke:
        c = collect(*core('a', 0, 1000, d5, 3, n_draw=1000), None)
        out['272c_stage2_D5_a_x3_none_1000paths'] = dict(success_pct=100 * float(1 - c['political_failure'].mean()), years_six_median=float(np.nanmedian(c['years_six'])), stored=dict(success_pct=95.6, years_six_median=44))
    for sit in SIT:
        raw, _ = core(sit, 0, set_n, {}, 5, n_draw=set_n)
        out[f'growth_{sit}_pct_a_year'] = 100 * C.growth(raw)
    json.dump(out, open(f'{ARGS.out}/checks.json', 'w'), indent=1)
    print(json.dumps(out, indent=1), flush=True)


if __name__ == '__main__':
    os.makedirs(ARGS.out, exist_ok=True)
    {'checks': checks, 'solve': solve, 'full': full, 'side': side, 'map': map_stage}[ARGS.stage]()

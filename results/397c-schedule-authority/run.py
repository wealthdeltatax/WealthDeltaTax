"""397c: the control authority of the tax schedule. READ-ONLY on 288c's driver: every cell is 288c's own `cell()` and `run_cell()` (results/292c-headline/run.py, through 385c's driver, imported, not changed), with the schedule of the
household arm changed through the `spec` the council core already takes (`council_two.core(..., spec=)`), so the schedule levers need no stored solve: the pace x is an input of a cell and the schedule enters the receipts M1a, the refunds and the payers.
The settings are run 8's (288c): situations a and b, the unreactive council, the tranche levy N1, fund A2 s 6 cap off, horizon 300, every effect 0; three seeds (20261118 to 20261120) of 1,000 paths a cell, pooled; x 10 (the reference), and for the curves the guru named (the default, the axis cells, the flat 0.2, the ramp, and the matched version of each) 294c's 75% line: the largest x of 5, 10, 20, 30, 40, 60 with at most 25% of 200 paths breaching.
A curve is one of: `logistic_ln` (tau_0, tau_m, k_ln, as run 8), or a curve by KNOTS (core/schedule.py `knots_function`: a rate at each multiple of the threshold, straight lines in ln(W / W_min), no steps): flat (one rate), ramp (tau_0 at the threshold rising
in ln W to tau_m at 1,000 times the threshold). The threshold is the end threshold of 385c (ratio = pounds / 300,000: 75k 0.25, 150k 0.5, 300k 1.0), fixed.
Units: kind `asbuilt` (the curve as written) and kind `matched` (the same curve scaled by s, tau_0 and tau_m x s, or every knot rate x s, so that the wealth-tax equivalent M2 is the target 1.0 or 1.5 % of wealth a year: s solved by secant on 200 paths over 60 years
(M2 reads the short window only and the household arm does not depend on the council: the smoke checks that 60 years give the same M2 as the full horizon)). A top effective rate above 1.0 (more than the whole gain) is run, as 294c did: the curve is built at a top rate of 1.0 and the excess is the constant multiplier `mu` (`council_two.core`'s `mu`), and the cell is
labelled `regime` redistribution (top rate above 1.0) or gains (the author, 2026-12-13: tau_m above 1 is explored).
Per cell: M2 (overall and by wealth band, as `burden.m2`), the share of households paying, relief (M1a + M1b + M1c, % of GDP) and the retired taxes M1d, the median time to replace the six and the nine, and 382c's three failure axes (385c's `path_features`).
Usage (Actions only): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/397c-schedule-authority/run.py --parts 4 --part 0 --workers 3 --out out [--smoke | --identity] [--list]"""
import sys, os, csv, json, time, argparse, importlib.util, multiprocessing as mp
ap = argparse.ArgumentParser()
ap.add_argument('--parts', type=int, default=4)
ap.add_argument('--part', type=int, default=0, help='0 to 3 the planned parts, 4 the tau_m axis beyond 1')
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='the identity checks, then 3 units of the part, 50 paths, 30 years, one seed: a check of the driver, not the study')
ap.add_argument('--identity', action='store_true', help='only the identity checks (default schedule equals run 8\'s cell; flat knots equal the logistic with tau_m = tau_0; 60 years give the same M2) at the size of the study')
ap.add_argument('--list', action='store_true', help='print the plan (units, weights, parts) and stop; no model is run')
ARGS = ap.parse_args()
if ARGS.workers < 0:
    ARGS.workers = max(1, (os.cpu_count() or 2) + ARGS.workers)
sys.path.insert(0, 'model')
_argv = sys.argv
sys.argv = ['x', '--parts', '4', '--part', '0', '--workers', '1'] + (['--smoke'] if ARGS.smoke else [])         # 385c's driver parses its own arguments at import and loads 288c's; its main() sits under __main__ and does not run
_s = importlib.util.spec_from_file_location('tg', 'results/385c-threshold-grid/run.py')
tg = importlib.util.module_from_spec(_s)
sys.modules['tg'] = tg
_s.loader.exec_module(tg)
sys.argv = _argv
hr, np = tg.hr, tg.np
from model_v3.core import burden as bd
from model_v3.core import schedule as sc
ct = hr.cs.ct

SMOKE = ARGS.smoke
REDO = ('matched|b|k_0.5|M2_1',)
SEED = 20261118
SEEDS = (SEED,) if SMOKE else (20261118, 20261119, 20261120)           # a cell pools three seeds of 1,000 paths (the guru, 2026-12-13); the solves use the first seed, 200 paths
XGRID = (5.0, 10.0, 20.0, 30.0, 40.0, 60.0)                            # the pace line: the largest x here with the breach share at most 25% (success at least 75%, 294c's line), on 200 paths of the first seed
LINE_SUCCESS = 0.75
CELL_N = 50 if SMOKE else 1000
SOLVE_N, SOLVE_H = (50 if SMOKE else 200), (30 if SMOKE else 60)
X = 10.0
HOUSE = 300_000.0
TARGETS = (1.0, 1.5)                                                   # M2, % of wealth a year: the range 286c could build
TOL_M2 = 1e-3                                                          # relative
RAMP_TOP = 1000.0                                                      # multiples of the threshold at which the ramp reaches tau_m
TAU0, TAUM, K_LN, END = 0.04, 0.9, 1.0, 150_000                        # the default: run 8's schedule (levers.json axes; `council_two`'s 217c schedule)
tg.SEEDS3 = SEEDS                                                    # cell_row writes `seeds` from it
SCHED = {}                                                             # the schedule the next cores run with (set per unit, in the process that runs it)
MU = [1.0]                                                             # the constant multiplier of the next cores (the excess of a top rate above 1.0), 1.0: none
_core0 = ct.core


def _core(*a, spec=None, **k):
    mu = np.full(a[2].shape, MU[0]) if MU[0] != 1.0 else None          # a[2] is the growth array (rows, P): the horizon of the cell, not council_two's T of 100
    return _core0(*a, **k, mu=mu, spec=dict(spec or hr.cs.sw.SPEC, **SCHED))


ct.core = _core
_kf0 = sc.knots_function


def _kf(knots, W_min):
    """knots_function with the multiplier mu applied as `council_two` applies it to the logistic."""
    base = _kf0(knots, W_min)

    def f(W):
        v = np.asarray(base(W), float)
        if ct.CFG['mu'] is None:
            return v
        n, P = (v.shape[0] if v.ndim else 0), ct.CFG['mu'].shape[1]
        if n == 0 or n % P:
            ct.ODD[0] += 1
            return v
        return v * np.repeat(ct.CFG['mu'][ct.YEAR[0] - 1], n // P)
    return f


sc.knots_function = _kf


def shape(sid, family, tau_0=TAU0, tau_m=TAUM, k_ln=K_LN, end=END, level=None):
    """One curve. `knots` is the curve by knots for the families flat and ramp (None for the logistic)."""
    knots = ((1.0, level), (RAMP_TOP, level)) if family == 'flat' else ((1.0, tau_0), (RAMP_TOP, tau_m)) if family == 'ramp' else None
    return dict(sid=sid, family=family, tau_0=level if family == 'flat' else tau_0, tau_m=level if family == 'flat' else tau_m, k_ln=k_ln, end=end, knots=knots)


L16 = ((0, 0, 0, 0), (0, 1, 1, 1), (0, 2, 2, 2), (0, 3, 3, 3), (1, 0, 1, 2), (1, 1, 0, 3), (1, 2, 3, 0), (1, 3, 2, 1), (2, 0, 2, 3), (2, 1, 3, 2), (2, 2, 0, 1), (2, 3, 1, 0), (3, 0, 3, 1), (3, 1, 2, 0), (3, 2, 1, 3), (3, 3, 0, 2))   # an orthogonal array of 16 runs for four factors of four levels
T0S, TMS, KS, ENDS = (0.04, 0.06, 0.08, 0.12), (0.5, 0.7, 0.9, 1.0), (0.5, 1.0, 2.0, 4.0), (75_000, 150_000, 300_000, 150_000)          # the fourth threshold level repeats the default (the threshold has three values, 385c's ends)


def shapes():
    s = [shape('default', 'logistic_ln')]
    s += [shape(f'tau0_{v:g}', 'logistic_ln', tau_0=v) for v in T0S[1:]] + [shape(f'taum_{v:g}', 'logistic_ln', tau_m=v) for v in TMS if v != TAUM] + [shape(f'k_{v:g}', 'logistic_ln', k_ln=v) for v in KS if v != K_LN]
    s += [shape(f'end_{v // 1000}k', 'logistic_ln', end=v) for v in (75_000, 300_000)]
    s += [shape('cross_%02d_t0_%g_tm_%g_k_%g_e_%dk' % (i, T0S[a], TMS[b], KS[c], ENDS[d] // 1000), 'logistic_ln', T0S[a], TMS[b], KS[c], ENDS[d]) for i, (a, b, c, d) in enumerate(L16)]
    s += [shape(f'flat_{v:g}', 'flat', level=v) for v in (0.1, 0.2, 0.3)] + [shape('ramp', 'ramp')]
    seen, out = set(), []
    for q in s:                                                          # a cross cell equal to an axis cell or the default is the same curve: written once
        key = (q['family'], q['tau_0'], q['tau_m'], q['k_ln'], q['end'])
        if key not in seen:
            seen.add(key)
            out.append(q)
    return out


def eff_rates(q, s=1.0):
    return [s * r for _, r in q['knots']] if q['knots'] else [s * q['tau_m']]


def unit(q, sit, kind, target=None, line=False):
    flat_matched = q['family'] == 'flat'
    key = f"{kind}|{sit}|{q['sid']}" + (f'|M2_{target:g}' if target else '')
    return dict(sit=sit, q=q, kind=kind, target=target, line=line, key=key, weight=(0.25 if kind == 'matched' else 0.0) + len(SEEDS) + (0.8 if line else 0.0), flat_matched=flat_matched)


def extra_shapes():
    """Added after the first parts were planned (the author, 2026-12-13: tau_m above 1 is explored): the tau_m axis beyond 1; run as part 4."""
    return [shape(f'taum_{v:g}', 'logistic_ln', tau_m=v) for v in (1.2, 1.5)]


def units(extra=False):
    u, sh = [], (extra_shapes() if extra else shapes())
    on = lambda q: q['sid'] in ('default', 'ramp', 'flat_0.2') or q['sid'].split('_')[0] in ('tau0', 'taum', 'k', 'end')       # the pace line: the default, the axis cells, the flat, the ramp, and the matched version of each (the guru, 2026-12-13)
    for sit in 'ab':
        u += [unit(q, sit, 'asbuilt', line=on(q)) for q in sh]
        matched = [q for q in sh if q['family'] != 'flat'] + ([] if extra else [next(q for q in sh if q['sid'] == 'flat_0.2')])          # the flat curves are one shape after scaling: one of them is matched
        u += [unit(q, sit, 'matched', t, line=on(q)) for q in matched for t in TARGETS]
    return u


def set_sched(q, s=1.0):
    """The curve times s. A top rate above 1.0 is the curve at a top rate of 1.0 (every rate divided by M) and mu = M, as 294c built tau_m above 1."""
    M = max(1.0, max(eff_rates(q, s)))
    MU[0] = M
    SCHED.clear()
    SCHED.update(tau_0=q['tau_0'] * s / M, tau_m=q['tau_m'] * s / M, k_ln=q['k_ln'], ratio=hr.PD.RATIO(q['end']))
    if q['knots']:
        SCHED['knots'] = tuple((m, r * s / M) for m, r in q['knots'])


def m2_paths(raw):
    """M2 (overall and by band) of the paths that are ok, as arrays."""
    return {k: np.asarray(v)[np.asarray(raw.ok, dtype=bool)] for k, v in bd.m2(raw.fl, raw.lo['short'], raw.hi['short']).items()}


def m2_of(raw):
    return {k: float(np.mean(v)) for k, v in m2_paths(raw).items()}


def run_chunk(q, s, sit, a, b, seed=SEED, H=None, x=X):
    set_sched(q, s)
    old = hr.H
    if H:
        hr.H = H
    try:
        c = hr.cell(sit, x=x, levy='N1', end=float(q['end']), thr=None)
        return (c,) + hr.run_cell(c, seed, a, b)
    finally:
        hr.H = old


def solve_s(q, sit, target):
    """The scale s with M2 = target by secant on 200 paths over SOLVE_H years; M2 is nearly linear in s. Returns (s, M2 at s, evaluations) or (None, last M2, n) if not converged."""
    ev = {}

    def f(s):
        if s not in ev:
            c, raw, hk, ctx0, th2, xs = run_chunk(q, s, sit, 0, SOLVE_N, H=SOLVE_H)
            ev[s] = m2_of(raw)['overall']
            del raw, hk
        return ev[s]
    s0 = 1.0
    m0 = f(s0)
    s1 = target / m0 if m0 > 0 else 2.0
    for _ in range(8):
        m1 = f(s1)
        if abs(m1 - target) <= TOL_M2 * target:
            return s1, m1, len(ev)
        if abs(m1 - m0) < 1e-12:
            break
        s2 = s1 + (target - m1) * (s1 - s0) / (m1 - m0)
        s0, m0, s1 = s1, m1, max(s2, 1e-6)
    return None, m1, len(ev)


def pace_line(q, s, sit):
    """294c's 75% line for this curve: the largest x of XGRID whose breach share is at most 25% (200 paths, first seed, full horizon); the six and nine medians and the failure at that x. x_line 0 if even the smallest fails."""
    best, last = None, None
    for xv in XGRID:
        c, raw, hk, ctx0, th2, xs = run_chunk(q, s, sit, 0, SOLVE_N, x=xv)
        ex = hr.extract(c, raw, hk, ctx0, th2, full=False)
        feats = tg.path_features(raw, hk, ex)
        r = tg.cell_row(dict(block='S', sit=sit, x=xv, levy='N1', end=q['end'], start=None, n=None, shape='', kind='point', path=q['sid']), c, feats, xs, 0.0)
        del raw, hk, ex
        last = r
        if r['breach_pct'] / 100.0 > 1.0 - LINE_SUCCESS:
            break
        best = (xv, r)
    xv, r = best if best else (0.0, last)
    return dict(x_line=xv, line_breach_pct=r['breach_pct'], line_six_median=r.get('six_median', ''), line_nine_median=r.get('nine_median', ''), line_S4_pct=r.get('sev_S4_20plus_pct', ''), line_P4_pct=r.get('per_P4_100plus_pct', ''), line_R4_pct=r.get('run_R4_under5_pct', ''))


def job(u):
    t0 = time.time()
    q, sit = u['q'], u['sit']
    row0 = dict(kind=u['kind'], situation=sit, shape=q['sid'], family=q['family'], tau_0=q['tau_0'], tau_m=q['tau_m'], k_ln=q['k_ln'], end_gbp=q['end'], x=X, target_M2=u['target'] or '')
    try:
        s, m2s, ne, why = 1.0, None, 0, ''
        if u['kind'] == 'matched':
            s, m2s, ne = solve_s(q, sit, u['target'])
            if s is None:
                return u, dict(row0, status='not_converged', scale='', cap_ok='', solve_M2=m2s, solve_evals=ne, why='secant did not reach the target in 8 steps'), [], None
        top = max(eff_rates(q, s))
        row0.update(scale=s, max_rate=top, regime='redistribution' if top > 1.0 else 'gains', solve_M2=m2s if m2s is not None else '', solve_evals=ne)
        odd0 = ct.ODD[0]
        feats, m2l, rel = [], [], {}
        for sd in SEEDS:                                                 # three seeds of 1,000 paths, pooled; one at a time to keep the memory of one chunk
            c, raw, hk, ctx0, th2, xs = run_chunk(q, s, sit, 0, CELL_N, seed=sd)
            ex = hr.extract(c, raw, hk, ctx0, th2, full=False)
            feats.append(tg.path_features(raw, hk, ex))
            m2l.append(m2_paths(raw))
            T = np.asarray(raw.r['relief']).shape[0]
            for nm, ys in (('relief', (10, 30, 100)), ('M1d', (30, 100)), ('M1a', (10, 30))):
                for y in ys:
                    rel.setdefault((nm, y), []).append(np.asarray(raw.r[nm])[min(y, T) - 1])
            del raw, hk, ex
        m2 = {k: float(np.mean(np.concatenate([d[k] for d in m2l]))) for k in m2l[0]}
        extra = dict(M2=m2['overall'], **{f'M2_{k}': v for k, v in m2.items() if k != 'overall'}, **{f'{"retired" if nm == "M1d" else nm}_y{y}_pct_gdp_median'.replace('relief_y', 'relief_y'): float(np.median(np.concatenate(v))) for (nm, y), v in rel.items()})
        cat = {k: np.concatenate([f[k] for f in feats]) for k in feats[0]}
        uu = dict(block='S', sit=sit, x=X, levy='N1', end=q['end'], start=None, n=None, shape='', kind='grid', path=q['sid'])
        row = tg.cell_row(uu, c, cat, xs, time.time() - t0)
        drop = ('block', 'path', 'shape', 'start_gbp', 'years', 'kind', 'x_solved', 'situation', 'x', 'levy', 'end_gbp')
        line = pace_line(q, s, sit) if u['line'] else {}
        row0['odd_rate_calls'] = ct.ODD[0] - odd0
        return u, dict(row0, status='ok', why='', **{k: v for k, v in row.items() if k not in drop}, **extra, **line), [], None
    except Exception as e:
        import traceback
        print('FAILED', u['key'], repr(e)[:300], flush=True)
        traceback.print_exc()
        return u, None, None, repr(e)[:300]


def identity():
    """The three identities of the brief, at the size of the study. Returns {name: bool}; prints one line each."""
    out, n = {}, 100 if SMOKE else 1000
    d = shapes()[0]
    SCHED.clear()
    c = hr.cell('a', x=X, levy='N1', end=float(END), thr=None)
    raw0, hk0, _, _, _ = hr.run_cell(c, SEED, 0, n)                                         # run 8's cell through 288c's own driver, no schedule set here
    ref = {k: np.asarray(v) for k, v in hr.cs.sw.per_path(raw0.r).items()}
    c1, raw1, hk1, _, _, _ = run_chunk(d, 1.0, 'a', 0, n)                                    # the default schedule written out in full, through this driver
    new = {k: np.asarray(v) for k, v in hr.cs.sw.per_path(raw1.r).items()}
    out['default_equals_run_8_cell'] = sorted(ref) == sorted(new) and all(np.array_equal(ref[k], new[k]) for k in ref) and np.array_equal(np.asarray(raw0.r['M1a']), np.asarray(raw1.r['M1a']))
    del raw0, raw1, hk0, hk1
    lg = dict(shape('lg', 'logistic_ln', tau_0=0.2, tau_m=0.2), knots=None)
    fl = shape('fl', 'flat', level=0.2)
    ca, rawa, _, _, _, _ = run_chunk(lg, 1.0, 'a', 0, n)
    cb, rawb, _, _, _, _ = run_chunk(fl, 1.0, 'a', 0, n)
    pa, pb = ({k: np.asarray(v) for k, v in hr.cs.sw.per_path(r.r).items()} for r in (rawa, rawb))
    out['flat_knots_equal_logistic_tau_m_eq_tau_0'] = all(np.array_equal(pa[k], pb[k]) for k in pa) and np.array_equal(np.asarray(rawa.r['M1a']), np.asarray(rawb.r['M1a']))
    ma = m2_of(rawa)['overall']
    del rawa, rawb
    cc, rawc, _, _, _, _ = run_chunk(lg, 1.0, 'a', 0, n, H=SOLVE_H)
    mb = m2_of(rawc)['overall']
    out['m2_short_horizon_equals_full'] = bool(abs(ma - mb) <= 1e-12 * max(abs(ma), 1.0))
    lg6 = dict(shape('lg6', 'logistic_ln', tau_0=0.2, tau_m=0.2), knots=None)
    fl6 = shape('fl6', 'flat', level=0.2)
    cd, rawd, _, _, _, _ = run_chunk(lg6, 6.0, 'a', 0, n)                                    # a flat 1.2: the mu route, once through the logistic and once through the knots
    ce, rawe, _, _, _, _ = run_chunk(fl6, 6.0, 'a', 0, n)
    pd_, pe = ({k: np.asarray(v) for k, v in hr.cs.sw.per_path(r.r).items()} for r in (rawd, rawe))
    out['mu_route_flat_knots_equal_logistic_above_1'] = abs(MU[0] - 1.2) < 1e-12 and all(np.array_equal(pd_[k], pe[k]) for k in pd_) and np.array_equal(np.asarray(rawd.r['M1a']), np.asarray(rawe.r['M1a'])) and ct.ODD[0] == 0
    del rawd, rawe
    print('identity', json.dumps(dict(out, M2_full=ma, M2_short=mb, base_spec={k: (v if isinstance(v, (int, float, str)) else str(v)) for k, v in hr.cs.sw.SPEC.items()}), sort_keys=True), flush=True)
    return out


def wcsv(path, rows):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(path, 'w', newline='\n') as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows({k: (f'{v:.6g}' if isinstance(v, float) else v) for k, v in r.items()} for r in rows)


def main():
    t0 = time.time()
    allu = units()
    mine, load = tg.assign(allu, ARGS.parts)
    mine = mine + [units(extra=True)]                                    # part 4: the tau_m axis beyond 1, added after the four parts were planned
    if ARGS.list:
        print(json.dumps(dict(units=len(allu), weight=round(sum(u['weight'] for u in allu), 1), shapes=len(shapes()), parts=ARGS.parts, part_weights=[round(v, 1) for v in load], part_units=[len(m) for m in mine]), indent=1))
        return
    out = ARGS.out
    os.makedirs(out, exist_ok=True)
    ident = identity() if (SMOKE or ARGS.identity) else None
    if ARGS.identity:
        json.dump(dict(identity=ident, wall_s=round(time.time() - t0, 1)), open(f'{out}/identity.json', 'w'), indent=1, sort_keys=True)
        sys.exit(0 if all(ident.values()) else 1)
    us = [u for u in mine[ARGS.part] if u['key'] not in REDO] + ([u for u in allu if u['key'] in REDO] if ARGS.part == 3 else [])      # REDO: units that failed in part 0 (run 49089673046) on a trial scale above the cap; part 3 runs them
    if SMOKE:
        pick = lambda f: next(u for u in us + allu if f(u))
        us = [pick(lambda u: u['kind'] == 'asbuilt' and u['q']['sid'] == 'default'), pick(lambda u: u['kind'] == 'matched' and u['q']['family'] == 'flat' and u['sit'] == 'a'), pick(lambda u: u['kind'] == 'asbuilt' and u['q']['family'] == 'ramp'), next(u for u in units(extra=True) if u['kind'] == 'matched' and u['sit'] == 'a' and u['q']['sid'] == 'taum_1.5' and u['target'] == 1.5)]    # the last one: a top rate above 1.0, the mu route
    print(f"397c part {ARGS.part} of {ARGS.parts}: {len(us)} units, weight {sum(u['weight'] for u in us):.1f}, horizon {hr.H}, seed {SEED}, workers {ARGS.workers}", flush=True)
    res = list(mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1).imap_unordered(job, us, chunksize=1)) if ARGS.workers > 1 else [job(u) for u in us]
    ok = sorted([(u['key'], r) for u, r, d, e in res if r is not None], key=lambda t: t[0])
    failed = [dict(unit=u['key'], why=e) for u, r, d, e in res if r is None]
    if ok:
        wcsv(f'{out}/cells_part{ARGS.part}.csv', [r for _, r in ok])
    meta = dict(part=ARGS.part, parts=ARGS.parts, smoke=SMOKE, horizon=hr.H, seed=SEED, units=len(us), done=len(ok), failed=failed, weight=round(sum(u['weight'] for u in us), 1), wall_s=round(time.time() - t0, 1), identity=ident,
                unit_wall_s={k: r.get('wall_s') for k, r in ok})
    json.dump(meta, open(f'{out}/part.json', 'w'), indent=1, sort_keys=True)
    f1 = lambda v, d=1: f'{float(v):,.{d}f}' if v not in ('', None) and v == v else ''
    md = [f'# 397c part {ARGS.part}: {len(ok)} of {len(us)} units, wall {meta["wall_s"]} s', '', '| kind | sit | shape | target | scale | max rate | status | M2 | pay y30 % | relief y30 % GDP | six med | nine med | breach % | S4 % | P4 % | R4 % |', '|' + '---|' * 16]
    for _, r in ok:
        md.append(f"| {r['kind']} | {r['situation']} | {r['shape']} | {r['target_M2']} | {f1(r.get('scale'), 4)} | {f1(r.get('max_rate'), 3)} | {r['status']} | {f1(r.get('M2'), 3)} | {f1(r.get('payers_y30_pct_households_mean'))} | {f1(r.get('relief_y30_pct_gdp_median'), 2)} | "
                  f"{f1(r.get('six_median'), 0)} | {f1(r.get('nine_median'), 0)} | {f1(r.get('breach_pct'))} | {f1(r.get('sev_S4_20plus_pct'))} | {f1(r.get('per_P4_100plus_pct'))} | {f1(r.get('run_R4_under5_pct'))} |")
    open(f'{out}/tables.md', 'w').write('\n'.join(md) + '\n')
    print('\n'.join(md), flush=True)
    print(json.dumps({k: v for k, v in meta.items() if k != 'unit_wall_s'}, sort_keys=True), flush=True)
    if failed or (ident is not None and not all(ident.values())):
        sys.exit(1)


if __name__ == '__main__':
    main()

"""293c: the corporate levy by holder tranche (`corporate_levy: tranche`, core/levy.py) on 268c's council. ANALYSIS ONLY: nothing under `model/` changes.
Reuses 268c's machinery (`results/268c-council-scenario/run.py`: council = G1 plus the 256c stall hold with the 272c D5 detector, ascending one-at-a-time order, phase two as in 268c; situations a and b;
household arm, `median_mid`, 217c schedule, n 3, p 0.75, o 20 bp, E0) and 285c's boundary method (`results/285c-corporate-levy-credited/run.py`: five seeds x 200 paths pooled, scenario none, bracket search, one-decimal refinement).
THE SWEEP IS ONE-DIMENSIONAL. The council sees the levy only through the net receipt M1b (gross and credit are memo lines that change no run: tests/model/model_v3/test_levy.py T3, T5), and
M1b_t = K * U_t with K = (1 - n)(a tau_f + (1 - a) tau_h) m and U_t = 100 max(g_t, 0) / (1 + gdp_g_t). So tau_f, the ratio tau_h / tau_f, a, m and n act on the pace, success, fund failure and completion times through K alone;
the same five give the gross cash and the drain exactly through tau_prov = n tau_0 + (1 - n)(a tau_f + (1 - a) tau_h). The boundary is run on a grid of K (CASES; each K is realised as tranche rows, below); `tables.py` maps every
five-way cell to its K. The assumption is checked here, not taken: pairs of different five-way cells with equal K must give equal council runs (checks.json `equal_K`), and `levy.lines` must equal K U (`scaling`).
Stage (results/293c-corporate-levy-tranche/stage.json; a commit with [run] starts the study; nothing is run by hand):
  boundary  checks (stop on any difference in the neutral check or the two special cases), then every K and the constant levy, both situations: the pooled success of five seeds x 200 paths over x, bracket search
            (grid below), refined at one decimal as 268c does. Writes checks.json, boundary.json, unit.json (the levy per unit of K by decade, calm and A1 to A4).
  final     1,000 paths by three seeds (20261118, 20261125, 20261201) at the three x nearest each boundary (stage1/boundary.json, the stage 1 file copied after it was read). Writes final.npz, final.json.
Run: NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/293c-corporate-levy-tranche/run.py --workers N --out DIR   (on Actions only)."""
import sys, os, json, time, argparse, importlib.util, multiprocessing as mp, csv
from dataclasses import replace

sys.path.insert(0, 'model')
HERE = 'results/293c-corporate-levy-tranche'
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--stage', default=None)
ap.add_argument('--budget-min', type=float, default=300.0, help='stop starting new rounds after this many minutes (the job limit is 360)')
ap.add_argument('--expect-reproduction', action=argparse.BooleanOptionalAction, default=True, help='370c (gates inventory G22): on (the default), a mismatch with a stored number of an earlier brief stops the run, as before; off (--no-expect-reproduction), the difference is printed and the run goes on. In-run identities (a lever at 0 equals the default, and similar) always stop.')
ARGS = ap.parse_args()


def repro_stop(msg):
    """370c: a stored number of an earlier brief that this run does not reproduce. Stops the run only while --expect-reproduction is on (the default); otherwise prints the difference and returns. Identity checks never call this."""
    if ARGS.expect_reproduction:
        sys.exit(msg)
    print('REPRODUCTION DIFFERENCE (--no-expect-reproduction: the run goes on):', msg, flush=True)


if __name__ == '__main__':                                                         # not when another study loads this file
    print('370c: reproduction of stored numbers is', 'EXPECTED (a difference stops the run)' if ARGS.expect_reproduction else 'NOT EXPECTED (--no-expect-reproduction: a difference is printed and the run goes on)', flush=True)
T0 = time.time()
STAGE = ARGS.stage or json.load(open(f'{HERE}/stage.json'))['stage']
_argv = sys.argv
sys.argv = ['x', 'checks']                                         # 268c's argument parser runs at import; nothing of it runs (its stages sit under __main__)
_spec = importlib.util.spec_from_file_location('run268', 'results/268c-council-scenario/run.py')
m = importlib.util.module_from_spec(_spec)
sys.modules['run268'] = m
_spec.loader.exec_module(m)
sys.argv = _argv
import numpy as np
from model_v3.core import levy as LV

SEEDS = (20261118, 20261125, 20261201, 20261202, 20261203)        # five seeds of 200 paths (stage 1); 268c's two plus three; stage 2 uses the first three
S2_SEEDS = SEEDS[:3]
LINE = 0.75
SITS = ('a', 'b')
N_SMALL, N_STORED = 200, 1000
GRID = (1, 1.5, 2, 3, 4, 5, 7, 10, 15, 20, 25, 30, 35, 40, 50, 60, 80, 100)     # x: 268c's grid (5 to 100) extended down to 1 and with 35, 50, 80
MAX_REFINE = 2
DEC = m.DEC
TAU0, TAU_M = 0.04, 0.9                                            # the schedule's tau_0 and tau_m (217c; levers.json axes); tau_h <= tau_m
BASE = dict(n=41.2, a=0.0, ratio=1.0, m=84.1)                      # the realisation of a K: ONS native share 41.2%, nothing attributed, tau_h = tau_f, central market cap
KS = (0.0, 0.02, 0.04, 0.07, 0.10, 0.14, 0.18, 0.23, 0.28, 0.34, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90)      # K as a fraction (net levy per unit of U); K = 0.463 is 2.82% of GDP on a calm mean path
CASES = {'constant': dict(levy='constant', yield_=2.82, label='constant 2.82% of GDP (268c)')}
CASES.update({f'K{k:.2f}': dict(levy='tranche', K=k, label=f'tranche, K = {k:.2f}') for k in KS})


def realise(K, n=BASE['n'], a=BASE['a'], ratio=BASE['ratio'], mc=None):
    """The tranche rows (I-D7e, g, h, i, j) that give K = (1 - n)(a tau_f + (1 - a) tau_h) m with tau_h = ratio tau_f <= tau_m. mc None: the central market cap, or 175.3 where K needs more than tau_m allows."""
    for mm in ((mc,) if mc is not None else (BASE['m'], 175.3)):
        tf = K / ((1 - n / 100) * (a / 100 + (1 - a / 100) * ratio) * (mm / 100))          # tau_f as a fraction
        if tf * ratio <= TAU_M:
            return {'I-D7e': mm, 'I-D7g': 100 * tf, 'I-D7h': ratio, 'I-D7i': a, 'I-D7j': n}
    raise ValueError(f'K = {K} needs tau_h above tau_m = {TAU_M} (n {n}, a {a}, ratio {ratio}, m {mc})')


def theta_for(spec, th):
    th = dict(th)
    if spec['levy'] == 'constant':
        th['I-D7a'] = spec['yield_']
    elif spec['levy'] == 'tranche':
        th.update(spec['rows'] if 'rows' in spec else realise(spec['K']))
    elif spec['levy'] == 'credited':
        th.update({'I-D7e': spec['mc'], 'I-D7f': spec['s']})
    return th


def levy_cfg(spec):
    return {'tranche': dict(tau=TAU0, kind='tranche', tau_m=TAU_M), 'credited': dict(tau=TAU0)}.get(spec['levy'])


def run_spec(spec, sit, x, seed, a, b):
    """One council run of a levy `spec` on the paths a to b - 1 of the 10,000 drawn at `seed` (268c's draw). Returns (raw, hook)."""
    ctx, th, gr, gd = m.context(seed, m.N_ALL)
    m.sw.SEED = seed
    m.set_sit(sit, ctx)
    if spec['levy'] != 'constant':
        ctx = replace(ctx, levy=levy_cfg(spec))
    raw = m.ct.core(ctx, theta_for(spec, th), gr[:, a:b], gd[:, a:b], x, council=dict(m.COUNCIL), adv=None)
    return raw, m.ct.HOOK[0]


def run_case(case, sit, x, seed, a, b):
    return run_spec(CASES[case], sit, x, seed, a, b)


def success_counts(raw):
    ok = np.asarray(raw.r['fund']['political_n']) == 0
    ff = np.asarray(m.sw.per_path(raw.r)['fund_fail']) > 0
    return int(ok.sum()), int(ff.sum()), int(ok.size)


def wilson(k, n, z=1.959964):
    if n == 0:
        return (None, None)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (float(c - h), float(c + h))


def pool_map(fn, jobs):
    if ARGS.workers > 1 and len(jobs) > 1:
        with mp.get_context('fork').Pool(ARGS.workers) as p:
            return p.map(fn, jobs, chunksize=1)
    return [fn(j) for j in jobs]


def arrays(raw):
    """The per-path failure flags of a run."""
    return np.asarray(raw.r['fund']['political_n']) > 0, np.asarray(m.sw.per_path(raw.r)['fund_fail']) > 0


# ---- the checks --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def x268():
    return {sit: json.load(open(f'results/268c-council-scenario/solve_{sit}_20261118.json'))['x_used'] for sit in SITS}


def stored_268c():
    """268c's stored first-1,000-path council counts at its x_used (scenario none): political failures and fund failures."""
    out, rows = {}, list(csv.DictReader(open('results/268c-council-scenario/stats_side.csv')))
    for sit, x in x268().items():
        r = {row['measure']: row for row in rows if row['sit'] == sit and row['case'] == 'council' and row['scenario'] == 'none' and row['n_paths'] == str(N_STORED) and row['measure'] in ('political_failure', 'fund_failure')}
        out[sit] = dict(x=x, political_failures=round(float(r['political_failure']['share']) * N_STORED), fund_failures=round(float(r['fund_failure']['share']) * N_STORED))
    return out


def _check_job(job):
    """name, sit: one 1,000-path council run at 268c's x of the first seed; returns the failure flags."""
    name, sit = job
    t0 = time.time()
    spec = CASES.get(name) or CHECKS[name]
    raw, _ = run_spec(spec, sit, x268()[sit], SEEDS[0], 0, N_STORED)
    pf, ff = arrays(raw)
    print('check', name, sit, 'political failures', int(pf.sum()), 'fund failures', int(ff.sum()), f'{time.time() - t0:.0f} s', flush=True)
    return name, sit, pf, ff


# special cases and equal-K pairs, as specs with explicit rows
CHECKS = {
    'credited_s0': dict(levy='credited', mc=84.1, s=0.0),
    'tranche_n0': dict(levy='tranche', rows={'I-D7e': 84.1, 'I-D7g': 4.0, 'I-D7h': 1.0, 'I-D7i': 0.0, 'I-D7j': 0.0}),                          # n 0, a 0, tau_h = tau_0: credited at s_in 0
    'tranche_n1': dict(levy='tranche', rows={'I-D7e': 84.1, 'I-D7g': 15.0, 'I-D7h': 2.0, 'I-D7i': 50.0, 'I-D7j': 100.0}),                      # n 1: no receipt
    'no_levy': dict(levy='constant', yield_=0.0),
    'eqK_1': dict(levy='tranche', rows=realise(0.14)),                                                                                          # three realisations of K = 0.14
    'eqK_2': dict(levy='tranche', rows=realise(0.14, n=0.0, a=100.0, ratio=1.0, mc=63.6)),
    'eqK_3': dict(levy='tranche', rows=realise(0.14, n=46.3, a=50.0, ratio=3.0, mc=175.3)),
}


def checks():
    st = stored_268c()
    names = ['constant', 'credited_s0', 'tranche_n0', 'tranche_n1', 'no_levy', 'eqK_1', 'eqK_2', 'eqK_3']
    res = {(n, s): (pf, ff) for n, s, pf, ff in pool_map(_check_job, [(n, s) for n in names for s in SITS])}
    out = dict(neutral={}, differences=0, special={}, equal_K={}, rows={k: v['rows'] for k, v in CHECKS.items() if 'rows' in v})
    for sit in SITS:
        pf, ff = res[('constant', sit)]
        got, ref = dict(political_failures=int(pf.sum()), fund_failures=int(ff.sum())), st[sit]
        diff = int(got['political_failures'] != ref['political_failures']) + int(got['fund_failures'] != ref['fund_failures'])
        out['neutral'][sit] = dict(this_run=got, stored_268c=ref, differences=diff)
        out['differences'] += diff
    d = lambda p, q, sit: int((res[(p, sit)][0] != res[(q, sit)][0]).sum() + (res[(p, sit)][1] != res[(q, sit)][1]).sum())
    for sit in SITS:
        out['special'][sit] = dict(n0_vs_credited_s0_paths_differing=d('tranche_n0', 'credited_s0', sit), n1_vs_no_levy_paths_differing=d('tranche_n1', 'no_levy', sit))
        out['equal_K'][sit] = dict(K=0.14, rows={k: out['rows'][k] for k in ('eqK_1', 'eqK_2', 'eqK_3')}, paths_differing_1_vs_2=d('eqK_1', 'eqK_2', sit), paths_differing_1_vs_3=d('eqK_1', 'eqK_3', sit),
                                   political_failures=int(res[('eqK_1', sit)][0].sum()))
    ctx, th, gr, gd = m.context(SEEDS[0], m.N_ALL)                   # scaling: lines = K U and gross = m tau_prov U on 200 paths
    U = unit_levy(gr[:, :200], gd[:, :200])
    sc = []
    for key in ('eqK_1', 'eqK_2', 'eqK_3'):
        rows = CHECKS[key]['rows']
        t = {**th, **rows}
        o = LV.lines(levy_cfg(CHECKS[key]), t, gr[:, :200], gd[:, :200])
        n, a, tf, mc = rows['I-D7j'] / 100, rows['I-D7i'] / 100, rows['I-D7g'] / 100, rows['I-D7e'] / 100
        K = (1 - n) * (a * tf + (1 - a) * tf * rows['I-D7h']) * mc
        prov = n * TAU0 + (1 - n) * (a * tf + (1 - a) * tf * rows['I-D7h'])
        sc.append(dict(case=key, K=K, net_equals_K_U=bool(np.allclose(o['net'], K * U, rtol=1e-12, atol=0)), gross_equals_m_tau_prov_U=bool(np.allclose(o['gross'], mc * prov * U, rtol=1e-12, atol=0)),
                       gross_mean_pct_gdp=float(o['gross'].mean()), net_mean_pct_gdp=float(o['net'].mean())))
    out['scaling'] = sc
    json.dump(out, open(f'{ARGS.out}/checks.json', 'w'), indent=1)
    print(json.dumps(out), flush=True)
    bad = any(v['n0_vs_credited_s0_paths_differing'] or v['n1_vs_no_levy_paths_differing'] for v in out['special'].values()) or not all(s['net_equals_K_U'] and s['gross_equals_m_tau_prov_U'] for s in sc)   # in-run identities
    if bad:
        print('STOP: a special case or the scaling check failed (see checks.json); nothing else is run', flush=True)
        sys.exit(1)
    if out['differences']:                                                                                    # 268c's stored counts
        repro_stop('the neutral check differs from 268c (see checks.json)')


# ---- the levy per unit of K ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def unit_levy(g, gd):
    """U_t = 100 max(g_t, 0) / (1 + gdp_g_t), percent of GDP per unit of m x rate, from levy.lines itself (n 0, a 1, tau_f 1, ratio 1, m 1): (T, P)."""
    th = {'I-D7e': 100.0, 'I-D7g': 100.0, 'I-D7h': 1.0, 'I-D7i': 100.0, 'I-D7j': 0.0}
    return LV.lines(dict(tau=1.0, kind='tranche', tau_m=1.0), th, g, gd)['net']


def shocked(g, a):
    """268c's adverse scenarios A1 to A4 applied to the return the levy reads (as in 285c)."""
    g = np.array(g, float)
    if a == 'A1':
        g[29:49] = 0.0
    elif a == 'A2':
        g[39] = (1.0 + g[39]) * 0.7 - 1.0
    elif a == 'A3':
        g[19:59] = 0.005
    elif a == 'A4':
        for i in (29, 59):
            g[i] = (1.0 + g[i]) * 0.8 - 1.0
    return g


def unit_profile():
    """U by decade over the first 1,000 paths of the first three seeds (3,000 paths): p10, median, mean, p90 of the decade means across paths, and the 100-year mean; A1 to A4: the same, shocked."""
    gs, ds = [], []
    for s in S2_SEEDS:
        ctx, th, gr, gd = m.context(s, m.N_ALL)
        gs.append(np.asarray(gr[:, :N_STORED], float))
        ds.append(np.asarray(gd[:, :N_STORED], float))
    g, gd = np.concatenate(gs, axis=1), np.concatenate(ds, axis=1)
    out = dict(paths=int(g.shape[1]), seeds=list(S2_SEEDS), decades=list(DEC))
    for name in ('calm', 'A1', 'A2', 'A3', 'A4'):
        U = unit_levy(g if name == 'calm' else shocked(g, name), gd)
        dm = np.stack([U[d - 10:d].mean(axis=0) for d in DEC])
        q = lambda v: [float(np.percentile(v, 10)), float(np.percentile(v, 50)), float(v.mean()), float(np.percentile(v, 90))]
        out[name] = dict(by_decade=[q(row) for row in dm], hundred_year=q(U.mean(axis=0)), share_of_path_years_with_gain=float((U > 0).mean()))
    json.dump(out, open(f'{ARGS.out}/unit.json', 'w'), indent=1)
    print('unit profile: calm 100-year mean (p10, median, mean, p90)', out['calm']['hundred_year'], flush=True)


# ---- stage 1: the boundary search ---------------------------------------------------------------------------------------------------------------------------------------------------------
def start_x(case, sit):
    if case == 'constant':
        return {'a': 25, 'b': 40}[sit]
    K = CASES[case]['K']
    return ({'a': 15, 'b': 30} if K < 0.15 else {'a': 20, 'b': 40} if K < 0.35 else {'a': 25, 'b': 55})[sit]


def _cell(job):
    case, sit, x, seed = job
    t0 = time.time()
    raw, _ = run_case(case, sit, x, seed, 0, N_SMALL)
    ok, ff, n = success_counts(raw)
    print('cell', case, sit, 'x', x, 'seed', seed, 'success', ok, 'of', n, f'{time.time() - t0:.0f} s', flush=True)
    return case, sit, x, seed, ok, ff, n, time.time() - t0


def pooled(ev):
    return {x: (sum(v['ok'] for v in d.values()), sum(v['ff'] for v in d.values()), sum(v['n'] for v in d.values())) for x, d in ev.items() if len(d) == len(SEEDS)}


def crossing(xs, succ):
    """268c's rule: the first x at which success falls under the line, linear between grid points; None if the lowest x is already under it, inf if none is."""
    if succ[0] < LINE:
        return None
    for i in range(1, len(xs)):
        if succ[i] < LINE:
            return xs[i - 1] + (succ[i - 1] - LINE) / (succ[i - 1] - succ[i]) * (xs[i] - xs[i - 1])
    return float('inf')


def next_x(case, sit, ev):
    """The next x to evaluate for one (case, sit), or None when its search is done; (x, status) where the status is set when done."""
    p = pooled(ev)
    if not p:
        return start_x(case, sit), None
    xs = sorted(p)
    s = {x: p[x][0] / p[x][2] for x in xs}
    hi = next((x for x in xs if s[x] < LINE), None)
    if hi is None:                                                  # every evaluated x reaches the line: go up
        up = [g for g in GRID if g > xs[-1]]
        return (up[0], None) if up else (None, 'above_grid')
    i = xs.index(hi)
    if i == 0:                                                      # the lowest evaluated x is already under the line: go down, to x = 1
        dn = [g for g in GRID if g < xs[0]]
        return (dn[-1], None) if dn else (None, 'below_grid')
    lo = xs[i - 1]
    between = [g for g in GRID if lo < g < hi and g not in p]
    if between:
        return between[len(between) // 2], None
    refined = [x for x in xs if x not in GRID]
    if len(refined) >= MAX_REFINE:
        return None, 'solved'
    c = lo + (s[lo] - LINE) / (s[lo] - s[hi]) * (hi - lo)
    cand = round(float(c), 1)
    if cand in p or cand <= lo or cand >= hi:
        return None, 'solved'
    return cand, None


def boundary():
    for s in SEEDS:                                                 # draw before the workers fork
        m.context(s, m.N_ALL)
    combos = [(c, s) for c in CASES for s in SITS]
    ev = {k: {} for k in combos}                                    # k -> x -> seed -> counts
    status, rounds = {}, 0
    while True:
        todo = {}
        for k in combos:
            if k in status:
                continue
            x, done = next_x(*k, ev[k])
            if done:
                status[k] = done
            else:
                todo[k] = x
        if not todo:
            break
        if (time.time() - T0) / 60.0 > ARGS.budget_min:
            for k in todo:
                status[k] = 'time_budget'
            print('time budget reached: the remaining searches stop here', flush=True)
            break
        rounds += 1
        jobs = [(c, s, x, seed) for (c, s), x in todo.items() for seed in SEEDS]
        print(f'round {rounds}: {len(todo)} searches, {len(jobs)} cells, {(time.time() - T0) / 60:.0f} min', flush=True)
        for case, sit, x, seed, ok, ff, n, sec in pool_map(_cell, jobs):
            ev[(case, sit)].setdefault(x, {})[seed] = dict(ok=ok, ff=ff, n=n, sec=round(sec, 1))
    out = dict(seeds=list(SEEDS), paths_per_seed=N_SMALL, grid=list(GRID), line=LINE, rounds=rounds, minutes=round((time.time() - T0) / 60, 1), Ks=list(KS), cases={})
    for (case, sit) in combos:
        p = pooled(ev[(case, sit)])
        xs = sorted(p)
        base = dict(case=case, sit=sit, label=CASES[case]['label'], K=CASES[case].get('K'), status=status[(case, sit)])
        if not xs:                                                  # the time budget ended before this search had one complete x
            out['cases'][f'{case}|{sit}'] = dict(base, x_star=None, x_used=None, nearest_x=[], extended_below_5=False, curve=[])
            continue
        succ = [p[x][0] / p[x][2] for x in xs]
        c = crossing(xs, succ)
        ref = c if c is not None and np.isfinite(c) else (xs[0] if c is None else xs[-1])
        near = sorted(sorted(xs, key=lambda x: (abs(x - ref), x))[:3])
        out['cases'][f'{case}|{sit}'] = dict(
            base, x_star=None if c is None or not np.isfinite(c) else float(c), x_used=None if c is None or not np.isfinite(c) else float(np.floor(c * 10) / 10), nearest_x=near, extended_below_5=bool(xs[0] < 5),
            curve=[dict(x=float(x), success=p[x][0] / p[x][2], success_lo_hi=list(wilson(p[x][0], p[x][2])), fund_failure=p[x][1] / p[x][2], paths=p[x][2],
                        per_seed_success=[ev[(case, sit)][x][s]['ok'] / ev[(case, sit)][x][s]['n'] for s in SEEDS]) for x in xs])
    json.dump(out, open(f'{ARGS.out}/boundary.json', 'w'), indent=1)
    print(json.dumps({k: dict(status=v['status'], x_star=v['x_star'], nearest_x=v['nearest_x']) for k, v in out['cases'].items()}), flush=True)


# ---- stage 2: 1,000 paths by three seeds -------------------------------------------------------------------------------------------------------------------------------------------------------
def lean(raw, hk):
    """Per-path arrays of one run: failures, years to replace the six and the nine from the schedule start (nan = not within 100 years)."""
    rec = m.sw.per_path(raw.r)
    start = hk.start_year
    phi6, phi9 = hk.phi_group(hk.names[:6]), hk.phi_group(None)

    def years(phi):
        full = phi >= 1.0 - 1e-9
        has = full.any(axis=0) & (start > 0)
        return np.where(has, full.argmax(axis=0) + 1 - start + 1, np.nan)

    out = dict(political_failure=np.asarray(rec['political_n']) > 0, fund_failure=np.asarray(rec['fund_fail']) > 0, started=start > 0, years_six=years(phi6), years_nine=years(phi9))
    return {k: np.asarray(v, np.float32) for k, v in out.items()}


def _final_job(job):
    case, sit, x, seed = job
    t0 = time.time()
    raw, hk = run_case(case, sit, x, seed, 0, N_STORED)
    res = lean(raw, hk)
    key = '|'.join([case, sit, f'{x:g}', str(seed)])
    print('final', key, 'success', int((res['political_failure'] == 0).sum()), f'{time.time() - t0:.0f} s', flush=True)
    return key, res


def final():
    b = json.load(open(f'{HERE}/stage1/boundary.json'))['cases']
    jobs = [(v['case'], v['sit'], x, seed) for v in b.values() for x in v['nearest_x'] for seed in S2_SEEDS]
    for s in S2_SEEDS:
        m.context(s, m.N_ALL)
    print(f'{len(jobs)} runs of {N_STORED} paths, seeds {list(S2_SEEDS)}', flush=True)
    res, i, skipped, step = {}, 0, 0, 8 * max(ARGS.workers, 1)
    while i < len(jobs):
        if (time.time() - T0) / 60.0 > ARGS.budget_min:
            skipped = len(jobs) - i
            print(f'time budget reached: {skipped} runs not made', flush=True)
            break
        for key, r in pool_map(_final_job, jobs[i:i + step]):
            res[key] = r
        i += step
    np.savez_compressed(f'{ARGS.out}/final.npz', **{f'{k}|{f}': v for k, d in res.items() for f, v in d.items()})
    json.dump(dict(runs=len(res), planned=len(jobs), skipped=skipped, seeds=list(S2_SEEDS), paths=N_STORED, minutes=round((time.time() - T0) / 60, 1)), open(f'{ARGS.out}/final.json', 'w'))


if __name__ == '__main__':
    os.makedirs(ARGS.out, exist_ok=True)
    commit = os.popen('git rev-parse --short HEAD').read().strip()
    print('293c stage', STAGE, 'commit', commit, 'workers', ARGS.workers, flush=True)
    if STAGE == 'boundary':
        for s in SEEDS:
            m.context(s, m.N_ALL)
        checks()
        unit_profile()
        boundary()
    elif STAGE == 'final':
        final()
    else:
        raise SystemExit(f'stage {STAGE!r} unknown')
    json.dump(dict(stage=STAGE, commit=commit, seeds=list(SEEDS), minutes=round((time.time() - T0) / 60, 1)), open(f'{ARGS.out}/meta.json', 'w'))

"""285c: the credited corporate levy on 268c's council, at its ranges, and what it costs companies. ANALYSIS ONLY: nothing under `model/` changes.
Reuses 268c's machinery (`results/268c-council-scenario/run.py`: council = G1 plus the 256c stall hold with the 272c D5 detector, ascending one-at-a-time order, phase two as in 268c; situations a and b;
household arm, `median_mid`, 217c schedule, n 3, p 0.75, o 20 bp, E0). Only the levy changes: lever `corporate_levy: credited` (284c, `core/levy.py`) is switched on for a run by replacing `ctx.levy`
with {'tau': tau} and setting the register rows I-D7e (market cap over GDP, %) and I-D7f (s_in, %) in the run's theta. `constant` is today's 2.82% of GDP (I-D7a), 268c's reference.
The ranges are low and high observations of 283r (note OA-20261205-07, 284c "What 283r found"), NOT P10 and P90: 283r has no distribution.
Cases (CASES): constant, central (tau 4%, MC 84.1%, s_in 30%), tau15 (legacy RATES Balanced), mc_low 63.6, mc_high 175.3, s_in_high 41.2 (smallest net), s_in_low 11.6 (largest net),
corner_low (tau 4, MC 63.6, s_in 41.2: smallest net levy), corner_high (tau 15, MC 175.3, s_in 11.6), no_levy.
Stage and its inputs come from `results/285c-corporate-levy-credited/stage.json` (a commit with [run] starts the study; nothing is run by hand):
  boundary  neutral check against 268c's stored figures (stop on any difference), then for every case and situation the pooled success of five seeds x 200 paths, scenario none, over x, found by a bracket
            search (grid below, extended downward to x = 1 until a cell reaches the 75% line), refined at one decimal as 268c does. Writes boundary.json and checks.json.
  final     1,000 paths by three seeds (20261118, 20261125, 20261201): the three x nearest each boundary (stage1/boundary.json), and the verdict cases at their own x and at 268c's, calm and A1 to A4
            (the levy's return shocked with the scenario, and unshocked as in 268c). Writes final.npz; tables.py builds every table from it.
Run: NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/285c-corporate-levy-credited/run.py --workers N --out DIR   (on Actions only)."""
import sys, os, json, time, argparse, importlib.util, csv, multiprocessing as mp
from dataclasses import replace

sys.path.insert(0, 'model')
HERE = 'results/285c-corporate-levy-credited'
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

# The adverse scenarios of 268c (A1 to A4) act on the household's growth and on the fund's return mix, not on the return the levy reads (the pack's real return `g` passed to `levy.net`).
# `shock=True` applies the same replacement to that return for the levy: the listed companies' gain is stalled or crashed with the households' (a loss year pays nothing). `shock=False` leaves it, 268c's reading.
SHOCK = [None]
_NET0 = LV.net


def _net_shocked(cfg, theta, g, gdp_g):
    a = SHOCK[0]
    if a is None or cfg is None:
        return _NET0(cfg, theta, g, gdp_g)
    g = np.array(g, float)
    if a == 'A1':
        g[29:49] = 0.0                                              # years 30 to 49: no gain
    elif a == 'A2' and len(g) > 39:
        g[39] = (1.0 + g[39]) * 0.7 - 1.0                           # year 40: a 30% fall
    elif a == 'A3':
        g[19:59] = 0.005                                            # years 20 to 59: 0.5% a year
    elif a == 'A4':
        for i in (29, 59):                                          # years 30 and 60: a 20% fall
            if len(g) > i:
                g[i] = (1.0 + g[i]) * 0.8 - 1.0
    return _NET0(cfg, theta, g, gdp_g)


LV.net = _net_shocked                                               # runner.py reads `lv.net` at call time

SEEDS = (20261118, 20261125, 20261201, 20261202, 20261203)        # five seeds of 200 paths (stage 1); 268c's two plus three; stage 2 uses the first three
LINE = 0.75
SITS = ('a', 'b')
N_SMALL, N_STORED = 200, 1000
GRID = (1, 1.5, 2, 3, 4, 5, 7, 10, 15, 20, 25, 30, 40, 60, 100)  # x: 268c's grid (5 to 100) extended downward
START = {'constant': {'a': 25, 'b': 40}}                          # 268c's boundaries are 23.7 and 49.4; every other case starts at 10
MAX_REFINE = 2
TAU0 = 0.04                                                        # the schedule's tau_0 (levers.json axes), a fraction
CASES = {
    'constant':    dict(levy='constant', yield_=2.82, label='constant 2.82% of GDP (268c, today\'s default)'),
    'central':     dict(levy='credited', tau=TAU0, mc=84.1, s=30.0, label='credited, central (tau 4%, MC 84.1%, s_in 30%)'),
    'tau15':       dict(levy='credited', tau=0.15, mc=84.1, s=30.0, label='credited, tau 15% (legacy RATES Balanced)'),
    'mc_low':      dict(levy='credited', tau=TAU0, mc=63.6, s=30.0, label='credited, MC_0/GDP_0 63.6%'),
    'mc_high':     dict(levy='credited', tau=TAU0, mc=175.3, s=30.0, label='credited, MC_0/GDP_0 175.3%'),
    's_in_high':   dict(levy='credited', tau=TAU0, mc=84.1, s=41.2, label='credited, s_in 41.2% (smaller net)'),
    's_in_low':    dict(levy='credited', tau=TAU0, mc=84.1, s=11.6, label='credited, s_in 11.6% (larger net)'),
    'corner_low':  dict(levy='credited', tau=TAU0, mc=63.6, s=41.2, label='low corner (tau 4%, MC 63.6%, s_in 41.2%: smallest net levy)'),
    'corner_high': dict(levy='credited', tau=0.15, mc=175.3, s=11.6, label='high corner (tau 15%, MC 175.3%, s_in 11.6%: largest net levy)'),
    'no_levy':     dict(levy='constant', yield_=0.0, label='no levy'),
}


def run_case(case, sit, x, seed, a, b, adv='none', shock=False):
    """One council run of `case` on the paths a to b - 1 of the 10,000 drawn at `seed` (268c's draw). Returns (raw, hook)."""
    spec = CASES[case]
    ctx, th, gr, gd = m.context(seed, m.N_ALL)
    m.sw.SEED = seed
    m.set_sit(sit, ctx)
    th = dict(th)
    if spec['levy'] == 'credited':
        ctx = replace(ctx, levy=dict(tau=spec['tau']))
        th.update({'I-D7e': spec['mc'], 'I-D7f': spec['s']})
    else:
        th['I-D7a'] = spec['yield_']
    SHOCK[0] = adv if (shock and adv != 'none') else None
    try:
        raw = m.ct.core(ctx, th, gr[:, a:b], gd[:, a:b], x, council=dict(m.COUNCIL), adv=None if adv == 'none' else adv)
    finally:
        SHOCK[0] = None
    return raw, m.ct.HOOK[0]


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


# ---- the neutral check and the wiring check -------------------------------------------------------------------------------------------------------------------------------------------------------
def _neutral(job):
    sit, x = job
    t0 = time.time()
    raw, _ = run_case('constant', sit, x, 20261118, 0, N_STORED)
    ok, ff, n = success_counts(raw)
    print('neutral', sit, 'x', x, 'success', ok, 'of', n, 'fund failures', ff, f'{time.time() - t0:.0f} s', flush=True)
    return sit, x, ok, ff, n


def stored_268c():
    """268c's stored first-1,000-path council figures at its x_used (scenario none): political failures and fund failures as counts."""
    out = {}
    rows = list(csv.DictReader(open('results/268c-council-scenario/stats_side.csv')))
    for sit in SITS:
        x = json.load(open(f'results/268c-council-scenario/solve_{sit}_20261118.json'))['x_used']
        r = {row['measure']: row for row in rows if row['sit'] == sit and row['case'] == 'council' and row['scenario'] == 'none' and row['n_paths'] == str(N_STORED)
             and row['measure'] in ('political_failure', 'fund_failure')}
        out[sit] = dict(x=x, political_failures=round(float(r['political_failure']['share']) * N_STORED), fund_failures=round(float(r['fund_failure']['share']) * N_STORED))
    return out


def checks():
    st = stored_268c()
    res = pool_map(_neutral, [(sit, st[sit]['x']) for sit in SITS])
    out = dict(neutral={}, differences=0)
    for sit, x, ok, ff, n in res:
        got = dict(x=x, political_failures=n - ok, fund_failures=ff, paths=n)
        diff = int(got['political_failures'] != st[sit]['political_failures']) + int(got['fund_failures'] != st[sit]['fund_failures'])
        out['neutral'][sit] = dict(this_run=got, stored_268c=st[sit], differences=diff)
        out['differences'] += diff
    raw, _ = run_case('central', 'a', 5, 20261118, 0, 20)            # wiring: M1b is the net, the memo lines are gross and credit (core/levy.py)
    r = raw.r
    net, gross, cred = (np.asarray(r[k], float) for k in ('M1b', 'levy_gross', 'levy_credit'))
    out['wiring'] = dict(net_equals_70pct_of_gross=bool(np.allclose(net, 0.7 * gross, rtol=1e-12, atol=1e-15)), credit_plus_net_equals_gross=bool(np.allclose(cred + net, gross, rtol=1e-12, atol=1e-15)),
                         gross_mean_pct_gdp=float(gross.mean()), net_mean_pct_gdp=float(net.mean()), zero_share_of_path_years=float((gross == 0).mean()))
    json.dump(out, open(f'{ARGS.out}/checks.json', 'w'), indent=1)
    print(json.dumps(out), flush=True)
    if not all(out['wiring'][k] for k in ('net_equals_70pct_of_gross', 'credit_plus_net_equals_gross')):      # an in-run identity
        print('STOP: the wiring check failed (see checks.json); nothing else is run', flush=True)
        sys.exit(1)
    if out['differences']:                                                                                    # 268c's stored counts
        repro_stop('the neutral check differs from 268c (see checks.json)')


# ---- stage 1: the boundary search ------------------------------------------------------------------------------------------------------------------------------------------------------------------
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
        return START.get(case, {}).get(sit, 10), None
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
    out = dict(seeds=list(SEEDS), paths_per_seed=N_SMALL, grid=list(GRID), line=LINE, rounds=rounds, minutes=round((time.time() - T0) / 60, 1), cases={})
    for (case, sit) in combos:
        p = pooled(ev[(case, sit)])
        xs = sorted(p)
        if not xs:                                                  # the time budget ended before this search had one complete x
            out['cases'][f'{case}|{sit}'] = dict(case=case, sit=sit, label=CASES[case]['label'], status=status[(case, sit)], x_star=None, x_used=None, nearest_x=[], extended_below_5=False, curve=[])
            continue
        succ = [p[x][0] / p[x][2] for x in xs]
        c = crossing(xs, succ)
        near = sorted(sorted(xs, key=lambda x: (abs(x - (c if c is not None and np.isfinite(c) else (xs[0] if c is None else xs[-1]))), x))[:3])
        out['cases'][f'{case}|{sit}'] = dict(
            case=case, sit=sit, label=CASES[case]['label'], status=status[(case, sit)], x_star=None if c is None or not np.isfinite(c) else float(c),
            x_used=None if c is None or not np.isfinite(c) else float(np.floor(c * 10) / 10), nearest_x=near, extended_below_5=bool(xs and xs[0] < 5),
            curve=[dict(x=float(x), success=p[x][0] / p[x][2], success_lo_hi=list(wilson(p[x][0], p[x][2])), fund_failure=p[x][1] / p[x][2], paths=p[x][2],
                        per_seed_success=[ev[(case, sit)][x][s]['ok'] / ev[(case, sit)][x][s]['n'] for s in SEEDS]) for x in xs])
    json.dump(out, open(f'{ARGS.out}/boundary.json', 'w'), indent=1)
    print(json.dumps({k: dict(status=v['status'], x_star=v['x_star'], nearest_x=v['nearest_x']) for k, v in out['cases'].items()}), flush=True)


# ---- stage 2: 1,000 paths by three seeds -------------------------------------------------------------------------------------------------------------------------------------------------------------
S2_SEEDS = SEEDS[:3]
VERDICT = ('constant', 'central', 'corner_low', 'corner_high')     # the 268c reference, the low corner, central and the high corner (central stands between the corners)
ADV4 = ('A1', 'A2', 'A3', 'A4')
DEC = m.DEC


def lean(raw, hk):
    """Per-path arrays of one run: failures, years to replace the six and the nine from the schedule start (nan = not within 100 years), decade means of M1a, M1b and the gross levy (percent of GDP)."""
    r = raw.r
    rec = m.sw.per_path(r)
    start = hk.start_year
    phi6, phi9 = hk.phi_group(hk.names[:6]), hk.phi_group(None)

    def years(phi):
        full = phi >= 1.0 - 1e-9
        has = full.any(axis=0) & (start > 0)
        return np.where(has, full.argmax(axis=0) + 1 - start + 1, np.nan)

    dm = lambda a: np.stack([np.asarray(a, float)[d - 10:d].mean(axis=0) for d in DEC])
    m1b = np.asarray(r['M1b'], float)
    gross = np.asarray(r['levy_gross'], float) if 'levy_gross' in r else m1b          # constant: the whole levy is the cost and the receipt
    out = dict(political_failure=np.asarray(rec['political_n']) > 0, fund_failure=np.asarray(rec['fund_fail']) > 0, started=start > 0, years_six=years(phi6), years_nine=years(phi9),
               M1a=dm(r['M1a']), M1b=dm(m1b), gross=dm(gross))
    return {k: np.asarray(v, np.float32) for k, v in out.items()}


def _final_job(job):
    group, case, sit, x, seed, adv, shock = job
    t0 = time.time()
    raw, hk = run_case(case, sit, x, seed, 0, N_STORED, adv, shock)
    res = lean(raw, hk)
    key = '|'.join([group, case, sit, f'{x:g}', adv, 'sh' if shock else 'ns', str(seed)])
    print('final', key, 'success', int((res['political_failure'] == 0).sum()), f'{time.time() - t0:.0f} s', flush=True)
    return key, res


def plan(cfg):
    b = json.load(open(cfg['boundary']))['cases']
    x268 = {sit: json.load(open(f'results/268c-council-scenario/solve_{sit}_20261118.json'))['x_used'] for sit in SITS}
    jobs = []
    for case in VERDICT:                                           # B2: the verdict rows, calm and the four adverse scenarios (shocked and unshocked levy)
        for sit in SITS:
            x = x268[sit] if case == 'constant' else b[f'{case}|{sit}']['x_used']
            for seed in S2_SEEDS:
                jobs.append(('verdict', case, sit, x, seed, 'none', False))
                for adv in ADV4:
                    for shock in ((False,) if case == 'constant' else (True, False)):
                        jobs.append(('verdict', case, sit, x, seed, adv, shock))
    for case in VERDICT:                                           # B1: every verdict case at 268c's pace, calm
        for sit in SITS:
            for seed in S2_SEEDS:
                jobs.append(('pace268', case, sit, x268[sit], seed, 'none', False))
    for case in CASES:                                             # A: the three x nearest each boundary, calm
        for sit in SITS:
            for x in b[f'{case}|{sit}']['nearest_x']:
                for seed in S2_SEEDS:
                    jobs.append(('near', case, sit, x, seed, 'none', False))
    seen, out = set(), []
    for j in jobs:                                                 # a run is made once: the same case, x, seed, scenario and shock
        k = j[1:]
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def final():
    cfg = json.load(open(f'{HERE}/stage.json'))
    for s in S2_SEEDS:
        m.context(s, m.N_ALL)
    jobs = plan(cfg)
    print(f'{len(jobs)} runs of {N_STORED} paths, seeds {list(S2_SEEDS)}', flush=True)
    res, i, skipped = {}, 0, 0
    while i < len(jobs):
        if (time.time() - T0) / 60.0 > ARGS.budget_min:
            skipped = len(jobs) - i
            print(f'time budget reached: {skipped} runs not made', flush=True)
            break
        for key, r in pool_map(_final_job, jobs[i:i + 8 * max(ARGS.workers, 1)]):
            res[key] = r
        i += 8 * max(ARGS.workers, 1)
    np.savez_compressed(f'{ARGS.out}/final.npz', **{f'{k}|{f}': v for k, d in res.items() for f, v in d.items()})
    json.dump(dict(runs=len(res), planned=len(jobs), skipped=skipped, seeds=list(S2_SEEDS), paths=N_STORED, minutes=round((time.time() - T0) / 60, 1)), open(f'{ARGS.out}/final.json', 'w'))


if __name__ == '__main__':
    os.makedirs(ARGS.out, exist_ok=True)
    commit = os.popen('git rev-parse --short HEAD').read().strip()
    print('285c stage', STAGE, 'commit', commit, 'workers', ARGS.workers, flush=True)
    if STAGE == 'boundary':
        checks()
        boundary()
    elif STAGE == 'final':
        final()
    else:
        raise SystemExit(f'stage {STAGE!r} unknown')
    json.dump(dict(stage=STAGE, commit=commit, seeds=list(SEEDS), minutes=round((time.time() - T0) / 60, 1)), open(f'{ARGS.out}/meta.json', 'w'))

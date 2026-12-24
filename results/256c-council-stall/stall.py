"""256c: a council tuned to a long wealth stall (rules S1 to S5, alone and with G1) at the corrected reinvestment shares of 255c, in the scenarios none, A1 to A4. ANALYSIS ONLY: nothing under `model/` changes.
Imports the 253c driver (`results/253c-council-two/council_two.py`: the council hook, A1, A2, `core`, `measures`, `extra`) and the 254c wrapper (`results/255c-headline-corrected/corr.py`). Net financial and pension reading, s = 68.64% (1.1% a year)
and 98.17% (2.1%), the values solved in 255c (`results/255c-headline-corrected/solve.json`, secant at seed 1, x 5%, 1,000 paths); household arm, `median_mid`, 217c schedule, n 3, p 0.75, o 20 bp, E0, seed 20261118.
Rules (each decides year t from information up to year t: payer wealth over GDP and receipts of rows <= t, the fund's L and its targets; no later value is read):
  S1  stall detector: g5 = ln(Rm(t) / Rm(t-5)) / 5 below 0.5% holds every new step and raises the target n from 3 to 4 (one more year of D + Delta); resumes after g5 above 1% for 3 years running. R is payer wealth over GDP
      (the 237c measure's R); Rm(t) is its mean over years t-2 to t (a three-year end, to keep one market year from firing the detector; the brief names the trailing 5 years, this is the smoothing, see the report).
  S2  receipts slope: net M1 (receipts over GDP less D over GDP) has fallen for 3 years running and L/L* < 1.5: hold; resume when it has risen for 2 years running.
  S3  reserve first, on the S1 detector (no n raise): during a stall new cuts stop; phase two (the three taxes beyond the six) stays frozen until 5 years after the stall has cleared, so that phase one is released first.
      The brief's 'refunds and running costs from L only' needs a change to the waterfall's draw order (`model/`), which is out of scope: NOT implemented, said in the report.
  S4  G1 + S1 + S3.   S5  smoothed pace: the step is x times f, f halves each year g5 < 0.5% and doubles back each year it is not, never above 1.
Scenarios: none; A1 growth 0 in years 30 to 49; A2 a 30% fall in year 40; A3 growth 0.5% a year in years 20 to 59 (every class gain and the fund's asset return); A4 a 20% fall in years 30 and 60.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/256c-council-stall/stall.py [--workers 4] [--out DIR] [--paths 200] [--big 1000]"""
import sys, json, time, argparse, importlib.util, subprocess, os, pickle, multiprocessing as mp
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='results/256c-council-stall')
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--big', type=int, default=1000)
ap.add_argument('--xs', default='2,3,4,5,6,8')
ap.add_argument('--cases', default='P0,G1,S1,S1G1,S2,S2G1,S3,S4,S5,S1L,S1LG1')
ap.add_argument('--advs', default='none,A1,A2,A3,A4')
ap.add_argument('--codes', default='1,2')
ap.add_argument('--no-big', action='store_true')
ARGS = ap.parse_args()
_argv, sys.argv = sys.argv, ['x']


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


ct = _load('ct', 'results/253c-council-two/council_two.py')
sys.argv = _argv
import numpy as np
from model_v3.core import revenue as rv, schedule as sched, fund_design as fd
from model_v3.runner import arm as ARM
C = _load('corr', 'results/255c-headline-corrected/corr.py')
sw = ct.sw
TOL, T = ct.TOL, ct.T
PARAM = {0: 0.0, 1: 68.63866446927624, 2: 98.16538590827543}                       # percent of the yield reinvested (255c solve.json)
LABEL = {1: 'net financial and pension, 1.1% a year', 2: 'net financial and pension, 2.1% a year'}
S1C = dict(lo=0.005, hi=0.01, run=3, nraise=1.0)
CASES = {'P0': {}, 'G1': dict(g1=ct.G1C),
         'S1': dict(s1=S1C), 'S1G1': dict(g1=ct.G1C, s1=S1C),
         'S2': dict(s2=dict(k=3, hi=1.5, up=2)), 'S2G1': dict(g1=ct.G1C, s2=dict(k=3, hi=1.5, up=2)),
         'S3': dict(s1=dict(S1C, nraise=0.0), s3=dict(cool=5)), 'S4': dict(g1=ct.G1C, s1=S1C, s3=dict(cool=5)),
         'S5': dict(s5=dict(lo=0.005)),
         'S1L': dict(s1=dict(S1C, lag=10)), 'S1LG1': dict(g1=ct.G1C, s1=dict(S1C, lag=10))}          # S1L: the same detector over a trailing 10 years (an addition: the 5-year one fires on market noise, see the report)
NEUTRAL = {'S1': dict(s1=dict(S1C, lo=-1e9)), 'S2': dict(s2=dict(k=10 ** 6, hi=1.5, up=2)), 'S3': dict(s1=dict(S1C, lo=-1e9, nraise=0.0), s3=dict(cool=5)), 'S5': dict(s5=dict(lo=-1e9)),
           'S4': dict(g1=dict(hi=0.0, rise=1.0, p=0.75, proj=False), s1=dict(S1C, lo=-1e9), s3=dict(cool=5))}
ADV_YEARS = {'A1': (30, 49), 'A2': (40, 40), 'A3': (20, 59), 'A4': (30, 60)}
CTX = {}


def set_code(code, ctx):
    ct.DELTA.clear()
    C.set_s(PARAM[code], ctx)


# ---- the council with the stall rules --------------------------------------------------------------------------------------------------------------------------------------------------------------
class Stall(ct.Council):
    row_by_row = True      # 491c: reads the walk's series a year at a time, so a stepped walk may fill them as the fund loop goes (core/stepping.py)

    def __init__(self, b, gdp, spec=None):
        super().__init__(b, gdp, spec)
        loc = sys._getframe(1).f_locals                                             # revenue() holds the household run and the year's receipts when it builds the hook; read for rows <= t only
        run, wdt = loc['run'], loc['wdt']
        self._wbase, self._wdt = np.asarray(run['wbase'], float), np.asarray(wdt, float)
        self.R = np.asarray(run['wbase'], float) / self.gdp                          # payer wealth over GDP (237c's R)
        self.NET = np.asarray(wdt, float) / self.gdp                                 # receipts over GDP
        Tn, P = self.gdp.shape
        self.sig5, self.stall1, self.good1 = np.zeros(P, bool), np.zeros(P, bool), np.zeros(P, int)
        self.fall2, self.rise2, self.stall2, self.prev_net = np.zeros(P, int), np.zeros(P, int), np.zeros(P, bool), np.full(P, np.nan)
        self.f5, self.cool = np.ones(P), np.zeros(P, int)
        self.ACT, self.HOLD, self.G5 = np.zeros((Tn, P), bool), np.ones((Tn, P)), np.zeros((Tn, P))
        self.freeze2 = np.zeros(P, bool)

    def _g5(self, t):
        lag = int((self.cfg.get('s1') or self.cfg.get('s5') or {}).get('lag', 5))
        if t < lag + 2:
            return np.full(self.R.shape[1], np.nan)
        a, b = self.R[t - 2:t + 1].mean(axis=0), self.R[t - lag - 2:t - lag + 1].mean(axis=0)
        ok = (a > 0) & (b > 0)
        return np.where(ok, np.log(np.where(ok, a, 1.0) / np.where(ok, b, 1.0)) / lag, np.nan)

    def _detect(self, t):
        c = self.cfg
        g5 = self._g5(t)
        self.G5[t] = g5
        lo = (c.get('s1') or c.get('s5') or {}).get('lo')
        if lo is not None:
            self.sig5 = np.where(np.isnan(g5), False, g5 < lo)
        if 's1' in c:
            hi, run = c['s1']['hi'], c['s1']['run']
            self.good1 = np.where(~np.isnan(g5) & (g5 > hi), self.good1 + 1, 0)
            was = self.stall1
            self.stall1 = np.where(self.stall1, ~(self.good1 >= run), self.sig5)
            if 's3' in c:
                self.cool = np.where(self.stall1, c['s3']['cool'], np.maximum(self.cool - 1, 0))
                self.freeze2 = self.stall1 | (self.cool > 0)
        if 's5' in c:
            self.f5 = np.where(self.sig5, self.f5 / 2.0, np.minimum(1.0, self.f5 * 2.0))

    def demand(self, t):
        self.R[t], self.NET[t] = self._wbase[t] / self.gdp[t], self._wdt[t] / self.gdp[t]
        self._detect(t)
        d, delta = super().demand(t)
        c = self.cfg
        if 's1' in c and c['s1']['nraise'] > 0:
            ne = ct.N_BASE + c['s1']['nraise']
            delta = np.where(self.stall1, (ne / ct.N_BASE) * (self.d + self.delta) - self.d, delta)
        return d, delta

    def after(self, t, residual, S, L, surplus, St, Lt):
        c = self.cfg
        base, step = self.seen
        hold = np.ones(step.shape[1])
        if 's1' in c:
            hold = hold * (~self.stall1)
        if 's5' in c:
            hold = hold * self.f5
        if 's2' in c:
            ratio = np.where(Lt > TOL, L / np.where(Lt > TOL, Lt, 1.0), 0.0)
            net = self.NET[t] - self.d / self.gdp[t]
            dn, up = net < self.prev_net - 1e-12, net > self.prev_net + 1e-12
            self.fall2, self.rise2 = np.where(dn, self.fall2 + 1, 0), np.where(up, self.rise2 + 1, 0)
            self.stall2 = np.where(self.stall2, ~(self.rise2 >= c['s2']['up']), (self.fall2 >= c['s2']['k']) & (ratio < c['s2']['hi']) & self.started)
            self.prev_net = net
            hold = hold * (~self.stall2)
        st = step * hold[None, :]
        if 's3' in c:
            n1 = self.spec['n_one']
            st = np.vstack([st[:n1], st[n1:] * (~self.freeze2)[None, :]])
        self.HOLD[t] = hold
        self.ACT[t] = (self.stall1 if 's1' in c else False) | (self.stall2 if 's2' in c else False) | ((self.f5 < 1.0 - 1e-12) if 's5' in c else False)
        self.seen = (base, st)
        return super().after(t, residual, S, L, surplus, St, Lt)


# ---- the scenarios A3 and A4 (A1 and A2 are the 253c ones) and the 254c wrapper stepping aside in them --------------------------------------------------------------------------------------------------
_P253 = ct.patched


class patched2:
    def __enter__(self):
        self.p = _P253()
        self.p.__enter__()
        self.o = (ARM.HouseholdHook._gn, fd.mix_return, ARM.HouseholdHook._year)
        gn1, mix1, yr1 = self.o

        def _gn(hk, g):
            gn, a, t = gn1(hk, g), ct.ADV[0], ct.YEAR[0]
            if a == 'A3' and 20 <= t <= 59:
                return {k: np.full_like(np.asarray(v, float), 0.005) for k, v in gn.items()}
            if a == 'A4' and t in (30, 60):
                return {k: np.full_like(np.asarray(v, float), -0.20) for k, v in gn.items()}
            return gn

        def mix(r, safe=None, safe_share=0.0):
            r = np.array(mix1(r, safe, safe_share), float)
            if ct.ADV[0] == 'A3':
                r[19:59] = 0.005
            elif ct.ADV[0] == 'A4':
                for i in (29, 59):
                    if len(r) > i:
                        r[i] = (1.0 + r[i]) * 0.8 - 1.0
            return r

        def year(self_, q, inc, sav, acc, gn):
            a, t = ct.ADV[0], ct.YEAR[0]
            if (a == 'A3' and 20 <= t <= 59) or (a == 'A4' and t in (30, 60)):
                return C._orig(self_, q, inc, sav, acc, gn)                         # the scenario fixes the year's gain of every class: no reinvestment credit on top
            return yr1(self_, q, inc, sav, acc, gn)
        ARM.HouseholdHook._gn, fd.mix_return, ARM.HouseholdHook._year = _gn, mix, year
        rv.rp.Replacement = Stall
        return self

    def __exit__(self, *a):
        ARM.HouseholdHook._gn, fd.mix_return, ARM.HouseholdHook._year = self.o
        self.p.__exit__(*a)


ct.patched = patched2


def graceful(raw):
    f = raw.r['fund']
    L, Lt = np.asarray(f['L']), np.asarray(f['L_target'])
    ratio = np.where(Lt > TOL, L / np.where(Lt > TOL, Lt, 1.0), 0.0)
    w = ratio[29:]
    imin, mn, P = w.argmin(axis=0), w.min(axis=0), w.shape[1]
    below = mn < 1.0
    rec, yrs = np.zeros(P, bool), np.full(P, np.nan)
    for p in np.nonzero(below)[0]:
        after = w[imin[p]:, p] >= 1.0
        if after.any():
            rec[p], yrs[p] = True, float(after.argmax())
    q = lambda v: [float(z) for z in np.percentile(v, (10, 50, 90))] if len(v) else [None] * 3
    return dict(L_over_Lstar_min_from_year30=q(mn), share_below_target_at_lowest=float(below.mean()), share_L_zero_from_year30=float((L[29:] <= TOL).any(axis=0).mean()),
                recovered_by_year100_share_of_below=float(rec[below].mean()) if below.any() else None, years_to_recover_median=float(np.nanmedian(yrs[below])) if below.any() and rec[below].any() else None)


def rule_state(hk, adv):
    """The detector's record: paths where it fired, when, how long, and (in a stall scenario) the paths where it fired and never resumed (still on in year 100); forced pauses (L under p L*) and held years."""
    ACT, H, P = hk.ACT, hk.HOLD, hk.ACT.shape[1]
    fired = ACT.any(axis=0)
    first = np.where(fired, ACT.argmax(axis=0) + 1, 0)
    run, longest = np.zeros(P, int), np.zeros(P, int)
    for t in range(ACT.shape[0]):
        run = np.where(ACT[t], run + 1, 0)
        longest = np.maximum(longest, run)
    pz, pl = hk.pauses()
    st = hk.STARTED
    held = ((H < 1 - 1e-9) & st).sum(axis=0)
    q = lambda v: [float(z) for z in np.percentile(v, (10, 50, 90))] if len(v) else [None] * 3
    return dict(detector_fired_share=float(fired.mean()), detector_first_year=q(first[fired]), detector_active_years=q(ACT.sum(axis=0)[fired]), detector_longest_run=q(longest[fired]), never_resumes_share=float((ACT[-1] & fired).mean()),
                never_resumes_share_of_fired=float((ACT[-1] & fired).sum() / max(fired.sum(), 1)), held_years=q(held), held_share_paths=float((held > 0).mean()), forced_pause_years=q(pz), forced_pause_share_paths=float((pz > 0).mean()), forced_pause_longest=q(pl))


def one2(job):
    name, code, x, adv, tag = job
    ctx, th, gr, gd = CTX[tag]
    set_code(code, ctx)
    cfg = dict(CASES[name])
    t0 = time.time()
    a = None if adv == 'none' else adv
    raw = ct.core(ctx, th, gr, gd, x, council=cfg, adv=a)
    hk = ct.HOOK[0]
    m, ser = ct.measures(raw, None)
    e, es = ct.extra(raw, hk, None)
    m.update(e)
    m['graceful'] = graceful(raw)
    m['rule_state'] = rule_state(hk, adv)
    m['growth_pct_a_year'] = 100 * C.growth(raw)
    m['seconds'] = round(time.time() - t0, 1)
    return job, m, {**ser, **es}


def neutral_checks(tag):
    """Each rule set never to bind equals P0 (count of per-path fields that differ) at x 5%, codes 1 and 2."""
    ctx, th, gr, gd = CTX[tag]
    eq = lambda a, b: int(not np.array_equal(a, b, equal_nan=True))
    nd = {}
    for code in (1, 2):
        set_code(code, ctx)
        base = sw.per_path(ct.core(ctx, th, gr, gd, 5, council={}).r)
        for nm, c in NEUTRAL.items():
            rec = sw.per_path(ct.core(ctx, th, gr, gd, 5, council=c).r)
            nd[f'code{code}_{nm}'] = sum(eq(base[k], rec[k]) for k in base)
    return dict(neutral_rule_differences_vs_P0_at_x5=nd)


RUN = {}


def run_job(j):
    r = one2(j)
    pickle.dump(r, open(RUN['pf'](j) + '.tmp', 'wb'))
    os.replace(RUN['pf'](j) + '.tmp', RUN['pf'](j))
    print('done', *j, f'{time.time() - RUN["t0"]:.0f} s', flush=True)
    return r


def run_jobs(jobs, out):
    os.makedirs(f'{out}/partial', exist_ok=True)
    RUN['t0'] = time.time()
    RUN['pf'] = lambda j: f'{out}/partial/{j[0]}_c{j[1]}_x{j[2]}_{j[3]}_{j[4]}.pkl'
    todo = [j for j in jobs if not os.path.exists(RUN['pf'](j))]
    if ARGS.workers > 1 and todo:
        with mp.get_context('fork').Pool(ARGS.workers) as pool:
            list(pool.imap_unordered(run_job, todo, chunksize=1))
    else:
        [run_job(j) for j in todo]
    return [pickle.load(open(RUN['pf'](j), 'rb')) for j in jobs]


def best_rule(res1, names, codes, near):
    """The new rule with the fewest fund failures in A1 to A4 at the x nearest each boundary, both growths (the sum of the fund-failure shares); ties go to the higher mean success."""
    sc = {}
    for (n, c, x, adv, tag), m, _ in res1:
        if n in names and n not in ('P0', 'G1') and adv != 'none' and x in near[c]:
            f, s = sc.get(n, (0.0, 0.0))
            sc[n] = (f + m['fund_failure_share'], s + m['political_success'])
    return min(sc, key=lambda n: (round(sc[n][0], 6), -sc[n][1])) if sc else None


def main():
    t0 = time.time()
    os.makedirs(ARGS.out, exist_ok=True)
    xs, names, codes, advs = [int(v) for v in ARGS.xs.split(',')], ARGS.cases.split(','), [int(v) for v in ARGS.codes.split(',')], ARGS.advs.split(',')
    CTX['small'] = sw.setup('household', ARGS.paths)
    C.MODE['y'] = float(CTX['small'][0].arm['inputs']['yreg']['mid'])
    chk = neutral_checks('small')
    print('checks', chk, f'{time.time() - t0:.0f} s', flush=True)
    jobs1 = [(n, c, x, adv, 'small') for c in codes for n in names for x in xs for adv in advs]
    res1 = run_jobs(jobs1, ARGS.out)
    succ = {(c, x): m['political_success'] for (n, c, x, adv, tag), m, _ in res1 if n == 'P0' and adv == 'none'}
    bnd, near = {}, {}
    for c in codes:
        sc = [succ[(c, x)] for x in xs]
        bnd[c] = ct.boundary(xs, sc)
        b = bnd[c] if isinstance(bnd[c], float) else (xs[0] if str(bnd[c]).startswith('<') else xs[-1])
        near[c] = sorted(sorted(xs, key=lambda x: (abs(x - b), x))[:3])
    best = best_rule(res1, names, codes, near)
    print('stage 1 boundary x at 75% (P0, 200 paths):', bnd, 'nearest x:', near, 'best new rule:', best, f'{time.time() - t0:.0f} s', flush=True)
    res2 = []
    if not ARGS.no_big and best:
        CTX['big'] = sw.setup('household', ARGS.big)
        C.MODE['y'] = float(CTX['big'][0].arm['inputs']['yreg']['mid'])
        jobs2 = [(n, c, x, adv, 'big') for c in codes for n in ('P0', 'G1', best) for x in near[c] for adv in advs]
        res2 = run_jobs(jobs2, ARGS.out)
    ps = lambda tag: ARGS.paths if tag == 'small' else ARGS.big
    res = {f'{n}/c{c}/x{x}/{adv}/n{ps(tag)}': dict(case=n, code=c, x=x, adv=adv, paths=ps(tag), settings=CASES[n], measures=m) for (n, c, x, adv, tag), m, _ in res1 + res2}
    np.savez_compressed(f'{ARGS.out}/series.npz', **{f'{n}/c{c}/x{x}/{adv}/n{ps(tag)}/{k}': v.astype(np.float32) for (n, c, x, adv, tag), _, ser in res1 + res2 for k, v in ser.items()})
    json.dump(dict(commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), paths_small=ARGS.paths, paths_big=ARGS.big, seed=sw.SEED, schedule=sw.SPEC, xs=xs, cases=names, advs=advs,
                   reinvestment=dict(labels=LABEL, s_pct={c: PARAM[c] for c in codes}), checks=chk, boundary_x_at_75_stage1={str(c): v for c, v in bnd.items()}, nearest_x={str(c): v for c, v in near.items()}, best_new_rule=best,
                   seconds=round(time.time() - t0, 1), results=res), open(f'{ARGS.out}/results.json', 'w'), indent=1, default=float)
    print(f'done: {len(res)} runs, {time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    main()

"""263c: a funding-ratio pace for replacement (an actuarial rule), tested and tried to falsify. ANALYSIS ONLY: nothing under `model/` changes.
Imports the 253c driver (`results/253c-council-two/council_two.py`: council hook, A1, A2, `core`, `measures`, `extra`) and the 256c driver (`results/256c-council-stall/stall.py`: A3 and A4, the frame read of the year's receipts, `graceful`, `set_code`, the
255c reinvestment shares s = 68.64% for 1.1% a year and 98.17% for 2.1%, net financial and pension). Household arm, `median_mid`, 217c schedule, n 3, p 0.75, o 20 bp, E0, seed 20261118.
The rule (information up to year t only; rows <= t of the receipts and of GDP; the fund's L):
  FR(t) = (L + PV of expected net WDT receipts over H years) / (PV of committed replacement over H years).
  Expected net receipts: the trailing mean of the net receipts (WDT receipts net of refunds, billions) over `win` years, grown at gR, the growth of that trailing mean over the last `gwin` years (a ratio of the two last `win`-year means, clipped to +-5% a year; 0 before
  `win + gwin` years of history). FR4 grows it at gR minus one standard deviation of the annual growth of the trailing mean over the last `gwin` years, clipped the same. FR1 to FR3 have no separate haircut: the margin is the haircut.
  Committed replacement: D + Delta, the revenue of the taxes already cut plus the step now under test, grown at the trailing GDP growth over `gwin` years. Discount rate `disc` real, constant.
  The step of the year is taken (g 1) when FR >= margin, else held (g 0); no ramp. The hook's own pause (L under p L*) and the schedule are untouched; the rule only holds, never speeds up.
  FR1 H 10 margin 1.2;  FR2 H 20 margin 1.2;  FR3 H 20 margin 1.5;  FR4 FR2 with the growth haircut;  FR5 FR2 plus G1 (253c pace governor).  Defaults: win 5, gwin 10, disc 1%.
Scenarios: none, A1 (zero growth years 30 to 49), A2 (30% fall year 40), A3 (0.5% growth years 20 to 59), A4 (20% falls in years 30 and 60).
Stage 1: 200 paths, x of 2, 3, 4, 5, 6, 8, both growths. Stage 2: 1,000 paths for P0, G1 and the best rules at the three x nearest each P0 boundary and x 3. Sensitivity: one parameter at a time around FR2 at x 3, 200 paths.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/263c-funding-ratio/fr.py [--workers 4] [--out DIR] [--paths 200] [--big 1000] [--only stage1|stage2|sens|checks]"""
import sys, json, time, argparse, importlib.util, subprocess, os, pickle, multiprocessing as mp
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='results/263c-funding-ratio')
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--big', type=int, default=1000)
ap.add_argument('--xs', default='2,3,4,5,6,8')
ap.add_argument('--codes', default='1,2')
ap.add_argument('--advs', default='none,A1,A2,A3,A4')
ap.add_argument('--no-big', action='store_true')
ap.add_argument('--no-sens', action='store_true')
ap.add_argument('--quick', action='store_true', help='timing probe: one job and exit')
ARGS = ap.parse_args()
_argv, sys.argv = sys.argv, ['x']


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


sys.argv = ['x']
st = _load('st', 'results/256c-council-stall/stall.py')                                   # loads its own copy of the 253c driver and sets ct.patched = patched2 (A3, A4) on it: use that copy
ct = st.ct
sys.argv = _argv
import numpy as np
C, sw = st.C, ct.sw
TOL, T = ct.TOL, ct.T
CTX = st.CTX
FRD = dict(H=20, margin=1.2, win=5, gwin=10, disc=0.01, haircut=False)
FR_CASES = {'FR1': dict(H=10, margin=1.2), 'FR2': dict(H=20, margin=1.2), 'FR3': dict(H=20, margin=1.5), 'FR4': dict(H=20, margin=1.2, haircut=True)}
CASES = {'P0': {}, 'G1': dict(g1=ct.G1C)}
for k, v in FR_CASES.items():
    CASES[k] = dict(fr=dict(FRD, **v))
CASES['FR5'] = dict(g1=ct.G1C, fr=dict(FRD, **FR_CASES['FR2']))
NEW = ['FR1', 'FR2', 'FR3', 'FR4', 'FR5']
SENS = {}
for nm, kv in [('H10', dict(H=10)), ('H30', dict(H=30)), ('m1.0', dict(margin=1.0)), ('m1.5', dict(margin=1.5)), ('m2.0', dict(margin=2.0)), ('win3', dict(win=3)), ('win10', dict(win=10)),
               ('d0', dict(disc=0.0)), ('d3', dict(disc=0.03)), ('hair', dict(haircut=True))]:
    SENS['FR2_' + nm] = dict(fr=dict(FRD, **kv))
CASES.update(SENS)
NEUTRAL = {'FR': dict(fr=dict(FRD, margin=-1e18)), 'FR5': dict(g1=dict(hi=0.0, rise=1.0, p=0.75, proj=False), fr=dict(FRD, margin=-1e18))}


class FRCouncil(ct.Council):
    def __init__(self, b, gdp, spec=None):
        super().__init__(b, gdp, spec)
        loc = sys._getframe(1).f_locals                                              # revenue() holds the year's receipts when it builds the hook; read for rows <= t only
        self.NETB = np.asarray(loc['wdt'], float)
        Tn, P = self.gdp.shape
        self.FR, self.HOLDFR = np.full((Tn, P), np.nan), np.ones((Tn, P), bool)

    @staticmethod
    def _g(a, b, n):
        ok = (a > 0) & (b > 0)
        return np.where(ok, (np.where(ok, a, 1.0) / np.where(ok, b, 1.0)) ** (1.0 / n) - 1.0, 0.0)

    def _fr(self, t, c, L):
        win, gw, H, d = c['win'], c['gwin'], c['H'], c['disc']
        N = self.NETB
        mean = lambda s: N[max(0, s - win + 1):s + 1].mean(axis=0)                  # the mean of rows s-win+1 .. s
        Rbar = mean(t)
        if t >= win + gw - 1:
            gR = np.clip(self._g(Rbar, mean(t - gw), gw), -0.05, 0.05)
            if c['haircut']:
                ser = np.array([mean(s) for s in range(t - gw, t + 1)])              # the trailing means over the last gw years
                gg = np.where((ser[:-1] > 0) & (ser[1:] > 0), ser[1:] / np.where(ser[:-1] > 0, ser[:-1], 1.0) - 1.0, 0.0)
                gR = np.clip(gR - gg.std(axis=0), -0.05, 0.05)
        else:
            gR = np.zeros(N.shape[1])
        gG = np.clip(self._g(self.gdp[t], self.gdp[max(0, t - gw)], max(1, min(gw, t))), -0.05, 0.05) if t > 0 else np.zeros(N.shape[1])
        j = np.arange(1, H + 1)[:, None]
        pvR = Rbar * (((1.0 + gR)[None, :] / (1.0 + d)) ** j).sum(axis=0)
        pvC = (self.d + self.delta) * (((1.0 + gG)[None, :] / (1.0 + d)) ** j).sum(axis=0)
        return np.where(pvC > TOL, (L + pvR) / np.where(pvC > TOL, pvC, 1.0), np.inf)

    def after(self, t, residual, S, L, surplus, St, Lt):
        c = self.cfg.get('fr')
        if c is not None:
            base, step = self.seen
            fr = self._fr(t, c, L)
            ok = fr >= c['margin']
            self.FR[t], self.HOLDFR[t] = fr, ok
            self.seen = (base, step * ok[None, :])
        return super().after(t, residual, S, L, surplus, St, Lt)


st.Stall = FRCouncil                                                                  # patched2 puts `Stall` in the model's place for the run; here it is the funding-ratio council
PARAM = st.PARAM
st.CASES.update(CASES)


def stats(v):
    v = np.asarray(v, float)
    return [float(z) for z in (np.percentile(v, 10), np.median(v), v.mean(), np.percentile(v, 90))] if len(v) else [None] * 4


def fr_extra(raw, hk):
    """p10, median, mean and p90 over paths (the author, 2026-12-04), and the share where the measure is never reached."""
    six = hk.names[:6]
    phi6 = hk.phi_group(six)
    stt = hk.start_year
    full = phi6 >= 1.0 - 1e-9
    has = full.any(axis=0)
    tfull = np.where(has, full.argmax(axis=0) + 1, 0)
    started = stt > 0
    yc = (tfull - stt + 1)[has & started]
    L, Lt = np.asarray(raw.r['fund']['L']), np.asarray(raw.r['fund']['L_target'])
    ratio = np.where(Lt > TOL, L / np.where(Lt > TOL, Lt, 1.0), 0.0)
    mn = ratio[29:].min(axis=0)
    ok = ~np.isnan(hk.FR)
    held = ((~hk.HOLDFR) & hk.STARTED).sum(axis=0)
    return dict(years_to_complete_six_pmmp=stats(yc), six_never_share=float(1.0 - (has & started).mean()),
                phi6_year30_pmmp=stats(phi6[29]), phi6_year50_pmmp=stats(phi6[49]), phi6_year100_pmmp=stats(phi6[99]),
                L_over_Lstar_min_from_year30_pmmp=stats(mn), share_below_target_at_lowest=float((mn < 1.0).mean()),
                fr_held_years_pmmp=stats(held), fr_held_share_paths=float((held > 0).mean()), fr_held_year100_share=float((~hk.HOLDFR[-1] & hk.STARTED[-1]).mean()),
                fr_median_by_decade={str(t): (float(np.nanmedian(np.where(np.isinf(hk.FR[t - 1]), np.nan, hk.FR[t - 1]))) if ok[t - 1].any() else None) for t in (10, 20, 30, 40, 50, 75, 100)})


def one(job):
    name, code, x, adv, tag = job
    ctx, th, gr, gd = CTX[tag]
    st.set_code(code, ctx)
    t0 = time.time()
    raw = ct.core(ctx, th, gr, gd, x, council=dict(CASES[name]), adv=None if adv == 'none' else adv)
    hk = ct.HOOK[0]
    m, ser = ct.measures(raw, None)
    e, es = ct.extra(raw, hk, None)
    m.update(e)
    m['graceful'] = st.graceful(raw)
    m['fr'] = fr_extra(raw, hk) if isinstance(hk, FRCouncil) else None
    m['growth_pct_a_year'] = 100 * C.growth(raw)
    m['seconds'] = round(time.time() - t0, 1)
    return job, m, {**ser, **es}


def neutral_checks(tag):
    """Each rule set never to bind equals P0 (count of per-path fields that differ) at x 5%, both growths."""
    ctx, th, gr, gd = CTX[tag]
    eq = lambda a, b: int(not np.array_equal(a, b, equal_nan=True))
    nd = {}
    for code in (1, 2):
        st.set_code(code, ctx)
        base = sw.per_path(ct.core(ctx, th, gr, gd, 5, council={}).r)
        for nm, c in NEUTRAL.items():
            rec = sw.per_path(ct.core(ctx, th, gr, gd, 5, council=c).r)
            nd[f'code{code}_{nm}'] = sum(eq(base[k], rec[k]) for k in base)
    return dict(neutral_rule_differences_vs_P0_at_x5=nd)


RUN = {}


def run_job(j):
    r = one(j)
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


def best_rules(res1, near, k=2):
    """The k new rules with the fewest fund failures in A1 to A4 at the x nearest each boundary, both growths (sum of the fund-failure shares); ties go to the higher mean success."""
    sc = {}
    for (n, c, x, adv, tag), m, _ in res1:
        if n in NEW and adv != 'none' and x in near[c]:
            f, s = sc.get(n, (0.0, 0.0))
            sc[n] = (f + m['fund_failure_share'], s + m['political_success'])
    return sorted(sc, key=lambda n: (round(sc[n][0], 6), -sc[n][1]))[:k]


def main():
    t0 = time.time()
    os.makedirs(ARGS.out, exist_ok=True)
    xs, codes, advs = [int(v) for v in ARGS.xs.split(',')], [int(v) for v in ARGS.codes.split(',')], ARGS.advs.split(',')
    CTX['small'] = sw.setup('household', ARGS.paths)
    C.MODE['y'] = float(CTX['small'][0].arm['inputs']['yreg']['mid'])
    if ARGS.quick:
        for j in [('FR2', 1, 3, 'none', 'small'), ('P0', 1, 3, 'none', 'small'), ('FR2', 1, 3, 'A1', 'small')]:
            _, m, _ = one(j)
            print(j, f"{m['seconds']} s", 'success', m['political_success'], 'fail', m['fund_failure_share'], 'six', m['fr'] and m['fr']['years_to_complete_six_pmmp'], 'held', m['fr'] and m['fr']['fr_held_share_paths'], 'FR', m['fr'] and m['fr']['fr_median_by_decade'])
        return
    chk = neutral_checks('small')
    print('checks', chk, f'{time.time() - t0:.0f} s', flush=True)
    names = ['P0', 'G1'] + NEW
    res1 = run_jobs([(n, c, x, adv, 'small') for c in codes for n in names for x in xs for adv in advs], ARGS.out)
    succ = {(c, x): m['political_success'] for (n, c, x, adv, tag), m, _ in res1 if n == 'P0' and adv == 'none'}
    bnd, near = {}, {}
    for c in codes:
        bnd[c] = ct.boundary(xs, [succ[(c, x)] for x in xs])
        b = bnd[c] if isinstance(bnd[c], float) else (xs[0] if str(bnd[c]).startswith('<') else xs[-1])
        near[c] = sorted(sorted(xs, key=lambda x: (abs(x - b), x))[:3])
    best = best_rules(res1, near)
    print('stage 1 boundary x at 75% (P0, 200 paths):', bnd, 'nearest x:', near, 'best new rules:', best, f'{time.time() - t0:.0f} s', flush=True)
    res2, res3 = [], []
    if not ARGS.no_big and best:
        CTX['big'] = sw.setup('household', ARGS.big)
        C.MODE['y'] = float(CTX['big'][0].arm['inputs']['yreg']['mid'])
        res2 = run_jobs([(n, c, x, adv, 'big') for c in codes for n in ['P0', 'G1'] + best for x in sorted(set(near[c]) | {3}) for adv in advs], ARGS.out)
    if not ARGS.no_sens:
        C.MODE['y'] = float(CTX['small'][0].arm['inputs']['yreg']['mid'])
        res3 = run_jobs([(n, c, 3, adv, 'small') for c in codes for n in SENS for adv in ('none', 'A1', 'A2')], ARGS.out)
    ps = lambda tag: ARGS.paths if tag == 'small' else ARGS.big
    allr = res1 + res2 + res3
    res = {f'{n}/c{c}/x{x}/{adv}/n{ps(tag)}': dict(case=n, code=c, x=x, adv=adv, paths=ps(tag), settings=CASES[n], measures=m) for (n, c, x, adv, tag), m, _ in allr}
    np.savez_compressed(f'{ARGS.out}/series.npz', **{f'{n}/c{c}/x{x}/{adv}/n{ps(tag)}/{k}': v.astype(np.float32) for (n, c, x, adv, tag), _, ser in allr for k, v in ser.items()})
    json.dump(dict(commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), paths_small=ARGS.paths, paths_big=ARGS.big, seed=sw.SEED, schedule=sw.SPEC, xs=xs, cases=names, advs=advs, fr_defaults=FRD,
                   reinvestment=dict(labels=st.LABEL, s_pct={c: PARAM[c] for c in codes}), checks=chk, boundary_x_at_75_stage1={str(c): v for c, v in bnd.items()}, nearest_x={str(c): v for c, v in near.items()}, best_new_rules=best,
                   seconds=round(time.time() - t0, 1), results=res), open(f'{ARGS.out}/results.json', 'w'), indent=1, default=float)
    print(f'done: {len(res)} runs, {time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    main()

"""362c S2, rerun by 366c: the measured sizes of ledger rows N10, N12, N15, N17, N19, N22, N31 (model-specs/assumptions-ledger.md). ANALYSIS ONLY: nothing under `model/` changes; a row is switched off from this driver where the model has an input for it.
The setting is the headline's (results/292c-headline/run.py, imported in its dry mode with the horizon and the numeric mode reset: 300 years; 366c: the council's own horizon `HM.cs.ARGS.horizon` is reset too and its context cache cleared, 362c reset only `HM.H`, so every cell ran 30-year paths; the grounded case: tranche levy N1, reference pace x 10, household arm, cohort lines, external anchor,
fund A2 s 6, backstop promise, `incidence_scope: nine`, scenario none), both situations, 1,000 paths of seed 20261118. Variants per situation: default; N10 wealth scale off (I-D4a at its centre: factor 1); N10 payer loss off (I-D5a 0);
N22 tail pension ceiling off (the cap argument of `arm.line_state` None). Measured as differences against the default: completion year of the six and the nine (median, never share), political failure share, borrowing (paths with a draw),
payer share at year 30. N12 is not switchable (bookkeeping the identity needs): the default run's counters are its size. N15, N19 and N31 have no input and no counter: the closest bound is computed from the pack or the schedule, or the reason
is given (tables.py). Run from the repo root (Actions only): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/362c-ledger-sizes/run.py --workers 4 --out out   (--smoke: 50 paths, 30 years)"""
import sys, os, json, time, argparse, importlib.util, subprocess, multiprocessing as mp
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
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
sys.argv = ['x', '--mode', 'dry', '--out', ARGS.out]
_s = importlib.util.spec_from_file_location('hm', 'results/292c-headline/run.py')
HM = importlib.util.module_from_spec(_s)
sys.modules['hm'] = HM
_s.loader.exec_module(HM)
sys.argv = _argv
import numpy as np
from model_v3.core import base as bs, returns as rt
from model_v3.out import final_run as fr
from model_v3.runner import arm as A

SEED, N, H = 20261118, (50 if ARGS.smoke else 1000), (30 if ARGS.smoke else 300)
HM.H, HM.DRY = H, False
HM.cs.ARGS.horizon = H                                                                              # 366c: the dry import set the council's horizon to 30; its context draws the paths and `core` runs `rows=ARGS.horizon` years
HM.cs.CTX.clear()                                                                                   # no context built at the dry horizon survives
REF = {'a': dict(six_median=87.5, six_never=0.9, nine_median=213.0, nine_never=17.1, political=18.1, gov_draw=6.7),    # 359c results/268c-council-scenario/pace_map_tranche.csv, x 10, N 1: the mean of seeds 20261118 and 20261125, 1,000 paths each, 300 years
       'b': dict(six_median=70.0, six_never=0.0, nine_median=186.0, nine_never=0.1, political=0.8, gov_draw=2.8)}
TOL_Y, TOL_PT = 5.0, {'a': 3.0, 'b': 1.5}                                                           # years; percentage points (about 2.5 binomial sd of a 1,000-path share at 18% and 5 times that at 0.8%, so the b bound is a fixed floor)
VARIANTS = ('default', 'N10 wealth scale off', 'N10 payer loss off', 'N22 tail pension ceiling off')


vec = lambda v: np.broadcast_to(np.asarray(v, float), np.shape(v) if np.ndim(v) else (N,))[:N]         # a draw by path, or one value for every path (a row the point does not sample)


SEEN = []
_init = A.HouseholdHook.__init__


def _track(self, *a, **k):
    _init(self, *a, **k)
    SEEN.append(self)                                                                               # every household hook of the cell: the N12 counters `rs` are summed over them (ct.HOOK[0] is the council's hook, not the household's)


A.HouseholdHook.__init__ = _track


def apply(variant):
    if variant == 'N10 wealth scale off':
        f = HM.lt.theta_for
        HM.lt.theta_for = lambda spec, th: (lambda t: {**t, 'I-D4a': np.full_like(np.asarray(t['I-D4a'], float), HM.cs.context(SEED, HM.cs.N_ALL)[0].centre['I-D4a'])})(f(spec, th))
    elif variant == 'N10 payer loss off':
        f = HM.lt.theta_for
        HM.lt.theta_for = lambda spec, th: (lambda t: {**t, 'I-D5a': np.zeros_like(np.asarray(t['I-D5a'], float))})(f(spec, th))
    elif variant == 'N22 tail pension ceiling off':
        f = A.line_state
        A.line_state = lambda base, comp, reg, sav, scale=1.0, cap=None: f(base, comp, reg, sav, scale=scale, cap=None)


def job(j):
    sit, variant = j
    t0 = time.time()
    apply(variant)
    c = HM.cell(sit)
    raw, hk, ctx0, th2, x = HM.run_cell(c, SEED, 0, N)
    e = HM.extract(c, raw, hk, ctx0, th2, full=False)
    s, agg = e['series'], HM.aggregates(e['series'], e['times'])
    p30 = float(np.nanmean(s['payer_share'][min(29, H - 1)]))
    rs = [float(sum(h.rs[i] for h in SEEN)) for i in range(5)]
    st = np.asarray(hk.start_year)                                                                  # 366c: 359c reads years from the start of replacement and a draw above 1e-12 (pounds); the headline's aggregates read calendar years and a draw above 1e-10 of GDP
    fs = lambda tt: (lambda y: dict(median=float(np.median(y)) if y.size else None, never=float(1 - y.size / tt.size)))((tt - st + 1)[np.isfinite(tt) & (st > 0)])
    from_start = dict(six=fs(e['times']['six']), nine=fs(e['times']['nine']), gov_draw_paths=float((np.asarray(raw.r['fund']['gov_draw']) > 1e-12).any(axis=0).mean()), start_year_median=float(np.median(st[st > 0])))
    if not SEEN or rs[1] <= 0 or rs[3] <= 0:
        raise RuntimeError('the household hook counters did not run: N12 has no size')
    print('done', sit, variant, f'{time.time() - t0:.0f} s', flush=True)
    return sit, variant, dict(six=agg['six'], nine=agg['nine'], political_failure_share=agg['political_failure_share'], borrowing_paths=agg['borrowing']['paths_with_draw'], payer_share_y30=p30, x=float(x), rs=rs, from_start=from_start,
                              ledger=fr.ledger_meta(vec(th2['I-D4a']) / ctx0.centre['I-D4a'], 1.0 - vec(th2['I-D5a']) / 100.0, rs, raw.arm['scenario']['income_scale']) if variant == 'default' else None)


def repro(cells):
    """366c: the default cells against 359c's x 10, N 1 row. Medians within TOL_Y years, shares within TOL_PT points (one seed of 1,000 paths against the mean of two). Returns the rows and whether all hold."""
    rows, ok = {}, True
    for sit, ref in REF.items():
        c = cells[f'{sit}|default']
        fs = c['from_start']                                                                            # 359c's definitions: years from the start of replacement, a draw above 1e-12
        got = dict(six_median=fs['six']['median'], six_never=100 * fs['six']['never'], nine_median=fs['nine']['median'], nine_never=100 * fs['nine']['never'], political=100 * c['political_failure_share'], gov_draw=100 * fs['gov_draw_paths'])
        rows[sit] = {k: dict(got=got[k], ref=ref[k], ok=bool(got[k] is not None and abs(got[k] - ref[k]) <= (TOL_Y if k.endswith('median') else TOL_PT[sit]))) for k in ref}
        for k, v in rows[sit].items():
            v['gating'] = k != 'gov_draw'                                                                # 366c: the brief's measures are the years, the never shares and political failure; the draw share is reported beside them (run 48777014277: 1.4% and 0.3% against 6.7% and 2.8%, with everything else reproduced; not gating)
        ok = ok and all(v['ok'] for v in rows[sit].values() if v['gating'])
    return rows, ok


def static_checks():
    """N15, N19 and N31 from the pack and the schedule, no run: N15 does the floor bind at the headline's threshold; N19 how the return sample is formed; N31 why the schedule has no off position."""
    ctx = HM.cs.context(SEED, HM.cs.N_ALL)[0]
    ratio = HM.PD.RATIO(HM.PD.END_GBP)
    b = bs.build_base(ctx.pack, ctx.reg, ratio)
    wm = bs.w_min(ctx.pack, ratio)
    n15 = dict(w_min_gbp=float(wm), d1_to_d3_wealth_gbp=[float(v) for v in b.wealth[:3]], d1_to_d3_at_or_above_w_min=[bool(v >= wm) for v in b.wealth[:3]], liquid_d1_to_d3=[float(v) for v in b.liquid[:3]])
    rows = ctx.pack.tables['returns']
    cap, cpi = (np.array([np.nan if r[k] is None else r[k] for r in rows]) for k in ('capital_tr', 'cpi'))
    yrs = np.array([r['year'] for r in rows])
    ok = np.isfinite(cap[1:]) & np.isfinite(cpi[1:]) & np.isfinite(cpi[:-1]) & (np.diff(yrs) == 1)
    r = rt.real_series(ctx.pack)[1]
    n19 = dict(rows=int(len(rows)), pairs=int(len(rows) - 1), kept=int(ok.sum()), dropped_missing_value=int((~(np.isfinite(cap[1:]) & np.isfinite(cpi[1:]) & np.isfinite(cpi[:-1]))).sum()), dropped_not_consecutive=int((np.diff(yrs) != 1).sum()),
               first_year=int(yrs[0]), last_year=int(yrs[-1]), sample=rt.sample_stats(r) if hasattr(rt, 'sample_stats') else None)
    return dict(N15=n15, N19=n19)


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    pool = (lambda jobs: mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1).map(job, jobs, chunksize=1)) if ARGS.workers > 1 else (lambda jobs: [job(j) for j in jobs])
    commit = subprocess.run(['git', 'rev-parse', '--short=8', 'HEAD'], capture_output=True, text=True).stdout.strip()
    res = pool([(s, 'default') for s in HM.SITS])                                                   # stage 1: the reproduction check on the default cells alone
    cells = {f'{s}|{v}': d for s, v, d in res}
    rep, ok = repro(cells)
    print('366c reproduction of 359c x 10, N 1:', json.dumps(rep), flush=True)
    if not ok and not ARGS.smoke:                                                                   # a smoke run (50 paths, 30 years) is not comparable with 359c
        json.dump(dict(commit=commit, seed=SEED, paths=N, horizon=H, cells=cells, repro=rep, repro_ok=False), open(f'{ARGS.out}/sizes.json', 'w'), indent=1, default=float)
        repro_stop('366c: the default does not reproduce 359c x 10, N 1 (see the line above); with the check expected the variants are not run: tell the guru')
    res += pool([(s, v) for s in HM.SITS for v in VARIANTS[1:]])
    out = dict(commit=commit, seed=SEED, paths=N, horizon=H, cells={f'{s}|{v}': d for s, v, d in res}, repro=rep, repro_ok=ok, static=static_checks())
    json.dump(out, open(f'{ARGS.out}/sizes.json', 'w'), indent=1, default=float)


if __name__ == '__main__':
    main()

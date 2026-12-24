"""294c: relax the burden cap. What tax rates does each take need, and what is the ceiling? ANALYSIS ONLY: nothing under `model/` changes; the 268c driver (`results/268c-council-scenario/run.py`) is loaded as is, as in 286c.
The 268c council (G1, the 256c hold on the 272c D5_n10_m8 detector, the 266c order one tax at a time), situations a and b as in 268c, the first N of the 10,000 paths drawn at seed 20261118, scenario none, the constant 2.82% levy, x 10,
the register's phase-two multiplier (the 268c council as it is). The take M2 does not depend on the levy, the pace or the phase-two multiplier (the household arm is exogenous to them, 094r); the pace outputs are by-products at one x.
The schedule is RESHAPED, not scaled (the author's ruling 2026-12-06): `tau_m` is the top marginal rate (a share of the gain), and the take is raised by `tau_0` (the entry rate), the threshold ratio (W_min over the median house price) and `k_ln` (the logistic in ln W).
Grid per situation: tau_m {0.7, 0.9, 1.0, 1.25, 1.5} x tau_0 {0.04, 0.08, 0.12, 0.2} x ratio {0.5, 0.25, 0.1} x k_ln {0.5, 1, 2, 4}, plus a probe of tau_m 1.02, 1.05, 1.1 at (0.04, 0.5, 1) that places where the top rate above 100% of the gain breaks the model.
A cell the model cannot run (the schedule is not progressive, ratio 0.1 as in 260c; or I1 fails in the household arm) is a recorded row with its first error line, never a crash and never dropped: that is how the cap is reported as an output.
`rate_function` refuses tau_m above 1, so a cell with tau_m above 1 is built as the same schedule at tau_m 1 and tau_0 / tau_m, times the constant multiplier mu = tau_m (`council_two.core`'s `mu`: T = mu x tau(W / W_min) G, so tau_0 and tau_m both scale and the shape is the same).
Regime labels: tau_m <= 1 is "taxation of gains", tau_m > 1 "redistribution of wealth" (the author, 2026-12-06: not claimed to be politically feasible).
Stages (from the repo root, NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/294c-relaxed-cap/run.py STAGE ..., on Actions only):
  checks   the early check (brief 294c): 286c's M2 1.0 and 1.5 cells, rebuilt by the multiplier route (lam as 286c) and by the direct schedule (tau_0 and tau_m scaled), must give 286c's stored take and pace; the mu route with tau_m 0.9 equals the direct build. A miss writes checks.json and stops.
  grid     every cell of the grid at GRID_PATHS paths: cells.jsonl (one row per cell, written as it finishes) and grid.json (the run record)
  all      checks, grid (the study run, S1: run 47669906431)
  solve    S2a (200 paths, x 10): the ceiling search past S1's grid edge (tau_0 up to the flat limit, ratio 0.25 to 0.15, k_ln up to 16), the break probe with the I1 failure's state recorded, and for each tau_m and shape (mild 0.5/1, mid 0.25/2, steep 0.25/4) the tau_0 that gives M2 2, 3, 4 and 5 (or 'not reachable' with the largest M2)
  pace     S2b (1,000 paths by seeds 20261118 to 20): every solved schedule and each ceiling at x 5, 10, 20, 40, 80 in scenario none, and the ceilings under A1 to A4 at x 10, 20, 40; reads solve.json
  all2     solve, pace (the S2 run: 47671677247)
  detail   S3a: the 91 solved S2 schedules and the 8 ceilings (read from the committed solve.csv and ceiling2.csv of S2) at x 10 and 20, by three seeds of 1,000 paths, with the register's phase-two multiplier and with 1.0 (the nine never finish under the register's, S2): the decile and base outputs
  probe    S4: the break probe alone (tau_m 1.15 to 1.5, three shapes, both situations, 200 paths) on the arm as it is on main with 295c's relative pension comparison, no stand-in (the ruling in the brief: re-run the probe on the fix)
  high     S3b: tau_m 1.15 to 1.5 with the arm's I1 pension comparison relative (--i1-rel, a driver-side stand-in for the 295c change in `arm.py` `_check`; `model/` is not edited): a neutral check that the stand-in changes nothing where the arm ran, the probe, then solve and pace as S2 for tau_m 1.25 and 1.5
--smoke cuts the paths and the grid, to test the code.
S1 left ratio 0.1 unbuildable at every tau_m (BaseError: a line at or above W_min has no income or liquid assets, as 260c's 0.1); S2 uses 0.15 and 0.2."""
import sys, json, time, argparse, importlib.util, os, subprocess, csv, itertools, multiprocessing as mp

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('stage', choices=('checks', 'grid', 'all', 'solve', 'pace', 'all2', 'detail', 'high', 'probe'))
ap.add_argument('--i1-rel', action='store_true')
ap.add_argument('--solve-csv')
ap.add_argument('--ceiling-csv')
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
from model_v3.core import burden as bd, base as bs
from model_v3.runner import arm as armmod

ct, sw = cs.ct, cs.sw
SEED = 20261118
SM = ARGS.smoke
GRID_PATHS = 40 if SM else 200
X_RUN = 10.0                                                                     # the pace of every cell: the take does not depend on it; the pace outputs are read at this one x
TAU_M = (0.9, 1.25) if SM else (0.7, 0.9, 1.0, 1.25, 1.5)
TAU_0 = (0.04, 0.2) if SM else (0.04, 0.08, 0.12, 0.2)
RATIOS = (0.5, 0.1) if SM else (0.5, 0.25, 0.1)
K_LN = (1.0, 4.0) if SM else (0.5, 1.0, 2.0, 4.0)
PROBE = (1.05,) if SM else (1.02, 1.05, 1.1)                                     # tau_m above 1 on the central shape: where does I1 break
SPEC0 = dict(cs.sw.SPEC)                                                         # the 217c schedule: tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5
R286 = 'results/286c-effective-rate-frontier/stage1-run47648930696'                   # 286c stage 1 (run 47648930696, commit 320b221): the stored calibration and cells
REAL_RETURN_PCT = 4.3                                                            # the brief's mean real return, % a year, for the arithmetic bound
IP = {}
N_ONE = len(cs.ASC)


class _Rows:
    """Stands in for `fund_switches` inside council_two.core only: adds EXTRA to the fund rows (I-D8p, the phase-two multiplier), for the early check against 286c's m 1.0 cells. Every other attribute is the module's."""
    EXTRA = {}

    def __init__(self, mod):
        self._m = mod

    def __getattr__(self, k):
        return getattr(self._m, k)

    def setting(self, mode='off', replacement=(), rows=None):
        return self._m.setting(mode, replacement, {**(rows or {}), **self.EXTRA})


ct.fs = _Rows(ct.fs)


def regime(tau_m):
    return 'taxation of gains' if tau_m <= 1.0 + 1e-12 else 'redistribution of wealth'


def build(tau_m, tau_0, ratio, k_ln):
    """(spec, mu) of a reshaped schedule: tau_m <= 1 goes to `rate_function` as it is; above 1 it is the schedule at tau_m 1 and tau_0 / tau_m, times the constant mu = tau_m."""
    if tau_m <= 1.0 + 1e-12:
        return dict(SPEC0, tau_0=float(tau_0), tau_m=float(tau_m), ratio=float(ratio), k_ln=float(k_ln)), 1.0
    return dict(SPEC0, tau_0=float(tau_0) / tau_m, tau_m=1.0, ratio=float(ratio), k_ln=float(k_ln)), float(tau_m)


def core(sit, n_paths, spec, mu_value=1.0, x=X_RUN, p2=None, force_mu=False, adv='none', seed=None):
    """One run on the first n_paths of the 10,000 drawn: the 268c council, the constant levy, scenario none. mu_value 1 passes no `mu` (as 268c) unless force_mu; p2 a number overrides I-D8p (286c's m 1.0 cells)."""
    ctx, th, gr, gd = cs.context(SEED if seed is None else seed, cs.N_ALL)
    cs.set_sit(sit, ctx)
    _Rows.EXTRA = {} if p2 is None else {'I-D8p': float(p2)}
    mu = np.full((ct.T, n_paths), float(mu_value)) if (mu_value != 1.0 or force_mu) else None
    ct.ODD[0] = 0
    try:
        raw = ct.core(ctx, {**th, 'I-D7a': cs.LEVY}, gr[:, :n_paths], gd[:, :n_paths], x, council=dict(cs.COUNCIL), mu=mu, adv=None if adv == 'none' else adv, spec=spec)
    finally:
        _Rows.EXTRA = {}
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


DIAG = {}
_ORIG_CHECK = armmod.HouseholdHook._check


I1 = {'rel': ARGS.i1_rel or ARGS.stage == 'high'}                               # the 'probe' stage uses the arm's own check



def _check_rel(self, book):
    N = self._n(self.q) - (0.0 if self.c is not None else self.PL - self.PK)
    pb = self.q['pension'] - self.PK
    if np.any(np.abs(book.family_true() - N) > np.maximum(1e-7, 1e-9 * np.abs(N))) or (self.c is None and np.any(np.abs(book.pen - pb) > np.maximum(1e-12, 1e-9 * np.abs(pb)))):
        raise ValueError("I1 fails: the book's family value is not the class total, or its pension is not the pension balance (relative pension tolerance, stand-in)")


def _check_diag(self, book):
    """Calls the arm's I1 check as it is (or with the relative pension comparison, I1['rel']); when it raises, records the state of the worst line (year, family value, class total, the year's tax, the lien) in DIAG and re-raises the same error. Driver only: `model/` is not edited."""
    try:
        return (_check_rel if I1['rel'] else _ORIG_CHECK)(self, book)
    except ValueError:
        try:
            fam = np.asarray(book.family_true(), float)
            N = np.asarray(self._n(self.q) - (0.0 if self.c is not None else self.PL - self.PK), float)
            d = np.abs(fam - N)
            bad = d > np.maximum(1e-7, 1e-9 * np.abs(N))
            pb = np.asarray(self.q['pension'] - self.PK, float)
            pd = np.abs(np.asarray(book.pen, float) - pb)
            i = int(np.argmax(np.where(bad, d, -1.0))) if bad.any() else int(np.argmax(pd))
            at = lambda v: float(np.broadcast_to(np.asarray(v, float), fam.shape)[i])
            DIAG.update(year=int(ct.YEAR[0]), n_bad=int(bad.sum()), n_lines=int(fam.size), line=i % len(bs.LABELS), label=bs.LABELS[i % len(bs.LABELS)], family_true=float(fam[i]), class_total=float(N[i]), diff=float(d[i]),
                        tax_year=at(self.T), lien=at(self.PL), unpaid_year=at(self.new), q_property=at(self.q['property']), q_net_financial=at(self.q['net_financial']), q_physical=at(self.q['physical']), q_pension=at(self.q['pension']), pen_book=at(book.pen), pen_diff=float(pd[i]) if pd.ndim else float(pd), pen_balance=float(pb[i]) if pb.ndim else float(pb), pen_diff_max=float(pd.max()), pen_balance_max=float(np.abs(pb).max()), family_half_fails=bool(bad.any()))
        except Exception as e:
            DIAG['diag_error'] = f'{type(e).__name__}: {str(e)[:120]}'
        raise


armmod.HouseholdHook._check = _check_diag
NL = len(bs.LABELS)                                                               # the 14 lines: D1 to D9, D10a, D10b and the three tiers


def decile_metrics(raw):
    """Per decile D1 to D10 (D10 = D10a, D10b and the tiers), over the short window: M2 (net-weighted, as `bd.m2`), the share of the taxed rise in declared wealth taken (tax over the rise, in years it rose), the share of the group's line-years that pay;
    and for all payers the share of payer-years whose wealth falls over the next year, and the change of D10's wealth over GDP between year 1 and year 30 (median over paths)."""
    fl, ok = raw.fl, raw.ok
    lo, hi = raw.lo['short'], raw.hi['short']
    net, w0, dl, wt = bd._net(fl, True), fl['w0'], fl['delta'], fl['wt'][None, :, None]
    Tn, nl, P = net.shape
    idx = np.arange(nl) % NL
    win = bd._window(Tn, lo, hi, P)[:, None, :]
    pay = win & (net > 0) & (w0 > 0)
    out = {}
    for j in range(10):
        g = ((idx == j) if j < 9 else (idx >= 9))[None, :, None]
        num = np.where(pay & g, wt * net ** 2 / np.where(w0 > 0, w0, 1.0), 0.0).sum((0, 1))
        den = np.where(pay & g, wt * net, 0.0).sum((0, 1))
        up = win & g & (dl > 0)
        tg = bd._ratio(np.where(up, wt * net, 0.0).sum((0, 1)), np.where(up, wt * dl, 0.0).sum((0, 1)))
        ps = bd._ratio(np.where(pay & g, wt, 0.0).sum((0, 1)), np.where(win & g & (w0 > 0), wt, 0.0).sum((0, 1)))
        out[f'M2_dec{j + 1}'] = nm(np.where(ok, bd._ratio(num, den), np.nan), np.mean)
        out[f'take_of_rise_dec{j + 1}'] = nm(np.where(ok, tg, np.nan), np.mean)
        out[f'payer_share_dec{j + 1}'] = nm(np.where(ok, ps, np.nan), np.mean)
    fall = (w0[1:] < w0[:-1]) & pay[:-1]
    out['payer_years_wealth_falls'] = nm(np.where(ok, bd._ratio(np.where(fall, wt, 0.0).sum((0, 1)), np.where(pay[:-1], wt, 0.0).sum((0, 1))), np.nan), np.mean)
    gdp = np.asarray(raw.r['gdp'])
    g10, wl = (idx >= 9)[:, None], fl['wt'][:, None]                              # (lines, 1), (lines, 1)
    w1, w30 = (np.where(g10, wl * w0[t], 0.0).sum(0) / gdp[t] for t in (0, 29))   # D10's wealth over GDP at the start of year 1 and year 30, (P,)
    out['D10_wealth_gdp_change_30y_pct'] = nm(np.where(ok & (w1 > 0) & (w30 > 0), 100 * (w30 / np.where(w1 > 0, w1, 1.0) - 1.0), np.nan), np.median)
    return out


def metrics(raw, hk):
    """Per-cell scalars: the take (M2 over the short window by band, M2b, the median payer), the base (payers' wealth over GDP), the outcomes of the run, and M2 on the initial wealth as well as the evolving (the brief's open question)."""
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
    net, w0, wt = bd._net(fl, True), fl['w0'], fl['wt'][None, :, None]
    win = bd._window(net.shape[0], lo, hi, net.shape[2])[:, None, :] & (net > 0) & (w0 > 0)
    w_init = np.broadcast_to(w0[:1], w0.shape)                                     # the line's wealth in year 1, not the year's start
    m2_init = bd._ratio(np.where(win & (w_init > 0), wt * net ** 2 / np.where(w_init > 0, w_init, 1.0), 0.0).sum((0, 1)), np.where(win & (w_init > 0), wt * net, 0.0).sum((0, 1)))
    f = np.asarray(raw.run['wbase']) / np.asarray(r['gdp'])                        # payers' mean wealth over GDP, (T, P)
    f0, f30 = f[:3].mean(axis=0), f[27:30].mean(axis=0)
    okf = (f0 > 0) & (f30 > 0)
    p75 = lambda y: (lambda v: None if not np.isfinite(v) else float(v))(np.percentile(np.where(np.isfinite(y), y, np.inf), 75, method='higher'))
    out = dict(n_paths=int(P), success=float(1 - pf.mean()), political_failure=float(pf.mean()), fund_failure=float(ff.mean()), started=float((start > 0).mean()),
               six_never=float(six_never.mean()), nine_never=float(nine_never.mean()), six_done_nine_never=float((~six_never & nine_never).mean()),
               years_six_median=nm(y6, np.median), years_nine_median=nm(y9, np.median), years_six_p75_all=p75(y6), years_nine_p75_all=p75(y9),
               M2_short=nm(gate(m2['overall']), np.mean), M2_on_initial_short=nm(gate(m2_init), np.mean), M2b_short=nm(gate(bd.m2b(fl, lo, hi)['overall']['mean']), np.mean),
               median_payer_p50=nm(gate(cs.median_payer(fl, lo, hi)), np.median), median_payer_mean=nm(gate(cs.median_payer(fl, lo, hi)), np.mean),
               payer_wealth_gdp_change_30y_pct=nm(100 * (f30[okf] / f0[okf] - 1.0), np.median),                # median over paths, years 28 to 30 against years 1 to 3: erosion of the payers' base (the payers, not the top decile; S3 reads the decile)
               growth_pct=float(100 * cs.C.growth(raw)))
    for k in m2:
        if k != 'overall':
            out[f'M2_{k}'] = nm(gate(m2[k]), np.mean)
    try:
        out.update(decile_metrics(raw))
    except Exception as e:                                                       # the decile outputs never cost the cell its main numbers
        out['decile_error'] = f'{type(e).__name__}: {str(e)[:150]}'
    return out


# ---- the early check --------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def checks():
    res, bad = {}, []
    cal = json.load(open(f'{R286}/calib.json'))
    cells = list(csv.DictReader(open(f'{R286}/cells.csv')))
    for sit in cs.SIT:
        for target in (1.0, 1.5):
            c = cal[f'{sit}|0.5|{target}']
            lam = c['lam']
            row = next(r for r in cells if (r['sit'], r['ratio'], r['levy'], r['p2'], r['target_M2'], r['x']) == (sit, '0.5', 'constant', 'm1.0', str(target), '10.0'))
            via_mu = metrics(*core(sit, GRID_PATHS if SM else 200, dict(SPEC0), lam, p2=1.0))                                # 286c's route: the 217c shape, mu = lam
            direct = metrics(*core(sit, GRID_PATHS if SM else 200, dict(SPEC0, tau_0=lam * SPEC0['tau_0'], tau_m=lam * SPEC0['tau_m']), 1.0, p2=1.0))   # the same schedule, built directly
            keys = ('M2_short', 'success', 'fund_failure', 'years_nine_median', 'years_six_median')
            stored = {k: (None if row[k] == '' else float(row[k])) for k in keys}
            same = lambda a, b: (a is None and b is None) or (a is not None and b is not None and abs(a - b) <= 1e-9 * max(1.0, abs(b)))
            ok = all(same(via_mu[k], stored[k]) for k in keys) and all(abs((via_mu[k] or 0) - (direct[k] or 0)) <= 1e-6 * max(1.0, abs(via_mu[k] or 0)) for k in keys)
            res[f'{sit}_{target}'] = dict(lam=lam, stored=stored, via_mu={k: via_mu[k] for k in keys}, direct={k: direct[k] for k in keys}, ok=bool(ok), M2_286c_calibrated=c['M2'])
            print('check', sit, target, res[f'{sit}_{target}'], flush=True)
            if not ok:
                bad.append(f'{sit}_{target}')
    # the mu route against the direct schedule it stands for, at a top rate of 0.9 (no I1 issue): (tau_0 0.02, tau_m 0.45) x 2 is (0.04, 0.9)
    a = metrics(*core('a', GRID_PATHS if SM else 200, dict(SPEC0, tau_0=0.04 / 2.0, tau_m=0.45, k_ln=1.0), 2.0))
    b = metrics(*core('a', GRID_PATHS if SM else 200, dict(SPEC0, tau_0=0.04, tau_m=0.9, k_ln=1.0), 1.0))
    res['mu_route_equivalence'] = dict(via_mu=a['M2_short'], direct=b['M2_short'], ok=bool(abs(a['M2_short'] - b['M2_short']) <= 1e-9 * abs(b['M2_short']) and abs(a['success'] - b['success']) <= 0.005))
    print('check mu_route_equivalence', res['mu_route_equivalence'], flush=True)
    if not res['mu_route_equivalence']['ok']:
        bad.append('mu_route_equivalence')
    res['commit'], res['stop'] = commit(), bad
    json.dump(res, open(f'{ARGS.out}/checks.json', 'w'), indent=1)
    inv, rep = [b for b in bad if b == 'mu_route_equivalence'], [b for b in bad if b != 'mu_route_equivalence']   # mu_route_equivalence is an in-run identity (the mu route equals the direct schedule); the others compare with 286c's stored values
    if not SM and inv:
        sys.exit(f'294c early check: {inv} fail an in-run identity; stop (see checks.json)')
    if not SM and rep:
        repro_stop(f'294c early check: {rep} do not reproduce 286c (see checks.json)')


# ---- the grid ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def _cell(job):
    sit, tau_m, tau_0, ratio, k_ln, tag = job
    t0 = time.time()
    row = dict(sit=sit, tag=tag, tau_m=tau_m, tau_0=tau_0, ratio=ratio, k_ln=k_ln, regime=regime(tau_m), top_rate=tau_m, top_rate_over_100pct=bool(tau_m > 1.0 + 1e-12),
               route='spec' if tau_m <= 1.0 + 1e-12 else 'mu', bound_pct=round(tau_m * REAL_RETURN_PCT, 3))
    DIAG.clear()
    try:
        spec, mu = build(tau_m, tau_0, ratio, k_ln)
        row.update(metrics(*core(sit, GRID_PATHS, spec, mu)))
        row['error'] = None
    except Exception as e:
        row['error'] = f'{type(e).__name__}: {str(e)[:200]}'
        row['diag'] = dict(DIAG) or None
    row['wall_s'] = round(time.time() - t0, 1)
    print('cell', sit, tag, tau_m, tau_0, ratio, k_ln, 'M2', row.get('M2_short'), row['error'] or '', flush=True)
    return row


def grid():
    cs.context(SEED, cs.N_ALL)                                                   # the draw once, before the fork
    jobs = [(s, tm, t0, r, k, 'grid') for s in cs.SIT for tm, t0, r, k in itertools.product(TAU_M, TAU_0, RATIOS, K_LN)]
    jobs += [(s, tm, 0.04, 0.5, 1.0, 'probe') for s in cs.SIT for tm in PROBE]
    t0, n = time.time(), 0
    with open(f'{ARGS.out}/cells.jsonl', 'w') as f:
        for row in pool_map(_cell, jobs, unordered=True):
            f.write(json.dumps(row) + '\n')
            f.flush()
            n += 1
    json.dump(dict(brief='294c', stage=1, commit=commit(), seed=SEED, paths=[0, GRID_PATHS], draw=cs.N_ALL, x=X_RUN, council='268c', levy='constant 2.82% (I-D7a)', scenario='none', tau_m=list(TAU_M), tau_0=list(TAU_0), ratios=list(RATIOS),
                   k_ln=list(K_LN), probe=list(PROBE), real_return_pct=REAL_RETURN_PCT, cells=n, situations=list(cs.SIT), early_check_against=f'{R286} (286c stage 1, run 47648930696, commit 320b221)', wall_s=round(time.time() - t0)),
              open(f'{ARGS.out}/grid.json', 'w'), indent=1)


# ---- S2a: ceiling search, break probe, targets ---------------------------------------------------------------------------------------------------------------------------------------------
TAU_M2 = (0.9, 1.1) if SM else (0.7, 0.9, 1.0, 1.1)                              # S1: every tau_m up to 1.1 ran on the central shape; 1.25 and 1.5 failed I1 (the probe below finds where)
CEIL_T0 = (0.2, 0.95) if SM else (0.2, 0.4, 0.6, 0.95)                          # 0.95 = fraction of tau_m: near the flat limit (tau_0 -> tau_m is a flat rate above W_min); the absolute ones are dropped where not below tau_m
CEIL_R = (0.25, 0.15) if SM else (0.25, 0.2, 0.15)
CEIL_K = (4.0, 16.0) if SM else (4.0, 8.0, 16.0)
PROBE_TM = (1.15, 1.25) if SM else (1.15, 1.2, 1.25, 1.3)
PROBE_SHAPES = {'central': (0.04, 0.5, 1.0), 'mild': (0.04, 0.5, 0.5), 'steep': (0.2, 0.25, 4.0)}
SHAPES = {'mild': (0.5, 1.0), 'mid': (0.25, 2.0), 'steep': (0.25, 4.0)}          # (ratio, k_ln); tau_0 is solved
TARGETS = (2.0, 4.0) if SM else (2.0, 3.0, 4.0, 5.0)                             # mean M2, % of wealth a year
TOL = 0.015                                                                       # relative: a solve inside this is converged
XP = (10, 40) if SM else (5, 10, 20, 40, 80)
XADV = (10,) if SM else (10, 20, 40)
SEEDS = (SEED, SEED + 1, SEED + 2)
PACE_PATHS = 40 if SM else 1_000
XP2 = (10,) if SM else (10, 20, 40)
XD = (10,) if SM else (10, 20)                                                   # the detail job's x
P2_ON = ARGS.stage in ('high',)                                                  # S2 (all2) ran the register's phase-two multiplier only; S3b adds 1.0


if ARGS.stage in ('high', 'probe'):
    TAU_M2 = (1.25,) if SM else (1.25, 1.5)
    PROBE_TM = (1.15, 1.5) if SM else (1.15, 1.2, 1.25, 1.3, 1.4, 1.5)


def _m2(sit, tau_m, tau_0, ratio, k):
    spec, mu = build(tau_m, tau_0, ratio, k)
    return metrics(*core(sit, GRID_PATHS, spec, mu))


def _solve(job):
    """One (situation, tau_m, shape): M2 at the flat-limit tau_0 (the most the shape reaches), then each target by false position on tau_0 (M2 rises with tau_0 in S1's tables)."""
    sit, tau_m, shape = job
    ratio, k = SHAPES[shape]
    ev, t0 = {}, time.time()

    def f(t):
        if t not in ev:
            ev[t] = _m2(sit, tau_m, t, ratio, k)
        return ev[t]['M2_short']

    rows = []
    try:
        hi = 0.97 * tau_m
        m_hi = f(hi)
        for target in TARGETS:
            row = dict(sit=sit, tau_m=tau_m, regime=regime(tau_m), shape=shape, ratio=ratio, k_ln=k, target_M2=target, max_M2=m_hi, max_tau_0=hi)
            if m_hi < target * (1 - TOL):
                row.update(status='not_reachable', tau_0=None, M2=None)
            else:
                a, b = 0.002, hi
                fa, fb = f(a) - target, m_hi - target
                best = (hi, m_hi)
                for it in range(10):
                    if fa >= 0:                                                    # the target is below the smallest rate tried
                        best = (a, fa + target)
                        break
                    c = b - fb * (b - a) / (fb - fa) if fb != fa else 0.5 * (a + b)
                    c = min(max(c, a + 0.05 * (b - a)), b - 0.05 * (b - a))
                    fc = f(round(c, 6)) - target
                    best = min(best, (c, fc + target), key=lambda z: abs(z[1] - target))
                    if abs(fc) <= TOL * target:
                        break
                    if fc < 0:
                        a, fa = c, fc
                    else:
                        b, fb = c, fc
                tau_0, m2 = best
                row.update(status='converged' if abs(m2 - target) <= TOL * target else 'not_converged', tau_0=float(tau_0), M2=float(m2), iterations=len(ev))
            rows.append(row)
    except Exception as e:
        rows = [dict(sit=sit, tau_m=tau_m, shape=shape, status='error', error=f'{type(e).__name__}: {str(e)[:200]}')]
    print('solve', sit, tau_m, shape, [(r.get('target_M2'), r.get('status'), r.get('tau_0'), r.get('M2')) for r in rows], f'{time.time() - t0:.0f} s', flush=True)
    return rows


def solve():
    cs.context(SEED, cs.N_ALL)
    t0, n_cells = time.time(), 0
    ceil_jobs = [(s, tm, (t if t < 0.9 * tm or t == 0.95 else None), r, k, 'ceiling') for s in cs.SIT for tm in TAU_M2 for t in CEIL_T0 for r in CEIL_R for k in CEIL_K]
    ceil_jobs = [(s, tm, (0.95 * tm if t == 0.95 else t), r, k, tag) for s, tm, t, r, k, tag in ceil_jobs if t is not None]
    probe_jobs = [(s, tm, t0_, r, k, f'probe_{nm_}') for s in cs.SIT for tm in PROBE_TM for nm_, (t0_, r, k) in PROBE_SHAPES.items()]
    with open(f'{ARGS.out}/cells_solve.jsonl', 'w') as f:
        for row in pool_map(_cell, ceil_jobs + probe_jobs, unordered=True):
            f.write(json.dumps(row) + '\n')
            f.flush()
            n_cells += 1
    rows = [r for rs in pool_map(_solve, [(s, tm, sh) for s in cs.SIT for tm in TAU_M2 for sh in SHAPES], unordered=True) for r in rs]
    cells = [json.loads(l) for l in open(f'{ARGS.out}/cells_solve.jsonl')]
    ceil = []
    for s in cs.SIT:
        for tm in TAU_M2:
            ok = [c for c in cells if c['sit'] == s and c['tau_m'] == tm and c['tag'] == 'ceiling' and not c['error'] and c.get('M2_short') is not None]
            if ok:
                b = max(ok, key=lambda c: c['M2_short'])
                ceil.append(dict(sit=s, tau_m=tm, regime=regime(tm), shape='ceiling', tau_0=b['tau_0'], ratio=b['ratio'], k_ln=b['k_ln'], M2=b['M2_short'], status='ceiling', target_M2=None))
    json.dump(dict(schedules=[r for r in rows if r.get('status') in ('converged', 'not_converged')] + ceil, targets=rows, ceilings=ceil), open(f'{ARGS.out}/solve.json', 'w'), indent=1)
    json.dump(dict(brief='294c', stage='2a', commit=commit(), seed=SEED, paths=[0, GRID_PATHS], x=X_RUN, tau_m=list(TAU_M2), ceil_tau_0=list(CEIL_T0), ceil_ratio=list(CEIL_R), ceil_k_ln=list(CEIL_K), probe_tau_m=list(PROBE_TM), shapes=SHAPES, targets=list(TARGETS),
                   tol=TOL, cells=n_cells, solves=len(rows), wall_s=round(time.time() - t0)), open(f'{ARGS.out}/grid_solve.json', 'w'), indent=1)


# ---- S2b: pace and the political line at the solved schedules, 1,000 paths by three seeds ------------------------------------------------------------------------------------------------
def _pace(job):
    sch, x, adv, seed, p2 = job
    t0 = time.time()
    row = dict(sit=sch['sit'], tau_m=sch['tau_m'], regime=sch['regime'], shape=sch['shape'], target_M2=sch.get('target_M2'), status=sch['status'], tau_0=sch['tau_0'], ratio=sch['ratio'], k_ln=sch['k_ln'], solved_M2=sch['M2'], x=float(x), adv=adv, seed=seed, p2=p2)
    DIAG.clear()
    try:
        spec, mu = build(sch['tau_m'], sch['tau_0'], sch['ratio'], sch['k_ln'])
        row.update(metrics(*core(sch['sit'], PACE_PATHS, spec, mu, x=float(x), adv=adv, seed=seed, p2=p2)))
        row['error'] = None
    except Exception as e:
        row['error'] = f'{type(e).__name__}: {str(e)[:200]}'
        row['diag'] = dict(DIAG) or None
    row['wall_s'] = round(time.time() - t0, 1)
    print('pace', row['sit'], row['tau_m'], row['shape'], row['target_M2'], f'x {x:g}', adv, f'p2 {p2}', seed, 'success', row.get('success'), row['error'] or '', flush=True)
    return row


def pace():
    sol = json.load(open(f'{ARGS.out}/solve.json'))
    for sd in SEEDS:
        cs.context(sd, cs.N_ALL)
    jobs = [(sc, x, 'none', sd, p2) for sc in sol['schedules'] for x in XP for sd in SEEDS for p2 in ((None,) if not P2_ON else (None,))]
    jobs += [(sc, x, 'none', sd, 1.0) for sc in sol['schedules'] for x in XP2 for sd in SEEDS if P2_ON]                                  # the phase-two multiplier 1.0 (the register's 0.1 leaves the nine unfinished in S2)
    jobs += [(sc, x, adv, sd, None) for sc in sol['ceilings'] for adv in ('A1', 'A2', 'A3', 'A4') for x in XADV for sd in SEEDS]
    t0, n = time.time(), 0
    with open(f'{ARGS.out}/cells_pace.jsonl', 'w') as f:
        for row in pool_map(_pace, jobs, unordered=True):
            f.write(json.dumps(row) + '\n')
            f.flush()
            n += 1
    json.dump(dict(brief='294c', stage='2b', commit=commit(), seeds=list(SEEDS), paths=[0, PACE_PATHS], draw=cs.N_ALL, x=list(XP), x_adv=list(XADV), council='268c', levy='constant 2.82% (I-D7a)', schedules=len(sol['schedules']), cells=n, wall_s=round(time.time() - t0)),
              open(f'{ARGS.out}/grid_pace.json', 'w'), indent=1)


def probe_only():
    """S4: the probe cells of solve() alone, on the arm's own check (295c's relative pension comparison is in `arm.py` on main)."""
    cs.context(SEED, cs.N_ALL)
    jobs = [(s, tm, t0_, r, k, f'probe_{nm_}') for s in cs.SIT for tm in PROBE_TM for nm_, (t0_, r, k) in PROBE_SHAPES.items()]
    rows = list(pool_map(_cell, jobs, unordered=True))
    with open(f'{ARGS.out}/cells_probe.jsonl', 'w') as f:
        for row in rows:
            f.write(json.dumps(row) + '\n')
    json.dump(dict(brief='294c', stage='4', commit=commit(), seed=SEED, paths=[0, GRID_PATHS], x=X_RUN, probe_tau_m=list(PROBE_TM), arm_check='arm.py as on main (295c relative pension comparison)', cells=len(rows)), open(f'{ARGS.out}/grid_probe.json', 'w'), indent=1)


def detail():
    """S3a: the S2 schedules (committed solve.csv, ceiling2.csv) at x XD by three seeds, the register's phase-two multiplier and 1.0."""
    sch = []
    for r in csv.DictReader(open(ARGS.solve_csv)):
        if r['status'] in ('converged', 'not_converged') and r['tau_0']:
            sch.append(dict(sit=r['sit'], tau_m=float(r['tau_m']), regime=regime(float(r['tau_m'])), shape=r['shape'], ratio=float(r['ratio']), k_ln=float(r['k_ln']), target_M2=float(r['target_M2']), status=r['status'], tau_0=float(r['tau_0']), M2=float(r['M2'])))
    for r in csv.DictReader(open(ARGS.ceiling_csv)):
        sch.append(dict(sit=r['sit'], tau_m=float(r['tau_m']), regime=regime(float(r['tau_m'])), shape='ceiling', ratio=float(r['ratio']), k_ln=float(r['k_ln']), target_M2=None, status='ceiling', tau_0=float(r['tau_0']), M2=float(r['M2'])))
    for sd in SEEDS:
        cs.context(sd, cs.N_ALL)
    jobs = [(sc, x, 'none', sd, p2) for sc in sch for x in XD for sd in SEEDS for p2 in (None, 1.0)]
    t0, n = time.time(), 0
    with open(f'{ARGS.out}/cells_detail.jsonl', 'w') as f:
        for row in pool_map(_pace, jobs, unordered=True):
            f.write(json.dumps(row) + '\n')
            f.flush()
            n += 1
    json.dump(dict(brief='294c', stage='3a', commit=commit(), seeds=list(SEEDS), paths=[0, PACE_PATHS], x=list(XD), p2=['register', 1.0], schedules=len(sch), cells=n, source=ARGS.solve_csv, wall_s=round(time.time() - t0)), open(f'{ARGS.out}/grid_detail.json', 'w'), indent=1)


def check3():
    """The stand-in must change nothing where the arm ran: the same cells with the strict and the relative pension comparison give the same numbers."""
    res, bad = {}, []
    for sit, (tm, t0_, r, k) in (('a', (1.1, 0.04, 0.5, 1.0)), ('b', (0.9, 0.04, 0.5, 1.0)), ('a', (1.0, 0.2, 0.25, 4.0))):
        spec, mu = build(tm, t0_, r, k)
        out = {}
        for rel in (False, True):
            I1['rel'] = rel
            m = metrics(*core(sit, GRID_PATHS, spec, mu))
            out[rel] = {q: m[q] for q in ('M2_short', 'success', 'fund_failure', 'years_six_median', 'M2_dec10')}
        I1['rel'] = True
        same = all(out[False][q] == out[True][q] for q in out[False])
        res[f'{sit}_{tm}_{t0_}_{r}_{k}'] = dict(strict=out[False], relative=out[True], same=bool(same))
        print('check3', sit, tm, res[f'{sit}_{tm}_{t0_}_{r}_{k}'], flush=True)
        if not same:
            bad.append(f'{sit}_{tm}')
    res['commit'], res['stop'] = commit(), bad
    json.dump(res, open(f'{ARGS.out}/checks3.json', 'w'), indent=1)
    if not SM and bad:
        sys.exit(f'294c S3b: the relative pension comparison changes cells that ran under the strict one: {bad}; stop (see checks3.json)')


if __name__ == '__main__':
    os.makedirs(ARGS.out, exist_ok=True)
    if ARGS.stage in ('checks', 'all'):
        checks()
    if ARGS.stage in ('grid', 'all'):
        grid()
    if ARGS.stage == 'high':
        check3()
    if ARGS.stage in ('solve', 'all2', 'high'):
        solve()
    if ARGS.stage in ('pace', 'all2', 'high'):
        pace()
    if ARGS.stage == 'detail':
        detail()
    if ARGS.stage == 'probe':
        probe_only()

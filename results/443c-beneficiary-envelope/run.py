"""Brief 443c S3: the beneficiary envelope's early checks and the cost of one cell-seed (the sweep itself is 444c's).

  python results/443c-beneficiary-envelope/run.py --checks [--paths N]    the checks of S3 and the timings, printed and written to checks.md
Reads the 434c driver (results/434c-ldw-household/run.py) for the capture, the household constants and the joint weights; adds the retired-share cap, the yearly individual block with its smoothing window,
the four time measures and the materiality cut (model/model_v3/core/support.py). A council walk of PATH_YEARS = 101 years: the last year is the horizon settlement and is dropped (`bill_series`), so H = 100.
Run `export NPY_DISABLE_CPU_FEATURES=X86_V4` first (the fixtures hold only on the AVX512 path)."""
import argparse
import importlib.util
import os
import pathlib
import sys
import time

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'model'))
os.chdir(ROOT)
_spec = importlib.util.spec_from_file_location('ldw_household_run', ROOT / 'results' / '434c-ldw-household' / 'run.py')
W = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(W)

CUTS = (0.0, 100.0, 250.0, 500.0, 1000.0, 2500.0)       # materiality, pounds an adult a year (S1 ruling G11)
XF = 34.0                                               # the faster of 434c's two council paces: the six finish within the horizon on most paths
LINES = (0.3, 0.4, 0.5)                                 # the lines of the time measures (swept; none is a pass mark)


def inc_by_tax(S):
    """(K, 10) pounds a household a year by income decile of each of the nine, `burden.incidence` rescaled to the household tax bill as 434c's `saving` (its column sums are `HH.sav`)."""
    from model_v3.core import burden as bd
    from model_v3.runner import runner as R
    pack = R.patched(S.ctx, S.theta)
    inc = bd.incidence(pack, list(S.raw.order), S.ctx.mp['parts'], S.ctx.mp['payer_taxes'], 'etb')
    return inc * float(bd.pack_deciles(pack)[0].sum() / inc.sum())


def council_walk(S, HH, cell, seed, paths, x, rho=None):
    """434c's path reading with the cap: the council's walk at pace x for PATH_YEARS years under the cell's schedule, recording every year's cash to the state. Returns (cash (T, L, P) phase-averaged,
    pounds an adult over the index, PHI (T, K, P), inc (K, 10), seconds). `rho` None leaves the spec as it is."""
    from model_v3.core import schedule as sc
    from model_v3.runner import runner as R
    H = W.load()
    rate = W.rate_of(W.shape_f(cell['shape'], float(HH.wealth.min()), cell['tau_0'], cell['k']), cell['scale'], cell['cap'])
    log = dict(cash=[], life=[], lien=[], first=None)
    rf, build, env = sc.rate_function, R.ab.build, os.environ.get('WDT_PHASE_BATCH')

    def recording(arm, ctx, theta, base, *a):
        object.__setattr__(ctx, 'pglien', True)
        if rho is not None:
            object.__setattr__(ctx, 'order', {**(ctx.order or {}), 'retired_share': rho})
        ar = build(arm, ctx, theta, base, *a)

        def make(m=ar.make):
            hook = m()
            hook.__class__ = W.recorder(type(hook), log)
            return hook
        object.__setattr__(ar, 'make', make)
        return ar
    sc.rate_function, R.ab.build = (lambda *a, **k: rate), recording
    os.environ['WDT_PHASE_BATCH'] = '1'
    old, H.H = H.H, W.PATH_YEARS
    t0 = time.time()
    try:
        with W.heir_cap(1.0):
            raw, hk = H.run_cell(H.cell(cell['sit'], end=W.ALL_END, incidence='etb', x=x), seed, 0, paths)[:2]
    finally:
        sc.rate_function, R.ab.build, H.H = rf, build, old
        if env is None:
            os.environ.pop('WDT_PHASE_BATCH', None)
        else:
            os.environ['WDT_PHASE_BATCH'] = env
    secs = time.time() - t0
    L, P = S.L, paths
    cash = np.stack([v.reshape(W.PHASES, P, L).transpose(0, 2, 1) for v in log['cash']]).mean(axis=1)      # (T, L, P), millions of pounds an adult
    idx = np.asarray(raw.fl['idx'], float)[:, None, :]
    return 1e6 * cash / idx, np.asarray(hk.PHI, float), inc_by_tax(S), secs


def block_series(bill, phi, inc, HH, J, curves=None, cuts=CUTS, floor=False):
    """The yearly block of the individual and its time measures from the council walk's outputs."""
    from model_v3.core import support as su
    b = su.bill_series(bill, n_phase=W.PHASES)
    b = np.maximum(b, 0.0) if floor else b                                            # floor: a refund is not counted as a gain
    T = b.shape[0]
    r = su.year_block(su.relief(phi[:T, :len(inc)], inc, curves), b, HH.aph, J, cuts)
    return dict(series=r, times=su.time_measures(r['share'], LINES), bill=b)


def checks(paths):
    """443c's checks. WARNING (449c): run it in a process of its own. It leaves the model's state changed, so the 436c fund module's base cell, built after it in the same process, differs in 106 of 162 fields; and the fund cell built before it makes its own headline check fail. `sweep.py --check` runs it as `--check1` in a subprocess."""
    from model_v3.core import support as su, burden as bd
    out, ok = [], True

    def say(s):
        out.append(s)
        print(s, flush=True)

    def check(name, cond):
        nonlocal ok
        ok &= bool(cond)
        say(f"- {'PASS' if cond else 'FAIL'}: {name}")
    H = W.load()
    t0 = time.time()
    S = W.capture('a', 1, paths)
    HH = W.household(S)
    say(f'Capture of situation a, seed 1, {paths} paths: {time.time() - t0:.1f} s.')
    cell = dict(sit='a', shape='council_logistic', tau_0=0.04, k=1.0, scale=2.0, cap=1.0)
    inc = inc_by_tax(S)
    check('the per-tax pounds sum to the 434c saving by decile', np.allclose(inc.sum(axis=0), HH.sav, rtol=1e-12))

    say('\n## C1. rho = 1 reproduces 434c')
    w = W.walk(S, S.rate)
    bills = 1e6 * np.asarray(w['cash']).reshape(W.YEARS, W.PHASES, S.L, S.P).mean(axis=(0, 1))      # (L, P), the 434c bill: pounds an adult, the 30-year mean
    old = W.block(HH.J['independent'], HH.aph, HH.sav, bills, HH.inc_d, HH.tax_d)
    new = su.year_block(su.relief(np.ones((1, inc.shape[0], S.P)), inc), bills[None], HH.aph, HH.J['independent'], (0.0,))
    check('the adults block equals 434c share_adults (the 30-year mean bill, every tax retired in full)', np.allclose(new['share'][0], old['share_adults'], atol=1e-12))
    check('the household block equals 434c share_hh', np.allclose(new['share_hh'][0], old['share_hh'], atol=1e-12))
    say(f"  (headline cell, independent arm: adults {100 * new['share'][0].mean():.2f}%, households {100 * new['share_hh'][0].mean():.2f}%)")
    a, b = W.walk(S, S.rate)['cash'], None
    r1 = council_walk(S, HH, cell, 1, min(paths, 6), XF, rho=None)
    r2 = council_walk(S, HH, cell, 1, min(paths, 6), XF, rho=1.0)
    check('retired_share = 1.0 and off give the same cash, the same PHI (a real council walk, 6 paths)', np.array_equal(r1[1], r2[1]) and np.array_equal(r1[0], r2[0]))

    say('\n## C2. rho = 0, and no relief at all')
    r0 = council_walk(S, HH, cell, 1, min(paths, 6), XF, rho=0.0)
    phi0 = r0[1]
    say(f"  rho = 0 on the council path: the last three taxes' PHI max {phi0[:, 6:].max():.3f}; the six's max {phi0[:, :6].max():.3f}; relief share of the nine's pounds at the end of path 1 {np.einsum('k,kd->', phi0[-1, :, 0], inc) / inc.sum():.3f} (the six hold {inc[:6].sum() / inc.sum():.3f} of it)")
    check('rho = 0 keeps the three at 0 and retires the six', phi0[:, 6:].max() == 0.0 and phi0[:, :6].max() > 0.99 and (phi0[:, :6] <= 1.0).all())
    bs = block_series(r0[0], phi0, inc, HH, HH.J['independent'])
    say(f"  rho = 0: block (adults) mean over paths, year 1 / 50 / 99: {np.round(100 * bs['series']['share'].mean(axis=1)[[0, 49, 98]], 2).tolist()} %")
    T = bs['bill'].shape[0]
    J = HH.J['independent']
    a = J * HH.aph[None, :] / (J * HH.aph[None, :]).sum()
    neg = (bs['bill'] < 0)                                                                   # (T, L, P): a year in which the state PAYS the line (a refund of a loss, a lien turned back)
    by_hand = np.einsum('dl,tlp->tp', a, neg.astype(float))                                  # with no relief a household is in the block exactly when its bill is negative
    z = su.year_block(su.relief(np.zeros_like(phi0[:T]), inc), bs['bill'], HH.aph, J, CUTS)
    zt = su.time_measures(z['share'], LINES)[0.5]
    say(f"  NO relief (PHI = 0 for all nine), the bill as it falls: the block is not 0 but the share of adults whose smoothed yearly bill is a REFUND: mean over years and paths {100 * z['share'].mean():.2f}%, largest year {100 * z['share'].max():.1f}% (path 1: first year at or above 50% = {zt['first'].tolist()}, 0 is never)")
    check('with no relief the block equals the share of adults whose bill is negative (computed by hand)', np.allclose(z['share'], by_hand, atol=1e-12))
    zf = su.year_block(su.relief(np.zeros_like(phi0[:T]), inc), np.maximum(bs['bill'], 0.0), HH.aph, J, CUTS)
    zft = su.time_measures(zf['share'], LINES)[0.5]
    say(f"  NO relief and refunds floored at 0 (the bill is what the household pays, never what it receives): the block is {zf['share'].max():.1f} in every year and path; `first` = {zft['first'].tolist()} (0 never), `stay` = {zft['stay'].tolist()}, `f_below` = {zft['f_below'].tolist()}, `s_max` = {zft['s_max'].tolist()} (nan: undefined), gain mean all nan = {bool(np.isnan(zf['gain_mean']).all())}, quantiles all nan = {bool(np.isnan(zf['gain_q']).all())}")
    check('no relief and no refunds: block 0, never reached, f_below 1, s_max undefined, gains nan', zf['share'].max() == 0 and (zft['first'] == 0).all() and (zft['f_below'] == 1).all() and np.isnan(zft['s_max']).all() and np.isnan(zf['gain_mean']).all() and np.isnan(zf['gain_q']).all())

    say('\n## C3. the time measures on a worked path')
    p = np.array([0.2, 0.4, 0.5, 0.6, 0.3, 0.3, 0.55, 0.7, 0.8])[:, None]
    t = su.time_measures(p, LINES)[0.5]
    say(f"  b = {p[:, 0].tolist()}; line 0.5: first {t['first'][0]}, stay {t['stay'][0]}, f_below {t['f_below'][0]:.4f} (4/9), f_after {t['f_after'][0]:.4f} (2/6), s_max {t['s_max'][0]:.0f}")
    check('first 3, stay 7, f_below 4/9, f_after 2/6, s_max 2', (t['first'][0], t['stay'][0], t['s_max'][0]) == (3, 7, 2) and abs(t['f_below'][0] - 4 / 9) < 1e-12 and abs(t['f_after'][0] - 2 / 6) < 1e-12)

    say('\n## C4. rho = 0.5 on the council path (6 paths): the series, the measures, a threshold arm')
    r5 = council_walk(S, HH, cell, 1, min(paths, 6), XF, rho=0.5)
    check('the three never pass 0.5 and the six reach 1 on some path', r5[1][:, 6:].max() <= 0.5 + 1e-12 and r5[1][:, :6].max() > 0.99)
    say(f'  (PHI at the horizon, mean over the paths: {np.round(r5[1][-1].mean(axis=1), 3).tolist()}; the order is the pack\'s: iht, stamp duties, cgt, business rates, council tax, corporation tax, income tax, NICs, VAT)')
    bs = block_series(r5[0], r5[1], inc, HH, HH.J['independent'])
    s = bs['series']['share']
    say(f"  block (adults) by year 1, 30, 60, 99, mean over paths: {np.round(100 * s.mean(axis=1)[[0, 29, 59, 99]], 1).tolist()} %")
    for ln in LINES:
        q = bs['times'][ln]
        say(f"  line {ln}: reached {int(q['reached'].sum())} of {s.shape[1]} paths; first {q['first'].tolist()}, stay {q['stay'].tolist()}, f_below {np.round(q['f_below'], 2).tolist()}, s_max {np.round(q['s_max'], 0).tolist()}")
    fl = block_series(r5[0], r5[1], inc, HH, HH.J['independent'], floor=True)
    say(f"  with refunds floored at 0: block by year 1, 30, 60, 99: {np.round(100 * fl['series']['share'].mean(axis=1)[[0, 29, 59, 99]], 1).tolist()} %; line 0.5 reached {int(fl['times'][0.5]['reached'].sum())} of {s.shape[1]} paths, first {fl['times'][0.5]['first'].tolist()}, stay {fl['times'][0.5]['stay'].tolist()}")
    say(f"  materiality (share of adults who gain more than m, mean over paths, year 99): {dict(zip(CUTS, (100 * bs['series']['mat'][:, 99].mean(axis=1)).round(1).tolist()))} %")
    kt = [list(S.raw.order).index(n) for n in ('income_tax', 'nics')]
    mean = HH.inc_d / HH.aph.mean()
    sched = dict(income_tax=([12570.0, 50270.0, 125140.0], [0.2, 0.4, 0.45], [1, 1, 1]), nics=([12570.0, 50270.0], [0.08, 0.02], [1, 0]))      # the UK schedule as DATA of this study (the model names no tax)
    curves = {k: bd.threshold_curve(inc[k], mean, 0.6, *sched[n]) for k, n in zip(kt, ('income_tax', 'nics'))}
    th = block_series(r5[0], r5[1], inc, HH, HH.J['independent'], curves)
    say(f"  threshold arm (income tax and NICs by a raise, lognormal sigma 0.6, a LABELLED SHAPE): block year 100 {100 * th['series']['share'][99].mean():.1f}% against {100 * s[99].mean():.1f}% with the scalar")
    check('every figure of the threshold arm is finite and in [0, 1]', np.isfinite(th['series']['share']).all() and th['series']['share'].max() <= 1.0 + 1e-12)
    say('\n(Outputs of 6 paths for the check only: shape evidence, not a result.)')
    return ok, out


def cost(paths_list=(20, 60)):
    """Timings: the capture, the council walk at 100 years by path count, and the block series alone at 1,000 paths on synthetic arrays of the right shape."""
    from model_v3.core import support as su
    out = []
    S = W.capture('a', 1, max(paths_list))
    HH = W.household(S)
    cell = dict(sit='a', shape='council_logistic', tau_0=0.04, k=1.0, scale=2.0, cap=1.0)
    for n in paths_list:
        r = council_walk(S, HH, cell, 1, n, XF)
        t0 = time.time()
        block_series(r[0], r[1], inc_by_tax(S), HH, HH.J['independent'])
        out.append((n, r[3], time.time() - t0))
        print(f'council walk {n} paths, {W.PATH_YEARS} years: {r[3]:.1f} s; the block series on it: {out[-1][2]:.2f} s', flush=True)
    rng = np.random.default_rng(0)
    P = 1000
    t0 = time.time()
    su.time_measures(rng.random((100, P)), LINES)
    tm = time.time() - t0
    bill, phi, inc = rng.random((101, 14, P)) * 5e4, rng.random((101, 9, P)), inc_by_tax(S)
    t0 = time.time()
    block_series(bill, phi, inc, HH, HH.J['independent'])
    bl = time.time() - t0
    print(f'synthetic, 1,000 paths, 100 years, 14 lines: block series with the time measures {bl:.1f} s (time measures alone {tm:.2f} s)', flush=True)
    return out, bl


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--checks', action='store_true')
    ap.add_argument('--cost', action='store_true')
    ap.add_argument('--paths', type=int, default=20)
    a = ap.parse_args()
    if a.checks:
        ok, out = checks(a.paths)
        pathlib.Path(__file__).with_name('checks.md').write_text('# 443c S3: early checks (generated by `run.py --checks`)\n\n' + '\n'.join(out) + '\n', encoding='utf-8')
        sys.exit(0 if ok else 1)
    if a.cost:
        cost()

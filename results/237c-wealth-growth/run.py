"""237c: wealth that outgrows GDP. Rerun of the 217c household screening point with extra real holding gains, so that private wealth over GDP grows. ANALYSIS ONLY: nothing under `model/` changes.
The extra gain is a driver override of `arm.household_inputs` (it adds to the class gain dict the household hook reads); the fund's safe return, which `arm.build` takes from the net financial gain, is held at its
217c value unless --fund-moves (the receipts side only). One schedule (207c: tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5), `median_mid`, seed 20261118, 200 paths, n 3, E0, p 0.75, o 20 bp, x 1 to 10%.
Cases (--case): flat (extra gain 0: the 217c point), central (wealth over GDP +1.1% a year), high (+2.1%), g<PCT> (any other target, e.g. g3.1), yield10 and yield25 (that share of the 4.26% yield reinvested on net financial
and pension), match10 and match25 (all-class gain calibrated to the realised growth of yield10 and yield25), high_fundmoves (high, with the fund's safe return rising with the gain).
Growth target: median over paths of ln(R10 / R1) / 90, R the path's mean payer wealth over GDP (run['wbase'] / gdp) in years 91 to 100 (R10) and 1 to 10 (R1). It is calibrated at x 5% (x does not touch wealth, 235c).
Writes under --out: calibration.json (the extra gain by case), `<case>_points.json`, `<case>_paths.npz`, `<case>_series.npz` (per point `q/<point>/<name>` (3, 100) p10, median, p90, `mean/<point>/<name>` (100,),
`full/<point>/<name>` (100, 200) at x 5% (and x 1 and 10% for flat, for the 217c equality check), `scalar/<point>/<name>` (4,) of the 233c first-event scalars).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/237c-wealth-growth/run.py --case flat [--workers 2]"""
import sys, json, argparse, importlib.util, time, warnings, subprocess, os, multiprocessing as mp
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--case', required=True)
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='results/237c-wealth-growth')
ARGS = ap.parse_args()                                              # before the screening modules load: sweep_series3 rewrites sys.argv at import
from model_v3 import numerics  # noqa: F401  (before numpy: the numerics path, 169c)
from dataclasses import replace
import numpy as np


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


sw = _load('sw', 'results/217c-screening/sweep.py')
s3 = _load('s3', 'results/217c-screening/sweep_series3.py')
from model_v3.runner import runner as R, fund_switches as fs, arm as AB

TARGET = {'central': 0.011, 'high': 0.021, 'high_fundmoves': 0.021}      # wealth over GDP growth a year (236r: half the OBR's historical pace, the full pace)
START = {'central': 0.0126, 'high': 0.0226}                              # first guess of the extra gain: 235c's arithmetic (1.26 and 2.26 pp)
XS = tuple(range(1, 11))
KEEP_FULL = {5}                                                          # x of the points whose (T, P) series are saved; the flat case also keeps 1 and 10 (the 217c equality check)
CAL = f'{ARGS.out}/calibration.json'
DELTA, HOLD = {}, [True]                                                 # class -> extra real gain (fraction) of the run in hand; whether the fund's safe return is held at the unchanged value
_hi, _build = AB.household_inputs, AB.build


def _household_inputs(ctx, base, inp, sav, regime='mid'):
    st, gain, growth = _hi(ctx, base, inp, sav, regime)
    return st, {k: v + DELTA.get(k, 0.0) for k, v in gain.items()}, growth


def _build_arm(arm, ctx, theta, base, g=None, gdp_g=None):
    ar = _build(arm, ctx, theta, base, g, gdp_g)
    if not DELTA or not HOLD[0]:
        return ar
    keep = dict(DELTA)
    DELTA.clear()
    try:
        ar0 = _build(arm, ctx, theta, base, g, gdp_g)                    # the same arm with no extra gain: its safe series is the 217c one
    finally:
        DELTA.update(keep)
    return replace(ar, safe=ar0.safe)


AB.household_inputs, AB.build = _household_inputs, _build_arm
CTX = None


def classes(shape, d):
    return {k: d for k in (('property', 'net_financial', 'physical', 'pension') if shape == 'all' else ('net_financial', 'pension'))}


def run_x(x, full=True):
    ctx, th, gr, gd = CTX
    rows = {'I-D8o': x / 100.0, 'I-D8l': 3.0, 'I-D8s': 0, 'I-D8q': 0.75, 'I-D8m': 20.0}
    return R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, rows)), th, sw.SPEC, gr, gd, full=full)


def wealth_series(raw):
    """(T, P) payer wealth over GDP (start-of-year wealth of the lines taxed that year, run['wbase']) and all-line wealth over GDP (sum of the lines' opening wealth)."""
    fl, gdp = raw.fl, np.asarray(raw.r['gdp'])
    wall = (fl['wt'][None, :, None] * fl['w0']).sum(axis=1) * fl['adults_k']
    return np.asarray(raw.run['wbase']) / gdp, wall / gdp


def growth(raw):
    """The calibration measure: median over paths of ln(R10 / R1) / 90, R the path's mean payer wealth over GDP in years 91 to 100 and 1 to 10; and the share of paths where both are positive."""
    f, _ = wealth_series(raw)
    r1, r10 = f[:10].mean(axis=0), f[-10:].mean(axis=0)
    ok = (r1 > 0) & (r10 > 0)
    return float(np.median(np.log(r10[ok] / r1[ok]) / 90.0)), float(ok.mean())


def set_delta(shape, d):
    DELTA.clear()
    DELTA.update(classes(shape, d) if d else {})


def calibrate(target, shape, d0, tol=1e-5, it=14):
    """The extra gain d (fraction) for which the realised growth is `target` (secant on a smooth, near linear function); every evaluation is one core run at x 5%."""
    def f(d):
        set_delta(shape, d)
        return growth(run_x(5))[0] - target
    a, fa, b = 0.0, f(0.0), d0
    fb = f(b)
    for _ in range(it):
        if abs(fb) < tol:
            break
        a, fa, b = b, fb, b - fb * (b - a) / (fb - fa)
        fb = f(b)
    return b, fb + target


def load_cal():
    return json.load(open(CAL)) if os.path.exists(CAL) else {}


def save_cal(cal):
    json.dump(cal, open(CAL, 'w'), indent=1)


def yield_mid():
    return float(CTX[0].arm['inputs']['yreg']['mid'])                    # the regime yield (fraction), 4.26115%


def resolve(case, cal):
    """(shape, extra gain, note) of a case; calibrates and records what a target case needs."""
    if case == 'flat':
        return 'all', 0.0, 'as now: no extra gain'
    if case.startswith('yield'):
        s = int(case[5:]) / 100.0
        return 'fin', s * yield_mid(), f'{int(100 * s)}% of the regime yield ({100 * yield_mid():.5f}%) reinvested on net financial and pension'
    if case in cal:
        return cal[case]['shape'], cal[case]['extra_gain'], cal[case]['note']
    if case.startswith('match'):
        y = cal.get('yield' + case[5:]) or sys.exit(f'{case}: run yield{case[5:]} first (its realised growth is the target)')
        t, d0 = y['realised_growth'], y['extra_gain'] * 3.0
        note = f'all-class gain calibrated to the realised growth of yield{case[5:]}'
    else:
        t = TARGET[case] if case in TARGET else float(case[1:]) / 100.0
        d0 = START.get(case.replace('_fundmoves', ''), t + 0.0016)
        note = f'all-class extra gain calibrated so that the median payer wealth over GDP grows {100 * t:.2f}% a year'
        if case == 'high_fundmoves':
            hi = cal.get('high') or sys.exit('high_fundmoves: run high first')
            return hi['shape'], hi['extra_gain'], 'the high case with the fund safe return rising with the gain'
    d, got = calibrate(t, 'all', d0)
    cal = load_cal()
    cal[case] = dict(shape='all', extra_gain=d, extra_gain_pp=100 * d, target_growth=t, realised_growth=got, note=note)
    save_cal(cal)
    return 'all', d, note


def one(x):
    ctx, th, gr, gd = CTX
    raw = run_x(x)
    pt = dict(x=x, n=3, case=0, p=0.75, o=20.0)
    k = sw.key(pt)
    rec, ser = sw.per_path(raw.r), sw.series(raw, gr)
    f_pay, f_all = wealth_series(raw)
    ser |= dict(payer_wealth_over_gdp=f_pay.astype(np.float32), all_wealth_over_gdp=f_all.astype(np.float32))
    ns, sc, _ = s3.series3(raw, gr)
    ser |= ns
    L = np.asarray(raw.r['fund']['L'])
    ser['L_zero_flag'] = (L < 1e-9).astype(np.float32)
    q = {n: (v.mean(axis=1).astype(np.float32) if n.endswith('_flag') else s3.quant(v)) for n, v in ser.items()}
    mean = {n: np.nanmean(v, axis=1).astype(np.float32) for n, v in ser.items() if n in ('M1', 'M1a', 'M1b', 'M1c', 'D_pct_gdp', 'S_pct_gdp', 'L_pct_gdp', 'payer_wealth_over_gdp', 'all_wealth_over_gdp', 'gdp_index')}
    full = ser if x in KEEP_FULL or (ARGS.case == 'flat' and x in (1, 10)) else None
    return k, pt, rec, sw.agg(rec), q, mean, sc, full, growth(raw)


if __name__ == '__main__':
    t0 = time.time()
    CTX = sw.setup('household', ARGS.paths)
    HOLD[0] = ARGS.case != 'high_fundmoves'
    shape, d, note = resolve(ARGS.case, load_cal())
    set_delta(shape, d)
    if ARGS.case.startswith('yield'):
        cal = load_cal()
        cal[ARGS.case] = dict(shape=shape, extra_gain=d, extra_gain_pp=100 * d, note=note)
        save_cal(cal)
    if ARGS.workers > 1:
        with mp.get_context('fork').Pool(ARGS.workers) as pool:
            res = pool.map(one, XS, chunksize=1)
    else:
        res = [one(x) for x in XS]
    g_med, g_ok = res[XS.index(5)][8]
    if ARGS.case.startswith('yield'):
        cal = load_cal()
        cal[ARGS.case]['realised_growth'] = g_med
        save_cal(cal)
    tag = f'{ARGS.out}/{ARGS.case}'
    np.savez_compressed(f'{tag}_paths.npz', **{f'{k}/{f}': v for k, _, rec, *_ in res for f, v in rec.items()})
    np.savez_compressed(f'{tag}_series.npz', **{f'q/{k}/{n}': v for k, _, _, _, q, *_ in res for n, v in q.items()}, **{f'mean/{k}/{n}': v for k, _, _, _, _, mn, *_ in res for n, v in mn.items()},
                        **{f'scalar/{k}/{n}': v for k, _, _, _, _, _, sc, *_ in res for n, v in sc.items()}, **{f'full/{k}/{n}': v.astype(np.float32) for k, _, _, _, _, _, _, fu, _ in res if fu for n, v in fu.items()})
    json.dump(dict(case=ARGS.case, extra_gain_all_classes_or_fin_pension=dict(shape=shape, extra_gain=d, extra_gain_pp=100 * d), note=note, fund_safe_return='moves with the gain' if not HOLD[0] else 'held at the 217c value',
                   realised_median_growth_payer_wealth_over_gdp=g_med, paths_share_used=g_ok, commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), paths=ARGS.paths, seed=sw.SEED,
                   point=sw.POINT, schedule=sw.SPEC, seconds=round(time.time() - t0, 1), points={k: dict(settings=pt, measures=m, growth=gr_) for k, pt, _, m, _, _, _, _, gr_ in res}), open(f'{tag}_points.json', 'w'), indent=1)
    print(ARGS.case, f'extra gain {100 * d:.4f} pp, realised growth {100 * g_med:.3f}%', f'{time.time() - t0:.0f} s')

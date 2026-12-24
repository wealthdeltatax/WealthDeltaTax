"""247c: reinvest the yield. Rerun of the 217c household screening point with a share s of the regime yield reinvested on net financial and pension. ANALYSIS ONLY: nothing under `model/` changes.
The household arm credits those two classes with the real return less the regime yield (the yield is consumed, `arm.household_inputs`: gain = r - y). The share s is a driver override of `arm.household_inputs` (it adds
s x y, y = 4.26115% the 'mid' regime yield, to the gain of net financial and pension, the 237c `yield<PCT>` route); the fund's safe return, which `arm.build` takes from the net financial gain, is held at its 217c
value unless --fund-moves (the receipts side only). One schedule (217c: tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5), `median_mid`, seed 20261118, 200 paths, n 3, E0, p 0.75, o 20 bp, x 1 to 10%.
Per s: `s<PCT>_points.json` (headline measures per x, the realised growth, the P14 measures), `s<PCT>_paths.npz` (per-path records), `s<PCT>_series.npz` (per point `q/<point>/<name>` (3, 100) p10, median, p90, `mean/...` (100,),
`full/<point>/<name>` (100, 200) at x 5% (and x 1 and 10% for s = 0, the 217c equality check), `scalar/...` the 233c first-event scalars), `s<PCT>_factors.csv` (the 235c factors F1 to F4 by decade at x 1, 5, 10).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/247c-reinvest/run.py [--s 0,10,..,100] [--workers 2] [--fund-moves]"""
import sys, json, argparse, importlib.util, time, subprocess, csv, os, multiprocessing as mp
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--s', default='0,10,20,30,40,50,60,70,80,90,100', help='reinvested shares of the yield, percent')
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--fund-moves', action='store_true', help="let the fund's safe return rise with the gain (default: held at the 217c value)")
ap.add_argument('--out', default='results/247c-reinvest')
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
tr = _load('tr', 'results/235c-rate-trace/trace.py')                      # run_point and table_factors: the 235c factor identity
from model_v3.runner import runner as R, fund_switches as fs, arm as AB

XS = tuple(range(1, 11))
KEEP_FULL = {5}                                                      # x of the points whose (T, P) series are saved; s = 0 also keeps 1 and 10 (the 217c equality check)
FACTOR_XS = (1, 5, 10)
DELTA = {}                                                           # class -> extra real gain (fraction) of the run in hand
_hi, _build = AB.household_inputs, AB.build


def _household_inputs(ctx, base, inp, sav, regime='mid'):
    st, gain, growth = _hi(ctx, base, inp, sav, regime)
    return st, {k: v + DELTA.get(k, 0.0) for k, v in gain.items()}, growth


def _build_arm(arm, ctx, theta, base, g=None, gdp_g=None):
    ar = _build(arm, ctx, theta, base, g, gdp_g)
    if not DELTA or ARGS.fund_moves:
        return ar
    keep = dict(DELTA)
    DELTA.clear()
    try:
        ar0 = _build(arm, ctx, theta, base, g, gdp_g)                # the same arm with no extra gain: its safe series is the 217c one
    finally:
        DELTA.update(keep)
    return replace(ar, safe=ar0.safe)


AB.household_inputs, AB.build = _household_inputs, _build_arm
CTX = None


def run_x(x):
    ctx, th, gr, gd = CTX
    rows = {'I-D8o': x / 100.0, 'I-D8l': 3.0, 'I-D8s': 0, 'I-D8q': 0.75, 'I-D8m': 20.0}
    return R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, rows)), th, sw.SPEC, gr, gd, full=True)


def wealth_series(raw):
    """(T, P) payer wealth over GDP (start-of-year wealth of the lines taxed that year, run['wbase']) and all-line wealth over GDP (sum of the lines' opening wealth)."""
    fl, gdp = raw.fl, np.asarray(raw.r['gdp'])
    wall = (fl['wt'][None, :, None] * fl['w0']).sum(axis=1) * fl['adults_k']
    return np.asarray(raw.run['wbase']) / gdp, wall / gdp


def growth(raw):
    """Median over paths of ln(R10 / R1) / 90, R the path's mean payer wealth over GDP in years 91 to 100 and 1 to 10 (the 237c measure); and the share of paths where both are positive."""
    f, _ = wealth_series(raw)
    r1, r10 = f[:10].mean(axis=0), f[-10:].mean(axis=0)
    ok = (r1 > 0) & (r10 > 0)
    return float(np.median(np.log(r10[ok] / r1[ok]) / 90.0)), float(ok.mean())


def p14(raw):
    """The 240c shortfall measures per path (T, P arrays of the fund record): a unmet years, b unmet share of the committed replacement, c cumulative shortfall in % of GDP-years (checked against P3), d first unmet year (0 = never)
    and the share of years 71 to 100 with an unmet replacement. Each as (p10, median, p90) over failing paths and over all paths, and the never-share."""
    f, gdp = raw.r['fund'], np.asarray(raw.r['gdp'])
    U, D = np.asarray(f['unmet']), np.asarray(f['D'])
    flag = U > 1e-9
    a = flag.sum(axis=0).astype(float)
    b = np.where(D.sum(axis=0) > 0, U.sum(axis=0) / np.where(D.sum(axis=0) > 0, D.sum(axis=0), 1.0), 0.0)
    c = (100.0 * U / gdp).sum(axis=0)
    first = np.where(flag.any(axis=0), flag.argmax(axis=0) + 1, 0).astype(float)
    last30 = flag[70:].mean(axis=0)
    err = float(np.abs(c - np.asarray(raw.r['P3'])).max())
    q = lambda v: [float(z) for z in np.percentile(v, [10, 50, 90])] if len(v) else [None] * 3
    fail = a > 0
    out = {n: dict(failing=q(v[fail]), all=q(v)) for n, v in (('P14a_unmet_years', a), ('P14b_unmet_share', b), ('P14c_cum_shortfall_pct_gdp_years', c), ('P14d_first_unmet_year', first), ('P14d_share_last30_unmet', last30))}
    return dict(never_share=float((~fail).mean()), p3_check_max_abs_diff=err, **out)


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
    full = ser if x in KEEP_FULL or (SPCT == 0 and x in (1, 10)) else None
    return k, pt, rec, sw.agg(rec), q, mean, sc, full, growth(raw), p14(raw)


def factor_rows(spct):
    res = [tr.run_point(*CTX, x) for x in FACTOR_XS]
    scratch = f'{ARGS.out}/.scratch'
    os.makedirs(scratch, exist_ok=True)
    rows, wy, wd = tr.table_factors(res, scratch)
    assert wy < tr.TOL and wd < tr.TOL, f'factor identity fails: {wy} {wd}'
    pay = {(p['x'], d): float(np.median(tr.dec_sum(p['ts']['payers'], d) / 10.0)) for p in res for d in range(10)}          # payers (the lines taxed that year; units of run['payers']): decade mean per path, median over paths
    return [dict(s_pct=spct, payers_decade_mean_median=round(pay[(r['x'], r['decade'] - 1)], 6), **r) for r in rows], max(wy, wd)


def run_s(spct):
    global SPCT
    SPCT = spct
    y = float(CTX[0].arm['inputs']['yreg']['mid'])                   # the regime yield (fraction), 4.26115%
    d = spct / 100.0 * y
    DELTA.clear()
    DELTA.update({k: d for k in ('net_financial', 'pension')} if d else {})
    t0 = time.time()
    res = [one(x) for x in XS]
    g_med, g_ok = res[XS.index(5)][8]
    tag = f'{ARGS.out}/s{spct}' + ('_fundmoves' if ARGS.fund_moves else '')
    np.savez_compressed(f'{tag}_paths.npz', **{f'{k}/{f}': v for k, _, rec, *_ in res for f, v in rec.items()})
    np.savez_compressed(f'{tag}_series.npz', **{f'q/{k}/{n}': v for k, _, _, _, q, *_ in res for n, v in q.items()}, **{f'mean/{k}/{n}': v for k, _, _, _, _, mn, *_ in res for n, v in mn.items()},
                        **{f'scalar/{k}/{n}': v for k, _, _, _, _, _, sc, *_ in res for n, v in sc.items()}, **{f'full/{k}/{n}': v.astype(np.float32) for k, _, _, _, _, _, _, fu, *_ in res if fu for n, v in fu.items()})
    frows, ferr = factor_rows(spct)
    with open(f'{tag}_factors.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(frows[0]))
        w.writeheader(), w.writerows(frows)
    json.dump(dict(s_pct=spct, reinvested_share_of_yield=spct / 100.0, regime_yield=y, extra_gain_net_financial_and_pension=d, extra_gain_pp=100 * d, fund_safe_return='moves with the gain' if ARGS.fund_moves else 'held at the 217c value',
                   realised_median_growth_payer_wealth_over_gdp=g_med, paths_share_used=g_ok, factor_identity_worst_abs=ferr, paths=ARGS.paths, seed=sw.SEED, point=sw.POINT, schedule=sw.SPEC, seconds=round(time.time() - t0, 1),
                   commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(),
                   points={k: dict(settings=pt, measures=m, growth=gr_, p14=p) for k, pt, _, m, _, _, _, _, gr_, p in res}), open(f'{tag}_points.json', 'w'), indent=1, default=float)
    print(f's {spct}%', f'extra gain {100 * d:.4f} pp, realised growth {100 * g_med:.3f}%', f'{time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    CTX = sw.setup('household', ARGS.paths)
    SPCT = 0
    os.makedirs(ARGS.out, exist_ok=True)
    for sp in [int(v) for v in ARGS.s.split(',')]:
        run_s(sp)

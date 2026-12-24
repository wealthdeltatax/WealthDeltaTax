"""254c part 2: the 247c sweep with the overlap taken out. ANALYSIS ONLY, nothing under `model/` changes. Same point as 247c (household arm, `median_mid`, 217c schedule, seed 20261118, 200 paths, n 3, p 0.75, o 20 bp, E0).
Instead of adding s x y to the gain of net financial and pension on every line, the driver wraps `HouseholdHook._year` and credits, per line and year, only the part of s x y x balance that the saving rule does not already retain:
    extra = max(s y W - R, 0),  R = acc x income on pension (D.8 is retained fund income), R = share x sav x income on net financial,
with share 0.1333 ('low': saving is yield in proportion to the interest and dividends in B.6g, 2024) or 1 ('high': all non-pension saving is yield). Class returns of the ledger and the fund's safe return stay at their 217c values.
Case 'uniform' credits s x y on every line through the same wrapper: it must reproduce 247c (the check that the wrapper is the 247c route). Stage 1: growth at x 5 on s = 0, 10, .., 100; stage 2: s that gives 1.1% and 2.1% a year by linear interpolation; stage 3: the full x 1 to 10 at s 50, 85, 100 and at the two interpolated s.
Writes `corrected_<case>.json`. Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/254c-double-count/corrected.py [--cases low,high,uniform]"""
import sys, json, argparse, importlib.util, time
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--cases', default='uniform,low,high')
ap.add_argument('--paths', type=int, default=200)
ARGS = ap.parse_args()
from model_v3 import numerics  # noqa: F401
from dataclasses import replace
import numpy as np


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


sw = _load('sw', 'results/217c-screening/sweep.py')
from model_v3.runner import runner as R, fund_switches as fs, arm as AB

OUT = 'results/254c-double-count'
PROP_SHARE = (98189 + 142008) / 1801414                      # interest (D.41) and dividends (D.42) over B.6g, 2024 (data/uk-wealth-tables/097r); ons.csv
SHARE = {'low': PROP_SHARE, 'high': 1.0, 'uniform': None}
ST = dict(case='uniform', s=0.0, y=0.0426115)
_orig = AB.HouseholdHook._year


def _year(self, q, inc, sav, acc, gn):
    s = ST['s']
    if s == 0.0:
        return _orig(self, q, inc, sav, acc, gn)
    sh, y = SHARE[ST['case']], ST['y']
    nf, pe = np.asarray(q['net_financial'], float), np.asarray(q['pension'], float)
    if sh is None:
        ex_nf, ex_pe = s * y * np.maximum(nf, 0.0), s * y * pe
    else:
        ex_nf, ex_pe = np.maximum(s * y * np.maximum(nf, 0.0) - sh * sav * inc, 0.0), np.maximum(s * y * pe - acc * inc, 0.0)
    g2 = dict(gn)
    g2['net_financial'] = gn['net_financial'] + np.where(nf > 0, ex_nf / np.where(nf > 0, nf, 1.0), 0.0)
    g2['pension'] = gn['pension'] + np.where(pe != 0, ex_pe / np.where(pe != 0, pe, 1.0), 0.0)
    return _orig(self, q, inc, sav, acc, g2)


AB.HouseholdHook._year = _year
CTX = None


def run_x(x):
    ctx, th, gr, gd = CTX
    rows = {'I-D8o': x / 100.0, 'I-D8l': 3.0, 'I-D8s': 0, 'I-D8q': 0.75, 'I-D8m': 20.0}
    return R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, rows)), th, sw.SPEC, gr, gd, full=True)


def growth(raw):
    f = np.asarray(raw.run['wbase']) / np.asarray(raw.r['gdp'])
    r1, r10 = f[:10].mean(axis=0), f[-10:].mean(axis=0)
    ok = (r1 > 0) & (r10 > 0)
    return float(np.median(np.log(r10[ok] / r1[ok]) / 90.0))


def point(x):
    raw = run_x(x)
    m = sw.agg(sw.per_path(raw.r))
    L = np.asarray(raw.r['fund']['L'])
    return dict(growth=growth(raw), fail=m['political_failure_share'], fund_fail=m['fund_failure_share'], L_zero_y100=float((L[-1] < 1e-9).mean()), measures=m)


def interp(xs, ys, target):
    for i in range(len(xs) - 1):
        if (ys[i] - target) * (ys[i + 1] - target) <= 0 and ys[i] != ys[i + 1]:
            return xs[i] + (target - ys[i]) * (xs[i + 1] - xs[i]) / (ys[i + 1] - ys[i])
    return None


def main():
    global CTX
    CTX = sw.setup('household', ARGS.paths)
    ST['y'] = float(CTX[0].arm['inputs']['yreg']['mid'])
    for case in ARGS.cases.split(','):
        ST['case'], t0, res = case, time.time(), {}
        grid = list(range(0, 101, 10))
        g5 = {}
        for s in grid:
            ST['s'] = s / 100.0
            g5[s] = point(5)['growth']
        tg = {'central_1.1': interp(grid, [100 * g5[s] for s in grid], 1.1), 'high_2.1': interp(grid, [100 * g5[s] for s in grid], 2.1)}
        todo = {f'{s}': float(s) for s in (50, 85, 100)} | {f'to_{k}': v for k, v in tg.items() if v is not None}
        if case == 'uniform':
            todo = {f'{s}': float(s) for s in (50, 85, 100)}
        full = {}
        for name, s in todo.items():
            ST['s'] = s / 100.0
            full[name] = dict(s_pct=s, points={x: point(x) for x in range(1, 11)})
        json.dump(dict(case=case, share_of_saving_that_is_yield=SHARE[case], growth_x5_by_s_pct={str(s): 100 * g for s, g in g5.items()}, s_for_target=tg, runs=full, seconds=round(time.time() - t0)),
                  open(f'{OUT}/corrected_{case}.json', 'w'), indent=1, default=float)
        print(case, 'growth x5', {s: round(100 * g, 3) for s, g in g5.items()}, 'targets', tg, f'{time.time() - t0:.0f} s', flush=True)


main()

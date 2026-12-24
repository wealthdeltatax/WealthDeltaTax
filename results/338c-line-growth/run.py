"""338c: what the lever `line_growth` does. `persons` (the model's default: a line is one person for 100 years) against `cohort` (a line cannot outgrow the distribution). STUDY: no default changes, no headline run.
Setting as 335c: the 268c council, household arm (`median_mid`), fixed threshold, seed 20261118, the 268c solved x of each situation (a: 1.1% growth, net financial and pension reinvested; b: 2.1%, all four classes), 1,000 paths.
(319c's threshold paths are not merged: the fixed threshold only.) The lever is set by replacing `Ctx.lines` on the cached context, as 311c does for `eff`.
Per situation and value: payer share by year (median over paths), the six and the nine (median completion year, share of paths that never finish), political failure, fund failure, `maj50` (share of paths in which the six's maj50 holds, by year),
and the growth check on the mean-path walk: the wealth-weighted aggregate growth against the situation's rate and the growth of D1 to D5 against the aggregate.
Run (Actions only): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/338c-line-growth/run.py --workers N --out DIR   (--smoke: 40 paths)"""
import sys, os, json, time, argparse, importlib.util, traceback
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()
_argv = sys.argv
sys.argv = ['x', '--stage', 'replace', '--out', ARGS.out]      # 335c's parser runs at import; its stages sit under __main__ and do not run
_s = importlib.util.spec_from_file_location('run335', 'results/335c-threshold-growth/run.py')
T = importlib.util.module_from_spec(_s)
sys.modules['run335'] = T
_s.loader.exec_module(T)
sys.argv = _argv
import numpy as np
from model_v3.core import burden as bd, support as su
from model_v3.runner import runner as R

m, SEED, CAP = T.m, T.SEED, T.CAP
YRS = (1, 5, 10, 20, 30, 50, 75, 100)


def set_lines(n, value):
    """The cached context of the run with `lines` = value (the same draws; only the lever differs)."""
    m.context(SEED, n)
    c = m.CTX[SEED, n]
    m.CTX[SEED, n] = (replace(c[0], lines=value),) + tuple(c[1:])


def maj50(raw, hk, n):
    ctx0, th = m.context(SEED, n)[:2]
    fl, base = raw.fl, raw.base
    L = len(base.labels)
    k = len(fl['wt']) // L
    hw = np.tile(base.households_k, k)
    hw = hw / hw.sum()
    wdt = 1e6 * bd._net(fl, True) * np.tile(base.adults_k / base.households_k, k)[None, :, None] / fl['idx'][:, None, :]
    names = list(hk.names)
    inc = bd.incidence(R.patched(ctx0, th), names, ctx0.mp['parts'], ctx0.mp['payer_taxes'])
    b = su.bloc(hk.PHI[:, :6], inc[:6], base.income_deciles['total_tax'], base.income_deciles['gross_income'], wdt, hw, fl['payer0'])
    mj = np.asarray(b['maj50'], float)
    return dict(maj50_by_year={str(y): float(mj[y - 1].mean()) for y in YRS if y <= mj.shape[0]}, maj50_ever=float((mj > 0).any(axis=0).mean()), bloc_by_year={str(y): float(np.asarray(b['share'], float)[y - 1].mean()) for y in YRS if y <= mj.shape[0]})


def growth_check(hook, base, n):
    """The mean-path walk (335c's) of the run's lines under the value in force: the aggregate growth a year, the growth of every line, and the situation's rate."""
    w = T.walk(hook)
    ad = np.asarray(base.adults_k, float)
    agg = (w['W1'] * ad).sum(axis=1) / (w['W0'] * ad).sum(axis=1) - 1.0
    line = np.where(w['W0'] > 0, w['W1'] / np.where(w['W0'] > 0, w['W0'], 1.0) - 1.0, np.nan)
    c = T.cagr(w)
    aggc = float(((w['W1'][-1] * ad).sum() / (w['W0'][0] * ad).sum()) ** (1.0 / len(agg)) - 1.0)
    return dict(agg_year={str(y): float(agg[y - 1]) for y in YRS}, agg_cagr=aggc, line_cagr=[T.fl(v) for v in c], line_year1=[T.fl(v) for v in line[0]], line_year100=[T.fl(v) for v in line[-1]],
                d1_d5_max_over_agg_year=float(np.nanmax(line[:, :5] - agg[:, None])), lines_over_agg_cagr=int(np.nansum(c > aggc + 1e-9)), labels=list(base.labels))


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    t0 = time.time()
    n = 40 if ARGS.smoke else 1000
    out = dict(brief='338c', commit=T.commit(), seed=SEED, n=n, cases={})
    for sit in ('a', 'b'):
        x = T.x_of(sit)
        for val in ('persons', 'cohort'):
            key = f'{sit}/{val}'
            try:
                set_lines(n, val)
                raw, hk = T.krun(sit, n, x)
                hook = CAP['hook']
                rec = dict(sit=sit, value=val, x=x, **T.measures(raw, hk), **maj50(raw, hk, n), growth=growth_check(hook, raw.base, n), index_growth=float(m.context(SEED, n)[0].gdp_g))
                out['cases'][key] = rec
                print('line-growth', key, 'ok', flush=True)
            except Exception:
                out['cases'][key] = dict(failed=traceback.format_exc()[-1500:])
                print('line-growth', key, 'FAILED', traceback.format_exc()[-800:], flush=True)
            json.dump(out, open(f'{ARGS.out}/line_growth.json', 'w'))
    set_lines(n, 'persons')
    json.dump(dict(brief='338c', commit=T.commit(), seed=SEED, smoke=ARGS.smoke, wall_s=round(time.time() - t0)), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

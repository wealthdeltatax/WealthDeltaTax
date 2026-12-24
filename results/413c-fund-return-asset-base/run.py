"""413c S3: where the conclusions break against the fund's return, wealth growth and the asset base. Analysis only: the model changes are the S2 lever; this driver sets cells and changes nothing else.
The cell is 401c's own (results/401c-return-size/run.py: the headline cell of 288c, x 10, tranche levy N1, 300 years, seed 20261118, one seed), in situations a and b, with the council unreactive and with 364c's proactive control (base_lag1).
Two blocks. return: the mean return of the FUND only (R %, the drawn path shifted by R - I-D1a, spread kept; the households' returns are not touched) x the external anchor of wealth growth (W points a year over the GDP index; a ceiling: above the arm's own growth, about 1.7 in a and 3.3 in b, it does nothing).
base: the lever return_size_effect share (core/asset_base.py), the base at the start B0 (UK GDPs) x its real growth g x the elasticity z, at the situation's own wealth growth and the pack's return, with the fixed return as the first cell.
Run on Actions:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/413c-fund-return-asset-base/run.py --sit a --council unreactive --block return --out out     (--smoke: 30 years, three cells; --paths N)"""
import sys, os, json, time, argparse, importlib.util
from dataclasses import replace
ap = argparse.ArgumentParser()
ap.add_argument('--sit', default='a', choices=('a', 'b'))
ap.add_argument('--council', default='unreactive', choices=('unreactive', 'proactive'))
ap.add_argument('--block', default='return', choices=('return', 'base'))
ap.add_argument('--paths', type=int, default=1000)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--out', default='out')
A_ = ap.parse_args()
sys.argv = ['x', '--mode', 'full', '--confirm-full', '288c', '--workers', '1']
sys.path.insert(0, 'model')
_s = importlib.util.spec_from_file_location('hl288', 'results/292c-headline/run.py')
hl = importlib.util.module_from_spec(_s)
sys.modules['hl288'] = hl
_s.loader.exec_module(hl)
import numpy as np
from model_v3.core import waterfall as wf
from model_v3.runner import fund_switches as FS

SEED, LEVY, X = 20261118, 'N1', 10.0
MEAN = 4.74                                                           # I-D1a, checked against the register in one()
RETURNS = (2.5, 3.0, 3.5, 4.0, 4.74, 5.5)
WEALTH = (0.5, 1.1, 2.1, 3.0)
BASES = (40.0, 81.0, 145.0)
GROWTH = (0.0157, 0.025, 0.030)
ELAST = (0.2, 1.0, 5.0)
YEARS = (50, 100, 200, 300)
LIMITS = (0.1, 0.3, 1.0)
BASE_CTL = dict(levels=5, r_low=10.0, r_high=30.0, k=3, lag=1, ewma=1, dead=0.0, step=None, dwell=0)         # 364c's base_lag1
CTL, RS, SHIFT, MEAN_SEEN = [None], [None], [0.0], [None]
_orig_repl = FS.repl
FS.repl = lambda ctx: {**_orig_repl(ctx), **({'council': dict(CTL[0])} if CTL[0] is not None else {})}      # as results/364c-proactive-council/run.py
_fund = wf.waterfall_fund
wf.waterfall_fund = lambda rec, ref, r, *a, **k: _fund(rec, ref, r + SHIFT[0], *a, **k)                     # the fund's mean only; 0 changes nothing


def with_control(base):
    class ProCouncil(base):
        def demand(self, t):
            if self.ctl is None:
                return super().demand(t)
            self._reinstate(t, self._base(t))
            x0 = self.spec['x']
            self.spec['x'] = x0 * np.maximum(self.ctl.f, 0.0)
            try:
                return super().demand(t)
            finally:
                self.spec['x'] = x0
    return ProCouncil


hl.ct.Council = with_control(hl.ct.Council)
hl.cs.st.Stall = with_control(hl.cs.st.Stall)
_core = hl.cs.ct.core


def core(ctx, *a, **k):
    MEAN_SEEN[0] = float(ctx.reg['I-D1a'].central)
    return _core(replace(ctx, rsize=RS[0]) if RS[0] else ctx, *a, **k)      # the lever reaches the council core's context here and nowhere else


hl.cs.ct.core = core


def cells(sit):
    own = 100.0 * hl.ANCHOR[sit]
    if A_.block == 'return':
        out = [dict(label=f'R {r:g}%, W {w:g}', R=r, W=w) for r in RETURNS for w in WEALTH]
    else:
        out = [dict(label='off (fixed return)', R=MEAN, W=own)] + [dict(label=f'B0 {b:g}, g {100 * g:.2f}%, z {z:g}', R=MEAN, W=own, B0=b, g=g, z=z) for b in BASES for g in GROWTH for z in ELAST]
    return out


def pct(v, q):
    return float(np.percentile(np.asarray(v, float), q))


def one(c, sit, P):
    t0 = time.time()
    rs = wf.return_size_setting(dict(return_size_effect='share', fund_base_gdp=c['B0'], fund_base_growth=c['g'], fund_base_elasticity=c['z'])) if 'B0' in c else None
    own = hl.ANCHOR[sit]
    RS[0], CTL[0], SHIFT[0] = rs, (dict(BASE_CTL) if A_.council == 'proactive' else None), (c['R'] - MEAN) / 100.0
    hl.ANCHOR[sit] = c['W'] / 100.0
    try:
        raw, hk, _c, _t, xs = hl.run_cell(hl.cell(sit, levy=LEVY, x=X), SEED, 0, P)
    finally:
        RS[0], CTL[0], SHIFT[0], hl.ANCHOR[sit] = None, None, 0.0, own
    if abs(MEAN_SEEN[0] - MEAN) > 1e-9:
        raise RuntimeError(f'the register mean is {MEAN_SEEN[0]}, the driver assumes {MEAN}')
    if A_.council == 'proactive' and (hk.ctl is None or type(hk).__name__ != 'ProCouncil'):
        raise RuntimeError('the run did not build the study hook with the control')
    r, f = raw.r, raw.r['fund']
    gdp = np.asarray(r['gdp'], float)
    Lf, Df = np.asarray(f['L'], float), np.asarray(f['D'], float)                                         # 382c's runway, as results/292c-headline/run.py
    gap = Df - (np.asarray(f['repl_paid'], float) - np.asarray(f['dL_repl'], float))
    with np.errstate(divide='ignore', invalid='ignore'):
        rw = np.minimum(np.where(100.0 * gap / gdp > 1e-9, np.vstack([np.zeros((1, Lf.shape[1])), Lf[:-1]]) / np.maximum(gap, 1e-300), 999.0), 999.0)
    T = gdp.shape[0]
    s = dict(shortfall_pct_gdp=100.0 * np.asarray(f['unmet'], float) / gdp)
    ax = hl.axes(s, dict(minrw50=rw[49:].min(axis=0) if T > 49 else np.full(gdp.shape[1], 999.0)))
    names = list(hk.names)
    done = {}
    for key, group in (('six', names[:6]), ('nine', None)):
        y = np.asarray(hk.time(1.0, group), float)
        y = np.where(y > 0, y, np.inf)
        med = float(np.median(y))
        done[key] = dict(median_year=med if np.isfinite(med) else None, never=float(np.isinf(y).mean()))
    Lp, rr = 100.0 * np.asarray(f['stock'], float) / gdp, np.asarray(f['rr'], float)
    br = s['shortfall_pct_gdp'] > 0.01
    share = None
    if rs:
        sh = np.asarray(f['fund_share'], float)
        first = lambda lim: np.where((sh >= lim).any(axis=0), (sh >= lim).argmax(axis=0) + 1, 0)
        share = dict(median={str(y): float(np.median(sh[y - 1])) for y in YEARS if y <= T},
                     passed={f'{lim:g}': dict(paths=float((first(lim) > 0).mean()), median_first_year=float(np.median(first(lim)[first(lim) > 0])) if (first(lim) > 0).any() else None) for lim in LIMITS},
                     first_breach_share=float(np.median(sh[br.argmax(axis=0), np.arange(sh.shape[1])][br.any(axis=0)])) if br.any() else None)
    out = dict(c, situation=sit, council=A_.council, paths=int(gdp.shape[1]), horizon=int(T), seconds=round(time.time() - t0), axes=ax, done=done, share=share,
               fund_pct_gdp={str(y): [pct(Lp[y - 1], q) for q in (10, 50, 90)] for y in YEARS if y <= T}, earned_return_median={str(y): float(np.median(rr[y - 1])) for y in (10, 100, 300) if y <= T})
    print('done', c['label'], sit, A_.council, f'{out["seconds"]} s', 'breach', f'{ax["paths_with_breach"]:.3f}', flush=True)
    return out


def main():
    os.makedirs(A_.out, exist_ok=True)
    cs = cells(A_.sit)
    if A_.smoke:
        hl.H = 30
        cs = cs[:2] + cs[-1:]
    res = [one(c, A_.sit, A_.paths) for c in cs]
    json.dump(dict(situation=A_.sit, council=A_.council, block=A_.block, seed=SEED, x=X, levy=LEVY, control=BASE_CTL if A_.council == 'proactive' else None, cells=res), open(f'{A_.out}/summary_{A_.sit}_{A_.council}_{A_.block}.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

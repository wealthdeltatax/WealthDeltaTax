"""401c S2: how much of the failure pattern, and of L's growth, is the fixed return. Analysis only: the model change is the lever `return_size_effect` (S1); this driver sets it per cell and changes nothing else.
The cell is the headline run's own (288c: `results/292c-headline/run.py` `cell`, `run_cell`: the reference point x 10, tranche levy N1, cohort lines, the external anchor, backstop unlimited, the fund A2 s 6 with the cap flag off, 300 years, seed 20261118, one seed, 1,000 paths here; the headline point has 10,000),
once with the council unreactive and once with 364c's proactive control (`base_lag1`: levels 5, bands 10 and 30, k 3, lag 1, a labelled choice, the 364c grid's base setting), in situations a and b.
The fixed-return cell (`off`) is the baseline of each job. The lever cells: M (a multiple of GDP, never chosen: 0.84 the UK listed market, 1.68 twice it, 5.65 household wealth at the run's start (390c), 11.3 twice it), r_floor (1.46% the real return on bills and safe assets, S10 in model-specs/inputs.md, and 3.10% midway to the 4.74% mean I-D1a), q 1 and 2.
Per cell: the three failure axes of 382c (`results/292c-headline/run.py` `axes`, the same bands: breach is unmet replaced revenue above 0.01% of GDP in a year, censored at the horizon), the fund (S + L) over GDP at years 50, 100, 200 and 300 (P10, P50, P90), the return the fund earned (median over paths, years 10, 100, 300) and the share of paths with a breach.
Run on Actions only:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/401c-return-size/run.py --sit a --council unreactive --paths 1000 --out out     (--smoke: 50 paths, 30 years, three cells)"""
import sys, os, json, time, argparse, importlib.util
from dataclasses import replace
ap = argparse.ArgumentParser()
ap.add_argument('--sit', default='a', choices=('a', 'b'))
ap.add_argument('--council', default='unreactive', choices=('unreactive', 'proactive'))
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
MS = (('listed market 0.84', 0.84), ('twice the listed market', 1.68), ('household wealth 5.65', 5.65), ('twice household wealth', 11.3))
FLOORS = (('safe real 1.46%', 0.0146), ('midway 3.10%', 0.0310))
QS = (1, 2)
YEARS = (50, 100, 200, 300)
BASE_CTL = dict(levels=5, r_low=10.0, r_high=30.0, k=3, lag=1, ewma=1, dead=0.0, step=None, dwell=0)         # 364c's base_lag1
CTL = [None]
RS = [None]
_orig_repl = FS.repl
FS.repl = lambda ctx: {**_orig_repl(ctx), **({'council': dict(CTL[0])} if CTL[0] is not None else {})}      # as results/364c-proactive-council/run.py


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
hl.cs.ct.core = lambda ctx, *a, **k: _core(replace(ctx, rsize=RS[0]) if RS[0] else ctx, *a, **k)            # the lever reaches the council core's context here and nowhere else


def pct(v, q):
    return float(np.percentile(np.asarray(v, float), q))


def one(label, rs, sit, P):
    t0 = time.time()
    RS[0], CTL[0] = rs, (dict(BASE_CTL) if A_.council == 'proactive' else None)
    try:
        raw, hk, _c, _t, xs = hl.run_cell(hl.cell(sit, levy=LEVY, x=X), SEED, 0, P)
    finally:
        RS[0], CTL[0] = None, None
    if A_.council == 'proactive' and (hk.ctl is None or type(hk).__name__ != 'ProCouncil'):
        raise RuntimeError('the run did not build the study hook with the control')
    r, f = raw.r, raw.r['fund']
    gdp = np.asarray(r['gdp'], float)
    Lf, Df = np.asarray(f['L'], float), np.asarray(f['D'], float)                                         # 382c's runway, as results/292c-headline/run.py: L at the start of the year over the structural gap, lowest from year 50
    gap = Df - (np.asarray(f['repl_paid'], float) - np.asarray(f['dL_repl'], float))
    with np.errstate(divide='ignore', invalid='ignore'):
        rw = np.minimum(np.where(100.0 * gap / gdp > 1e-9, np.vstack([np.zeros((1, Lf.shape[1])), Lf[:-1]]) / np.maximum(gap, 1e-300), 999.0), 999.0)
    T = gdp.shape[0]
    s = dict(shortfall_pct_gdp=100.0 * np.asarray(f['unmet'], float) / gdp)
    t = dict(minrw50=rw[49:].min(axis=0) if T > 49 else np.full(gdp.shape[1], 999.0))
    ax = hl.axes(s, t)
    Lp, rr = 100.0 * np.asarray(f['stock'], float) / gdp, np.asarray(f['rr'], float)
    br = s['shortfall_pct_gdp'] > 0.01                                                                     # the 382c breach rule, % of GDP
    first = np.where(br.any(axis=0), br.argmax(axis=0) + 1, 0)
    out = dict(label=label, M=(rs or {}).get('base'), r_floor=(rs or {}).get('floor'), q=(rs or {}).get('q'), situation=sit, council=A_.council, paths=int(gdp.shape[1]), horizon=int(T), seconds=round(time.time() - t0),
               axes=ax, first_breach_year_median_of_breaching=float(np.median(first[first > 0])) if (first > 0).any() else None,
               fund_pct_gdp={str(y): [pct(Lp[y - 1], q) for q in (10, 50, 90)] for y in YEARS if y <= T}, earned_return_median={str(y): float(np.median(rr[y - 1])) for y in (10, 100, 300) if y <= T})
    print('done', label, sit, A_.council, f'{out["seconds"]} s', 'breach', f'{ax["paths_with_breach"]:.3f}', flush=True)
    return out


def main():
    os.makedirs(A_.out, exist_ok=True)
    P = 50 if A_.smoke else A_.paths
    if A_.smoke:
        hl.H = 30
    cells = [('off (fixed return)', None)] + [(f'M {mn}, floor {fn}, q {q}', wf.return_size_setting(dict(return_size_effect='on', return_size_base=m, return_size_floor=fl, return_size_q=q))) for mn, m in MS for fn, fl in FLOORS for q in QS]
    if A_.smoke:
        cells = cells[:1] + cells[3:4] + cells[-1:]
    res = [one(lab, rs, A_.sit, P) for lab, rs in cells]
    json.dump(dict(situation=A_.sit, council=A_.council, seed=SEED, x=X, levy=LEVY, control=BASE_CTL if A_.council == 'proactive' else None, cells=res), open(f'{A_.out}/summary_{A_.sit}_{A_.council}.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

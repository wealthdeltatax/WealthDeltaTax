"""423c: one fixed-return cell, run inside a checked-out tree of one commit (the parent, run.py, sets the working directory).
Two variants of the same cell, both the unreactive council, the headline cell of 288c (x 10, tranche levy N1, 300 years, seed 20261118, 1,000 paths):
  401  as results/401c-return-size/run.py (401c) runs its `off (fixed return)` cell: the study patches of that driver, nothing else.
  413  as results/413c-fund-return-asset-base/run.py (413c) runs its `off (fixed return)` cell: the anchor set through the 100 x / 100 round trip and the fund's return passed through a shift of 0.
This script is the only code of the drift study; the model, the data and results/292c-headline/run.py are the tree's own, which is the point. A patch whose target does not exist in the tree is skipped and named in `patches_skipped`.
Run on Actions only (through run.py):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I /abs/path/cell.py --variant 401 --sit a --out /abs/path/cell.json     (cwd: the tree)"""
import sys, os, json, time, argparse, subprocess, importlib.util
from dataclasses import replace
ap = argparse.ArgumentParser()
ap.add_argument('--variant', required=True, choices=('401', '413'))
ap.add_argument('--sit', default='a', choices=('a', 'b'))
ap.add_argument('--paths', type=int, default=1000)
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--out', required=True)
A_ = ap.parse_args()
sys.argv = ['x', '--mode', 'full', '--confirm-full', '288c', '--workers', '1']
sys.path.insert(0, 'model')
_s = importlib.util.spec_from_file_location('hl288', 'results/292c-headline/run.py')
hl = importlib.util.module_from_spec(_s)
sys.modules['hl288'] = hl
_s.loader.exec_module(hl)
if A_.smoke:
    hl.H = 30                                                   # as the other drivers' --smoke
import numpy as np
from model_v3.core import waterfall as wf
from model_v3.runner import fund_switches as FS

SEED, LEVY, X = 20261118, 'N1', 10.0
MEAN = 4.74                                                    # I-D1a, as 413c's driver
YEARS = (50, 100, 200, 300)
SKIPPED = []
BASE_CTL = dict(levels=5, r_low=10.0, r_high=30.0, k=3, lag=1, ewma=1, dead=0.0, step=None, dwell=0)
CTL, RS, SHIFT = [None], [None], [0.0]


def patch(obj, name, make, label):
    if hasattr(obj, name):
        setattr(obj, name, make(getattr(obj, name)))
    else:
        SKIPPED.append(label)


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


# the patches both drivers make (inert with the council unreactive and the lever off; kept so the cell is the drivers' own)
patch(FS, 'repl', lambda f: (lambda ctx: {**f(ctx), **({'council': dict(CTL[0])} if CTL[0] is not None else {})}), 'FS.repl')
patch(hl.ct, 'Council', with_control, 'hl.ct.Council')
patch(hl.cs.st, 'Stall', with_control, 'hl.cs.st.Stall')
patch(hl.cs.ct, 'core', lambda f: (lambda ctx, *a, **k: f(replace(ctx, rsize=RS[0]) if RS[0] else ctx, *a, **k)), 'hl.cs.ct.core')
if A_.variant == '413':
    patch(wf, 'waterfall_fund', lambda f: (lambda rec, ref, r, *a, **k: f(rec, ref, r + SHIFT[0], *a, **k)), 'wf.waterfall_fund')


def pct(v, q):
    return float(np.percentile(np.asarray(v, float), q))


def main():
    t0 = time.time()
    sit = A_.sit
    own = hl.ANCHOR[sit]
    if A_.variant == '413':
        hl.ANCHOR[sit] = (100.0 * own) / 100.0                 # 413c's W = own, then W / 100
    try:
        raw, hk, _c, _t, xs = hl.run_cell(hl.cell(sit, levy=LEVY, x=X), SEED, 0, A_.paths)
    finally:
        hl.ANCHOR[sit] = own
    r, f = raw.r, raw.r['fund']
    gdp = np.asarray(r['gdp'], float)
    Lf, Df = np.asarray(f['L'], float), np.asarray(f['D'], float)
    gap = Df - (np.asarray(f['repl_paid'], float) - np.asarray(f['dL_repl'], float))
    with np.errstate(divide='ignore', invalid='ignore'):
        rw = np.minimum(np.where(100.0 * gap / gdp > 1e-9, np.vstack([np.zeros((1, Lf.shape[1])), Lf[:-1]]) / np.maximum(gap, 1e-300), 999.0), 999.0)
    T = gdp.shape[0]
    s = dict(shortfall_pct_gdp=100.0 * np.asarray(f['unmet'], float) / gdp)
    ax = hl.axes(s, dict(minrw50=rw[49:].min(axis=0) if T > 49 else np.full(gdp.shape[1], 999.0)))
    Lp, rr = 100.0 * np.asarray(f['stock'], float) / gdp, np.asarray(f['rr'], float)
    br = s['shortfall_pct_gdp'] > 0.01
    sha = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    out = dict(sha=sha, variant=A_.variant, situation=sit, paths=int(gdp.shape[1]), horizon=int(T), seconds=round(time.time() - t0), axes=ax,
               breach_paths=[int(i) for i in np.flatnonzero(br.any(axis=0))],
               fund_pct_gdp={str(y): [pct(Lp[y - 1], q) for q in (10, 50, 90)] for y in YEARS if y <= T},
               earned_return_median={str(y): float(np.median(rr[y - 1])) for y in (10, 100, 300) if y <= T},
               patches_skipped=SKIPPED)
    json.dump(out, open(A_.out, 'w'), indent=1)
    print('done', sha[:8], A_.variant, sit, f'{out["seconds"]} s', 'breach', f'{ax["paths_with_breach"]:.3f}', 'skipped', SKIPPED, flush=True)


if __name__ == '__main__':
    main()

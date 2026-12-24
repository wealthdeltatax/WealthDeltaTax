"""391c S2: a fund-size cap as a council rule. READ-ONLY on the model files: 288c's own cell code (results/292c-headline/run.py, imported, not changed) runs each cell once per setting on the same 1,000 paths of seed 20261118 (so every pair is exact). The only changes are the levers
`fund_cap_gdp` (the cap, a multiple of GDP; release `replace` only, author ruling 2026-12-12) and, for the proactive council, `council_control` (364c's base control at lag 1, put in the replacement spec as in results/364c-proactive-council/run.py).
Settings per cell: control in {off (the unreactive council), base_lag1 (the proactive council)} x cap in {none, 0.5, 1, 2, 3, 5} x GDP: 12. Cells: situations a and b, x 10 and 20, levy N1 (the 364c variants cells).
Read: the three failure axes of 382c (severity, persistence, lowest runway from year 50: results/292c-headline/run.py `axes`), the retired share of the six and the nine at years 100, 200 and 300, L's year-100 and year-200 medians, how often the cap binds and how often a council reversal skipped it.
Run on Actions only: NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/391c-fund-cap-council/run.py --sit a --x 10 --workers N --out out [--smoke]"""
import sys, os, json, time, argparse, importlib.util, multiprocessing as mp
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--sit', required=True, choices=('a', 'b'))
ap.add_argument('--x', type=float, default=10.0)
ap.add_argument('--levy', default='N1')
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='50 paths, 30 years: a check of the driver, not the study')
ARGS = ap.parse_args()
if ARGS.workers < 0:
    ARGS.workers = max(1, (os.cpu_count() or 2) + ARGS.workers)
sys.path.insert(0, 'model')
_argv = sys.argv
sys.argv = ['x', '--mode', 'full', '--confirm-full', '288c', '--workers', '1', '--chunk', '1000', '--out', '/tmp/_hr_unused']
_s = importlib.util.spec_from_file_location('hr', 'results/292c-headline/run.py')
hr = importlib.util.module_from_spec(_s)
sys.modules['hr'] = hr
_s.loader.exec_module(hr)
sys.argv = _argv
import numpy as np
from model_v3.core import waterfall as wf
from model_v3.runner import fund_switches as FS

OUT = Path(ARGS.out)
OUT.mkdir(parents=True, exist_ok=True)
if ARGS.smoke:
    hr.H = 30
N = 50 if ARGS.smoke else 1_000
BASE_CTL = dict(levels=5, r_low=10.0, r_high=30.0, k=3, lag=1, ewma=1, dead=0.0, step=None, dwell=0)          # 364c's base control at lag 1
CAPS = (None, 0.5, 1.0, 2.0, 3.0, 5.0)
CONTROLS = (('unreactive', None), ('proactive', BASE_CTL))
CTL = [None]
_orig_repl = FS.repl
FS.repl = lambda ctx: {**_orig_repl(ctx), **({'council': dict(CTL[0])} if CTL[0] is not None else {})}


def with_control(base):
    """As results/364c-proactive-council/run.py: a negative level reinstates before D is read, a positive level scales the cap x of the planned step."""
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


hr.ct.Council = with_control(hr.ct.Council)
hr.cs.st.Stall = with_control(hr.cs.st.Stall)
q = lambda v, p: float(np.percentile(np.asarray(v, float), p)) if np.size(v) else float('nan')


def summarize(c, raw, hk, ctx0, th2):
    f, gdp = raw.r['fund'], np.asarray(raw.r['gdp'], float)
    T, P = gdp.shape
    ex = hr.extract(c, raw, hk, ctx0, th2, full=False)
    ax = hr.axes(ex['series'], ex['times'])
    names = list(hk.names)
    Lp = 100.0 * np.asarray(f['L'], float) / gdp
    six, nine = hk.phi_group(names[:6]), hk.phi_group(None)
    r = {'paths': P, 'horizon': T, 'ever_breach_pct': 100.0 * ax['paths_with_breach']}
    for fam in ('severity', 'persistence', 'runway'):
        for k, v in ax[fam].items():
            r[f'{fam[:3]}_{k.replace(" ", "_")}_pct'] = 100.0 * v
    for y in (100, 200, 300):
        i = min(y - 1, T - 1)
        r.update({f'six_y{y}_mean_pct': 100.0 * float(six[i].mean()), f'six_y{y}_p50_pct': 100.0 * q(six[i], 50), f'nine_y{y}_mean_pct': 100.0 * float(nine[i].mean()), f'nine_y{y}_p50_pct': 100.0 * q(nine[i], 50)})
    r.update(L_y100_p50=q(Lp[min(99, T - 1)], 50), L_y200_p50=q(Lp[min(199, T - 1)], 50), L_y300_p50=q(Lp[-1], 50), L_max_p50=q(Lp.max(axis=0), 50), L_max_p90=q(Lp.max(axis=0), 90))
    started = np.asarray(hk.STARTED, bool)
    if 'cap_cut' in f:
        rel = (np.asarray(f['cap_cut'], float) + np.asarray(f['rebate'], float)) / gdp
        bind = rel > 1e-9
        skip = np.asarray(f['cap_skipped'], float) > 1e-9 * gdp if 'cap_skipped' in f else np.zeros_like(bind)
        r.update(bind_paths_pct=100.0 * float(bind.any(axis=0).mean()), bind_year_share_pct=100.0 * float(bind.sum() / max(started.sum(), 1)), bind_first_year_p50=q((bind.argmax(axis=0) + 1)[bind.any(axis=0)], 50),
                 skip_paths_pct=100.0 * float(skip.any(axis=0).mean()), skip_year_share_pct=100.0 * float(skip.sum() / max(started.sum(), 1)), released_pct_gdp_years_mean=100.0 * float(rel.sum(axis=0).mean()),
                 rebate_pct_gdp_years_mean=100.0 * float((np.asarray(f['rebate'], float) / gdp).sum(axis=0).mean()))
    return r


def job(item):
    sit, x, lev, clabel, ctl, g = item
    t0 = time.time()
    try:
        CTL[0] = ctl
        c = hr.cell(sit, x=x, levy=lev)
        if g is not None:
            c = dict(c, fcap=wf.cap_setting(dict(fund_cap_gdp=g, cap_release='replace')))
        raw, hk, ctx0, th2, _x = hr.run_cell(c, hr.SEEDS[0], 0, N)
        if ctl is not None and (hk.ctl is None or type(hk).__name__ != 'ProCouncil'):
            raise RuntimeError(f'the run built {type(hk).__mro__[:4]}, not the study hook with the control')
        row = summarize(c, raw, hk, ctx0, th2)
    except Exception as e:
        import traceback
        print('FAILED', item[:3], clabel, g, repr(e)[:300], flush=True)
        traceback.print_exc()
        return item, None, repr(e)[:300]
    finally:
        CTL[0] = None
    row.update(sit=sit, x=x, levy=lev, control=clabel, cap_x_gdp='none' if g is None else g)
    print('done', sit, x, lev, clabel, g, f'{time.time() - t0:.0f} s', hr.peak_mem(), flush=True)
    return item, row, None


def fmt(v):
    if isinstance(v, str) or v is None:
        return v or ''
    v = float(v)
    return '' if v != v else (str(int(v)) if v == int(v) and abs(v) < 1e9 else f'{v:.5g}')


def main():
    t0 = time.time()
    caps = (None, 1.0) if ARGS.smoke else CAPS
    jobs = [(ARGS.sit, ARGS.x, ARGS.levy, cl, ctl, g) for cl, ctl in CONTROLS for g in caps]
    print(f'391c: {len(jobs)} jobs, {N} paths, horizon {hr.H}, workers {ARGS.workers}', flush=True)
    res = list(mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1).imap_unordered(job, jobs, chunksize=1)) if ARGS.workers > 1 else [job(j) for j in jobs]
    ok = [r for _, r, e in res if r is not None]
    failed = [dict(job=[str(v) for v in i[:3]] + [i[3] if len(i) > 3 else '', str(i[5])], why=e) for i, r, e in res if r is None]
    key = ('sit', 'x', 'levy', 'control', 'cap_x_gdp')
    cols = list(key) + sorted({k for r in ok for k in r} - set(key))
    ok.sort(key=lambda r: (r['sit'], r['x'], r['levy'], r['control'], -1 if r['cap_x_gdp'] == 'none' else r['cap_x_gdp']))
    tag = f'{ARGS.sit}_x{ARGS.x:g}'
    with open(OUT / f'cells_{tag}.csv', 'w', newline='\n') as fh:
        fh.write(','.join(cols) + '\n')
        for r in ok:
            fh.write(','.join(fmt(r.get(c)) for c in cols) + '\n')
    meta = dict(brief='391c', sit=ARGS.sit, x=ARGS.x, smoke=ARGS.smoke, horizon=hr.H, seed=hr.SEEDS[0], paths=N, jobs=len(jobs), failed=failed, release='replace', control=BASE_CTL, wall_s=round(time.time() - t0, 1))
    (OUT / f'meta_{tag}.json').write_text(json.dumps(meta, indent=1, sort_keys=True), encoding='utf-8')
    print(json.dumps(meta, indent=1, sort_keys=True), flush=True)
    if failed:
        sys.exit(1)


if __name__ == '__main__':
    main()

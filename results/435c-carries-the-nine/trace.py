"""435c S5 step 2: the trace of the breach that rises with growth. Study only: NO model change; the diagnostic `kept` variant is a wrapper of `arm.HouseholdHook._year` in this driver (the author and guru, 2026-12-18; nothing is kept in the model).
Cells (the proactive council at lag 1, the lien at its default, the uncapped fund, 200 paths x 3 seeds, the first 200 paths of each seed):
  A (435c)  a, x 10, fund-free (r = g), `line_anchor: raise` at W 1.5, 3.0, 6.0;
  B (415c)  a, x 20, fund return 2.5 %, `external` at W 1.5, 2.0, 3.0 (run 10's arm C: its driver `results/415c-run10/run.py` is on origin/code/415c-run10-design and parses its arguments at import, so the cell is rebuilt here from the 435c driver's machinery: the same headline cell, fund shift, proactive hook and lien).
Each cell is run `scaled` (today's code: `mu` multiplies the realised gain, the market deviation with the mean) and `kept` (the scale multiplies the scenario rate only: the realised gain is gm x mu + (gn - gm), the deviation as it is), on the same seeds: the market draws are the same, so a path is paired.
Records: per cell and year the means over paths of the take T, the replacement D, the fund's draw, L and unmet (% of GDP), mu (median and maximum over the lines), the branch mix of the lines, the path deviation's spread, the lowest scaled class gain (the check for a gain below -100 %); per path the first breach year, the largest unmet, the deviation and the amplified deviation (deviation x mu) in the 3 years up to the breach, and T, D, L and the draw in the breach year.
Neutrality check: the instrumented `scaled` run equals the plain run in the summary fields (it exits non-zero after writing outputs if not).
Actions only (smoke by hand: PYTHONPATH=model, no -I): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/435c-carries-the-nine/trace.py --workers N --out out [--smoke]"""
import sys, os, json, csv, time, argparse, importlib.util, multiprocessing as mp
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='20 paths, 40 years')
ap.add_argument('--one', action='store_true', help='one cell at full size (200 paths, 300 years) and the neutrality check: the size and the timing')
ARGS = ap.parse_args()
if ARGS.workers < 0:
    ARGS.workers = max(1, (os.cpu_count() or 2) + ARGS.workers)
OUT = Path(ARGS.out)
OUT.mkdir(parents=True, exist_ok=True)
_argv = sys.argv
sys.argv = ['x', '--out', str(OUT / '_run_unused')] + (['--smoke', '--smoke-years', '40'] if ARGS.smoke else [])
_s = importlib.util.spec_from_file_location('rn435', 'results/435c-carries-the-nine/run.py')
rn = importlib.util.module_from_spec(_s)
sys.modules['rn435'] = rn
_s.loader.exec_module(rn)
sys.argv = _argv
import numpy as np
from model_v3.runner import line_anchor as la, arm

hr, pc = rn.hr, rn.pc
N = 20 if ARGS.smoke else 200
G_FREE = 100.0 * rn.G_GDP
LOG = dict(t=[0], dv={}, mu={}, kinds={}, mingain={})
KEPT = [False]
_pre, _year0, _fac = arm.HouseholdHook.pre, arm.HouseholdHook._year, la.factors


def _pre2(self, book, t, g):
    LOG['t'][0] = t
    out = _pre(self, book, t, g)
    if self.dv is not None:
        LOG['dv'][t] = np.asarray(self.dv, float).copy()
    return out


def _fac2(N0, A, B, G, raise_=False):
    out = _fac(N0, A, B, G, raise_)
    t = LOG['t'][0]
    mu, kind = np.asarray(out[1], float), np.asarray(out[2])
    LOG['mu'][t] = (float(np.median(mu)), float(mu.max()))
    LOG['kinds'][t] = {k: float((kind == k).mean()) for k in ('below', 'flows', 'returns', 'raise')}
    return out


def _year2(self, q, inc, sav, acc, gn):
    sc = getattr(self, 'scale', None)
    if sc is not None:
        mu = np.asarray(sc[1], float)
        if KEPT[0]:                                                       # the diagnostic: the scale multiplies the scenario rate only, the deviation (gn - gm) is kept as it is
            gm = arm.returns(q, self.gn)
            gn = {k: np.asarray(gm[k], float) + (np.asarray(gn[k], float) - np.asarray(gm[k], float)) / mu for k in gn}
        t = LOG['t'][0]
        LOG['mingain'][t] = min(float(LOG['mingain'].get(t, 9.0)), min(float(np.min(np.asarray(v, float) * mu)) for v in gn.values()))
    return _year0(self, q, inc, sav, acc, gn)


def instrument(on):
    arm.HouseholdHook.pre = _pre2 if on else _pre
    arm.HouseholdHook._year = _year2 if on else _year0
    la.factors = _fac2 if on else _fac


def run_cell(kind, sit, x, W, ret, up, kept, si, n, inst=True):
    for k in ('dv', 'mu', 'kinds', 'mingain'):
        LOG[k].clear()
    KEPT[0] = kept
    instrument(inst)
    rn.UP[0], rn.SHIFT[0], rn.REQ[0] = up, (ret - rn.MEAN) / 100.0, None
    pc.CTL[0] = dict(rn.CTLS)
    hr.cs.CTX.clear()
    own = hr.ANCHOR[sit]
    try:
        hr.ANCHOR[sit] = W / 100.0
        raw, hk, *_ = hr.run_cell(hr.cell(sit, x=x, levy='N1'), hr.SEEDS[si], 0, n)
        if type(hk).__name__ != 'ProCouncil':
            raise RuntimeError('not the study hook')
        return raw, pc.summarize(raw, hk, hr.H)
    finally:
        hr.ANCHOR[sit], pc.CTL[0], rn.SHIFT[0], rn.UP[0], KEPT[0] = own, None, 0.0, False, False
        instrument(False)


def records(cid, raw, summ, seed):
    f, gdp = raw.r['fund'], np.asarray(raw.r['gdp'], float)
    T0, P = gdp.shape
    pct = lambda a: 100.0 * np.asarray(a, float) / gdp
    un, D, L = pct(f['unmet']), pct(f['D']), pct(f['L'])
    take, draw = pct(raw.r['wdt_bn']), pct(f['dL_repl']) if 'dL_repl' in f else np.full_like(un, np.nan)
    br = un > pc.BREACH
    fb = np.where(br.any(axis=0), br.argmax(axis=0) + 1, 0)
    ts = sorted(LOG['dv'])
    dv = np.full((T0, P), np.nan)
    for t in ts:
        if 1 <= t <= T0:
            d = LOG['dv'][t]
            dv[t - 1] = d[::d.size // P]                                                  # the array is path-major, each path repeated over the lines
    muy = np.array([LOG['mu'].get(t, (1.0, 1.0))[0] for t in range(1, T0 + 1)])
    yrs = []
    for t in range(1, T0 + 1):
        i = t - 1
        mm = LOG['mu'].get(t, (float('nan'),) * 2)
        kd = LOG['kinds'].get(t, {})
        yrs.append(dict(cell=cid, seed=seed, t=t, T=take[i].mean(), D=D[i].mean(), draw=draw[i].mean(), L=L[i].mean(), unmet=un[i].mean(), breach_share=100.0 * float(br[i].mean()), mu_med=mm[0], mu_max=mm[1],
                        dv_sd=float(np.nanstd(dv[i])) if np.isfinite(dv[i]).any() else float('nan'), min_scaled_gain=LOG['mingain'].get(t, float('nan')), **{f'k_{k}': kd.get(k, float('nan')) for k in ('below', 'flows', 'returns', 'raise')}))
    paths = []
    Ys = int(np.median(fb[fb > 0])) if (fb > 0).any() else min(150, T0)                      # the cell's median first-breach year: the window in which every path's deviation is read, breaching or not
    ww = slice(max(0, Ys - 4), Ys)
    late = slice(min(100, T0 - 1), T0)                                                         # the years 101 to the horizon
    for p in range(P):
        row = dict(cell=cid, seed=seed, path=p, fb=int(fb[p]), unmet_max=float(un[:, p].max()), n_breach_years=int(br[:, p].sum()), Ystar=Ys,
                   dv_win_min=float(np.nanmin(dv[ww, p])) if np.isfinite(dv[ww, p]).any() else float('nan'), dvmu_win_min=float(np.nanmin(dv[ww, p] * muy[ww])) if np.isfinite(dv[ww, p]).any() else float('nan'),
                   T_late_med=float(np.median(take[late, p])), T_lt_D_late=float((take[late, p] < D[late, p]).mean()), T_spike_share=float((take[late, p] > 10.0 * np.maximum(D[late, p], 1e-9)).mean()))
        if fb[p]:
            i = int(fb[p]) - 1
            w = slice(max(0, i - 3), i + 1)
            row.update(dv_min3=float(np.nanmin(dv[w, p])), dvmu_min3=float(np.nanmin(dv[w, p] * muy[w])), mu_fb=float(muy[i]), T_fb=float(take[i, p]), D_fb=float(D[i, p]), L_fb=float(L[i, p]), draw_fb=float(draw[i, p]), L_prev=float(L[max(0, i - 1), p]))
        paths.append(row)
    return yrs, paths


def job(item):
    kind, sit, x, W, ret, up, kept, si = item
    t0 = time.time()
    cid = f'{kind}|{sit}|x{x:g}|W{W:g}|{"raise" if up else "external"}|{"kept" if kept else "scaled"}'
    try:
        raw, summ = run_cell(kind, sit, x, W, ret, up, kept, si, N)
        yrs, paths = records(cid, raw, summ, int(hr.SEEDS[si]))
        s = {k: summ[k] for k in ('fail_pct', 'first_breach_med', 'L100_p50', 'nine_p50', 'maxgap_p50') if k in summ}
        print('done', cid, hr.SEEDS[si], f'{time.time() - t0:.0f} s', flush=True)
        return item, dict(cell=cid, seed=int(hr.SEEDS[si]), seconds=round(time.time() - t0, 1), **s), yrs, paths, None
    except Exception as e:
        import traceback
        traceback.print_exc()
        return item, None, [], [], repr(e)[:300]


def neutral():
    """The instrumented scaled run equals the plain run: the wrappers change nothing."""
    a = run_cell('A', 'a', 10.0, 3.0, G_FREE, True, False, 0, N, True)[1]
    b = run_cell('A', 'a', 10.0, 3.0, G_FREE, True, False, 0, N, False)[1]
    keys = ('fail_pct', 'L100_p50', 'nine_p50', 'maxgap_p50', 'first_breach_med')
    return {k: (a[k], b[k]) for k in keys if k in a and not (a[k] == b[k] or (a[k] != a[k] and b[k] != b[k]))}


def main():
    t0 = time.time()
    SI = range(len(hr.SEEDS))
    cells = [('A', 'a', 10.0, W, G_FREE, True, kp, i) for W in (0.5, 1.5, 3.0, 6.0) for kp in (False, True) for i in SI]
    cells += [('B', 'a', 20.0, W, 2.5, False, kp, i) for W in (0.5, 1.0, 1.1, 1.5, 2.0, 3.0) for kp in (False, True) for i in SI]
    if ARGS.smoke:
        cells = [c for c in cells if c[7] == 0 and c[3] in (3.0, 2.0)][:4]
    if ARGS.one:
        cells = cells[:1]
    print(f'435c S5 trace: {len(cells)} cell runs, {N} paths, horizon {hr.H}, workers {ARGS.workers}', flush=True)
    bad = neutral()
    res = list(mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1).imap_unordered(job, cells, chunksize=1)) if ARGS.workers > 1 else [job(c) for c in cells]
    ok = [r for r in res if r[1] is not None]
    failed = [dict(job=list(r[0]), why=r[4]) for r in res if r[1] is None]
    ok.sort(key=lambda r: (r[1]['cell'], r[1]['seed']))

    def write(name, rows):
        cols = sorted({k for r in rows for k in r}, key=lambda k: (k not in ('cell', 'seed', 't', 'path'), k))
        with open(OUT / name, 'w', newline='\n') as fh:
            fh.write(','.join(cols) + '\n')
            for r in rows:
                fh.write(','.join('' if r.get(c) is None or (isinstance(r.get(c), float) and r.get(c) != r.get(c)) else (f'{r[c]:.6g}' if isinstance(r.get(c), (float, np.floating)) else str(r[c])) for c in cols) + '\n')
    write('trace_cells.csv', [r[1] for r in ok])
    write('trace_years.csv', [y for r in ok for y in r[2]])
    write('trace_paths.csv', [p for r in ok for p in r[3]])
    meta = dict(smoke=ARGS.smoke, paths=N, horizon=hr.H, seeds=list(hr.SEEDS), cells=len(cells), failed=failed, neutral_bad=bad, neutral_ok=not bad, wall_s=round(time.time() - t0, 1))
    (OUT / 'meta.json').write_text(json.dumps(meta, indent=1, sort_keys=True), encoding='utf-8')
    print(json.dumps(meta, indent=1, sort_keys=True), flush=True)
    if failed:
        sys.exit(1)
    if bad:
        sys.exit(f'NEUTRALITY CHECK FAILED (the instrumented run differs from the plain run): {bad}')


if __name__ == '__main__':
    main()

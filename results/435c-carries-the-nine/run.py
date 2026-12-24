"""435c S2: what carries the nine, the reverse hypotheses. A study run, not a check; the model changes only by the labelled `raise` mode of `line_anchor` (this brief).
Two labelled counterfactuals, tested as the author decided (2026-12-17):
  growth  wealth growth over GDP W (points a year, `line_anchor: raise`, so the lines grow at the index plus W also where the arm's own 1.7 (a) / 3.4 (b) is below it) x the fund's mean return (2.5, 3.5, 4.74, 5.5 %
          and the fund-free cell r = g = 1.5704 %, the 413c shift on the fund's mean only), at the paces x 10, 34, 70, both situations a and b, the proactive council (364c's base control at lag 1), the lien at its default (on, net), three seeds;
  R       the required-tax cut of 410c (single channel, c = 1: the nine's b_k(t) multiplied by 1 - R/100 x min(i/N, 1)) at R 0, 5, 10, 25, 50, 75 % over N = 20 years (N 10 and 30 at R 25, x 34), at the situation's own wealth
          growth (the headline's: 1.1 a, 2.1 b) and the fund's mean 4.74 %.
Per cell: `summarize` of the proactive-council driver, and at the years 100, 200 and 300 the mean over paths of the nine's required receipts D, the net individual WDT T and the fund stock L (% of GDP), and the share of paths in which the
combined-funding condition T + (r - g) L >= D holds (r the cell's fund return, g = 1.5704 %; the model's own `unmet` breach is `fail_pct`). The legacy 13.8 to 15.4 % of 430c is not used as T.
EARLY CHECK (always 1,000 paths, seed 20261118, x 10): the base cell (no raise, R 0) equals 433c S4's stored row (results/433c-pension-lien-default/base-cells.csv, lien net, base_lag1) in fail_pct, L100_p50, nine_p50 and wdt_bn, and the
`raise` mode at the situation's own anchor equals the base cell. The run writes its outputs first, then exits non-zero if either fails.
Actions only (but --smoke: 20 paths, 30 years, a check that the driver runs): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/435c-carries-the-nine/run.py --workers N --out out [--coarse] [--smoke]   (by hand: PYTHONPATH=model, no -I)
--coarse: two seeds, 500 paths (the first pass)."""
import sys, os, json, csv, time, argparse, importlib.util, multiprocessing as mp
from dataclasses import replace
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--coarse', action='store_true', help='two seeds, 500 paths')
ap.add_argument('--smoke', action='store_true', help='20 paths, 30 years: a check of the driver, not the study')
ap.add_argument('--smoke-years', type=int, default=0, help='with --smoke: a longer horizon (the years 100 to 300 are read only if it reaches them)')
ARGS = ap.parse_args()
if ARGS.workers < 0:
    ARGS.workers = max(1, (os.cpu_count() or 2) + ARGS.workers)
sys.path.insert(0, 'model')
_argv = sys.argv
sys.argv = ['x', '--stage', 'grid', '--out', '/tmp/_pc_unused'] + (['--smoke'] if ARGS.smoke else [])
_s = importlib.util.spec_from_file_location('pc364', 'results/364c-proactive-council/run.py')
pc = importlib.util.module_from_spec(_s)
sys.modules['pc364'] = pc
_s.loader.exec_module(pc)
sys.argv = _argv
import numpy as np
from model_v3.core import replacement as rpm, waterfall as wf

hr = pc.hr
if ARGS.smoke and ARGS.smoke_years:
    hr.H = ARGS.smoke_years
OUT = Path(ARGS.out)
OUT.mkdir(parents=True, exist_ok=True)
SMOKE, COARSE = ARGS.smoke, ARGS.coarse
N = 20 if SMOKE else (500 if COARSE else 1_000)
SEEDS = hr.SEEDS[:2] if COARSE else hr.SEEDS
G_GDP = 0.015704                                                                   # real GDP growth a year (408c-headline-second-reading/q2_schedule.py)
MEAN = 4.74                                                                        # I-D1a, the register mean (413c driver)
SITS = ('a', 'b')
XS = (10.0, 34.0, 70.0)
GROWTH = (0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0)
RETS = (2.5, 3.5, 4.74, 5.5, 100.0 * G_GDP)                                        # the last is the fund-free cell, r = g
RVALS = (0, 5, 10, 25, 50, 75)
RAMP = 20
YEARS = (100, 200, 300)
SHIFT, UP, REQ = [0.0], [False], [None]
_fund = wf.waterfall_fund
wf.waterfall_fund = lambda rec, ref, r, *a, **k: _fund(rec, ref, r + SHIFT[0], *a, **k)                   # the fund's mean only; 0 changes nothing
_orig_factor = rpm.factor


def _factor(gdp, e, ramp):
    F = _orig_factor(gdp, e, ramp)
    if REQ[0] is None:
        return F
    R, n = REQ[0]
    G = 1.0 - R / 100.0 * np.minimum(np.arange(gdp.shape[0]) / float(n), 1.0)
    if (G == 1.0).all():
        return F
    G = np.ones_like(np.asarray(gdp, float)) * G[:, None]
    return G if F is None else G * F


rpm.factor = _factor
_context = hr.cs.context
hr.cs.context = lambda *a, **k: (lambda r: (replace(r[0], anchor_up=UP[0]),) + tuple(r[1:]))(_context(*a, **k))   # `raise` reaches the context here and nowhere else
CTLS = dict(pc.BASE_CTL, lag=1)


def horizon(raw, ret, row):
    """D, T and L (% of GDP, mean over paths) at the years 100, 200, 300, and the share of paths with T + (r - g) L >= D."""
    f, gdp = raw.r['fund'], np.asarray(raw.r['gdp'], float)
    T0 = gdp.shape[0]
    D, L, T = (100.0 * np.asarray(a, float) / gdp for a in (f['D'], f['L'], raw.r['wdt_bn']))
    r = ret / 100.0
    for y in YEARS:
        if y > T0:
            continue
        i = y - 1
        row[f'D_y{y}'], row[f'T_y{y}'], row[f'L_y{y}'] = float(D[i].mean()), float(T[i].mean()), float(L[i].mean())
        row[f'cond_y{y}_pct'] = 100.0 * float((T[i] + (r - G_GDP) * L[i] >= D[i] - 1e-9).mean())
        row[f'cond_nofund_y{y}_pct'] = 100.0 * float((T[i] >= D[i] - 1e-9).mean())


def one(sit, x, si, n, up, anchor, ret, R, ramp):
    UP[0] = up
    SHIFT[0] = (ret - MEAN) / 100.0
    REQ[0] = (R, ramp) if R else None
    pc.CTL[0] = dict(CTLS)
    hr.cs.CTX.clear()
    own = hr.ANCHOR[sit]
    try:
        if anchor is not None:
            hr.ANCHOR[sit] = anchor / 100.0
        c = hr.cell(sit, x=x, levy='N1')
        raw, hk, *_ = hr.run_cell(c, hr.SEEDS[si], 0, n)
        if hk.ctl is None or type(hk).__name__ != 'ProCouncil':
            raise RuntimeError(f'the run built {type(hk).__mro__[:4]}, not the study hook with the control')
        row = pc.summarize(raw, hk, hr.H)
        row['wdt_bn'] = float(np.asarray(raw.r['wdt_bn'], float)[90:100].mean())
        horizon(raw, ret, row)
        return row
    finally:
        hr.ANCHOR[sit], pc.CTL[0], SHIFT[0], UP[0], REQ[0] = own, None, 0.0, False, None


def job(item):
    kind, sit, x, W, ret, R, ramp, si = item
    t0 = time.time()
    try:
        row = one(sit, x, si, N, kind == 'g', W if kind == 'g' else None, ret, R, ramp)
    except Exception as e:
        import traceback
        print('FAILED', item, repr(e)[:300], flush=True)
        traceback.print_exc()
        return item, None, repr(e)[:300]
    row.update(kind=kind, sit=sit, x=x, W=W if W is not None else '', ret=round(ret, 4), R=R, ramp=ramp, seed=hr.SEEDS[si], seconds=round(time.time() - t0, 1))
    print('done', item, f'{time.time() - t0:.0f} s', flush=True)
    return item, row, None


def early(item):
    """The base cell and `raise` at the own anchor, 1,000 paths, seed 0, x 10 (always full size, also in a coarse run)."""
    name, sit = item
    t0 = time.time()
    try:
        own = 100.0 * hr.ANCHOR[sit]
        row = one(sit, 10.0, 0, 20 if SMOKE else 1_000, name == 'raise_own', own if name == 'raise_own' else None, MEAN, 0, RAMP)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return item, None, repr(e)[:300]
    row.update(kind=name, sit=sit, x=10.0, W='', ret=MEAN, R=0, ramp=RAMP, seed=hr.SEEDS[0], seconds=round(time.time() - t0, 1))
    return item, row, None


def run_item(item):
    return early(item[1:]) if item[0] == 'early' else job(item)


def fmt(v):
    if isinstance(v, str) or v is None:
        return v or ''
    v = float(v)
    return '' if v != v else (str(int(v)) if v == int(v) and abs(v) < 1e9 else f'{v:.6g}')


def main():
    t0 = time.time()
    SI = range(len(SEEDS))
    cells = [('g', s, x, w, r, 0, RAMP, i) for s in SITS for x in XS for w in GROWTH for r in RETS for i in SI]
    cells += [('r', s, x, None, MEAN, R, RAMP, i) for s in SITS for x in XS for R in RVALS for i in SI]
    cells += [('rn', s, 34.0, None, MEAN, 25, n, i) for s in SITS for n in (10, 30) for i in SI]
    if SMOKE:
        cells = [c for c in cells if c[1] == 'a' and c[2] == 10.0 and c[7] == 0 and (c[0] != 'g' or (c[3] in (1.0, 6.0) and c[4] in (4.74, 100.0 * G_GDP)))][:8]
    early_jobs = [('early', n, s) for n in ('base', 'raise_own') for s in SITS][:2 if SMOKE else 4]
    print(f'435c S2: {len(cells)} cells, {len(early_jobs)} early units, {N} paths, horizon {hr.H}, seeds {len(SEEDS)}, workers {ARGS.workers}', flush=True)
    jobs = early_jobs + cells
    res = list(mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1).imap_unordered(run_item, jobs, chunksize=1)) if ARGS.workers > 1 else [run_item(j) for j in jobs]
    ok = [r for _, r, e in res if r is not None]
    failed = [dict(job=list(i), why=e) for i, r, e in res if r is None]
    head = ['kind', 'sit', 'x', 'W', 'ret', 'R', 'ramp', 'seed']
    ok.sort(key=lambda r: tuple(str(r[k]) if k in ('kind', 'sit') else float(r[k]) if r[k] != '' else -1.0 for k in head))
    cols = head + sorted({k for r in ok for k in r} - set(head))
    with open(OUT / 'cells.csv', 'w', newline='\n') as fh:
        fh.write(','.join(cols) + '\n')
        for r in ok:
            fh.write(','.join(fmt(r.get(c)) for c in cols) + '\n')
    stored = {(r['sit']): r for r in csv.DictReader(open('results/433c-pension-lien-default/base-cells.csv')) if r['kind'] == 'cell' and r['lien'] == 'net' and r['council'] == 'base_lag1' and float(r['x']) == 10.0 and int(r['seed']) == hr.SEEDS[0]}
    keys = ('fail_pct', 'L100_p50', 'nine_p50', 'wdt_bn')
    close = lambda a, b: abs(float(a) - float(b)) <= 1e-5 * max(1.0, abs(float(b)))
    bad = {}
    if not SMOKE:
        for r in ok:
            if r['kind'] in ('base', 'raise_own'):
                for k in keys:
                    if not close(r[k], stored[r['sit']][k]):
                        bad[f"{r['kind']} {r['sit']} {k}"] = (round(float(r[k]), 6), float(stored[r['sit']][k]))
    meta = dict(smoke=SMOKE, coarse=COARSE, horizon=hr.H, paths=N, seeds=list(SEEDS), cells=len(cells), early_units=len(early_jobs), failed=failed, early_bad=bad, early_ok=None if SMOKE else not bad and not failed, wall_s=round(time.time() - t0, 1))
    (OUT / 'meta.json').write_text(json.dumps(meta, indent=1, sort_keys=True), encoding='utf-8')
    print(json.dumps(meta, indent=1, sort_keys=True), flush=True)
    if failed:
        sys.exit(1)
    if bad:
        sys.exit(f'EARLY CHECK FAILED (the base cell and raise at the own anchor must equal 433c S4): {bad}')


if __name__ == '__main__':
    main()

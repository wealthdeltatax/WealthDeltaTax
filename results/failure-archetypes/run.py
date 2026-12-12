"""382c S1: what a failure looks like, from the per-path records of the headline point. READ-ONLY on the model: it re-runs 288c's own cells with 288c's own code (results/headline/run.py, imported, not changed)
and writes one row of features per path, from the path's year-by-year fund series, so that the archetypes, the leading indicators and the proposed definitions are read from the paths (analyse.py), not from fans.
Run 8 kept quantile fans across paths, not per-path records, so the point is re-run here (10,000 paths a situation, seed 20261118, chunks of 1,000: the same paths and, by 288c's chunking invariance, the same numbers).

Stages (Actions only: NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/failure-archetypes/run.py --stage point|grid --workers N --out out [--smoke]):
  point  the reference (x 10, levy N1), situations a and b, 10,000 paths each: features_point_{a,b}.csv (all columns).
  grid   the other 22 cells of the headline grid (x 5, 10, 20, 30 x levy N1, N2, N3, both situations, the reference excepted), the first 1,000 paths of the seed: features_grid_{a,b}.csv (the columns the archetypes need).
Series, a year t of a path (percent of that year's GDP unless said): `un` the replaced revenue not raised (the model's `unmet`: D less the cash and the fund's L that could pay it, waterfall.replace), `D` the revenue of taxes already cut,
`pay` the cash that paid part of D, `g` = D - pay the structural gap (what only L can cover), L the stock at the end of the year, `L open` = L of the year before, `Lt` its target, runway = L open / g in years (999: no gap that year),
cover = pay / D. A breach year has `un` above 0.01% of GDP (the materiality tier of 288c; the 1e-9 reading is kept as fb9). Nothing is classified here: the rules are in analyse.py and can be changed on the csv without a re-run."""
import sys, os, json, time, argparse, importlib.util, multiprocessing as mp
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--stage', required=True, choices=('point', 'grid'))
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='50 paths a chunk, 30 years, two grid cells: a check of the driver, not the study')
ARGS = ap.parse_args()
if ARGS.workers < 0:
    ARGS.workers = max(1, (os.cpu_count() or 2) + ARGS.workers)
sys.path.insert(0, 'model')
_argv = sys.argv
sys.argv = ['x', '--mode', 'full', '--confirm-full', '288c', '--workers', '1', '--chunk', '1000', '--out', '/tmp/_hr_unused']           # 288c's driver parses its own arguments at import; its main() sits under __main__ and does not run
_s = importlib.util.spec_from_file_location('hr', 'results/headline/run.py')
hr = importlib.util.module_from_spec(_s)
sys.modules['hr'] = hr
_s.loader.exec_module(hr)
sys.argv = _argv
import numpy as np

OUT = Path(ARGS.out)
OUT.mkdir(parents=True, exist_ok=True)
SMOKE = ARGS.smoke
if SMOKE:
    hr.H = 30
CHUNK = 50 if SMOKE else 1000
POINT_N = 100 if SMOKE else 10_000
GRID_N = 50 if SMOKE else 1_000
BREACH = 0.01                                           # % of GDP: 288c's materiality tier
SIGNALS = (('rw', 30.0), ('rw', 20.0), ('rw', 10.0), ('rw', 5.0), ('lr', 0.5), ('lr', 0.25), ('cov', 0.9), ('cov', 0.5))
Y0 = (1, 50)                                            # a signal is read over all years, and over the years from 50 (after the fund has had time to fill)
BASE_COLS = ('fb', 'fb9', 'lb', 'nb', 'spell', 'fin10', 'maxgap', 'gapcum', 'gapfb', 'gapstart', 'Lpk_year', 'Lpk', 'L100', 'L300', 'L10', 'L25', 'L50', 'minrw50', 'minrw50_year', 'six', 'nine', 'start')
SIG_COLS = tuple(f'{k}{int(v * 100) if k != "rw" else int(v)}_{y}' for k, v in SIGNALS for y in Y0)
POINT_COLS = BASE_COLS + SIG_COLS
GRID_COLS = ('fb', 'fb9', 'lb', 'nb', 'spell', 'fin10', 'maxgap', 'gapcum', 'Lpk_year', 'Lpk', 'L100', 'L300', 'L10', 'L25', 'six', 'nine')


def first_year(m):
    """First year (1-based) a (T, P) condition holds, per path; 0 if never."""
    return np.where(m.any(axis=0), m.argmax(axis=0) + 1, 0)


def longest_spell(pos):
    cur, best = np.zeros(pos.shape[1]), np.zeros(pos.shape[1])
    for row in pos:
        cur = (cur + 1.0) * row
        best = np.maximum(best, cur)
    return best


def features(raw, hk):
    f = raw.r['fund']
    gdp = np.asarray(raw.r['gdp'], float)
    T, P = gdp.shape
    a = lambda k: np.asarray(f[k], float)
    L, Lt, D, rL, unmet = a('L'), a('Lt'), a('D'), a('dL_repl'), a('unmet')
    pay = a('repl_paid') - rL                                                       # repl_paid = pay + rL (waterfall.replace)
    g = D - pay
    pct = lambda v: 100.0 * v / gdp
    un, gp, Lp = pct(unmet), pct(g), pct(L)
    L_open = np.vstack([np.zeros((1, P)), L[:-1]])
    with np.errstate(divide='ignore', invalid='ignore'):
        rw = np.where(gp > 1e-9, L_open / np.maximum(g, 1e-300), 999.0)
        rw = np.minimum(rw, 999.0)
        cov = np.where(D > 0, pay / np.maximum(D, 1e-300), 1.0)
        lr = np.where(Lt > 0, L / np.maximum(Lt, 1e-300), 99.0)
    yr = np.arange(1, T + 1)[:, None]
    breach = un > BREACH
    out = {}
    out['fb'] = first_year(breach)
    out['fb9'] = first_year(un > 1e-9)
    out['lb'] = np.where(breach.any(axis=0), T - breach[::-1].argmax(axis=0), 0)
    out['nb'] = breach.sum(axis=0)
    out['spell'] = longest_spell(breach)
    out['fin10'] = breach[-10:].sum(axis=0)
    out['maxgap'] = un.max(axis=0)
    out['gapcum'] = un.sum(axis=0)
    idx = np.arange(P)
    out['gapfb'] = np.where(out['fb'] > 0, un[np.maximum(out['fb'] - 1, 0), idx], 0.0)
    out['gapstart'] = first_year(gp > 1e-9)
    out['Lpk_year'] = Lp.argmax(axis=0) + 1
    out['Lpk'] = Lp.max(axis=0)
    out['L100'] = Lp[min(99, T - 1)]
    out['L300'] = Lp[-1]
    rm = np.maximum.accumulate(Lp, axis=0)
    for q, name in ((0.9, 'L10'), (0.75, 'L25'), (0.5, 'L50')):                      # the first year L is more than 10, 25, 50% below its running peak (peak above 1% of GDP)
        out[name] = first_year((rm > 1.0) & (Lp < q * rm))
    late = yr >= 50
    rwl = np.where(late, rw, 999.0)
    out['minrw50'] = rwl.min(axis=0)
    out['minrw50_year'] = np.where(rwl.min(axis=0) < 999.0, rwl.argmin(axis=0) + 1, 0)
    for k, v in SIGNALS:
        for y0 in Y0:
            m = yr >= y0
            c = {'rw': rw < v, 'lr': lr < v, 'cov': cov < v}[k]
            out[f'{k}{int(v * 100) if k != "rw" else int(v)}_{y0}'] = first_year(c & m)
    names = list(hk.names)
    done = lambda grp: np.where((t := hk.time(1.0, grp)) > 0, t, np.nan).astype(float)
    out['six'] = np.nan_to_num(done(hk.phi_group(names[:6])), nan=0.0)
    out['nine'] = np.nan_to_num(done(hk.phi_group(None)), nan=0.0)
    out['start'] = np.nan_to_num(np.asarray(hk.start_year, float), nan=0.0)
    return out, dict(L_med_100=float(np.median(Lp[min(99, T - 1)])), un_max=float(un.max()), ident=float(np.abs(g - (rL + unmet)).max() / max(float(gdp.mean()), 1.0)))


def job(item):
    kind, sit, x, lev, a, n = item
    t0 = time.time()
    try:
        c = hr.cell(sit, x=x, levy=lev)
        raw, hk, ctx0, th2, _ = hr.run_cell(c, hr.SEEDS[0], a, a + n)
        ft, chk = features(raw, hk)
    except Exception as e:                                       # a cell the model cannot build is reported with its reason, not hidden
        import traceback
        print('FAILED', item, repr(e)[:300], flush=True)
        traceback.print_exc()
        return item, None, repr(e)[:300]
    print('done', kind, sit, x, lev, a, f'{time.time() - t0:.0f} s', flush=True)
    return item, ft, chk


def fmt(v):
    v = float(v)
    return str(int(v)) if v == int(v) and abs(v) < 1e9 else f'{v:.4g}'


def main():
    t0 = time.time()
    jobs = []
    if ARGS.stage == 'point':
        for sit in hr.SITS:
            for a in range(0, POINT_N, CHUNK):
                jobs.append(('point', sit, hr.REF_X, hr.REF_LEVY, a, min(CHUNK, POINT_N - a)))
    else:
        cases = [(sit, x, lev) for sit in hr.SITS for x in (5.0, 10.0, 20.0, 30.0) for lev in ('N1', 'N2', 'N3') if not (x == hr.REF_X and lev == hr.REF_LEVY)]
        for sit, x, lev in (cases[:2] if SMOKE else cases):
            jobs.append(('grid', sit, x, lev, 0, GRID_N))
    print(f'382c {ARGS.stage}: {len(jobs)} jobs, horizon {hr.H}, chunk {CHUNK}, workers {ARGS.workers}, commit {hr.commit() if hasattr(hr, "commit") else "?"}', flush=True)
    res = list(mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1).imap_unordered(job, jobs, chunksize=1)) if ARGS.workers > 1 else [job(j) for j in jobs]
    failed = [(i, e) for i, f, e in res if f is None]
    ok = {i: (f, e) for i, f, e in res if f is not None}
    meta = dict(stage=ARGS.stage, smoke=SMOKE, horizon=hr.H, seed=hr.SEEDS[0], jobs=len(jobs), failed=[dict(job=list(i), why=e) for i, e in failed], breach_pct_gdp=BREACH, wall_s=round(time.time() - t0, 1), checks=[])
    if ARGS.stage == 'point':
        for sit in hr.SITS:
            parts = sorted((i, ok[i][0]) for i in ok if i[1] == sit)
            ft = {c: np.concatenate([p[c] for _, p in parts]) for c in POINT_COLS}
            with open(OUT / f'features_point_{sit}.csv', 'w', newline='\n') as fh:
                fh.write(','.join(POINT_COLS) + '\n')
                for i in range(len(ft['fb'])):
                    fh.write(','.join(fmt(ft[c][i]) for c in POINT_COLS) + '\n')
            meta[f'paths_{sit}'] = int(len(ft['fb']))
            meta[f'breach_share_{sit}'] = float((ft['fb'] > 0).mean())
    else:
        for sit in hr.SITS:
            rows = []
            for i in sorted(ok, key=lambda j: (j[1], j[2], j[3])):
                if i[1] == sit:
                    rows.append(((i[2], i[3]), ok[i][0]))
            with open(OUT / f'features_grid_{sit}.csv', 'w', newline='\n') as fh:
                fh.write(','.join(['x', 'levy'] + list(GRID_COLS)) + '\n')
                for lead, ft in rows:
                    for i in range(len(ft['fb'])):
                        fh.write(','.join([fmt(lead[0]), lead[1]] + [fmt(ft[c][i]) for c in GRID_COLS]) + '\n')
            meta[f'cases_{sit}'] = len(rows)
    meta['checks'] = [dict(job=list(i), **c) for i, (f, c) in sorted(ok.items(), key=lambda kv: str(kv[0]))][:60]
    (OUT / 'meta.json').write_text(json.dumps(meta, indent=1, sort_keys=True), encoding='utf-8')
    print(json.dumps({k: v for k, v in meta.items() if k != 'checks'}, indent=1, sort_keys=True), flush=True)
    if failed:
        sys.exit(1)


if __name__ == '__main__':
    main()

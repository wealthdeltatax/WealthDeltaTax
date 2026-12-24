"""231c: refund coverage and the tax mix for the screening sweep, household arm. Reruns every 217c point (same schedule, seed, 200 paths, settings) through the driver `sweep.py` imported unchanged, checks that every old
measure, old per-path record and old series equals the stored 217c value (a count of differences), and saves NEW series to new files `household[_2_<family>]_series2.npz`; no existing file is edited.
Per point `q/<point>/<name>`: (3, 100) p10, median, p90 over the paths; `full/<point>/<name>`: (100, 200) for the five points of `sweep.FULL` (n 3, p 0.75, o 20). float32.
  cover_S, cover_SL: S, and S + L, at the START of the year (= the end of the previous year; 0 before year 1) over the refunds due that year (`fund['due']`), years of refunds covered. A year with no refunds due
    (due <= 1e-9, the waterfall's TOL) has no ratio: NaN, quantiles over the paths that have one; cover_n (100,) is the share of paths with refunds due that year. No cap: when due is tiny the ratio is huge.
  tax_wealth_pct_gdp (M1a), tax_corp_pct_gdp (M1b), tax_fund_pct_gdp (M1c); tax_<tax>_pct_gdp for each of the nine replaceable taxes = baseline receipts b_k x (1 - phi_k(t)), phi_k from `repl['phi']` (the same
    per-tax replaced share that gives M1d, so the identity below is exact); tax_rest_pct_gdp = pack `total_current` minus the nine baselines (the heads never replaced); tax_total_pct_gdp = their sum.
  Identity (spot-checked here for every point and year): tax_total = total_current + M1, M1 = M1a + M1b + M1c - M1d.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/217c-screening/sweep_series2.py [--stage 1|2] [--family X|P|N|O] [--paths 200] [--workers 2]"""
import sys, json, argparse, importlib.util, time, warnings, multiprocessing as mp
sys.path.insert(0, 'model'); sys.argv, _argv = ['x', '--arm', 'household'], sys.argv
spec = importlib.util.spec_from_file_location('sw', 'results/217c-screening/sweep.py'); sw = importlib.util.module_from_spec(spec); spec.loader.exec_module(sw)
from dataclasses import replace
import numpy as np
from model_v3.core import pack as pk
from model_v3.runner import runner as R, fund_switches as fs

TOL = 1e-9
ap = argparse.ArgumentParser(); ap.add_argument('--stage', default='1'); ap.add_argument('--family', default=''); ap.add_argument('--paths', type=int, default=200); ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='results/217c-screening')
CTX, FAMILY, OLD = None, '', {}
HEADS = ('total_current',)


def baselines(raw, ctx):
    """({tax: baseline receipts, percent of GDP}, total_current): the six from the run's own record `rec`, the three phase-two taxes and the total from the pack's `receipts` rows."""
    b = {k: np.asarray(v, float) for k, v in raw.r['rec'].items()}
    b.update({k: np.asarray(pk.lookup(ctx.pack, 'receipts', line=k)[0]['pct_gdp'], float) for k in sw.TAXES})
    return b, float(pk.lookup(ctx.pack, 'receipts', line='total_current')[0]['pct_gdp'])


def new_series(raw, ctx):
    r, f, rp = raw.r, raw.r['fund'], raw.r['repl']
    S, L, due = np.asarray(f['S']), np.asarray(f['L']), np.asarray(f['due'])
    T, P = S.shape
    S0, L0 = np.vstack([np.zeros((1, P)), S[:-1]]), np.vstack([np.zeros((1, P)), L[:-1]])           # the start of the year is the end of the previous one
    has = due > TOL
    with np.errstate(divide='ignore', invalid='ignore'):
        cS, cSL = np.where(has, S0 / np.where(has, due, 1.0), np.nan), np.where(has, (S0 + L0) / np.where(has, due, 1.0), np.nan)
    b, total = baselines(raw, ctx)
    names = list(rp['names'])
    assert names == list(b), (names, list(b))
    phi = np.asarray(rp['phi'])                                                                       # (T, K, P)
    heads = {f'tax_{k}_pct_gdp': np.asarray(b[k]) * (1.0 - phi[:, i, :]) for i, k in enumerate(names)}
    rest = total - sum(float(np.mean(v)) for v in b.values())
    out = dict(cover_S=cS, cover_SL=cSL, tax_wealth_pct_gdp=np.asarray(r['M1a']), tax_corp_pct_gdp=np.asarray(r['M1b']), tax_fund_pct_gdp=np.asarray(r['M1c']), **heads, tax_rest_pct_gdp=np.full((T, P), rest))
    out['tax_total_pct_gdp'] = out['tax_wealth_pct_gdp'] + out['tax_corp_pct_gdp'] + out['tax_fund_pct_gdp'] + sum(heads.values()) + out['tax_rest_pct_gdp']
    ident = float(np.abs(out['tax_total_pct_gdp'] - (total + np.asarray(r['M1']))).max())            # the identity, every year and path
    return {k: np.asarray(v, np.float32) for k, v in out.items()}, has, ident


def quant(v):
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', RuntimeWarning)
        return np.nanpercentile(v, (10, 50, 90), axis=1).astype(np.float32)


def one(pt):
    ctx, th, gr, gd = CTX
    rows = {'I-D8o': pt['x'] / 100.0, 'I-D8l': float(pt['n']), 'I-D8s': pt['case'], 'I-D8q': pt['p'], 'I-D8m': pt['o']}
    raw = R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, rows)), th, sw.SPEC, gr, gd, full=True)
    k = sw.key(pt)
    rec, ser = sw.per_path(raw.r), sw.series(raw, gr)                                                   # the 217c computation, unchanged
    old_q = {n: np.percentile(v, (10, 50, 90), axis=1).astype(np.float32) for n, v in ser.items()}
    diffs = dict(measures=int(json.dumps(sw.agg(rec)) != json.dumps(OLD['points'][k]['measures'])),
                 paths=sum(int(not np.array_equal(v, OLD['paths'][f'{k}/{n}'])) for n, v in rec.items()),
                 series_q=sum(int(not np.array_equal(v, OLD['series'][f'q/{k}/{n}'])) for n, v in old_q.items()),
                 series_full=sum(int(not np.array_equal(v, OLD['series'][f'full/{k}/{n}'])) for n, v in ser.items() if f'full/{k}/{n}' in OLD['series']) if (pt['x'], pt['case']) in sw.FULL and (pt['n'], pt['p'], pt['o']) == (3, 0.75, 20.0) else 0)
    ns, has, ident = new_series(raw, ctx)
    q = {n: quant(v) for n, v in ns.items()}
    q['cover_n'] = has.mean(axis=1).astype(np.float32)
    full = {**ns, 'cover_n': has.astype(np.float32)} if (pt['x'], pt['case']) in sw.FULL and (pt['n'], pt['p'], pt['o']) == (3, 0.75, 20.0) else None
    due = np.asarray(raw.r['fund']['due'])
    tiny = float(((due > TOL) & (due < 0.1)).sum() / max((due > TOL).sum(), 1))                          # share of path-years with refunds due that are under 0.1 pounds bn
    return k, pt, diffs, ident, tiny, q, full


if __name__ == '__main__':
    a = ap.parse_args(_argv[1:])
    FAMILY = a.family
    sw.FAMILY = a.family
    t0 = time.time()
    CTX = sw.setup('household', a.paths)
    pts = sw.points(a.stage)
    tag = 'household' + ('' if a.stage == '1' else '_' + a.stage + (('_' + a.family) if a.family else ''))
    OLD = dict(points=json.load(open(f'{a.out}/{tag}_points.json'))['points'], paths=dict(np.load(f'{a.out}/{tag}_paths.npz')), series=dict(np.load(f'{a.out}/{tag}_series.npz')))
    if a.workers > 1:
        with mp.get_context('fork').Pool(a.workers) as pool:
            res = pool.map(one, pts, chunksize=1)
    else:
        res = [one(p) for p in pts]
    np.savez_compressed(f'{a.out}/{tag}_series2.npz', **{f'q/{k}/{n}': v for k, _, _, _, _, q, _ in res for n, v in q.items()}, **{f'full/{k}/{n}': v for k, _, _, _, _, _, fu in res if fu for n, v in fu.items()})
    tot = {m: sum(d[m] for _, _, d, _, _, _, _ in res) for m in ('measures', 'paths', 'series_q', 'series_full')}
    json.dump(dict(arm='household', file=tag, points=len(res), seconds=round(time.time() - t0, 1), differences_from_217c=tot, points_with_a_difference=[k for k, _, d, _, _, _, _ in res if any(d.values())],
                   identity_max_abs_pct_gdp=max(i for _, _, _, i, _, _, _ in res), share_due_under_0_1bn_mean=float(np.mean([t for _, _, _, _, t, _, _ in res]))), open(f'{a.out}/{tag}_series2_check.json', 'w'), indent=1)
    print(tag, len(res), 'points', tot, 'identity', max(i for _, _, _, i, _, _, _ in res), f'{time.time() - t0:.0f} s')

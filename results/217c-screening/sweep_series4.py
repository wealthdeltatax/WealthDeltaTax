"""240c: political failure by the size of the shortfall, beside the binary measure, for the screening sweep, household arm. Reruns every 217c point through `sweep.py` (imported unchanged, through `sweep_series3.py`),
checks that every old measure, per-path record and series (217c), every 231c series and every 233c series equals the stored value (counts), and writes NEW files `household[_2_<family>]_series4.npz`; no existing file is edited.
Same five files as 233c (stage 1 and the four stage 2 families): 48 + 40 + 120 + 160 + 80 = 448 points; 48 settings occur in two files (stage 2 repeats stage 1 points), so one file would need the file name in every key.
Per path (from the saved `unmet` and replacement-due `D` series of the waterfall, pounds billions real; a year is a year with `unmet > 1e-9`, the waterfall's own flag `political_flag`):
  unmet_years          number of years with an unmet replacement (= the model's `political_n`)
  unmet_share          cumulative unmet over cumulative committed replacement (sum unmet / sum D), a share 0 to 1; 0 where nothing was committed
  unmet_pct_gdp_years  cumulative unmet in percent of GDP-years (sum over years of 100 x unmet / GDP) = P3 (`raw.r['P3']`)
  first_unmet_year     the first year with an unmet replacement (`political_year`; 0 = never)
  unmet_last30_share   share of the last 30 years (71 to 100) with an unmet replacement, 0 to 1
  committed_pct_gdp_years  cumulative committed replacement, percent of GDP-years (context: the denominator of unmet_share in GDP terms)
Saved per point: `path/<point>/<name>`: (P,) float32, one value per path; `scalar/<point>/<name>`: (7,) = p10, median, p90 over ALL paths, p10, median, p90 over the paths with at least one unmet year ("failing"), and the
never-share (paths with no unmet year, = 1 - the binary political failure share); `first_unmet_year` has NaN for the all-paths three (a year exists only for a failing path); `binary_failure_share`: (1,) the binary measure
(share of paths with any unmet year); `no_commitment_share`: (1,) the share of paths that committed no replacement in 100 years. `check/differences`: int (5,) = counts of differences in the aggregate measures, the per-path
records, the 217c series, the 231c series and the 233c series (expected 0); `check/max_abs_P3_diff`: (1,) the largest |unmet_pct_gdp_years - P3|.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/217c-screening/sweep_series4.py [--all | --stage 1|2 --family X|P|N|O] [--paths 200] [--workers 2] [--limit N] [--old DIR] [--out DIR]
Tables for the report from the saved files:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/217c-screening/sweep_series4.py --tables [--out DIR]"""
import sys, json, argparse, importlib.util, time, multiprocessing as mp
sys.path.insert(0, 'model'); sys.argv, _argv = ['x', '--arm', 'household'], sys.argv
def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
s3 = _load('s3', 'results/217c-screening/sweep_series3.py'); sw, s2 = s3.sw, s3.s2
from dataclasses import replace
import numpy as np
from model_v3.runner import runner as R, fund_switches as fs

TOL, LAST = 1e-9, 30
TAGS = (('1', ''), ('2', 'X'), ('2', 'P'), ('2', 'N'), ('2', 'O'))
NAMES = ('unmet_years', 'unmet_share', 'unmet_pct_gdp_years', 'first_unmet_year', 'unmet_last30_share', 'committed_pct_gdp_years')
ap = argparse.ArgumentParser(); ap.add_argument('--all', action='store_true'); ap.add_argument('--stage', default='1'); ap.add_argument('--family', default=''); ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--workers', type=int, default=1); ap.add_argument('--limit', type=int, default=0); ap.add_argument('--old', default='results/217c-screening'); ap.add_argument('--out', default='results/217c-screening'); ap.add_argument('--tables', action='store_true')
CTX, OLD = None, {}


def tag_of(stage, family):
    return 'household' + ('' if stage == '1' else '_' + stage + (('_' + family) if family else ''))


def size4(raw):
    """The per-path shortfall measures of one run, (P,) each, and the failing mask."""
    r, f = raw.r, raw.r['fund']
    unmet, due, gdp = np.asarray(f['unmet']), np.asarray(f['D']), np.asarray(r['gdp'])
    flag = np.asarray(f['political_flag']).astype(bool)
    T = flag.shape[0]
    n = flag.sum(axis=0)
    assert np.array_equal(n, np.asarray(f['political_n'])), 'unmet years differ from the model political_n'
    assert (flag == (unmet > TOL)).all(), 'political_flag is not unmet > TOL'
    cu, cd = unmet.sum(axis=0), due.sum(axis=0)
    has = cd > TOL
    with np.errstate(divide='ignore', invalid='ignore'):
        share = np.where(has, cu / np.where(has, cd, 1.0), 0.0)
    ns = dict(unmet_years=n, unmet_share=share, unmet_pct_gdp_years=(100.0 * unmet / gdp).sum(axis=0), first_unmet_year=np.asarray(f['political_year']),
              unmet_last30_share=flag[T - LAST:].mean(axis=0), committed_pct_gdp_years=(100.0 * due / gdp).sum(axis=0))
    p3 = float(np.abs(ns['unmet_pct_gdp_years'] - np.asarray(r['P3'])).max())
    return {k: np.asarray(v, np.float32) for k, v in ns.items()}, n > 0, float((~has).mean()), p3


def summ4(v, fail, all_paths=True):
    """(p10, median, p90 over all paths; p10, median, p90 over failing paths; never-share)."""
    pa = np.percentile(v, (10, 50, 90)) if all_paths else np.full(3, np.nan)
    pf = np.percentile(v[fail], (10, 50, 90)) if fail.any() else np.full(3, np.nan)
    return np.concatenate([pa, pf, [1.0 - fail.mean()]]).astype(np.float32)


def one(pt):
    ctx, th, gr, gd = CTX
    rows = {'I-D8o': pt['x'] / 100.0, 'I-D8l': float(pt['n']), 'I-D8s': pt['case'], 'I-D8q': pt['p'], 'I-D8m': pt['o']}
    raw = R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, rows)), th, sw.SPEC, gr, gd, full=True)
    k = sw.key(pt)
    isfull = (pt['x'], pt['case']) in sw.FULL and (pt['n'], pt['p'], pt['o']) == (3, 0.75, 20.0)
    eq = lambda a, b: int(not np.array_equal(a, b, equal_nan=True))
    rec, ser = sw.per_path(raw.r), sw.series(raw, gr)                                                                      # 217c: aggregate measures, per-path records, series
    old_q = {n: np.percentile(v, (10, 50, 90), axis=1).astype(np.float32) for n, v in ser.items()}
    ns2, has2, _ = s2.new_series(raw, ctx)                                                                                 # 231c
    q2 = {n: s2.quant(v) for n, v in ns2.items()}; q2['cover_n'] = has2.mean(axis=1).astype(np.float32)
    ns3, sc3, _ = s3.series3(raw, gr)                                                                                      # 233c
    q3 = {n: (v.mean(axis=1).astype(np.float32) if n.endswith('_flag') else s3.quant(v)) for n, v in ns3.items()}
    O = OLD
    d = dict(measures=int(json.dumps(sw.agg(rec)) != json.dumps(O['points'][k]['measures'])), paths=sum(eq(v, O['paths'][f'{k}/{n}']) for n, v in rec.items()),
             series_217=sum(eq(v, O['series'][f'q/{k}/{n}']) for n, v in old_q.items()) + (sum(eq(v, O['series'][f'full/{k}/{n}']) for n, v in ser.items()) if isfull else 0),
             series_231=sum(eq(v, O['series2'][f'q/{k}/{n}']) for n, v in q2.items()) + (sum(eq(v, O['series2'][f'full/{k}/{n}']) for n, v in ns2.items()) if isfull else 0),
             series_233=sum(eq(v, O['series3'][f'q/{k}/{n}']) for n, v in q3.items()) + sum(eq(v, O['series3'][f'scalar/{k}/{n}']) for n, v in sc3.items())
                        + (sum(eq(v, O['series3'][f'full/{k}/{n}']) for n, v in ns3.items()) if isfull else 0))
    ns, fail, nocommit, p3 = size4(raw)
    sc = {n: summ4(v, fail, all_paths=(n != 'first_unmet_year')) for n, v in ns.items()}
    sc['binary_failure_share'] = np.array([fail.mean()], np.float32); sc['no_commitment_share'] = np.array([nocommit], np.float32)
    assert np.isclose(float(sc['binary_failure_share'][0]), O['points'][k]['measures']['political_failure_share'], rtol=0, atol=1e-6), 'binary share differs from the 217c measure'
    return k, d, p3, ns, sc


def run(stage, family, a):
    global OLD
    sw.FAMILY = family
    tag = tag_of(stage, family)
    OLD = dict(points=json.load(open(f'{a.old}/{tag}_points.json'))['points'], paths=dict(np.load(f'{a.old}/{tag}_paths.npz')), series=dict(np.load(f'{a.old}/{tag}_series.npz')),
               series2=dict(np.load(f'{a.old}/{tag}_series2.npz')), series3=dict(np.load(f'{a.old}/{tag}_series3.npz')))
    pts = sw.points(stage)
    pts = pts[:a.limit] if a.limit else pts
    t0 = time.time()
    if a.workers > 1:
        with mp.get_context('fork').Pool(a.workers) as pool:
            res = pool.map(one, pts, chunksize=1)
    else:
        res = [one(p) for p in pts]
    tot = np.array([[d[m] for m in ('measures', 'paths', 'series_217', 'series_231', 'series_233')] for _, d, _, _, _ in res]).sum(axis=0)
    p3 = max(p for _, _, p, _, _ in res)
    np.savez_compressed(f'{a.out}/{tag}_series4.npz', **{f'path/{k}/{n}': v for k, _, _, ns, _ in res for n, v in ns.items()}, **{f'scalar/{k}/{n}': v for k, _, _, _, sc in res for n, v in sc.items()},
                        **{'check/differences': tot.astype(np.int64), 'check/max_abs_P3_diff': np.array([p3], np.float64)})
    print(tag, len(res), 'points; differences (measures, paths, 217c, 231c, 233c):', tot.tolist(), f'max |size P3 - model P3| {p3:.2e};', f'{time.time() - t0:.0f} s', flush=True)
    return tot, [k for k, d, _, _, _ in res if any(d.values())]


def tables(out):
    """Markdown tables for the report, from the saved files (no run)."""
    import glob
    S, P, pts = {}, {}, {}
    for stage, fam in TAGS:
        tag = tag_of(stage, fam)
        z = dict(np.load(f'{out}/{tag}_series4.npz'))
        for key, v in z.items():
            if key.startswith('scalar/') or key.startswith('path/'):
                kind, k, n = key.split('/'); (S if kind == 'scalar' else P)[(tag, k, n)] = v
        pts[tag] = sorted({k for kk, k, _ in [(a, b, c) for a, b, c in S if a == tag]})
    rows = [(tag, k) for tag in pts for k in pts[tag]]
    print('points', len(rows), 'unique settings', len({k for _, k in rows}))
    g = lambda tag, k, n: S[(tag, k, n)]
    f1 = lambda v: f'{v:.1f}'
    f3 = lambda v: f'{v:.3f}'
    print('\n### base point (n 3, E0, p 0.75, o 20 bp), x = 1, 2, 5, 10: the binary measure and the size measures')
    print('| x % | binary fail % | years unmet: all paths p10 / med / p90 | years unmet: failing paths p10 / med / p90 | unmet share of committed %: all p10 / med / p90 | failing p10 / med / p90 | unmet %GDP-years: failing p10 / med / p90 | first unmet year (failing) p10 / med / p90 | last-30 share %: failing p10 / med / p90 |')
    print('|---:|---:|---|---|---|---|---|---|---|')
    for x in (1, 2, 5, 10):
        k = f'x{x}_n3_E0_p0.75_o20'
        b = 100 * g('household', k, 'binary_failure_share')[0]
        t = lambda n, s, fm=f1, m=1.0: ' / '.join(fm(m * v) for v in g('household', k, n)[s])
        print(f"| {x} | {b:.1f} | {t('unmet_years', slice(0, 3))} | {t('unmet_years', slice(3, 6))} | {t('unmet_share', slice(0, 3), f1, 100)} | {t('unmet_share', slice(3, 6), f1, 100)} | {t('unmet_pct_gdp_years', slice(3, 6), f3)} | {t('first_unmet_year', slice(3, 6), f1)} | {t('unmet_last30_share', slice(3, 6), f1, 100)} |")
    print('\n(never-share = 100 - binary; share of paths with no commitment at the base point, x = 1, 2, 5, 10:', ', '.join(f"{100 * g('household', f'x{x}_n3_E0_p0.75_o20', 'no_commitment_share')[0]:.1f}" for x in (1, 2, 5, 10)), ')')
    # all points: where binary and size disagree. 48 settings occur in two files (stage 2 repeats stage 1 points): check they are identical, then count each setting once.
    seen, urows = {}, []
    for t, k in rows:
        if k in seen:
            assert all(np.array_equal(P[(t, k, n)], P[seen[k] + (n,)]) for n in NAMES), f'repeated setting {k} differs between files'
        else:
            seen[k] = (t, k); urows.append((t, k))
    print('\nrepeated settings identical in both files; distinct settings:', len(urows))
    from scipy.stats import spearmanr
    arr = lambda n, i: np.array([g(t, k, n)[i] for t, k in urows])
    b = arr('binary_failure_share', 0); mfs = arr('unmet_share', 4); mfy = arr('unmet_years', 4)
    meanshare = np.array([P[(t, k, 'unmet_share')].mean() for t, k in urows]); meangdp = np.array([P[(t, k, 'unmet_pct_gdp_years')].mean() for t, k in urows])
    print(f'Spearman over {len(urows)} settings: binary vs mean unmet share (all paths, zeros included) {spearmanr(b, meanshare).statistic:.3f}; vs median unmet share among failing {spearmanr(b, np.nan_to_num(mfs)).statistic:.3f}; vs median years among failing {spearmanr(b, np.nan_to_num(mfy)).statistic:.3f}')
    print('binary share >= 75%:', int((b >= 0.75).sum()), '; >= 50%:', int((b >= 0.5).sum()), '; > 25% (fails the 75% line):', int((b > 0.25).sum()), '; 0 < share <= 25% (passes with some failure):', int(((b > 0) & (b <= 0.25)).sum()), '; no failing path:', int((b == 0).sum()))
    for lo, sm in ((0.25, 0.01), (0.25, 0.05), (0.25, 0.10), (0.5, 0.10)):
        sel = (b > lo) & (mfs < sm)
        print(f'binary share > {lo:.0%} and median unmet share of committed among failing paths < {sm:.0%}: {int(sel.sum())} settings')
    ok = b > 0
    print(f'among settings with any failure: median unmet share among failing paths ranges {np.nanmin(mfs[ok])*100:.2f}% to {np.nanmax(mfs[ok])*100:.2f}% (lowest at binary {b[ok][np.nanargmin(mfs[ok])]*100:.1f}%)')
    # saturation: the binary share cannot tell settings apart once nearly every path fails
    for lo in (0.9, 0.95):
        sel = b >= lo
        print(f'binary share >= {lo:.0%}: {int(sel.sum())} settings; mean unmet share of committed {meanshare[sel].min()*100:.1f}% to {meanshare[sel].max()*100:.1f}%; median years unmet {np.nanmin(mfy[sel]):.0f} to {np.nanmax(mfy[sel]):.0f}; mean unmet %GDP-years {meangdp[sel].min():.0f} to {meangdp[sel].max():.0f}')
    # largest rank disagreements between the binary and the mean shortfall share
    rk = lambda v: np.argsort(np.argsort(v, kind='stable'), kind='stable') + 1
    dr = rk(meanshare) - rk(b)
    print('\nlargest rank gaps (rank of mean unmet share minus rank of binary share; + = shortfall ranks bigger than the binary):')
    print('| setting | file | binary % | mean unmet share % | median unmet share % (failing) | median years unmet (failing) | rank gap |'); print('|---|---|---:|---:|---:|---:|---:|')
    for i in list(np.argsort(-dr)[:4]) + list(np.argsort(dr)[:4]):
        t, k = urows[i]
        print(f'| {k} | {t} | {b[i]*100:.1f} | {meanshare[i]*100:.1f} | {mfs[i]*100:.1f} | {mfy[i]:.0f} | {dr[i]:+d} |')
    print('\nsanity: largest unmet share of committed over all paths and settings', f"{max(P[(t, k, 'unmet_share')].max() for t, k in urows):.6f}", '; settings with a path that committed nothing:', sum(g(t, k, 'no_commitment_share')[0] > 0 for t, k in urows),
          '; smallest and largest cumulative committed, % GDP-years:', f"{min(P[(t, k, 'committed_pct_gdp_years')].min() for t, k in urows):.1f} / {max(P[(t, k, 'committed_pct_gdp_years')].max() for t, k in urows):.1f}")
    print('\n### stage 1 (48 points, household_series4.npz): binary and size measures (failing-path medians; p10 / p90 in the file)')
    print('| point | binary fail % | years unmet (failing, med) | unmet share of committed % (failing, med) | unmet %GDP-years (failing, med) | first unmet year (failing, med) | last-30 share % (failing, med) | mean unmet share % (all paths) |'); print('|---|---:|---:|---:|---:|---:|---:|---:|')
    for t, k in urows:
        if t != 'household':
            continue
        print(f"| {k} | {100 * g(t, k, 'binary_failure_share')[0]:.1f} | {g(t, k, 'unmet_years')[4]:.0f} | {100 * g(t, k, 'unmet_share')[4]:.1f} | {g(t, k, 'unmet_pct_gdp_years')[4]:.0f} | {g(t, k, 'first_unmet_year')[4]:.0f} | {100 * g(t, k, 'unmet_last30_share')[4]:.0f} | {100 * P[(t, k, 'unmet_share')].mean():.1f} |")
    # path level: among failing paths, how many have a small or late shortfall (each setting once)
    def pool(rr):
        c = dict(paths=0, failing=0, years_le2=0, share_lt1pct=0, share_lt5pct=0, first_ge90=0, first_gt70=0, none_in_last30=0)
        for t, k in rr:
            n = P[(t, k, 'unmet_years')]; fail = n > 0; sh = P[(t, k, 'unmet_share')]; fy = P[(t, k, 'first_unmet_year')]; l30 = P[(t, k, 'unmet_last30_share')]
            c['paths'] += len(n); c['failing'] += int(fail.sum()); c['years_le2'] += int((fail & (n <= 2)).sum()); c['share_lt1pct'] += int((fail & (sh < 0.01)).sum()); c['share_lt5pct'] += int((fail & (sh < 0.05)).sum())
            c['first_ge90'] += int((fail & (fy >= 90)).sum()); c['first_gt70'] += int((fail & (fy > 70)).sum()); c['none_in_last30'] += int((fail & (l30 == 0)).sum())
        return c
    print('\npooled over all distinct settings (path level):', json.dumps(pool(urows)))
    edge = [(t, k) for (t, k), bb in zip(urows, b) if 0 < bb <= 0.25]
    print('pooled over the settings that pass the 75% line with some failure (0 < binary <= 25%),', len(edge), 'settings:', json.dumps(pool(edge)))
    print('\nbase point, failing paths only, path level: failing paths; with years<=2; share<5%; first unmet year >= 90')
    for x in (1, 2, 5, 10):
        k = f'x{x}_n3_E0_p0.75_o20'; n = P[('household', k, 'unmet_years')]; fail = n > 0; sh = P[('household', k, 'unmet_share')]; fy = P[('household', k, 'first_unmet_year')]
        print(f'x {x}: failing {int(fail.sum())} of {len(n)}; years<=2 {int((fail & (n <= 2)).sum())}; share<5% {int((fail & (sh < 0.05)).sum())}; first>=90 {int((fail & (fy >= 90)).sum())}')
    return rows, S, P


if __name__ == '__main__':
    a = ap.parse_args(_argv[1:])
    if a.tables:
        tables(a.out)
        sys.exit(0)
    t0 = time.time()
    CTX = sw.setup('household', a.paths)
    todo = TAGS if a.all else ((a.stage, a.family),)
    allt, bad = np.zeros(5, int), []
    for stage, fam in todo:
        t, b = run(stage, fam, a)
        allt += t; bad += b
    print('TOTAL differences (measures, paths, 217c, 231c, 233c):', allt.tolist(), '; points with a difference:', bad, f'; {time.time() - t0:.0f} s')

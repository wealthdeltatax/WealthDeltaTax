"""233c: reserve targets, L draws, below-target and empty shares, first-event years and minima for the screening sweep, household arm. Reruns every 217c point through `sweep.py` (imported unchanged), checks that
every old measure, per-path record and series (217c) and every 231c series equals the stored value (counts), and writes NEW files `household[_2_<family>]_series3.npz` (+ `_series3_check.json`); no existing file is edited.
Per point `q/<point>/<name>`: (3, 100) p10, median, p90 over paths, except the three flag shares (`S_below_flag`, `L_below_flag`, `S_empty_flag`): (100,) shares of paths, 0 to 1; `full/<point>/<name>`: (100, 200) for the five
points of `sweep.FULL`. `scalar/<point>/<name>`: (4,) = p10, median, p90, never-share (never is its own share, not a year). float32.
Series: S_target_pct_gdp, L_target_pct_gdp (S*, L*); L_draw_refunds, L_draw_S, L_draw_replacement, L_draw_plan (pounds billions: L's draws by use; the planned cut's first-year draw is added to the three asked for);
S_short_pct_gdp (the short reserve alone), cover_S_fix, cover_SL_fix (CORRECTED coverage: S, and S + L, at the start of the year over the year's refunds due; see report_series3.md: 231c's `cover_*` and 217c's `S_pct_gdp` used the whole stock).
Scalars (over paths): first_S_empty, first_L_below, first_unpaid_refund (insolvent_year), first_political (unmet_year) are the model's own first years; the `_after_fill` versions count only years after that reserve's own
fill year (the model's flags include the fill period, when a reserve starts empty); min_S_over_target, min_L_over_target (from the reserve's fill year on); longest_below_S, longest_below_L (longest run of years below target after the fill).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/217c-screening/sweep_series3.py [--stage 1|2] [--family X|P|N|O] [--paths 200] [--workers 2]"""
import sys, json, argparse, importlib.util, time, warnings, multiprocessing as mp
sys.path.insert(0, 'model'); sys.argv, _argv = ['x', '--arm', 'household'], sys.argv
def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
sw = _load('sw', 'results/217c-screening/sweep.py'); s2 = _load('s2', 'results/217c-screening/sweep_series2.py')
from dataclasses import replace
import numpy as np
from model_v3.runner import runner as R, fund_switches as fs

TOL = 1e-9
ap = argparse.ArgumentParser(); ap.add_argument('--stage', default='1'); ap.add_argument('--family', default=''); ap.add_argument('--paths', type=int, default=200); ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='results/217c-screening')
CTX, OLD = None, {}


def first(flag):
    return np.where(flag.any(axis=0), flag.argmax(axis=0) + 1, 0)


def after(flag, fill):
    """Years of `flag` (T, P) after the reserve's own fill year (1-based, 0 = never filled: no years)."""
    t = np.arange(1, flag.shape[0] + 1)[:, None]
    return flag & (fill[None, :] > 0) & (t > fill[None, :])


def longest(flag):
    run, best = np.zeros(flag.shape[1], int), np.zeros(flag.shape[1], int)
    for t in range(flag.shape[0]):
        run = np.where(flag[t], run + 1, 0); best = np.maximum(best, run)
    return best


def min_ratio(x, target, fill):
    """Minimum of x / target over the years from the reserve's fill year on (target > 0); NaN for paths that never fill."""
    t = np.arange(1, x.shape[0] + 1)[:, None]
    ok = (fill[None, :] > 0) & (t >= fill[None, :]) & (target > TOL)
    with np.errstate(divide='ignore', invalid='ignore'):
        r = np.where(ok, x / np.where(target > TOL, target, 1.0), np.inf).min(axis=0)
    return np.where(np.isfinite(r) & (fill > 0), r, np.nan)


def summ(v, never_is_zero):
    """(p10, median, p90, never-share): years (0 = never) or values (NaN = never)."""
    has = v > 0 if never_is_zero else np.isfinite(v)
    p = np.percentile(v[has], (10, 50, 90)) if has.any() else np.full(3, np.nan)
    return np.append(p, 1.0 - has.mean()).astype(np.float32)


def series3(raw, gr):
    r, f = raw.r, raw.r['fund']
    gdp = np.asarray(r['gdp']); pc = lambda a: 100.0 * np.asarray(a) / gdp
    S, L, due = np.asarray(f['S_short']), np.asarray(f['L']), np.asarray(f['due'])               # S_short: the short reserve alone ('S' in the run record is the whole stock)
    St, Lt = np.asarray(f['S_target']), np.asarray(f['L_target'])
    T, P = S.shape
    S0, L0 = np.vstack([np.zeros((1, P)), S[:-1]]), np.vstack([np.zeros((1, P)), L[:-1]])
    has = due > TOL
    with np.errstate(divide='ignore', invalid='ignore'):
        cS, cSL = np.where(has, S0 / np.where(has, due, 1.0), np.nan), np.where(has, (S0 + L0) / np.where(has, due, 1.0), np.nan)
    flags = {n: np.asarray(f[k]).astype(bool) for n, k in (('S_below_flag', 's_below_flag'), ('L_below_flag', 'l_below_flag'), ('S_empty_flag', 's_zero_after_refunds_flag'))}
    out = dict(S_target_pct_gdp=pc(St), L_target_pct_gdp=pc(Lt), L_draw_refunds=np.asarray(f['dL_refund']), L_draw_S=np.asarray(f['dL_S']), L_draw_replacement=np.asarray(f['dL_repl']), L_draw_plan=np.asarray(f['dL_plan']),
               S_short_pct_gdp=pc(S), cover_S_fix=cS, cover_SL_fix=cSL, **{k: v.astype(np.float32) for k, v in flags.items()})
    sf, lf = np.asarray(f['s_fill']), np.asarray(f['l_fill'])
    sc = {'first_S_empty': summ(np.asarray(f['s_zero_after_refunds_year']), True), 'first_L_below': summ(np.asarray(f['l_below_year']), True), 'first_unpaid_refund': summ(np.asarray(r['fund']['insolvent_year']), True),
          'first_political': summ(np.asarray(f['unmet_year']), True), 'first_S_empty_after_fill': summ(first(after(flags['S_empty_flag'], sf)), True), 'first_L_below_after_fill': summ(first(after(flags['L_below_flag'], lf)), True),
          'min_S_over_target': summ(min_ratio(S, St, sf), False), 'min_L_over_target': summ(min_ratio(L, Lt, lf), False),
          'longest_below_S': summ(np.where(sf > 0, longest(after(flags['S_below_flag'], sf)), np.nan), False), 'longest_below_L': summ(np.where(lf > 0, longest(after(flags['L_below_flag'], lf)), np.nan), False)}
    return {k: np.asarray(v, np.float32) for k, v in out.items()}, sc, has


def quant(v):
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', RuntimeWarning)
        return np.nanpercentile(v, (10, 50, 90), axis=1).astype(np.float32)


def one(pt):
    ctx, th, gr, gd = CTX
    rows = {'I-D8o': pt['x'] / 100.0, 'I-D8l': float(pt['n']), 'I-D8s': pt['case'], 'I-D8q': pt['p'], 'I-D8m': pt['o']}
    raw = R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, rows)), th, sw.SPEC, gr, gd, full=True)
    k = sw.key(pt)
    isfull = (pt['x'], pt['case']) in sw.FULL and (pt['n'], pt['p'], pt['o']) == (3, 0.75, 20.0)
    rec, ser = sw.per_path(raw.r), sw.series(raw, gr)
    old_q = {n: np.percentile(v, (10, 50, 90), axis=1).astype(np.float32) for n, v in ser.items()}
    ns2, has2, _ = s2.new_series(raw, ctx)
    q2 = {n: s2.quant(v) for n, v in ns2.items()}; q2['cover_n'] = has2.mean(axis=1).astype(np.float32)
    eq = lambda a, b: int(not np.array_equal(a, b, equal_nan=True))
    diffs = dict(measures=int(json.dumps(sw.agg(rec)) != json.dumps(OLD['points'][k]['measures'])), paths=sum(eq(v, OLD['paths'][f'{k}/{n}']) for n, v in rec.items()),
                 series_217=sum(eq(v, OLD['series'][f'q/{k}/{n}']) for n, v in old_q.items()) + (sum(eq(v, OLD['series'][f'full/{k}/{n}']) for n, v in ser.items()) if isfull else 0),
                 series_231=sum(eq(v, OLD['series2'][f'q/{k}/{n}']) for n, v in q2.items()) + (sum(eq(v, OLD['series2'][f'full/{k}/{n}']) for n, v in ns2.items()) if isfull else 0))
    ns, sc, has = series3(raw, gr)
    q = {n: (v.mean(axis=1).astype(np.float32) if n.endswith('_flag') else quant(v)) for n, v in ns.items()}
    full = ns if isfull else None
    f = raw.r['fund']
    chk = dict(refund_draw_vs_paidL=float(np.abs(np.asarray(f['dL_refund']) - np.asarray(f['paidL'])).max()), l_draw_total_mean=float(np.asarray(f['dL_refund']).sum(0).mean()),
               l_backstop_draw_mean_old=float(OLD['points'][k]['measures']['l_backstop_draw_mean']))
    return k, pt, diffs, chk, q, sc, full


if __name__ == '__main__':
    a = ap.parse_args(_argv[1:])
    sw.FAMILY = a.family
    t0 = time.time()
    CTX = sw.setup('household', a.paths)
    pts = sw.points(a.stage)
    tag = 'household' + ('' if a.stage == '1' else '_' + a.stage + (('_' + a.family) if a.family else ''))
    OLD = dict(points=json.load(open(f'{a.out}/{tag}_points.json'))['points'], paths=dict(np.load(f'{a.out}/{tag}_paths.npz')), series=dict(np.load(f'{a.out}/{tag}_series.npz')), series2=dict(np.load(f'{a.out}/{tag}_series2.npz')))
    if a.workers > 1:
        with mp.get_context('fork').Pool(a.workers) as pool:
            res = pool.map(one, pts, chunksize=1)
    else:
        res = [one(p) for p in pts]
    np.savez_compressed(f'{a.out}/{tag}_series3.npz', **{f'q/{k}/{n}': v for k, _, _, _, q, _, _ in res for n, v in q.items()}, **{f'scalar/{k}/{n}': v for k, _, _, _, _, sc, _ in res for n, v in sc.items()},
                        **{f'full/{k}/{n}': v for k, _, _, _, _, _, fu in res if fu for n, v in fu.items()})
    tot = {m: sum(d[m] for _, _, d, _, _, _, _ in res) for m in ('measures', 'paths', 'series_217', 'series_231')}
    json.dump(dict(arm='household', file=tag, points=len(res), seconds=round(time.time() - t0, 1), differences_from_217c_231c=tot, points_with_a_difference=[k for k, _, d, _, _, _, _ in res if any(d.values())],
                   max_abs_refund_draw_minus_paidL=max(c['refund_draw_vs_paidL'] for _, _, _, c, _, _, _ in res),
                   max_abs_l_draw_total_minus_217_measure=max(abs(c['l_draw_total_mean'] - c['l_backstop_draw_mean_old']) for _, _, _, c, _, _, _ in res)), open(f'{a.out}/{tag}_series3_check.json', 'w'), indent=1)
    print(tag, len(res), 'points', tot, f'{time.time() - t0:.0f} s')

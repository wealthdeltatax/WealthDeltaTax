"""270c: the corporate levy as a lever: yield, timing and who bears it. ANALYSIS ONLY: nothing under `model/` changes.
The 255c council machinery (`results/255c-council-corrected/council.py`: the passive rule P0, scenario none, corrected reinvestment s of 255c for 1.1% and 2.1% a year) with three driver overrides:
  yield   `theta['I-D7a']` (the levy, % of GDP) set to L: 0, 1.4, 2.82, 3.37, 4.2, 5.0 (0, 0.42, 0.84, 1.0, 1.25, 1.5 of the 3.37 of corporation tax retired);
  timing  a  constant from year 0 (today's M1b);  b  from the year the path retires corporation tax (levy 0 before it; the retirement year depends on the levy, so the study iterates 3 passes from the constant-levy retirement years and reports the paths whose year still moved);
          c  L x (GDP index)^(eps - 1), i.e. the levy grows as GDP^eps (eps 0.5, 1.5; eps 1 is the constant form a);  d (v2 equity-price form) is not run, see the report.
  incidence  a share b of the levy borne by shareholders: the net financial class gain is lowered every year by b x L / 100 / NFW, NFW = aggregate household net financial wealth over GDP = 1,915 / 2,211.48 (I-T2c: Round 8 stock, `gdp0`), a constant ratio (so it overstates the cut as wealth grows). Not a model change: `council_two.DELTA`.
A time-varying levy is passed by a run-time stand-in for the scalar `levy` argument of `revenue.revenue` (a float subclass whose division returns the (T, P) path) and a numpy proxy in that module whose `full` returns the path for `M1b`; nothing is edited. Check 1 runs the constant yield through that route and compares it with the scalar route.
Stage 1: 200 paths, seed 20261118, x 2, 3, 4, 5, 6, 8. Stage 2: 1,000 paths at the three x nearest each case's boundary (75% line, stage 1).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/270c-corporate-levy/levy.py [--workers 4] [--out DIR] [--paths 200] [--big 1000] [--xs ...] [--stage1-only]"""
import sys, json, time, argparse, importlib.util, subprocess, os, pickle, multiprocessing as mp
sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='results/270c-corporate-levy')
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--big', type=int, default=1000)
ap.add_argument('--xs', default='2,3,4,5,6,8')
ap.add_argument('--yields', default='0,1.4,2.82,3.37,4.2,5.0')
ap.add_argument('--b', default='0.25,0.5,0.75,1.0')
ap.add_argument('--eps', default='0.5,1.5')
ap.add_argument('--stage1-only', action='store_true')
ARGS = ap.parse_args()
_argv = sys.argv


def _load(name, path, argv):
    sys.argv = argv
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    sys.argv = _argv
    return m


CC = _load('cc', 'results/255c-council-corrected/council.py', ['x', '--workers', str(ARGS.workers), '--out', ARGS.out, '--big', str(ARGS.big)])
import numpy as np
from model_v3.core import revenue as REV
ct, C, sw = CC.ct, CC.C, CC.sw
T = ct.T
prev = json.load(open('results/255c-council-corrected/results.json'))
for c in (0, 1, 2):
    CC.PARAM[c] = float(prev['reinvestment']['s_pct'][str(c)])
CTP, LEVY_BASE, GDP0_NFW = 3.37, 2.82, 1915.0                       # corporation tax retired (I-D7b), the register's levy (I-D7a), Round 8 aggregate net financial wealth (I-T2c, 014g 5; GBP bn)
SENT = 987654.321
LEV = {'arr': None}
IDX_CT = None


class _NP:
    """numpy as `revenue.py` sees it: `full` returns the levy path in the one place the sentinel value is asked for (M1b); everything else is numpy."""
    def __getattr__(self, k):
        return getattr(np, k)

    def full(self, shape, v, *a, **k):
        if LEV['arr'] is not None and v == SENT:
            return np.array(np.broadcast_to(LEV['arr'], shape))
        return np.full(shape, v, *a, **k)


class Lev(float):
    def __new__(cls):
        return float.__new__(cls, SENT)

    def __truediv__(self, d):
        return LEV['arr'] / d


REV.np = _NP()
codes = {1: 0.011, 2: 0.021}


def cid(form, L, eps, b):
    return f'{form}|L{L:g}|e{eps:g}|b{b:g}'


def summ(v):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return [float(z) for z in (np.percentile(v, 10), np.percentile(v, 50), v.mean(), np.percentile(v, 90))] if len(v) else [None] * 4


def levy_path(form, L, eps, raw0, ctx):
    t = np.arange(1, T + 1)[:, None]
    if form == 'b':
        yrs = np.asarray(raw0.r['P5'])[:, IDX_CT]
        return np.where((yrs[None, :] > 0) & (t >= yrs[None, :]), L, 0.0)
    return L * (np.asarray(raw0.r['gdp']) / ctx.gdp0) ** (eps - 1.0)


def run_case(ctx, th, gr, gd, x, form, L, eps, b, via_array=False):
    """The runs of one case; returns the last raw, the passes' corporation-tax retirement years and the levy path used (None for a scalar)."""
    LEV['arr'] = None
    if form == 'a' and not via_array:
        return ct.core(ctx, {**th, 'I-D7a': L}, gr, gd, x, council={}), None
    raw0 = ct.core(ctx, {**th, 'I-D7a': L}, gr, gd, x, council={})
    if form == 'a':
        arr = np.full((T, 1), float(L))
        passes = 1
    elif form == 'c':
        arr, passes = levy_path('c', L, eps, raw0, ctx), 1
    else:
        arr, passes = levy_path('b', L, eps, raw0, ctx), 3
    raw, yrs = raw0, [np.asarray(raw0.r['P5'])[:, IDX_CT]]
    for k in range(passes):
        LEV['arr'] = arr
        try:
            raw = ct.core(ctx, {**th, 'I-D7a': Lev()}, gr, gd, x, council={})
        finally:
            LEV['arr'] = None
        yrs.append(np.asarray(raw.r['P5'])[:, IDX_CT])
        if form == 'b' and k < passes - 1:
            arr = levy_path('b', L, eps, raw, ctx)
    return raw, dict(arr=arr, moved_last=float((yrs[-1] != yrs[-2]).mean()) if form == 'b' else 0.0)


def decades(raw):
    r = raw.r
    m1a, m1b, m1c, m1d, gdp = (np.asarray(r[k]) for k in ('M1a', 'M1b', 'M1c', 'M1d', 'gdp'))
    tot = m1a + m1b + m1c
    sh = np.where(tot > 1e-9, m1b / np.where(tot > 1e-9, tot, 1.0), np.nan)
    gr_ = m1a + m1b
    shg = np.where(gr_ > 1e-9, m1b / np.where(gr_ > 1e-9, gr_, 1.0), np.nan)           # the levy over the gross receipts M1a + M1b (the brief's M1a + M1b + M1c can exceed 100% when the fund's M1c is negative)
    out = {}
    for t in ct.DEC:
        out[str(t)] = dict(M1a=summ(m1a[t - 1]), M1b=summ(m1b[t - 1]), M1c=summ(m1c[t - 1]), M1d=summ(m1d[t - 1]), levy_share_of_receipts=summ(sh[t - 1]), levy_share_gross=summ(shg[t - 1]))
    return out


def one3(job):
    form, L, eps, b, code, x, tag = job
    ctx, th, gr, gd = CC.CTX[tag]
    CC.set_code(code, ctx)
    if b:
        ct.DELTA['net_financial'] = ct.DELTA.get('net_financial', 0.0) - b * L / 100.0 / (GDP0_NFW / ctx.gdp0)
    t0 = time.time()
    raw, info = run_case(ctx, th, gr, gd, x, form, L, eps, b)
    hk = ct.HOOK[0]
    m, ser = ct.measures(raw, None)
    e, es = ct.extra(raw, hk, None)
    m.update(e)
    ns, fail, nocommit, p3 = ct.s4.size4(raw)
    f = raw.r['fund']
    Lr = np.asarray(f['L']) / np.where(np.asarray(f['L_target']) > ct.TOL, np.asarray(f['L_target']), np.nan)
    m['L_over_Lstar_summary_decades'] = {str(t): summ(Lr[t - 1]) for t in ct.DEC}
    phi6 = hk.phi_group(hk.names[:6])
    st = hk.start_year
    full = phi6 >= 1.0 - 1e-9
    has = full.any(axis=0)
    ycomp = ((full.argmax(axis=0) + 1) - st + 1)[has & (st > 0)]
    m['years_to_complete_six_summary'] = summ(ycomp)
    p5 = np.asarray(raw.r['P5'])
    m['retire_years_by_tax'] = {k: dict(reached_share=float((p5[:, i] > 0).mean()), summary=summ(p5[p5[:, i] > 0, i])) for i, k in enumerate(list(raw.r['rec'])[:6])}
    m['receipts_decades'] = decades(raw)
    m['growth_pct_a_year'] = 100 * C.growth(raw)
    if info is not None:
        m['levy_pct_gdp_decades'] = {str(t): summ(np.broadcast_to(info['arr'], (T, raw.r['M1b'].shape[1]))[t - 1]) for t in ct.DEC}
        m['corp_tax_retire_year_moved_last_pass'] = info['moved_last']
    m['seconds'] = round(time.time() - t0, 1)
    ct.DELTA.clear()
    return job, m, dict(succ=(~fail).astype(np.int8))


def run_job(j):
    r = one3(j)
    pf = RUN['pf'](j)
    pickle.dump(r, open(pf + '.tmp', 'wb'))
    os.replace(pf + '.tmp', pf)
    print('done', *j, f'{time.time() - RUN["t0"]:.0f} s', flush=True)
    return r


RUN = {}


def run_jobs(jobs, out):
    os.makedirs(f'{out}/partial', exist_ok=True)
    RUN['pf'] = lambda j: f'{out}/partial/{cid(*j[:4])}_c{j[4]}_x{j[5]:g}_{j[6]}.pkl'.replace('|', '_')
    RUN['t0'] = time.time()
    todo = [j for j in jobs if not os.path.exists(RUN['pf'](j))]
    if ARGS.workers > 1 and todo:
        with mp.get_context('fork').Pool(ARGS.workers) as pool:
            list(pool.imap_unordered(run_job, todo, chunksize=1))
    else:
        [run_job(j) for j in todo]
    return [pickle.load(open(RUN['pf'](j), 'rb')) for j in jobs]


def diff_leaves(a, b, path=''):
    """Count the leaves that differ (exact; floats equal to 1e-12 relative) between two measure dicts, over the keys both hold except `seconds`."""
    if isinstance(a, dict) and isinstance(b, dict):
        return sum(diff_leaves(a[k], b[k], path + '/' + k) for k in a if k in b and k != 'seconds')
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return sum(diff_leaves(u, v, path) for u, v in zip(a, b)) + int(len(a) != len(b))
    if a is None or b is None:
        return int(a is not b)
    try:
        fa, fb = float(a), float(b)
        return int(not (fa == fb or (fa != fa and fb != fb) or abs(fa - fb) <= 1e-12 * max(abs(fa), abs(fb), 1e-300)))
    except (TypeError, ValueError):
        return int(a != b)


def checks():
    """(1) the 255c point: the constant levy 2.82, b 0, P0, scenario none, x 5%, 200 paths, codes 1 and 2, against `results.json` of 255c (leaves that differ over the keys both hold; expected 0);
    (2) the stand-in route: the constant levy 2.82 passed as a (T, 1) path against the scalar route, per-path success, M1b, M1 and the fund's L (expected 0 differing per-path arrays)."""
    out = {}
    for code in (1, 2):
        j = ('a', LEVY_BASE, 0.0, 0.0, code, 5, 'small')
        _, m, _ = one3(j)
        old = prev['results'][f'P0/c{code}/x5/none/n{ARGS.paths}']['measures'] if f'P0/c{code}/x5/none/n{ARGS.paths}' in prev['results'] else None
        out[f'code{code}_vs_255c_leaves_differing'] = None if old is None else diff_leaves(m, old)
    ctx, th, gr, gd = CC.CTX['small']
    CC.set_code(1, ctx)
    r1, _ = run_case(ctx, th, gr, gd, 5, 'a', LEVY_BASE, 1.0, 0.0)
    r2, _ = run_case(ctx, th, gr, gd, 5, 'a', LEVY_BASE, 1.0, 0.0, via_array=True)
    eq = lambda u, v: int(not np.array_equal(np.asarray(u), np.asarray(v), equal_nan=True))
    out['array_route_vs_scalar_differing_arrays'] = sum(eq(r1.r[k], r2.r[k]) for k in ('M1', 'M1a', 'M1b', 'M1c', 'M1d', 'P5')) + sum(eq(r1.r['fund'][k], r2.r['fund'][k]) for k in ('L', 'S'))
    return out


def main():
    global IDX_CT
    t0 = time.time()
    os.makedirs(ARGS.out, exist_ok=True)
    xs = [float(v) if '.' in v else int(v) for v in ARGS.xs.split(',')]
    Ls = [float(v) for v in ARGS.yields.split(',')]
    bs = [float(v) for v in ARGS.b.split(',')]
    es = [float(v) for v in ARGS.eps.split(',')]
    CC.CTX['small'] = sw.setup('household', ARGS.paths)
    C.MODE['y'] = float(CC.CTX['small'][0].arm['inputs']['yreg']['mid'])
    IDX_CT = list(CC.CTX['small'][0].rec).index('corporation_tax')
    chk = checks()
    print('checks', chk, f'{time.time() - t0:.0f} s', flush=True)
    cases = [('a', L, 1.0, 0.0) for L in Ls]                                                   # the yield sweep
    cases += [('b', L, 1.0, 0.0) for L in (LEVY_BASE, 3.37)] + [('c', L, e, 0.0) for L in (LEVY_BASE, 3.37) for e in es]    # the timing forms
    cases += [('a', L, 1.0, b) for L in (LEVY_BASE, 4.2) for b in bs]                          # the incidence
    jobs1 = [(f, L, e, b, c, x, 'small') for (f, L, e, b) in cases for c in (1, 2) for x in xs]
    res1 = run_jobs(jobs1, ARGS.out)
    succ = {(j[:4], j[4], j[5]): m['political_success'] for j, m, _ in res1}
    bnd, near = {}, {}
    for (f, L, e, b) in cases:
        for c in (1, 2):
            s = [succ[((f, L, e, b), c, x)] for x in xs]
            bnd[(f, L, e, b, c)] = ct.boundary(xs, s)
            bb = bnd[(f, L, e, b, c)]
            bb = bb if isinstance(bb, float) else (xs[0] if str(bb).startswith('<') else xs[-1])
            near[(f, L, e, b, c)] = sorted(sorted(xs, key=lambda x: (abs(x - bb), x))[:3])
    print('stage 1 done', f'{time.time() - t0:.0f} s', flush=True)
    res2 = []
    if not ARGS.stage1_only:
        CC.CTX['big'] = sw.setup('household', ARGS.big)
        jobs2 = [(f, L, e, b, c, x, 'big') for (f, L, e, b) in cases for c in (1, 2) for x in near[(f, L, e, b, c)]]
        res2 = run_jobs(jobs2, ARGS.out)
    res = {}
    for j, m, _ in res1 + res2:
        f, L, e, b, c, x, tag = j
        res[f'{cid(f, L, e, b)}/c{c}/x{x:g}/n{ARGS.paths if tag == "small" else ARGS.big}'] = dict(form=f, L=L, eps=e, b=b, code=c, x=x, paths=ARGS.paths if tag == 'small' else ARGS.big, measures=m)
    np.savez_compressed(f'{ARGS.out}/succ.npz', **{f'{cid(*j[:4])}/c{j[4]}/x{j[5]:g}/n{ARGS.paths if j[6] == "small" else ARGS.big}': s['succ'] for j, _, s in res1 + res2})
    json.dump(dict(commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), paths_small=ARGS.paths, paths_big=ARGS.big, seed=sw.SEED, schedule=sw.SPEC, xs=xs, yields=Ls, b=bs, eps=es,
                   s_pct={c: CC.PARAM[c] for c in CC.PARAM}, nfw_over_gdp=GDP0_NFW / CC.CTX['small'][0].gdp0, checks=chk, boundary_stage1={f'{k[0]}|L{k[1]:g}|e{k[2]:g}|b{k[3]:g}/c{k[4]}': v for k, v in bnd.items()},
                   nearest_x={f'{k[0]}|L{k[1]:g}|e{k[2]:g}|b{k[3]:g}/c{k[4]}': v for k, v in near.items()}, seconds=round(time.time() - t0, 1), results=res), open(f'{ARGS.out}/results.json', 'w'), indent=1, default=float)
    print(f'done: {len(res)} runs, {time.time() - t0:.0f} s', flush=True)


if __name__ == '__main__':
    main()

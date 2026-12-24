"""314c: GDP draws in the council cells. ANALYSIS ONLY: nothing under `model/` changes.
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/314c-gdp-draws/run.py --stage S --workers 4 --out out    (--smoke: 20 paths, one seed)
The lever `gdp_draw` (constant | history) of this study is a switch of the driver, not of the model: `constant` passes the council's own GDP array (today's 1.57% a year on every path, the array the 268c and 308c runs use); `history` passes
`flow_switches.gdp(arm with gdp_paths 'hist', ...)`, the existing 146r draw (author rulings 2026-11-23): `gdp_g + SD x`, x a standard AR(1) (lag-1 0.28, marginal SD 2.68 points, the full 117-year sample) whose innovation is correlated
0.37 with the market return's (derived from the same years), the mean not moved. The council cells call `core_run` directly and so never reached that function. No wage draw: the pack holds no wage series.
Stages: check (the draw's statistics against the sample's and against `constant`), base (study i: the council base cell, constant against history, both situations, 3 seeds), cmp_constant and cmp_history (study ii: the 308c comparator,
all its jobs, with the GDP array of the mode; `cmp_constant` repeats 308c as its neutral check)."""
import sys, os, json, time, argparse, importlib.util, subprocess
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--stage', choices=('check', 'base', 'cmp_constant', 'cmp_history'), required=True)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()
os.makedirs(ARGS.out, exist_ok=True)
_argv = sys.argv
sys.argv = ['x', '--workers', str(ARGS.workers), '--out', ARGS.out] + (['--smoke'] if ARGS.smoke else [])      # the comparator parses its own arguments at import (and 299c's under it); only its jobs and main() run
_s = importlib.util.spec_from_file_location('cmp308', 'results/308c-current-system-comparator/run.py')
cmp = importlib.util.module_from_spec(_s)
sys.modules['cmp308'] = cmp
_s.loader.exec_module(cmp)
sys.argv = _argv
import numpy as np
import multiprocessing as mp
from model_v3.core import returns as rt, revenue as rv
from model_v3.runner import flow_switches as fsw, runner as R, out_revenue as ov

pd, cs, lt = cmp.pd, cmp.cs, cmp.lt
SEEDS, N = cmp.SEEDS, cmp.N
ARM = {'arm': 'household', 'gdp_paths': 'hist'}
MODE = 'constant'
_H = {}


def commit():
    return cmp.commit()


def history_gd(seed, n):
    """The (T, n) GDP-per-head growth of the draw of this seed under `history`: the 146r function on the council context's own market paths; the same for every situation, path and scenario of the seed."""
    if (seed, n) not in _H:
        ctx0, th, gr, gd = cs.context(seed, n)
        rng = R.env_of(ctx0, th, rt.streams(seed)['level1_paths'].bit_generator.seed_seq, (0,)).rng
        _H[seed, n] = np.asarray(fsw.gdp(ARM, th, gr, gd, rng), float)
    return _H[seed, n]


def run_cell(c, n, gd_start=None):
    """cmp.run_cell with the GDP array of MODE: constant = the context's own array (cmp's behaviour exactly), history = the 146r draw. gd_start zeroes growth for ten years from that year, as the ng shocks do. Returns (raw, hook, gd0): gd0 is
    the unshocked constant trend the comparator measures GDP deviations against."""
    ctx0, th, gr, gd = cs.context(pd.ARGS.seed, n)
    cs.set_sit(c['sit'], ctx0)
    gd0 = np.asarray(gd, float)
    gd1 = (history_gd(pd.ARGS.seed, n) if MODE == 'history' else gd0).copy()
    if gd_start:
        gd1[gd_start - 1:gd_start + 9, :] = 0.0
    spec = dict(levy='tranche', K=c['K'])
    object.__setattr__(ctx0, 'thr', c['thr'])
    try:
        ctx = replace(ctx0, levy=lt.levy_cfg(spec))
        raw = cs.ct.core(ctx, lt.theta_for(spec, th), gr, gd1, c['x'], council=dict(cs.COUNCIL), adv=None if c['adv'] == 'none' else c['adv'], spec=dict(cs.sw.SPEC, ratio=c['ratio']))
        return raw, cs.ct.HOOK[0], gd0
    finally:
        object.__setattr__(ctx0, 'thr', None)


def _stats(gd, g, trend):
    """mean, sd, lag-1 of GDP growth and its same-year correlation with the real return over (T, P) arrays; standard errors from ten groups of paths."""
    d = gd - gd.mean()
    out = dict(mean_pct=100 * float(gd.mean()), sd_pt=100 * float(gd.std(ddof=1)), lag1=float((d[:-1] * d[1:]).sum() / (d * d).sum()), corr=float(np.corrcoef(gd.ravel(), g.ravel())[0, 1]),
               min_pct=100 * float(gd.min()), share_neg=float((gd < 0).mean()), const_mean_pct=100 * float(trend.mean()))
    parts = np.array_split(np.arange(gd.shape[1]), 10)
    for k, f in (('mean_pct', lambda a, b: 100 * a.mean()), ('corr', lambda a, b: np.corrcoef(a.ravel(), b.ravel())[0, 1])):
        v = np.array([f(gd[:, p], g[:, p]) for p in parts])
        out[k + '_se'] = float(v.std(ddof=1) / np.sqrt(len(parts)))
    return out


def check_stage():
    rows = []
    for seed, n in [(s, N) for s in SEEDS] + ([] if ARGS.smoke else [(SEEDS[0], 1000)]):
        ctx0, th, gr, gd = cs.context(seed, n)
        gd0 = np.asarray(gd, float)
        gh = history_gd(seed, n)
        rows.append(dict(seed=seed, paths=n, constant=dict(mean_pct=100 * float(gd0.mean()), sd_across_paths=float(gd0.std(axis=1).max()), all_equal_to_gdp_g=bool(np.array_equal(gd0, np.full(gd0.shape, ctx0.gdp_g))), gdp_g_pct=100 * float(ctx0.gdp_g)),
                         history=_stats(gh, np.asarray(gr, float), gd0), returns_mean_pct=100 * float(np.asarray(gr).mean())))
    ys, r = rt.real_series(ctx0.pack)
    gh_ = 100 * rv.gdp_growth(ctx0.pack, ys)
    d = gh_ - gh_.mean()
    n_ = len(ys)
    cor = float(np.corrcoef(r, gh_)[0, 1])
    sample = dict(n=n_, years=[int(ys[0]), int(ys[-1])], gdp_mean_pct=float(gh_.mean()), gdp_sd_pt=float(gh_.std(ddof=1)), gdp_lag1=float((d[:-1] * d[1:]).sum() / (d * d).sum()), corr_return_gdp=cor,
                  corr_se=float(np.sqrt((1 - cor * cor) / (n_ - 2))), return_mean_pct=float(r.mean()), return_sd_pct=float(r.std(ddof=1)), anchor_removed_pct=float(gh_.mean()) - 100 * float(ctx0.gdp_g), gdp_g_pct=100 * float(ctx0.gdp_g),
                  draw_constants=dict(SD_pt=100 * fsw.SD, PHI=fsw.PHI, RHO=fsw.RHO['hist']))
    json.dump(dict(brief='314c', commit=commit(), smoke=ARGS.smoke, rows=rows, sample=sample), open(f'{ARGS.out}/check.json', 'w'), indent=1)


def base_job(item):
    """One council run of the base cell (the fixed threshold) in one mode: per-path marks."""
    global MODE
    sit, mode, seed = item
    MODE = mode
    pd.ARGS.seed = seed
    t0 = time.time()
    c = pd.cell(sit, None)
    raw, hk, _ = run_cell(c, N)
    r, f = raw.r, raw.r['fund']
    gdp = np.asarray(r['gdp'], float)
    ry, cy, pn, iy = (np.asarray(f[k]) for k in ('refund_unpaid_year', 'cost_unpaid_year', 'political_n', 'insolvent_year'))
    close = np.vstack([np.zeros((1, gdp.shape[1])), (f['unpaid'] - f['carried_paid'])[:-1]])
    cprev = np.vstack([np.zeros((1, gdp.shape[1])), f['cost_unpaid'][:-1]])
    new = np.maximum(f['unpaid'] - close, 0.0) + np.maximum(f['cost_unpaid'] - cprev, 0.0)
    sev = ov._severity(f, gdp, new)                                                   # 310c's severity lines, as promise-constraint reads them
    out = dict(sit=sit, mode=mode, seed=seed, n=int(ry.size), x=c['x'], success=(pn == 0).tolist(), fund_fail=(iy > 0).tolist(), refund_unpaid=ry.tolist(), cost_unpaid=cy.tolist(),
               sev={k: np.asarray(v, float).tolist() for k, v in sev.items()})
    for key, grp in (('six', hk.names[:6]), ('nine', None)):
        ph = hk.phi_group(grp)
        full = ph >= 1.0 - 1e-9
        out[key] = np.where(full.any(axis=0) & (hk.start_year > 0), full.argmax(axis=0) + 1 - hk.start_year + 1, np.nan).tolist()
    print('base', sit, mode, seed, f'{time.time() - t0:.0f} s', flush=True)
    return out


def base_stage():
    for sd in SEEDS:
        cs.context(sd, N)
    items = [(s, m, sd) for s in cmp.SITS for m in ('constant', 'history') for sd in SEEDS]
    with mp.get_context('fork').Pool(max(1, ARGS.workers)) as p, open(f'{ARGS.out}/base.jsonl', 'w') as fh:
        for row in p.imap_unordered(base_job, items, chunksize=1):
            fh.write(json.dumps(row) + '\n')
            fh.flush()
    json.dump(dict(brief='314c', commit=commit(), seeds=list(SEEDS), paths=N, smoke=ARGS.smoke), open(f'{ARGS.out}/meta_base.json', 'w'))


def main():
    global MODE
    t0 = time.time()
    print('314c gdp-draws, commit', commit(), 'stage', ARGS.stage, 'workers', ARGS.workers, 'smoke', ARGS.smoke, flush=True)
    if ARGS.stage == 'check':
        check_stage()
    elif ARGS.stage == 'base':
        base_stage()
    else:
        MODE = 'history' if ARGS.stage == 'cmp_history' else 'constant'
        cmp.run_cell = run_cell                                                      # cmp.job looks the function up in its module at each call
        cmp.main()
        json.dump(dict(brief='314c', commit=commit(), mode=MODE, seeds=list(SEEDS), paths=N, smoke=ARGS.smoke), open(f'{ARGS.out}/meta_cmp.json', 'w'))
    print('done', round((time.time() - t0) / 60, 1), 'min', flush=True)


if __name__ == '__main__':
    main()

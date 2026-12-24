"""450c S3: the fund cap that follows the residual replacement gap (`fund_cap_gap`), against the fund rules 436c compared. Analysis only: no default moved, no margin chosen.
Basis as 436c (results/436c-fund-rules/run.py, which this driver extends): situations a and b x paces x 10, 34, 70 x the fund's mean return 3.5, 4.74, 5.5% x three seeds (20261118, 20261125, 20261201), 1,000 paths, 300 years, no shock, levy N1, the proactive council at lag 1,
`pension_gain_lien` on, the backstop regime of the base cell in every arm (only the rule moves). The fund's return is the FUND's only (413c).
Full arms (all 54 cells): `uncapped`; `cap5` (fund_cap_gdp 5, release replace; 391c found no universal size, 5 is 436c's reference); `cap5safe` (release replace_safe); `gate_t100_m25_step` (431c's gate alone); `gap_m0`, `gap_m25`, `gap_m50`, `gap_m100` (fund_cap_gap, margin 0, 0.25, 0.5, 1.0; k 3, p r_minus_g, release replace, from 0, ahead 0).
Reference-cell arms (a x 34, 4.74, three seeds): `rule426`; k 1 and 5, p r, release replace_safe at margin 0.5; `fund_cap_gap_from` 10 and 20 and `fund_cap_gap_ahead` 5 and 10 at margins 0, 0.5, 1.0; from 10 with ahead 5 at 0.5.
New measures: F* from the council's own D (k 3, causal p) beside 436c's identity (from M1d, year t+1 growth); the fund at years 5, 10, 20 (the early drain); the cap's release by year 20 and in all; the share of paths the cap binds on; the fund over F*.
Usage (Actions; by hand only --list):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/450c-fund-gap-cap/run.py --parts 4 --part 0 --workers {nproc} --out out [--smoke] | --merge DIR --out out"""
import sys, os, csv, json, glob, time, argparse, resource, importlib.util, multiprocessing as mp

ap = argparse.ArgumentParser()
ap.add_argument('--parts', type=int, default=1)
ap.add_argument('--part', type=int, default=0)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--merge', default='')
ap.add_argument('--smoke', action='store_true', help='50 paths, 120 years, a x 34, return 4.74 and 3.5, one seed: a check of the driver')
ap.add_argument('--list', action='store_true')
A_ = ap.parse_args()
PATHS, H = (50, 120) if A_.smoke else (1000, 300)
SITS, XS, RETS, SEEDS = ('a', 'b'), (10, 34, 70), (3.5, 4.74, 5.5), (20261118, 20261125, 20261201)
MEAN = 4.74                                                       # I-D1a, checked against the register in one cell
ASSET_BASE = 40.0                                                 # listed equity, times GDP (413c); constant here
YEARS = (50, 100, 200, 300)
WINDOWS = ((91, 100), (191, 200), (291, 300))
GAP = dict(fund_cap_gap='on', fund_cap_k=3, cap_release='replace')
CAPS = {'cap5': dict(fund_cap_gdp=5, cap_release='replace'), 'cap5safe': dict(fund_cap_gdp=5, cap_release='replace_safe')}
RULE426 = dict(fund_size_rule='on', fund_size_confidence=20, fund_size_horizon=1, commit_share=0.5, commit_basis='as_built')
GATE = dict(sustain_gate='on', gate_tolerance=1.0, gate_retention=0.25, gate_commitment='step')
mid = lambda m: int(round(100 * m))


def settings():
    """[(name, levers, full)]: `full` settings run all 54 cells, the others the cell a x 34 at 4.74."""
    out = [('uncapped', {}, True)] + [(n, lv, True) for n, lv in CAPS.items()] + [('gate_t100_m25_step', GATE, True)]
    out += [(f'gap_m{mid(m)}', dict(GAP, fund_cap_margin=m), True) for m in (0.0, 0.25, 0.5, 1.0)]
    out += [('rule426', RULE426, False)]
    out += [('gap_m50_k1', dict(GAP, fund_cap_margin=0.5, fund_cap_k=1), False), ('gap_m50_k5', dict(GAP, fund_cap_margin=0.5, fund_cap_k=5), False), ('gap_m50_pr', dict(GAP, fund_cap_margin=0.5, fund_cap_p='r'), False),
            ('gap_m50_safe', dict(GAP, fund_cap_margin=0.5, cap_release='replace_safe'), False)]
    out += [(f'gap_m{mid(m)}_from{y}', dict(GAP, fund_cap_margin=m, fund_cap_gap_from=y), False) for m in (0.0, 0.5, 1.0) for y in (10, 20)]
    out += [(f'gap_m{mid(m)}_ahead{h}', dict(GAP, fund_cap_margin=m, fund_cap_gap_ahead=h), False) for m in (0.0, 0.5, 1.0) for h in (5, 10)]
    out += [('gap_m50_from10_ahead5', dict(GAP, fund_cap_margin=0.5, fund_cap_gap_from=10, fund_cap_gap_ahead=5), False)]
    return out


def jobs():
    full = [(n, s, x, r, d) for n, _, f in settings() if f for s in SITS for x in XS for r in RETS for d in SEEDS]
    one = [(n, 'a', 34, MEAN, d) for n, _, f in settings() if not f for d in SEEDS]
    return full + one


CS = None
SHIFT = [0.0]


def load():
    global CS, np, ar, wf, fz
    if CS is not None:
        return
    sys.path.insert(0, 'model')
    old, sys.argv = sys.argv, ['x', '--stage', 'screen']
    try:
        s = importlib.util.spec_from_file_location('cs400', 'results/400c-council-search/run.py')
        CS = importlib.util.module_from_spec(s)
        sys.modules['cs400'] = CS
        s.loader.exec_module(CS)
        s = importlib.util.spec_from_file_location('ar431', 'results/431c-architecture/run.py')
        sys.argv = ['x']
        AR = importlib.util.module_from_spec(s)
        sys.modules['ar431'] = AR
        s.loader.exec_module(AR)
    finally:
        sys.argv = old
    AR.load()
    globals()['AR'] = AR
    np = CS.np
    from model_v3.core import architecture as ar, fund_size as fz, waterfall as wf
    CS.hr.H = H
    replace = CS.hr.replace
    CS.hr.replace = lambda ctx, **kw: replace(ctx, **kw, **AR.EXTRA)
    _fund = wf.waterfall_fund
    wf.waterfall_fund = lambda rec, ref, r, *a, **k: _fund(rec, ref, r + SHIFT[0], *a, **k)     # the fund's mean only (413c); 0 changes nothing


def pc(v, q):
    return float(np.percentile(np.asarray(v, float), q))


def extra(raw, hk, R, seed_pct):
    """What 436c adds to 431c's `measure`: the fund at years 50, 100, 200, 300 against GDP, the asset base and the identity; the nine and the six at three horizons; the combined-funding condition per path in three windows."""
    r, f = raw.r, raw.r['fund']
    g = lambda k: np.asarray(f[k], float)
    gdp, stock, rr, Lr = np.asarray(r['gdp'], float), g('stock'), g('rr'), g('L')
    T, P = gdp.shape
    m1a, m1b, D = (np.asarray(r[k], float) for k in ('M1a', 'M1b', 'M1d'))
    lam, shock, rg = AR.fz.stress(rr, np.zeros_like(gdp), gdp, 20, 1)
    out = dict(asset_base_x_gdp=ASSET_BASE, r_median_pct=100.0 * float(np.median(rr)), r_mean_pct=100.0 * float(rr.mean()))
    if abs(float(rr.mean()) - R / 100.0) > 0.01:
        raise RuntimeError(f'the fund return did not move: mean {rr.mean():.4f} for R {R}')
    for y in YEARS:
        if y > T:
            continue
        s = 100.0 * stock[y - 1] / gdp[y - 1]
        idn = np.maximum(D[y - 1] - (m1a + m1b)[y - 1], 0.0) / max(float(rg[y - 1]) - 0.002, AR.fz.RG_MIN)
        out.update({f'fund_gdp_p10_y{y}': pc(s, 10), f'fund_gdp_p50_y{y}': pc(s, 50), f'fund_gdp_p90_y{y}': pc(s, 90), f'L_gdp_p50_y{y}': pc(100.0 * Lr[y - 1] / gdp[y - 1], 50),
                    f'fund_base_pct_p50_y{y}': pc(s / ASSET_BASE, 50), f'identity_gdp_p50_y{y}': pc(idn, 50), f'fund_over_identity_p50_y{y}': pc(np.where(idn > 1e-6, (s) / np.maximum(idn, 1e-6), np.inf), 50)})
    Dg = 100.0 * np.asarray(f['D'], float) / gdp                                                        # the council's own D, % GDP (the walk's count; M1d is the revenue record's)
    kk = 3
    Tc, Dc = np.cumsum(np.vstack([np.zeros((1, P)), m1a + m1b]), axis=0), np.cumsum(np.vstack([np.zeros((1, P)), Dg]), axis=0)
    rgc = AR.fz.stress(rr, np.zeros_like(gdp), gdp, 20, 1)[2]
    for y in YEARS:
        if y > T:
            continue
        lo = max(0, y - kk)
        Tm, Dm = (Tc[y] - Tc[lo]) / (y - lo), (Dc[y] - Dc[lo]) / (y - lo)
        Fd = np.maximum(Dm - Tm, 0.0) / max(float(np.median(rgc[lo:y])) - 0.002, AR.fz.RG_MIN)
        out.update({f'idyD_gdp_p50_y{y}': pc(Fd, 50), f'D_y_vs_M1d_p50_y{y}': pc(Dg[y - 1] - D[y - 1], 50)})
    for y in (5, 10, 20):
        if y <= T:
            out.update({f'fund_gdp_p10_y{y}': pc(100.0 * stock[y - 1] / gdp[y - 1], 10), f'fund_gdp_p50_y{y}': pc(100.0 * stock[y - 1] / gdp[y - 1], 50)})
    if 'gap_F' in f:
        GF = 100.0 * g('gap_F') / gdp
        for y in YEARS + (5, 10, 20):
            if y <= T:
                out.update({f'gapF_gdp_p50_y{y}': pc(GF[y - 1], 50), f'fund_over_gapF_p50_y{y}': pc(np.where(GF[y - 1] > 1e-6, 100.0 * stock[y - 1] / gdp[y - 1] / np.maximum(GF[y - 1], 1e-6), np.inf), 50)})
    names = list(hk.names)
    for label, group in (('six', names[:6]), ('nine', names)):
        t = np.asarray(hk.time(1.0, group), float)
        for h in (100, 200, 300):
            if h <= T:
                done = (t > 0) & (t <= h)
                out[f'{label}_never_pct_by{h}'] = 100.0 * float(1.0 - done.mean())
                out[f'{label}_median_by{h}'] = float(np.median(np.where(done, t, h + 1)))
    if 'cap_cut' in f:
        cut = 100.0 * g('cap_cut') / gdp
        out.update(cap_cut_cum20_gdp_mean=float(cut[:20].sum(axis=0).mean()), cap_cut_cum_gdp_mean=float(cut.sum(axis=0).mean()), cap_bound_paths_pct=100.0 * float((np.asarray(f['cap_bound_year']) > 0).mean()), cap_bound_year_p50=pc(np.asarray(f['cap_bound_year'])[np.asarray(f['cap_bound_year']) > 0], 50) if (np.asarray(f['cap_bound_year']) > 0).any() else '',
                   cap_skipped_years_mean=float((np.asarray(f['cap_skipped']) > 1e-12).sum(axis=0).mean()) if 'cap_skipped' in f else '')
    cost = 100.0 * (g('cost_paid')) / gdp
    gro = np.vstack([np.zeros((1, P)), gdp[1:] / gdp[:-1] - 1.0])
    prev = np.vstack([np.zeros((1, P)) + seed_pct / 100.0 * gdp[0], stock[:-1]])
    for a, b in WINDOWS:
        if b > T:
            continue
        s = slice(a - 1, b)
        w = lambda v: v[s].mean(axis=0)
        t_gross, c_, d_ = w(m1a + m1b), w(cost), w(D)
        Tn = t_gross - c_
        F = w(100.0 * prev / gdp)
        p_rg, p_r = np.maximum(w(rr) - w(gro), 0.0), np.maximum(w(rr), 0.0)
        cover = {}
        for nm, p in (('rg', p_rg), ('r', p_r)):
            pf = p * F
            cover[nm] = dict(pF=pf, ok=(Tn + pf) >= d_ - 1e-9, brk=np.where(p > 1e-9, np.maximum(d_ - Tn, 0.0) / np.maximum(p, 1e-9), np.inf))
        k = f'w{b}'
        out.update({f'{k}_T_gdp_p50': pc(Tn, 50), f'{k}_M1a_p50': pc(w(m1a), 50), f'{k}_M1b_p50': pc(w(m1b), 50), f'{k}_cost_p50': pc(c_, 50), f'{k}_D_gdp_p50': pc(d_, 50), f'{k}_F_gdp_p50': pc(F, 50), f'{k}_residual_p50': pc(np.maximum(d_ - Tn, 0.0), 50)})
        for nm, c in cover.items():
            out.update({f'{k}_pF_{nm}_gdp_p50': pc(c['pF'], 50), f'{k}_covered_{nm}_pct': 100.0 * float(c['ok'].mean()), f'{k}_breakeven_F_{nm}_gdp_p50': pc(c['brk'], 50),
                        f'{k}_coverage_ratio_{nm}_p50': pc(np.where(d_ > 1e-9, (Tn + c['pF']) / np.maximum(d_, 1e-9), np.inf), 50)})
    return out


def cell(job):
    name, sit, x, R, seed = job
    load()
    t0 = time.time()
    levers = dict(next(lv for n, lv, _ in settings() if n == name))
    if 'sustain_gate' in levers:
        levers['gate_return_pct'] = R
    arch = ar.setting(levers) if (ar := AR.ar) else None
    AR.EXTRA.clear()
    AR.EXTRA.update(pglien=True, arch=arch)
    SHIFT[0] = (R - MEAN) / 100.0
    rr_ = dict(CS.DEFAULT, x=float(x))
    c = CS.cell_of(rr_, sit, 'none')
    fcap = wf.cap_setting(levers) if any(k in levers for k in ('fund_cap_gdp', 'fund_size_rule', 'fund_cap_gap')) else None
    if fcap:
        c = dict(c, fcap=fcap)
    try:
        raw, hk, ctx0, th2 = CS.run_built(c, CS.control_of(rr_), seed, PATHS)
    finally:
        SHIFT[0] = 0.0
    if abs(float(ctx0.reg['I-D1a'].central) - MEAN) > 1e-9:
        raise RuntimeError('the register mean is not the 4.74 the driver assumes')
    f = raw.r['fund']
    if arch and 'gate' in arch and 'gate_shut' not in f:
        raise RuntimeError(f'{name}: the gate did not reach the run')
    if fcap and fcap.get('gap') and 'gap_F' not in f:
        raise RuntimeError(f'{name}: the gap cap did not reach the run')
    if fcap and fcap.get('gdp') and 'cap_cut' not in f:
        raise RuntimeError(f'{name}: the cap did not reach the run')
    if name == 'rule426' and 'size_T' not in f:
        raise RuntimeError('rule426: the fund-size rule did not run')
    row = dict(setting=name, situation=sit, x=x, R=R, seed=seed, paths=PATHS, **AR.measure(raw, hk, 'none', c['seed_pct']), **extra(raw, hk, R, c['seed_pct']), wall_s=round(time.time() - t0, 1), rss_mb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024)
    print('done', name, sit, x, R, seed, row['wall_s'], 's', row['rss_mb'], 'MB', flush=True)
    return row


def write(rows, path):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


def main():
    all_ = jobs()
    if A_.list:
        print(json.dumps(dict(settings=len(settings()), runs=len(all_), paths=PATHS, years=H, parts=A_.parts)))
        return
    os.makedirs(A_.out, exist_ok=True)
    if A_.merge:
        rows = [r for f in sorted(glob.glob(f'{A_.merge}/*/runs.csv')) for r in csv.DictReader(open(f, newline=''))]
        keys = {(r['setting'], r['situation'], int(r['x']), float(r['R']), int(r['seed'])) for r in rows}
        missing = [j for j in all_ if (j[0], j[1], j[2], float(j[3]), j[4]) not in keys]
        if missing or len(rows) != len(all_):
            sys.exit(f'merge: {len(rows)} rows for {len(all_)} runs, {len(missing)} missing, e.g. {missing[:5]}')
        write(rows, f'{A_.out}/runs.csv')
        json.dump(dict(brief='450c', stage='S3', runs=len(rows), paths=PATHS, years=H, paces=XS, returns=RETS, seeds=SEEDS, windows=WINDOWS, asset_base=ASSET_BASE, settings={n: lv for n, lv, _ in settings()}), open(f'{A_.out}/meta.json', 'w'), indent=1)
        return
    mine = all_[A_.part::A_.parts]
    if A_.smoke:                                                               # every setting once (a x 34), the 3.5 return once
        mine = [(n, 'a', 34, MEAN, SEEDS[0]) for n, *_ in settings()] + [('uncapped', 'a', 34, 3.5, SEEDS[0]), ('gap_m50', 'b', 10, 5.5, SEEDS[0])]
    if A_.workers > 1:
        with mp.Pool(A_.workers, maxtasksperchild=8) as pool:
            rows = pool.map(cell, mine, chunksize=1)
    else:
        rows = [cell(j) for j in mine]
    write(rows, f'{A_.out}/runs.csv')


if __name__ == '__main__':
    main()

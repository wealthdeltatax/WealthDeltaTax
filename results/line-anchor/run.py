"""341c S1: where the household arm's aggregate wealth growth comes from, against the anchors of the situations. READ-ONLY: nothing under `model/` changes, no default changes.
Setting as 335c and 338c: the 268c council, household arm (`median_mid`), fixed threshold, seed 20261118, the 268c solved x of each situation. Situations: raw (no reinvestment boost), a (1.1% growth, net financial and pension
reinvested, 255c s 68.64%), b (2.1%, +3.509 pp on all four classes).
Per situation (stage `decompose`):
  1. the lines walked untaxed on the mean path (335c's `walk`), the aggregate (adults x opening wealth weighted) growth of each year split into: class returns at the year-1 weights, drift of the class weights, the debt rule,
     the 1% saving, the 5% pension accrual and 255c's reinvested yield (the residual of the walk's identity, zero in raw and b); the 100-year rate of the aggregate and the mean of each part, for all lines and for the groups
     D1-D5, D6-D9, D10a, tail (D10b and the RL tiers), with each group's share of opening wealth and its contribution to the aggregate;
  2. the kernel's own run (200 paths, taxed): the 237c measure of 255c's calibration (median over paths of ln(R10/R1)/90, R the mean payer wealth over GDP in years 1 to 10 and 91 to 100) and the same measure for all lines,
     to say what the situations' definitions fix.
The anchors: GDP growth per head (the index) plus 1.1% (a) or 2.1% (b) a year, so 2.67% and 3.67% in total.
  3. the same lines walked untaxed on every path's own market returns (`hook.free`): the 237c measure on the untaxed wealth, all lines and D6 and above; with 1 and 2 it splits the excess into volatility, tax and composition.
Run (Actions only): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/line-anchor/run.py --workers N --stage decompose --out DIR   (--smoke: 40 paths)"""
import sys, os, json, time, argparse, importlib.util, traceback

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--stage', default='decompose', choices=('decompose', 'anchored', 'study'))
ap.add_argument('--workers', type=int, default=1)             # accepted for the caller; the stage runs in one process
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()
_argv = sys.argv
if ARGS.stage != 'study':                                     # the two council drivers patch the same hook: one copy per process
    sys.argv = ['x', '--stage', 'replace', '--out', ARGS.out]      # 335c's parser runs at import; its stages sit under __main__ and do not run
    _s = importlib.util.spec_from_file_location('run335', 'results/threshold-growth/run.py')
    T = importlib.util.module_from_spec(_s)
    sys.modules['run335'] = T
    _s.loader.exec_module(T)
    sys.argv = _argv
    m, SEED, CLS = T.m, T.SEED, T.CLS
else:
    sys.argv = ['x', '--workers', '1', '--stage', 'smoke']        # 299c's driver parses its own arguments at import; its stages sit under __main__ and do not run
    _s = importlib.util.spec_from_file_location('pd299', 'results/phased-design/run.py')
    PD = importlib.util.module_from_spec(_s)
    sys.modules['pd299'] = PD
    _s.loader.exec_module(PD)
    sys.argv = _argv
import numpy as np
from dataclasses import replace

TARGET = {'raw': 0.0, 'a': 0.011, 'b': 0.021}
PARTS = ('start_mix', 'drift', 'debt_rule', 'saving', 'accrual', 'yield')
GROUPS = (('D1-D5', 0, 5), ('D6-D9', 5, 9), ('D10a', 9, 10), ('tail', 10, None))


def fl(v):
    return None if v is None or not np.isfinite(v) else float(v)


def aggregate(w, ad, sl):
    """The adults-and-wealth weighted aggregate of the lines `sl` of a walk: (T,) growth and each part (fractions of the aggregate's opening wealth), and the 100-year rate."""
    W0, W1 = w['W0'][:, sl], w['W1'][:, sl]
    a = ad[sl]
    den = (W0 * a).sum(axis=1)
    safe = np.where(den > 0, den, np.nan)
    w2 = {p: (w['W0'][:, sl] * a * (w[p][:, sl] if p != 'yield' else w['check'][:, sl])).sum(axis=1) / safe for p in PARTS}
    tot = ((W1 - W0) * a).sum(axis=1) / safe
    n = len(tot)
    cagr = float(((W1[-1] * a).sum() / (W0[0] * a).sum()) ** (1.0 / n) - 1.0)
    return dict(total=tot, cagr=cagr, parts=w2, share0=float((W0[0] * a).sum()), den=den)


def split_record(w, ad, gdp_g, sit):
    out = dict(labels=None)
    L = w['W0'].shape[1]
    allg = aggregate(w, ad, slice(0, L))
    rec = dict(gdp_g=gdp_g, anchor_extra=TARGET[sit], anchor_total=gdp_g + TARGET[sit], agg_cagr=allg['cagr'], agg_cagr_over_index=allg['cagr'] - gdp_g,
               agg_total_mean=float(np.nanmean(allg['total'])), parts_mean={p: float(np.nanmean(allg['parts'][p])) for p in PARTS},
               parts_year={str(y): {p: float(allg['parts'][p][y - 1]) for p in PARTS} | {'total': float(allg['total'][y - 1])} for y in (1, 5, 10, 25, 50, 75, 100)},
               identity_resid_max=float(np.nanmax(np.abs(allg['total'] - sum(allg['parts'][p] for p in PARTS)))), groups={})
    tot0 = (w['W0'][0] * ad).sum()
    for name, lo, hi in GROUPS:
        sl = slice(lo, hi if hi is not None else L)
        g = aggregate(w, ad, sl)
        sh = np.asarray(g['den']) / np.asarray(allg['den'])                                                   # the group's share of opening wealth, by year
        rec['groups'][name] = dict(cagr=g['cagr'], wealth_share_year1=fl(sh[0]), wealth_share_year100=fl(sh[-1]), wealth_share_mean=fl(np.nanmean(sh)),
                                   parts_mean={p: float(np.nanmean(g['parts'][p])) for p in PARTS}, total_mean=float(np.nanmean(g['total'])),
                                   contribution_mean={p: float(np.nanmean(sh * g['parts'][p])) for p in PARTS}, contribution_total=float(np.nanmean(sh * g['total'])))
    rec['year1_wealth_bn'] = float(tot0)
    return rec


def kernel_measures(raw, n):
    """The 237c measure (255c's calibration) from the kernel's taxed run, for payer wealth over GDP and for all lines' wealth over GDP: median over paths of ln(R10/R1)/90, and the share of paths used."""
    f, gdp = raw.fl, np.asarray(raw.r['gdp'])
    pay = np.asarray(raw.run['wbase']) / gdp
    allw = (f['wt'][None, :, None] * f['w0']).sum(axis=1) * f['adults_k'] / gdp

    def g(R):
        r1, r10 = R[:10].mean(axis=0), R[-10:].mean(axis=0)
        ok = (r1 > 0) & (r10 > 0)
        return fl(np.median(np.log(r10[ok] / r1[ok]) / 90.0)), fl(ok.mean())
    gp, okp = g(pay)
    ga, oka = g(allw)
    ratio = lambda R: [fl(np.median(R[y - 1])) for y in (1, 10, 50, 100)]
    return dict(paths=int(pay.shape[1]), payer_growth_237c=gp, payer_paths_used=okp, all_growth_237c=ga, all_paths_used=oka, payer_over_gdp_median=ratio(pay), all_over_gdp_median=ratio(allw),
                payer_adults_share_year1=fl(np.median(np.asarray(raw.run['payers'], float)[0] / float(raw.run['adults_k']))))


def free_measures(hook, raw, gr, base):
    """The untaxed per-path wealth of all lines (`hook.free`: the same household year with no tax, on each path's own market returns) over the path's GDP, the 237c measure (median over paths of ln(R10/R1)/90) and its mean-path
    form (ln of the mean over paths); with the kernel's taxed measure this splits the walk's excess into volatility (median against mean path) and tax. Also the same for the lines D6 and above (the payers' side)."""
    ad = np.asarray(base.adults_k, float)
    fac = np.asarray(hook.free(np.asarray(gr)[:100]), float)                                   # (T, L, P): each line's yearly growth factor of total wealth, untaxed
    T, L, P = fac.shape
    W0 = sum(np.asarray(v, float) for v in hook.st['pos'].values())[:, None] * np.ones((1, P))        # (L, P) opening wealth of year 1
    open_ = np.concatenate([W0[None], W0[None] * np.cumprod(fac, axis=0)[:-1]], axis=0)          # (T, L, P) opening wealth of year t
    gdp = np.asarray(raw.r['gdp'])[:T]
    out = {}
    for name, sl in (('all', slice(0, L)), ('d6up', slice(5, L))):
        R = (open_[:, sl, :] * ad[sl][None, :, None]).sum(axis=1) / gdp
        r1, r10 = R[:10].mean(axis=0), R[-10:].mean(axis=0)
        ok = (r1 > 0) & (r10 > 0)
        out[name] = dict(growth_median_237c=fl(np.median(np.log(r10[ok] / r1[ok]) / 90.0)), growth_meanpath=fl(np.log(r10[ok].mean() / r1[ok].mean()) / 90.0),
                         over_gdp_median=[fl(np.median(R[y - 1])) for y in (1, 10, 50, 100)])
    return out


def set_anchor(n, value):
    """The cached context of the run with `anchor` = value (None: the arm as before); the same draws, only the lever differs (as 338c does for `lines`)."""
    m.context(SEED, n)
    c = m.CTX[SEED, n]
    m.CTX[SEED, n] = (replace(c[0], anchor=value),) + tuple(c[1:])


def decompose(anchored=False):
    """S1 (anchored False): the arm as it is, raw, a and b. The same walk under `external` (anchored True; a and b with their anchors): what the anchor takes out of each part, read as the walk's residual."""
    n = 40 if ARGS.smoke else 200
    out = dict(stage='anchored' if anchored else 'decompose', brief='341c', commit=T.commit(), seed=SEED, n=n, sits={})
    for sit in (('a', 'b') if anchored else ('raw', 'a', 'b')):
        try:
            set_anchor(n, TARGET[sit] if anchored else None)
            raw, hk = T.krun(sit, n, T.x_of(sit))
            hook = T.CAP['hook']
            gdp_g = float(m.context(SEED, n)[0].gdp_g)
            w = T.walk(hook)
            ad = np.asarray(raw.base.adults_k, float)
            rec = split_record(w, ad, gdp_g, sit)
            rec['labels'], rec['x'] = list(raw.base.labels), T.x_of(sit)
            rec['class_rates'] = {c: float(np.asarray(hook.gn[c]).mean()) for c in CLS}
            rec['kernel'] = kernel_measures(raw, n)
            rec['free'] = free_measures(hook, raw, m.context(SEED, n)[2], raw.base)
            rec['agg_log_over_index'] = float(np.log1p(rec['agg_cagr']) - np.log1p(gdp_g))
            out['sits'][sit] = rec
            print(out['stage'], sit, 'ok', 'agg', rec['agg_cagr'], 'resid', rec['identity_resid_max'], flush=True)
        except Exception:
            out['sits'][sit] = dict(failed=traceback.format_exc()[-1500:])
            print(out['stage'], sit, 'FAILED', traceback.format_exc()[-600:], flush=True)
    set_anchor(n, None)
    json.dump(out, open(f'{ARGS.out}/decompose{"_anchored" if anchored else ""}.json', 'w'))


# ---- S3: the study (299c's base cell as 336c: tranche levy at net 1% of GDP, fixed threshold GBP 150,000, x solved for the arm as it is, cost rule own, no opening reserve, promise floor off) ----
YEARS = (50, 100, 150, 300)
VALUES = (('arm', 'persons'), ('arm', 'cohort'), ('external', 'persons'), ('external', 'cohort'))


def med(v):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return float(np.median(v)) if v.size else None


def pct3(v):
    return [float(x) for x in np.percentile(np.asarray(v, float), (10, 50, 90))]


def years(phi, start):
    full = phi >= 1.0 - 1e-9
    has = full.any(axis=0) & (start > 0)
    return np.where(has, full.argmax(axis=0) + 1 - start + 1, np.nan)


def study_one(job):
    from model_v3.runner import out_revenue as ov
    sit, seed, anc, lines = job
    t0 = time.time()
    H, N = (120, 20) if ARGS.smoke else (300, 1000)
    lt, cs = PD.lt, PD.cs
    ctx, th, gr, gd = cs.context(seed, cs.N_ALL)
    cs.sw.SEED = seed
    cs.set_sit(sit, ctx)
    spec = dict(levy='tranche', K=PD.NET_BASE / PD.NET_PER_K)
    x = PD.x_solved(sit, spec['K'])
    ctx = replace(ctx, levy=lt.levy_cfg(spec), fcap=None, anchor=(None if anc == 'arm' else TARGET[sit]), lines=lines)
    raw = cs.ct.core(ctx, lt.theta_for(spec, th), gr[:H, :N], gd[:H, :N], x, rows=H, council=dict(cs.COUNCIL), spec=dict(cs.sw.SPEC, ratio=PD.RATIO(PD.END_GBP)))
    hk = cs.ct.HOOK[0]
    r, f, fl_ = raw.r, raw.r['fund'], raw.fl
    gdp = np.asarray(r['gdp'], float)
    zero = np.zeros_like(gdp)
    back = 100 * np.asarray(f.get('rebate', zero)) / gdp
    gross = 100.0 * (np.asarray(r['wdt_bn']) - np.asarray(raw.run['refund'])) / gdp
    wdt, stock = np.asarray(r['M1a']), np.asarray(r['S_gdp'])
    ry = np.asarray(f['refund_unpaid_year'])
    close = np.vstack([np.zeros((1, gdp.shape[1])), (f['unpaid'] - f['carried_paid'])[:-1]])
    cprev = np.vstack([np.zeros((1, gdp.shape[1])), f['cost_unpaid'][:-1]])
    new = np.maximum(f['unpaid'] - close, 0.0) + np.maximum(f['cost_unpaid'] - cprev, 0.0)
    sev = ov._severity(f, gdp, new)
    bad = ry > 0
    start = np.asarray(hk.start_year)
    y6, y9 = years(hk.phi_group(hk.names[:6]), start), years(hk.phi_group(None), start)
    w_pay = np.asarray(raw.run['wbase'], float) / gdp                                              # the payers' wealth over GDP (the base of the tax)
    w_all = (fl_['wt'][None, :, None] * fl_['w0']).sum(axis=1) * fl_['adults_k'] / gdp             # all lines' wealth over GDP
    share = np.asarray(raw.run['payers'], float) / float(raw.run['adults_k'])

    def g237(R):
        r1, r10 = R[:10].mean(axis=0), R[80:90].mean(axis=0) if R.shape[0] < 100 else R[90:100].mean(axis=0)
        ok = (r1 > 0) & (r10 > 0)
        return fl(np.median(np.log(r10[ok] / r1[ok]) / (85.0 if R.shape[0] < 100 else 90.0)))
    window = {str(y): {k: med(v[y - 10:y].mean(axis=0)) for k, v in (('gross', gross), ('wdt', wdt), ('net', wdt - back))} for y in YEARS if y <= H}
    row = dict(brief='341c', commit=T_commit(), sit=sit, seed=seed, anchor=anc, lines=lines, x=x, n=int(ry.size), horizon=H,
               wealth_pay={str(y): pct3(w_pay[y - 1]) for y in YEARS if y <= H}, wealth_all={str(y): pct3(w_all[y - 1]) for y in YEARS if y <= H},
               growth_pay_237c=g237(w_pay), growth_all_237c=g237(w_all), payer_share={str(y): pct3(share[y - 1]) for y in (1, 10, 50, 100, 150, 300) if y <= H},
               window=window, fund={str(y): pct3(stock[y - 1]) for y in YEARS if y <= H}, y6_median=med(y6), y9_median=med(y9), never6=float(np.isnan(y6).mean()), never9=float(np.isnan(y9).mean()),
               refund_fail=int(bad.sum()), refund_fail_share=float(bad.mean()), severity={k: ({'median': float(np.median(v[bad])), 'max': float(v[bad].max())} if bad.any() else None) for k, v in sev.items() if k.startswith('refund')},
               political=int((np.asarray(f['political_n']) > 0).sum()), series=dict(wealth_pay=[float(f'{v:.4g}') for v in np.median(w_pay, axis=1)], wealth_all=[float(f'{v:.4g}') for v in np.median(w_all, axis=1)],
               gross=[float(f'{v:.4g}') for v in np.median(gross, axis=1)], fund=[float(f'{v:.4g}') for v in np.median(stock, axis=1)]), seconds=round(time.time() - t0, 1))
    print('done', sit, seed, anc, lines, f"{row['seconds']} s", flush=True)
    return row


def T_commit():
    import subprocess
    try:
        return subprocess.check_output(['git', 'rev-parse', '--short=8', 'HEAD'], text=True).strip()
    except Exception:
        return 'unknown'


def study():
    import multiprocessing as mp
    H = 120 if ARGS.smoke else 300
    seeds = (20261118,) if ARGS.smoke else (20261118, 20261125, 20261201)
    cs = PD.cs
    cs.ARGS.horizon = H
    cs.CTX.clear()
    for sd in seeds:
        cs.context(sd, cs.N_ALL)                                          # drawn before the fork: each worker inherits it
    jobs = [(sit, sd, a, ln) for sd in seeds for sit in ('a', 'b') for a, ln in VALUES]
    t0 = time.time()
    with mp.get_context('fork').Pool(max(1, min(ARGS.workers, len(jobs))), maxtasksperchild=2) as p:
        rows = p.map(study_one, jobs, chunksize=1)
    with open(f'{ARGS.out}/runs.jsonl', 'w') as fh:
        for r in rows:
            fh.write(json.dumps(r) + '\n')
    return dict(jobs=len(jobs), paths=20 if ARGS.smoke else 1000, horizon=H, seeds=seeds, values=VALUES, wall_s=round(time.time() - t0))


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    t0 = time.time()
    extra = {}
    if ARGS.stage == 'study':
        extra = study()
    else:
        decompose(anchored=ARGS.stage == 'anchored')
    json.dump(dict(brief='341c', stage=ARGS.stage, commit=T_commit(), smoke=ARGS.smoke, council='268c' if ARGS.stage != 'study' else '299c', wall_s=round(time.time() - t0), **extra), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

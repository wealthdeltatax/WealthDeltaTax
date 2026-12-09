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
ap.add_argument('--stage', default='decompose', choices=('decompose',))
ap.add_argument('--workers', type=int, default=1)             # accepted for the caller; the stage runs in one process
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()
_argv = sys.argv
sys.argv = ['x', '--stage', 'replace', '--out', ARGS.out]      # 335c's parser runs at import; its stages sit under __main__ and do not run
_s = importlib.util.spec_from_file_location('run335', 'results/threshold-growth/run.py')
T = importlib.util.module_from_spec(_s)
sys.modules['run335'] = T
_s.loader.exec_module(T)
sys.argv = _argv
import numpy as np

m, SEED, CLS = T.m, T.SEED, T.CLS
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


def decompose():
    n = 40 if ARGS.smoke else 200
    out = dict(stage='decompose', brief='341c', commit=T.commit(), seed=SEED, n=n, sits={})
    for sit in ('raw', 'a', 'b'):
        try:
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
            print('decompose', sit, 'ok', 'agg', rec['agg_cagr'], 'resid', rec['identity_resid_max'], flush=True)
        except Exception:
            out['sits'][sit] = dict(failed=traceback.format_exc()[-1500:])
            print('decompose', sit, 'FAILED', traceback.format_exc()[-600:], flush=True)
    json.dump(out, open(f'{ARGS.out}/decompose.json', 'w'))


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    t0 = time.time()
    decompose()
    json.dump(dict(brief='341c', stage=ARGS.stage, commit=T.commit(), seed=SEED, smoke=ARGS.smoke, council='268c', wall_s=round(time.time() - t0)), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

"""235c rate trace: why the effective rate on gains falls (no model change). ANALYSIS ONLY: reads core_run's record, writes tables.
Re-runs the 217c base point (x 5%, n 3, case E0, p 0.75, o 20 bp; household arm, median_mid, seed 20261118, 200 paths) and x 1% and x 10%, each through
`core_run(..., full=True)` exactly as results/screening/sweep.py `one` does (the fresh base point reproduces the saved household_series.npz bit for bit).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/rate-trace/trace.py [--out results/rate-trace]
Writes: factors_by_decade.csv (item 1). Later blocks add rate_distribution.csv, growth_law.csv, lumpiness.csv, other_receipts.csv and summary.json."""
import sys, csv, json, argparse
sys.path.insert(0, 'model'); sys.path.insert(0, 'results/screening')
from model_v3 import numerics  # noqa: F401  (must come before numpy: the numerics path, 169c)
from dataclasses import replace
import numpy as np
import sweep as S
from model_v3.runner import runner as R, fund_switches as fs

POINTS = (1, 5, 10)                      # x in percent (I-D8o); n 3, case E0, p 0.75, o 20 bp: the 217c base settings
DECADES = [(i * 10, (i + 1) * 10) for i in range(10)]
YEARS = (1, 10, 30, 60, 100)
TOL = 1e-6


def run_point(ctx, th, gr, gd, x):
    """One core_run and the (T, P) arrays the tables read. Every array is a record of the run; nothing is a model input."""
    rows = {'I-D8o': x / 100.0, 'I-D8l': 3.0, 'I-D8s': 0, 'I-D8q': 0.75, 'I-D8m': 20.0}
    raw = R.core_run(replace(ctx, fund=fs.setting('waterfall', S.TAXES, rows)), th, S.SPEC, gr, gd, full=True)
    run, r, fl = raw.run, raw.r, raw.fl
    il, W0 = fl['idx'][:, None, :], fl['w0']                                  # (T, 1, P), (T, N, P): N = lines x death phases
    W1 = W0 + fl['delta']                                                     # wealth after growth, before tax (the hook's `grown`); checked below against run['wgain']
    pay1 = W1 >= fl['w_min'] * il
    rate1 = raw.rate(W1 / il)
    wt, A = fl['wt'][None, :, None], fl['adults_k']
    gain = np.where(pay1 & (W0 > 0), np.maximum(W1 - W0, 0.0), 0.0)
    agg = lambda v: (wt * v).sum(axis=1) * A                                  # billions of pounds, as run_lines' agg
    ts = {k: np.asarray(run[k]) for k in ('tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D', 'assessed', 'payers', 'entries', 'exits', 'wbase', 'wtau', 'wgain')}
    ts |= {k: np.asarray(r[k]) for k in ('M1a', 'M1b', 'M1c', 'M1d', 'wdt_bn', 'gdp')}
    ts |= dict(gain=agg(gain), wall=agg(W0), S=np.asarray(r['fund']['S']), L=np.asarray(r['fund']['L']), rr=np.asarray(r['fund']['rr']))
    err = np.abs(agg(np.where(pay1 & (W0 > 0), rate1 * gain, 0.0)) - ts['wgain']).max() / np.abs(ts['wgain']).max()
    assert err < 1e-9, f'reconstruction of wgain from w0 + delta fails: {err}'
    return dict(x=x, ts=ts, W0=W0, W1=W1, il=il, pay1=pay1, rate1=rate1, wt=fl['wt'], A=A, w_min=fl['w_min'], raw=raw, recon_err=float(err))


def dec_sum(a, d):
    """(P,) sum over the years of decade d (0-based years lo to hi - 1) of a (T, P) record."""
    lo, hi = DECADES[d]
    return a[lo:hi].sum(axis=0)


def factors(ts):
    """The identity. tax over GDP = wealth over GDP x average rate on gains x gain over wealth x net settlement, with
       F1 = wbase / gdp        payer wealth over GDP (start-of-year wealth of the lines taxed this year)
       F2 = wgain / gain       average rate on the pre-tax gains of those lines (gain-weighted marginal rate at the new wealth)
       F3 = gain / wbase       gain over wealth (the positive real change in net wealth, before tax, per unit of wealth)
       F4 = wdt / wgain        net settlement: what the year pays per unit of rate x gain (losses and refunds, death assessments, routes and the lien net against it)
       wdt is revenue.py's `wdt_bn` (the numerator of M1a). Product = wdt / gdp = M1a / 100, per path and year, exactly."""
    g = ts
    return dict(F1=g['wbase'] / g['gdp'], F2=g['wgain'] / g['gain'], F3=g['gain'] / g['wbase'], F4=g['wdt_bn'] / g['wgain'])


def table_factors(res, out):
    rows, worst_year, worst_dec, n_skip = [], 0.0, 0.0, {}
    global SKIPPED; SKIPPED = n_skip
    for p in res:
        ts = p['ts']
        ok = (ts['gain'] > 0) & (ts['wgain'] > 0)                          # a year with no gain (all paths' returns negative that year) has no F2 or F4: the identity is read on the decade sums there
        with np.errstate(all='ignore'):
            F = factors(ts)
            e = np.abs(F['F1'] * F['F2'] * F['F3'] * F['F4'] - ts['M1a'] / 100.0)
        assert np.isfinite(e[ok]).all()
        n_skip[p['x']] = int((~ok).sum())
        worst_year = max(worst_year, float(e[ok].max()))
        for d, (lo, hi) in enumerate(DECADES):
            s = {k: dec_sum(ts[k], d) for k in ('wbase', 'wgain', 'gain', 'wdt_bn', 'gdp', 'wtau', 'tax', 'refund')}
            s['death'] = sum(dec_sum(ts[k], d) for k in ('death_tax', 'heir', 'death_B', 'death_D'))
            per = dict(F1=s['wbase'] / s['gdp'], F2=s['wgain'] / s['gain'], F3=s['gain'] / s['wbase'], F4=s['wdt_bn'] / s['wgain'])   # per path, decade sums: the four ratios telescope to wdt / gdp
            m1a_dec = 100.0 * s['wdt_bn'] / s['gdp']
            assert all(np.isfinite(v).all() for v in per.values()), 'decade sums must be finite'
            worst_dec = max(worst_dec, float(np.abs(100.0 * per['F1'] * per['F2'] * per['F3'] * per['F4'] - m1a_dec).max()) / 100.0)
            pool = {k: v.sum() for k, v in s.items()}
            pooled = dict(F1=pool['wbase'] / pool['gdp'], F2=pool['wgain'] / pool['gain'], F3=pool['gain'] / pool['wbase'], F4=pool['wdt_bn'] / pool['wgain'])
            pm = 100.0 * pooled['F1'] * pooled['F2'] * pooled['F3'] * pooled['F4']
            extra = lambda v: dict(wtau_over_wbase=v['wtau'] / v['wbase'], wdt_over_wbase=v['wdt_bn'] / v['wbase'], tax_share=v['tax'] / v['wdt_bn'], refund_share=v['refund'] / v['wdt_bn'], death_share=v['death'] / v['wdt_bn'])
            for stat, f, e, m in (('pooled', pooled, extra(pool), pm), ('median', {k: float(np.median(v)) for k, v in per.items()}, extra({k: np.median(s[k]) for k in s}), float(np.median(m1a_dec))),
                                  ('mean', {k: float(v.mean()) for k, v in per.items()}, extra({k: s[k].mean() for k in s}), float(m1a_dec.mean()))):
                rows.append(dict(x=p['x'], decade=d + 1, years=f'{lo + 1}-{hi}', stat=stat, M1a_pct_gdp=round(float(m), 6), F1_wealth_over_gdp=round(float(f['F1']), 6), F2_avg_rate_on_gains=round(float(f['F2']), 6),
                                 F3_gain_over_wealth=round(float(f['F3']), 6), F4_net_settlement=round(float(f['F4']), 6), product_pct=round(100.0 * float(f['F1'] * f['F2'] * f['F3'] * f['F4']), 6),
                                 wtau_over_wbase=round(float(e['wtau_over_wbase']), 6), wdt_over_wbase=round(float(e['wdt_over_wbase']), 6)))
    with open(f'{out}/factors_by_decade.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    return rows, worst_year, worst_dec


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', default='results/rate-trace'); ap.add_argument('--paths', type=int, default=200)
    a = ap.parse_args()
    ctx, th, gr, gd = S.setup('household', a.paths)
    res = [run_point(ctx, th, gr, gd, x) for x in POINTS]
    rows, wy, wd = table_factors(res, a.out)
    print(f'path-years without gain (identity read on decade sums there): {SKIPPED}'); print(f'factor identity: worst |product - M1a/100| per path-year {wy:.2e}, per path-decade {wd:.2e} (limit {TOL:g}); wgain reconstruction error {max(p["recon_err"] for p in res):.1e}')
    assert wy < TOL and wd < TOL
    return res, rows


if __name__ == '__main__':
    main()

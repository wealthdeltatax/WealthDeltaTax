"""235c rate trace: why the effective rate on gains falls (no model change). ANALYSIS ONLY: reads core_run's record, writes tables.
Re-runs the 217c base point (x 5%, n 3, case E0, p 0.75, o 20 bp; household arm, median_mid, seed 20261118, 200 paths) and x 1% and x 10%, each through
`core_run(..., full=True)` exactly as results/217c-screening/sweep.py `one` does (the fresh base point reproduces the saved household_series.npz bit for bit).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/235c-rate-trace/trace.py [--out results/235c-rate-trace]
Writes: factors_by_decade.csv (item 1). Later blocks add rate_distribution.csv, growth_law.csv, lumpiness.csv, other_receipts.csv and summary.json."""
import sys, csv, json, argparse
sys.path.insert(0, 'model'); sys.path.insert(0, 'results/217c-screening')
from model_v3 import numerics  # noqa: F401  (must come before numpy: the numerics path, 169c)
from dataclasses import replace
import numpy as np
import sweep as S
from model_v3.runner import runner as R, fund_switches as fs, arm as AB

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
                                 wtau_over_wbase=round(float(e['wtau_over_wbase']), 6), wdt_over_wbase=round(float(e['wdt_over_wbase']), 6),
                                 F4a_inlife_net_over_wgain=round(float((pool['tax'] + pool['refund']) / pool['wgain']), 6), F4b_death_over_wgain=round(float(pool['death'] / pool['wgain']), 6)))
    with open(f'{out}/factors_by_decade.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    return rows, worst_year, worst_dec


def wq(v, w, qs):
    """Weighted quantiles of v (1-d) with weights w."""
    o = np.argsort(v); v, w = v[o], w[o]; c = np.cumsum(w) / w.sum()
    return [float(v[min(np.searchsorted(c, q), len(v) - 1)]) for q in qs]


QS = (0.10, 0.25, 0.50, 0.75, 0.90, 0.99)


def table_rate(res, out):
    """Item 2. By x and year in YEARS: the distribution of W1/il over payer lines (headcount weighted, pooled over paths; W1 the wealth after growth, before tax; il the threshold index = GDP per head; the rate function's argument, in base-year pounds m),
    the rate each quantile gets, the headcount mean rate, the wealth-weighted rate (wtau / wbase) and the wealth shares by W/il band. Then the composition split of the fall in the wealth-weighted rate (year 1 to year Y):
    E(Y) = sum u_Y tau_Y / sum u_Y with u = wt W0 (payer wealth). Rate effect: E(1 weights, Y rates) - E(1). Weight effect: E(Y) - E(1 weights, Y rates). Pooled over paths."""
    rows, dec = [], []
    for p in res:
        wt, pay1, W1, W0, il, r1 = p['wt'][None, :, None], p['pay1'], p['W1'], p['W0'], p['il'], p['rate1']
        arg = W1 / il
        for y in YEARS:
            t = y - 1
            m = pay1[t]; v = arg[t][m]; w = np.broadcast_to(wt[0], m.shape)[m]
            q = wq(v, w, QS); rq = [float(p['raw'].rate(np.array(x))) for x in q]
            u = np.where(m, wt[0] * W0[t], 0.0); tot = u.sum()
            band = lambda lo, hi: float(u[(arg[t] >= lo * p['w_min']) & (arg[t] < hi * p['w_min'])].sum() / tot)
            rows.append(dict(x=p['x'], year=y, payers_k=round(float(p['ts']['payers'][t].mean()), 1), **{f'arg_q{int(100 * a)}': round(b, 4) for a, b in zip(QS, q)}, **{f'rate_q{int(100 * a)}': round(b, 4) for a, b in zip(QS, rq)},
                             head_mean_rate=round(float((w * r1[t][m]).sum() / w.sum()), 4), wealth_wtd_rate=round(float((u * r1[t]).sum() / tot), 4), wealth_share_1_2=round(band(1, 2), 4), wealth_share_2_5=round(band(2, 5), 4),
                             wealth_share_5_20=round(band(5, 20), 4), wealth_share_20_100=round(band(20, 100), 4), wealth_share_over_100=round(band(100, 1e18), 4)))
        u1 = np.where(pay1[0], wt[0] * W0[0], 0.0); E1 = float((u1 * r1[0]).sum() / u1.sum())
        for y in YEARS[1:]:
            t = y - 1
            uY = np.where(pay1[t], wt[0] * W0[t], 0.0); EY = float((uY * r1[t]).sum() / uY.sum()); Emix = float((u1 * r1[t]).sum() / u1.sum())
            Ent = pay1[t] & ~pay1[0]                                                                                    # lines that pay in year Y and did not in year 1 (entrants)
            dec.append(dict(x=p['x'], year=y, E1=round(E1, 4), EY=round(EY, 4), rate_effect=round(Emix - E1, 4), weight_effect=round(EY - Emix, 4), entrant_wealth_share=round(float(uY[Ent].sum() / uY.sum()), 4),
                            entrant_mean_rate=round(float((uY[Ent] * r1[t][Ent]).sum() / max(uY[Ent].sum(), 1e-300)), 4), incumbent_mean_rate=round(float((uY[~Ent] * r1[t][~Ent]).sum() / uY[~Ent].sum()), 4)))
    for name, rr_ in (('rate_distribution.csv', rows), ('rate_decomposition.csv', dec)):
        with open(f'{out}/{name}', 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(rr_[0])); w.writeheader(); w.writerows(rr_)
    return rows, dec


def table_growth(res, ctx, th, gr, gd, out):
    """Item 3. By x: payer wealth, all-line wealth and GDP growth by decade (pooled mean over paths), wealth over GDP by decade (mean and median over paths), and, for the base-year state, the arithmetic of the growth law:
    aggregate gain rate = (sum over classes of rate_k Q_k + (saving + pension accrual) x income) / total wealth, with the household arm's own rates (class gains, saving, accrual; c is NOT read by this arm) and the wealth tax's drag wdt / wall."""
    rows = []
    for p in res:
        ts = p['ts']; wb, wa, g = ts['wbase'].mean(axis=1), ts['wall'].mean(axis=1), ts['gdp'].mean(axis=1)
        ratio = ts['wall'] / ts['gdp']; pr = ts['wbase'] / ts['gdp']
        for d, (lo, hi) in enumerate(DECADES):
            sl = slice(lo, hi); n = hi - lo
            cg = lambda a: float((a[min(hi, len(a)) - 1] / a[lo]) ** (1.0 / (n - 1)) - 1) if hi - 1 > lo else float('nan')
            rows.append(dict(x=p['x'], decade=d + 1, payer_wealth_cagr=round(cg(wb), 5), all_wealth_cagr=round(cg(wa), 5), gdp_cagr=round(cg(g), 5), payer_wealth_over_gdp_mean=round(float(pr[sl].mean()), 3),
                             payer_wealth_over_gdp_median=round(float(np.median(pr[sl])), 3), all_wealth_over_gdp_mean=round(float(ratio[sl].mean()), 3), all_wealth_over_gdp_median=round(float(np.median(ratio[sl])), 3),
                             tax_drag_wdt_over_wall=round(float(ts['wdt_bn'][sl].mean() / ts['wall'][sl].mean()), 5)))
    with open(f'{out}/growth_by_decade.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    p = next(q for q in res if q['x'] == 5); raw = p['raw']; base = raw.base
    ar = AB.build(ctx.arm, ctx, th, base, gr, gd); hk = ar.make(); st, gn, ak = hk.st, hk.gn, base.adults_k
    Q = {k: float((ak * v).sum()) for k, v in st['pos'].items()}; tot = sum(Q.values())
    inc = float((ak * st['income']).sum()); sav = float((ak * st['income'] * st['sav']).sum()); acc = float((ak * st['income'] * st['acc']).sum())
    gains = {k: float(gn[k]) * Q[k] for k in Q}
    law = dict(class_wealth_bn=Q, class_share={k: v / tot for k, v in Q.items()}, class_gain_rate={k: float(gn[k]) for k in Q}, income_bn=inc, income_over_wealth=inc / tot, saving_flow_pct_wealth=sav / tot, accrual_flow_pct_wealth=acc / tot,
               gains_pct_wealth={k: v / tot for k, v in gains.items()}, aggregate_rate_before_tax=(sum(gains.values()) + sav + acc) / tot, gdp_growth=float(gd.mean()), market_return_mean_paths=float(gr.mean()), c_read_by_household_arm=False, c_I_D14c=th['I-D14c'] / 100,
               income_growth_hook=float(hk.gr))
    g_y, agg_rate, drag = law['gdp_growth'], law['aggregate_rate_before_tax'], rows[0]['tax_drag_wdt_over_wall']              # decade 1 of the base point
    s_nf_pen = law['class_share']['net_financial'] + law['class_share']['pension']
    law['uplift_arithmetic'] = [dict(wealth_over_gdp_growth_a_year=d, extra_gain_all_classes=round(g_y + d + drag - agg_rate, 5), extra_gain_net_financial_and_pension_only=round((g_y + d + drag - agg_rate) / s_nf_pen, 5),
                                     legacy_arm_c_needed=round(1.0 - (1.0 + g_y + d) / (1.0 + law['market_return_mean_paths']), 5)) for d in (0.0, 0.005, 0.01, 0.02)]
    law['uplift_note'] = 'extra_gain: the rise in the real holding gain (percentage points a year, on top of the rates above) that, with the saving and accrual flows and the decade-1 tax drag unchanged, lifts all-line wealth over GDP by the stated rate a year. legacy_arm_c_needed: the consumption share c that gives (1 + r)(1 - c) = 1 + g_Y + d at the mean path return; the household arm does not read c.'
    return rows, law


def table_lumps(res, out):
    """Item 4. Per x: the death clock (phase i of V dies first at ceil((i+1) G / V), then every G years), M1a by year mod 3, the share of M1a that death flows carry, and decade means of M1a raw and on a centred three-year mean,
    each as the mean over paths and the median over paths."""
    rows, shares = [], []
    for p in res:
        ts = p['ts']; gdp = ts['gdp']
        death = sum(ts[k] for k in ('death_tax', 'heir', 'death_B', 'death_D')); m1a = ts['M1a']
        sm = m1a.copy(); sm[1:-1] = (m1a[:-2] + m1a[1:-1] + m1a[2:]) / 3.0                                              # centred three years; the end years keep their own value
        for d, (lo, hi) in enumerate(DECADES):
            sl = slice(lo, hi)
            rows.append(dict(x=p['x'], decade=d + 1, M1a_raw_mean=round(float(m1a[sl].mean()), 3), M1a_smooth3_mean=round(float(sm[sl].mean()), 3), M1a_raw_median_of_paths=round(float(np.median(m1a[sl], axis=1).mean()), 3),
                             M1a_smooth3_median_of_paths=round(float(np.median(sm[sl], axis=1).mean()), 3), M1a_raw_median_series_mean=round(float(np.median(m1a, axis=1)[sl].mean()), 3), M1a_smooth3_median_series_mean=round(float(np.median(sm, axis=1)[sl].mean()), 3)))
        yrs = np.arange(1, m1a.shape[0] + 1)
        for rem in (1, 2, 0):
            k = (yrs % 3) == rem
            shares.append(dict(x=p['x'], year_mod_3=rem, M1a_mean_pct_gdp=round(float(m1a[k].mean()), 3), M1a_mean_years_1_30=round(float(m1a[:30][k[:30]].mean()), 3), M1a_mean_years_71_100=round(float(m1a[70:][k[70:]].mean()), 3),
                               death_share_of_wdt=round(float(death[k].sum() / ts['wdt_bn'][k].sum()), 3), **{f'{c}_share': round(float(ts[c][k].sum() / ts['wdt_bn'][k].sum()), 3) for c in ('tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D')}, years=int(k.sum())))
    for name, rr_ in (('lumpiness_decades.csv', rows), ('lumpiness_mod3.csv', shares)):
        with open(f'{out}/{name}', 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(rr_[0])); w.writeheader(); w.writerows(rr_)
    return rows, shares


def table_receipts(res, out):
    """Item 5. By x and decade: M1a, M1b (the register row I-D7a, a constant), M1c split into fund income (S_prev x rr over GDP) and fund retention (change in S over GDP), the fund's stock S and long reserve L over GDP, and, on the path-years with L = 0, the shares of
    total receipts (M1a + M1b + M1c) and of M1a + M1b that M1c carries."""
    rows, empty = [], []
    for p in res:
        ts = p['ts']; gdp = ts['gdp']; S, L, rr = ts['S'], ts['L'], ts['rr']
        Sp = np.vstack([np.zeros((1, S.shape[1])), S[:-1]]); inc = 100 * Sp * rr / gdp; ret = 100 * (S - Sp) / gdp
        assert np.allclose(inc - ret, ts['M1c'], atol=1e-9), 'M1c is fund income minus retention'
        for d, (lo, hi) in enumerate(DECADES):
            sl = slice(lo, hi)
            rows.append(dict(x=p['x'], decade=d + 1, M1a=round(float(ts['M1a'][sl].mean()), 3), M1b=round(float(ts['M1b'][sl].mean()), 3), M1c=round(float(ts['M1c'][sl].mean()), 3), fund_income=round(float(inc[sl].mean()), 3), fund_retention=round(float(ret[sl].mean()), 3),
                             S_pct_gdp_mean=round(float((100 * S / gdp)[sl].mean()), 2), L_pct_gdp_mean=round(float((100 * L / gdp)[sl].mean()), 2), L_pct_gdp_median=round(float(np.median((100 * L / gdp)[sl])), 2), L_zero_share=round(float((L[sl] < 1e-9).mean()), 3)))
        z = L < 1e-9; tot = ts['M1a'] + ts['M1b'] + ts['M1c']
        empty.append(dict(x=p['x'], path_years_L_zero=int(z.sum()), M1c_share_of_total=round(float(ts['M1c'][z].sum() / tot[z].sum()), 3) if z.any() else None, fund_income_pct_gdp=round(float(inc[z].mean()), 3) if z.any() else None,
                          fund_income_share_of_total=round(float(inc[z].sum() / tot[z].sum()), 3) if z.any() else None, M1a_pct_gdp=round(float(ts['M1a'][z].mean()), 3) if z.any() else None, retention_pct_gdp=round(float(ret[z].mean()), 3) if z.any() else None,
                          S_pct_gdp=round(float((100 * S / gdp)[z].mean()), 2) if z.any() else None))
    for name, rr_ in (('other_receipts.csv', rows), ('receipts_when_L_zero.csv', empty)):
        with open(f'{out}/{name}', 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(rr_[0])); w.writeheader(); w.writerows(rr_)
    return rows, empty


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', default='results/235c-rate-trace'); ap.add_argument('--paths', type=int, default=200)
    a = ap.parse_args()
    ctx, th, gr, gd = S.setup('household', a.paths)
    res = [run_point(ctx, th, gr, gd, x) for x in POINTS]
    rows, wy, wd = table_factors(res, a.out)
    print(f'path-years without gain (identity read on decade sums there): {SKIPPED}'); print(f'factor identity: worst |product - M1a/100| per path-year {wy:.2e}, per path-decade {wd:.2e} (limit {TOL:g}); wgain reconstruction error {max(p["recon_err"] for p in res):.1e}')
    assert wy < TOL and wd < TOL
    rate, dec = table_rate(res, a.out)
    growth, law = table_growth(res, ctx, th, gr, gd, a.out)
    lump, mod3 = table_lumps(res, a.out)
    rec, empty = table_receipts(res, a.out)
    sch = dict(form='logistic_ln', **S.SPEC, w_min_base_year_pounds_m=res[0]['w_min'], threshold_index='GDP per head (yy = cumprod(1 + gdp_g))', gdp_growth_mean=float(gd.mean()), death_phases=int(res[0]['W0'].shape[1] // len(res[0]['raw'].base.labels)),
               G=30, death_years_first_cycle=[int(np.ceil((i + 1) * 30 / 10)) for i in range(10)])
    json.dump(dict(schedule=sch, growth_law=law, receipts_when_L_zero=empty, decomposition=dec, commit_note='analysis only; no model change'), open(f'{a.out}/summary.json', 'w'), indent=1, default=float)
    return res, rows


if __name__ == '__main__':
    main()

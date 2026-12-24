"""488c: the measures the engine (results/484c-pilot/engine.py) does not record: funding mix, stability, payability, equity, standing checks and the burden pair (461c R6 to R11; decisions 2026-12-21). Pure functions of one walk's arrays; no model import.
Arrays: fl net, death, w0 are (T, N, P) (net WDT paid, refunds negative; the part a death triggers; start-of-year wealth), wt (N,), band (N,), income (N,), liq_share (N,), idx (T, P); r is revenue.py's result; run the walk's receipts by kind, each (T, P) in billions; free (T, L, P) the untaxed yearly growth factors, base_w and base_wt (L,).
A year's figure over paths is a percentile; a rate with a zero or negative denominator is missing, never clipped. ANALYSIS ONLY."""
import numpy as np

QS = (10, 50, 90)
WINDOWS = ((1, 30), (31, 100), (101, 300))
TOPS = (1, 10)
BREACH = 0.01                                                                       # % of GDP: the studies' shortfall threshold, for the depth and spell measures


def pct(v, q):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return float(np.percentile(v, q)) if v.size else float('nan')


def spread(out, name, v, qs=QS):
    for q in qs:
        out[f'{name}_p{q}'] = pct(v, q)


def div(a, b):
    """a / b, missing where b is not positive."""
    with np.errstate(divide='ignore', invalid='ignore'):
        return np.where(b > 0, a / np.where(b > 0, b, 1.0), np.nan)


def wpct(v, w, qs=QS):
    """Weighted percentiles (linear on the cumulative mid-points, 442c's `wquantile`), NaN dropped."""
    v, w = np.asarray(v, float).ravel(), np.asarray(w, float).ravel()
    ok = np.isfinite(v) & (w > 0)
    if not ok.any():
        return [float('nan')] * len(qs)
    v, w = v[ok], w[ok]
    o = np.argsort(v, kind='stable')
    v, w = v[o], w[o]
    c = (np.cumsum(w) - 0.5 * w) / w.sum()
    return [float(np.interp(q / 100.0, c, v)) for q in qs]


def top_share(W, wt, top):
    """Share of total wealth held by the richest `top` percent of households, per path: W (L, P) wealth a line's household, wt (L,) its weight. The line the cut falls in is split pro rata."""
    W = np.asarray(W, float)
    o = np.argsort(-W, axis=0, kind='stable')
    s = np.take_along_axis(W, o, axis=0)
    w = np.asarray(wt, float)[o] / np.sum(wt)
    before = np.cumsum(w, axis=0) - w
    take = np.clip(top / 100.0 - before, 0.0, w)
    return div((take * s).sum(axis=0), (w * s).sum(axis=0))


def longest(pos):
    """Longest run of True years, per path: (T, P) -> (P,)."""
    cur, best = np.zeros(pos.shape[1]), np.zeros(pos.shape[1])
    for row in pos:
        cur = (cur + 1.0) * row
        best = np.maximum(best, cur)
    return best


def funding(r, years, short):
    """R6 and R11: the funding mix M1a + M1b + M1c - M1d = M1, % of GDP, by year; the identity residual.
    The model's M1c (core/revenue.py:574) credits the whole fund with the long fund's return, but under 495c S earns `short` (% real, flat; core/waterfall.py:234). `s_gap` is the difference on the year before's S, % of GDP:
    M1c and M1 less `s_gap` are what was paid out of what the fund did earn (M1c_own, M1_own). Missing in year 1 (no S before it)."""
    parts = {k: np.broadcast_to(np.asarray(r[k], float), np.asarray(r['gdp']).shape) for k in ('M1a', 'M1b', 'M1c', 'M1d', 'M1')}
    row = dict(identity_residual_max=float(np.max(np.abs(parts['M1a'] + parts['M1b'] + parts['M1c'] - parts['M1d'] - parts['M1']))))
    gdp, f = np.asarray(r['gdp'], float), r['fund']
    gap = np.full(gdp.shape, np.nan)
    gap[1:] = 100.0 * np.asarray(f['S_short'], float)[:-1] * (np.asarray(f['rr'], float)[1:] - short / 100.0) / gdp[1:]
    parts.update(s_gap=gap, M1c_own=parts['M1c'] - gap, M1_own=parts['M1'] - gap)
    ser = {y: {} for y in years}
    for y in years:
        for k, v in parts.items():
            spread(ser[y], k, v[y - 1])
    for lo, hi in WINDOWS:
        if hi <= parts['M1'].shape[0]:
            for k, v in parts.items():
                spread(row, f'{k}_mean_y{lo}_{hi}', v[max(lo, 2) - 1:hi].mean(axis=0))                      # year 2 on: the S gap has no year 1
    return row, ser


def stability(r, g, years):
    """R7: receipts volatility and its co-movement with the market return, the fund's largest fall from its running peak and its years of negative income, the depth and length of the shortfall."""
    gdp, f = np.asarray(r['gdp'], float), r['fund']
    rec = np.asarray(r['M1a'], float) + np.broadcast_to(np.asarray(r['M1b'], float), gdp.shape)
    d = np.diff(rec, axis=0)
    row = {}
    spread(row, 'receipts_change_pct_gdp', d)
    spread(row, 'receipts_change_sd', d.std(axis=0))
    x, y = np.asarray(g, float)[1:] - np.asarray(g, float)[1:].mean(axis=0), d - d.mean(axis=0)
    den = np.sqrt((x * x).sum(axis=0) * (y * y).sum(axis=0))
    spread(row, 'receipts_return_corr', div((x * y).sum(axis=0), den))
    stock = np.asarray(f['stock'], float)
    s = 100.0 * stock / gdp
    spread(row, 'fund_drawdown_share_of_peak', (1.0 - div(stock, np.maximum.accumulate(stock, axis=0))).max(axis=0) * 100.0)
    spread(row, 'fund_drawdown_pct_gdp', (np.maximum.accumulate(s, axis=0) - s).max(axis=0))
    prev = np.vstack([stock[:1] * 0.0, stock[:-1]])
    spread(row, 'fund_negative_income_years', (np.asarray(f['rr'], float) * prev < 0).sum(axis=0))
    short = 100.0 * np.asarray(f['unmet'], float) / gdp
    spread(row, 'shortfall_area_pct_gdp_years', short.sum(axis=0))
    spread(row, 'shortfall_longest_spell_years', longest(short > BREACH))
    return row, {y: {} for y in years}


def payers(fl, years):
    """R8: in life (the death part left out), the weighted share of household-years whose net payment exceeds income, or liquid assets; the share of households paying by year."""
    net, death, w0, wt = fl['net'], fl['death'], fl['w0'], np.asarray(fl['wt'], float)
    T, _, P = net.shape
    inc, liq = np.asarray(fl['income'], float), np.asarray(fl['liq_share'], float)
    over_inc, over_liq, pay_n, ever_inc = np.zeros(P), np.zeros(P), np.zeros(P), np.zeros(P, bool)
    ser = {y: {} for y in years}
    for t in range(T):
        life = net[t] - death[t]
        pay = life > 0
        share = wt @ pay / wt.sum()
        hit = pay & (life > inc[:, None] * fl['idx'][t][None, :])
        over_inc += wt @ hit
        over_liq += wt @ (pay & (life > liq[:, None] * w0[t]))
        pay_n += wt @ pay
        ever_inc |= hit.any(axis=0)
        if t + 1 in ser:
            spread(ser[t + 1], 'paying_households_pct', 100.0 * share)
    row = dict(paths_any_payment_over_income_pct=100.0 * float(ever_inc.mean()))
    spread(row, 'paying_years_over_income_pct', 100.0 * div(over_inc, pay_n))
    spread(row, 'paying_years_over_liquid_pct', 100.0 * div(over_liq, pay_n))
    spread(row, 'paying_nothing_y1_pct', 100.0 * (1.0 - wt @ ((net[0] - death[0]) > 0) / wt.sum()))
    return row, ser


def equity(fl, free, base_w, base_wt, years):
    """R9: the effective rate (net WDT over start-of-year wealth, % a year) by wealth band; the top 1% and 10% share of wealth with and without the tax; the refund to those refunded in the year over the fall in their net worth (a refund follows a fall, so the change itself is negative) and over their income."""
    net, w0, wt = fl['net'], fl['w0'], np.asarray(fl['wt'], float)
    T, N, P = net.shape
    band = np.array([str(b) if b else 'none' for b in fl['band']])
    L = len(base_w)
    grown = np.cumprod(np.concatenate([np.ones((1, L, P)), np.asarray(free, float)[:T - 1]]), axis=0) * np.asarray(base_w, float)[None, :, None]
    ser = {y: {} for y in years}
    for y in years:
        t, s = y - 1, ser[y]
        for b in sorted(set(band)):
            m = band == b
            spread(s, f'eff_rate_pct_{b}', 100.0 * div(wt[m] @ net[t, m], wt[m] @ w0[t, m]))
        for top in TOPS:
            spread(s, f'top{top}_share_taxed', top_share(w0[t], wt, top))
            spread(s, f'top{top}_share_untaxed', top_share(grown[t], base_wt, top))
        if y < T:
            chg = w0[t + 1] - w0[t] + net[t]
            back = np.maximum(-net[t], 0.0)
            income = np.asarray(fl['income'], float)[:, None] * fl['idx'][t][None, :]
            w = np.broadcast_to(wt[:, None], back.shape) * (back > 0)
            for name, den in (('refund_over_net_worth_fall_pct', -chg), ('refund_over_income_pct', income)):
                for q, v in zip(QS, wpct(100.0 * div(back, den), w)):
                    s[f'{name}_p{q}'] = v
    return {}, ser


def burden(fl):
    """The burden pair over a window, per line and path, pooled by weight: net WDT paid (refunds negative, deaths in) over the window's mean start-of-year wealth (wealth-tax equivalent), and over the change in net worth before the tax (income-tax equivalent; missing where not positive). Cumulative over the window, not yearly (473c)."""
    net, w0, wt = fl['net'], fl['w0'], np.asarray(fl['wt'], float)
    T, N, P = net.shape
    rich = np.array([str(b).startswith('RL') for b in fl['labels']])
    row = {}
    for lo, hi in WINDOWS:
        if hi > T:
            continue
        paid = net[lo - 1:hi].sum(axis=0)
        mean = w0[lo - 1:hi].mean(axis=0)
        nxt = w0[lo:hi + 1] if hi < T else None
        chg = (nxt - w0[lo - 1:hi] + net[lo - 1:hi]).sum(axis=0) if nxt is not None else (w0[lo:hi] - w0[lo - 1:hi - 1] + net[lo - 1:hi - 1]).sum(axis=0)
        for tag, v in (('burden_wealth', 100.0 * div(paid, mean)), ('burden_income', 100.0 * div(paid if nxt is not None else net[lo - 1:hi - 1].sum(axis=0), chg))):
            for group, m in (('deciles', ~rich), ('rich', rich)):
                w = np.broadcast_to(wt[m][:, None], v[m].shape)
                for q, val in zip(QS, wpct(v[m], w)):
                    row[f'{tag}_{group}_pct_y{lo}_{hi}_p{q}'] = val
                row[f'{tag}_{group}_missing_y{lo}_{hi}'] = float((w * ~np.isfinite(v[m])).sum() / w.sum())
    return row


def baselines(r, run, fl, free, base_w, base_wt, gdp0, years):
    """475c's baselines (results/475c-behaviour-design/design.md section 2). A1: wealth by band and in total, % of GDP, taxed and untaxed: start-of-year wealth over the year before's GDP (year 1: `gdp0`), revenue.follow's convention.
    A2: per band, net WDT over wealth in life (the death part out), % a year, by year and as each path's mean over the windows. A3: gross payments and gross refunds, % of GDP, and the fund's net purchases, % of GDP:
    the closing stock less the year before's stock with its return (positive: the fund buys); missing in year 1, which has no closing stock before it."""
    net, death, w0, wt = fl['net'], fl['death'], fl['w0'], np.asarray(fl['wt'], float)
    gdp, f = np.asarray(r['gdp'], float), r['fund']
    T, N, P = net.shape
    L = len(base_w)
    band = np.array([str(b) if b else 'none' for b in fl['band']])
    free_band = np.array([band[i] for i in range(L)])                                  # lines are block-major: the first block carries each line's band
    grown = np.cumprod(np.concatenate([np.ones((1, L, P)), np.asarray(free, float)[:T - 1]]), axis=0) * np.asarray(base_w, float)[None, :, None]
    before = np.vstack([np.full((1, P), float(gdp0)), gdp[:-1]])
    names = sorted(set(band))
    life = {b: np.zeros((T, P)) for b in names}
    ser = {y: {} for y in years}
    for t in range(T):
        for b in names:
            m = band == b
            life[b][t] = 100.0 * div(wt[m] @ (net[t, m] - death[t, m]), wt[m] @ w0[t, m])
        y = t + 1
        if y in ser:
            s = ser[y]
            for b in names + ['total']:
                m = np.ones(N, bool) if b == 'total' else band == b
                mu = np.ones(L, bool) if b == 'total' else free_band == b
                spread(s, f'wealth_pct_gdp_taxed_{b}', 100.0 * fl['adults_k'] * (wt[m] @ w0[t, m]) / before[t])
                spread(s, f'wealth_pct_gdp_untaxed_{b}', 100.0 * fl['adults_k'] * (np.asarray(base_wt, float)[mu] @ grown[t, mu]) / before[t])
            for b in names:
                spread(s, f'eff_rate_inlife_pct_{b}', life[b][t])
    row = {}
    for lo, hi in WINDOWS:
        if hi <= T:
            for b in names:
                v = life[b][lo - 1:hi]
                ok = np.isfinite(v)
                spread(row, f'eff_rate_inlife_pct_{b}_mean_y{lo}_{hi}', div(np.where(ok, v, 0.0).sum(axis=0), ok.sum(axis=0)))
    stock, rr = np.asarray(f['stock'], float), np.asarray(f['rr'], float)
    bought = np.full((T, P), np.nan)
    bought[1:] = stock[1:] - stock[:-1] * (1.0 + rr[1:])
    paid = sum(np.asarray(run[k], float) for k in ('tax', 'death_tax', 'heir', 'death_B', 'death_D') if k in run)
    flows = dict(gross_payments=paid, gross_refunds=-np.asarray(run['refund'], float), fund_net_purchases=bought)
    for y in years:
        for k, v in flows.items():
            spread(ser[y], f'{k}_pct_gdp', 100.0 * v[y - 1] / gdp[y - 1], (50, 90, 99))
    return row, ser


def assumptions(run, years):
    """R10a: the walk's own yearly totals, billions: tax assessed on gains, cash from assessments, refunds, the death and heir parts, and the lien balance. The ratio of realised to legislated receipts is the cash over the assessed: with no behaviour in the model it differs from 1 only by timing (liens) and settlement."""
    ser = {y: {} for y in years}
    keys = [k for k in ('assessed', 'tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D', 'pl_bal', 'pl_wo') if k in run]
    tot = {k: np.asarray(run[k], float).sum(axis=0) for k in keys}
    row = {}
    for k in keys:
        spread(row, f'sum_{k}_bn', tot[k])
    cash = sum(np.asarray(run[k], float) for k in ('tax', 'death_tax', 'heir', 'death_B', 'death_D') if k in run)
    ass = np.asarray(run['assessed'], float)
    spread(row, 'cash_over_assessed', div(cash.sum(axis=0), ass.sum(axis=0)))
    for lo, hi in WINDOWS:                                                             # the last year holds the terminal settlement, so it is left out; billions grow, so a whole-run ratio is set by the late years
        if hi <= cash.shape[0]:
            sl = slice(lo - 1, min(hi, cash.shape[0] - 1))
            spread(row, f'cash_over_assessed_y{lo}_{hi}', div(cash[sl].sum(axis=0), ass[sl].sum(axis=0)))
    for y in years:
        for k in keys:
            spread(ser[y], f'{k}_bn', np.asarray(run[k], float)[y - 1], (50,))
    return row, ser


def read(r, run, fl, g, free, base_w, base_wt, gdp0, short, years):
    """All the measures of one walk: (row, {year: entries})."""
    row, ser = {}, {y: {} for y in years}
    for got in (funding(r, years, short), stability(r, g, years), payers(fl, years), equity(fl, free, base_w, base_wt, years), baselines(r, run, fl, free, base_w, base_wt, gdp0, years), assumptions(run, years)):
        row.update(got[0])
        for y in years:
            ser[y].update(got[1][y])
    row.update(burden(fl))
    return row, ser


def selftest():
    """Toy values by hand: run at the start of every job."""
    W = np.array([[90.0], [10.0]])
    assert abs(float(top_share(W, [0.1, 0.9], 10)[0]) - 0.5) < 1e-12                  # 0.1 x 90 = 9 of 18
    assert abs(float(top_share(W, [0.1, 0.9], 1)[0]) - 0.05) < 1e-12
    assert longest(np.array([[1], [1], [0], [1]], bool))[0] == 2
    z = np.zeros((2, 1))
    q = funding(dict(gdp=np.full((2, 1), 100.0), M1a=z, M1b=z, M1c=z, M1d=z, M1=z, fund=dict(S_short=np.full((2, 1), 10.0), rr=np.full((2, 1), 0.05))), [2], 1.0)[1]
    assert abs(q[2]['s_gap_p50'] - 0.4) < 1e-12 and abs(q[2]['M1c_own_p50'] + 0.4) < 1e-12
    a = baselines(dict(gdp=np.full((2, 1), 200.0), fund=dict(stock=np.array([[10.0], [13.0]]), rr=np.array([[0.0], [0.1]]))), dict(tax=np.full((2, 1), 4.0), refund=np.full((2, 1), -2.0)),
                  dict(net=np.full((2, 1, 1), 3.0), death=np.full((2, 1, 1), 1.0), w0=np.full((2, 1, 1), 100.0), wt=np.array([1.0]), band=['D1'], adults_k=1.0), np.ones((2, 1, 1)), [100.0], [1.0], 100.0, [1, 2])[1]
    assert abs(a[1]['wealth_pct_gdp_taxed_total_p50'] - 100.0) < 1e-9 and abs(a[2]['wealth_pct_gdp_untaxed_D1_p50'] - 50.0) < 1e-9
    assert abs(a[2]['eff_rate_inlife_pct_D1_p50'] - 2.0) < 1e-9 and abs(a[2]['fund_net_purchases_pct_gdp_p50'] - 1.0) < 1e-9 and abs(a[2]['gross_refunds_pct_gdp_p50'] - 1.0) < 1e-9
    fl = dict(net=np.full((31, 1, 1), 1.0), death=np.zeros((31, 1, 1)), w0=np.arange(100.0, 131.0).reshape(31, 1, 1), wt=np.array([1.0]), labels=['D1'])
    b = burden(fl)
    assert abs(b['burden_wealth_deciles_pct_y1_30_p50'] - 100.0 * 30 / 114.5) < 1e-9
    assert abs(b['burden_income_deciles_pct_y1_30_p50'] - 50.0) < 1e-9                # 30 over (30 of wealth change + 30 paid)

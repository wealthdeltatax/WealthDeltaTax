"""Brief 426c (model-specs/fund-size-rule.md): the fund's size from four actuarial questions, read off the model's own records. numpy only; nothing runs at import.

The target of year t on a path, in pounds, from the year's records and the cross-path distribution of the returns and refund claims:
   a  accrued refund provisions  = SETTLE x the year's refund claims + the refunds still unpaid      (the model settles in the year; SETTLE is an assumed half-year settlement lag)
   b  12-month liquidity         = (1 + BUFFER) x (the year's refund claims + operating costs + planned draw)      (this year's flows stand for next year's; BUFFER a timing margin)
   c  joint-stress capital       = the refund-claims shock + lam x T     lam the 1-in-n loss of a fund over h years, the shock the 1-in-n h-year refund claims above their median (both from the paths' own draws)
   d  replacement commitment     = max(D - take, 0) / max(r - g, RG_MIN)      the replaced revenue the year's receipts do not carry, valued as a perpetuity at the median return less growth
   T = (a + b + shock + share x d) / (1 - lam), so that a + b + c + share x d = T (c holds the shock and the loss on T itself); `share` is the lever `commit_share`.
The constants are not levers (426c: no new inputs); each is a simplification, stated in the spec."""
import numpy as np

SETTLE, BUFFER, LAM_MAX, RG_MIN = 0.5, 0.25, 0.9, 0.01
BASES = ('full', 'incremental', 'as_built')


def setting(levers):
    """None for `fund_size_rule` off; dict(n, h, share, basis) for on: `fund_size_confidence` n (a 1-in-n event, above 1), `fund_size_horizon` h (whole years from 1), `commit_share` in [0, 1], `commit_basis` (426c S3, no default): `full` the commitment d of the whole planned schedule from launch, `incremental` d of the revenue replaced so far with a release that keeps the next step's commitment free, `as_built` the first reading (d of the revenue replaced so far, no guard; kept to explain the first S3). ValueError otherwise."""
    v = levers.get('fund_size_rule', 'off')
    if v not in ('off', 'on'):
        raise ValueError(f'fund_size_rule is off or on: {v!r}')
    if v == 'off':
        return None
    got = lambda k, d: d if levers.get(k, 'off') == 'off' else levers[k]                 # levers.json holds 'off' for a value not set
    basis = levers.get('commit_basis', 'off')
    if basis not in BASES:
        raise ValueError(f'fund_size_rule needs commit_basis, one of {BASES} (no default; both bases are arms): {basis!r}')
    n, h, s = got('fund_size_confidence', 20), got('fund_size_horizon', 1), got('commit_share', 0.5)
    num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool)
    if not (num(n) and n > 1 and isinstance(h, int) and not isinstance(h, bool) and h >= 1 and num(s) and 0 <= s <= 1):
        raise ValueError(f'fund_size_confidence is above 1, fund_size_horizon a whole number from 1, commit_share in [0, 1]: {n!r}, {h!r}, {s!r}')
    return dict(n=float(n), h=int(h), share=float(s), basis=basis)


def stress(r, ref, gdp, n, h):
    """(lam, shock, rg) by year, each (T,): lam the 1-in-n loss share of a fund held h years from the year, shock the 1-in-n refund claims of those years above their median, in units of the year's GDP, rg the median return less median
    growth. `r`, `ref`, `gdp` are (T, P); a window that runs past the horizon is cut there."""
    r, ref, gdp = (np.asarray(v, float) for v in (r, ref, gdp))
    T = r.shape[0]
    cp, cs = np.cumprod(1.0 + r, axis=0), np.cumsum(ref, axis=0)
    q = 1.0 - 1.0 / n
    lam, shock, rg = np.zeros(T), np.zeros(T), np.zeros(T)
    for t in range(T):
        u = min(t + h, T - 1)
        y = (cs[u] - cs[t]) / np.maximum(gdp[t], 1e-300)
        lam[t] = min(float(np.quantile(np.maximum(1.0 - cp[u] / cp[t], 0.0), q)), LAM_MAX)
        shock[t] = float(np.quantile(y, q) - np.median(y))
        g = gdp[min(t + 1, T - 1)] / gdp[t] - 1.0 if T > 1 else np.zeros(r.shape[1])
        rg[t] = max(float(np.median(r[t]) - np.median(g)), RG_MIN)
    return lam, shock, rg


def terms(ref, unpaid, cost, planned, D, take, gdp, lam, shock, rg, share):
    """The four terms and the target for arrays of one shape (a path or all), pounds: dict(a, b, c, d, T), with a + b + c + share x d = T."""
    a = SETTLE * ref + unpaid
    b = (1.0 + BUFFER) * (ref + cost + planned)
    d = np.maximum(D - take, 0.0) / rg
    T = (a + b + shock * gdp + share * d) / (1.0 - lam)
    return dict(a=a, b=b, c=T - a - b - share * d, d=d, T=T)


def hook(fcap, r, ref, gdp, T, P):
    """420c form, release phase before the fund cap: (t, y) -> dict(ceil), the L the year may keep (T less S, never below L*), which `replacement.cap_hook` releases above. None unless `fcap` carries `size` (cap_setting). `y` holds rec, S, U, Uo, cost, planned, D
    (the year's costs, planned draw and replaced revenue); the year's refund claims are `ref` and the stress comes from the paths' own `r`, `ref`, `gdp`. `.out()` records a, b, c, d (share x d) and T, (T, P), pounds."""
    if not fcap or not fcap.get('size'):
        return None
    s, G = fcap['size'], np.asarray(gdp, float)
    lam, shock, rg = stress(r, ref, G, s['n'], s['h'])
    rec = {k: np.zeros((T, P)) for k in ('size_a', 'size_b', 'size_c', 'size_d', 'size_T')}

    def year(t, y):
        full = getattr(y.council, 'full_demand', None)                                       # `full`: the revenue replaced when the whole schedule is done (no council: D)
        tm = terms(ref[t], y.U + y.Uo, y.cost, y.planned, full(t) if full and s['basis'] == 'full' else y.D, np.maximum(y.rec[t] - ref[t], 0.0), G[t], lam[t], shock[t], rg[t], s['share'])
        for k, v in zip(rec, (tm['a'], tm['b'], tm['c'], s['share'] * tm['d'], tm['T'])):
            rec[k][t] = v
        keep = s['share'] * np.maximum(getattr(y.council, 'delta', 0.0), 0.0) / rg[t] if s['basis'] == 'incremental' else 0.0     # `incremental`: the next step's commitment stays in the fund
        return dict(ceil=np.maximum(tm['T'] + keep - y.S, y.Lt))                             # never below L*, as fund_cap (a multiple from 1)
    year.name, year.at, year.out = 'fund_size', 'release', lambda: rec
    return year


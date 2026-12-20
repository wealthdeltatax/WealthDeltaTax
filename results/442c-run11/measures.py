"""442c: the pure measures of run 11 (no model import, so a test can run them on a toy): the fund-size record (R3), the weighted quantile and the burden statistics (R1), the pairing key against run 10 and the digit comparison."""
import numpy as np

FYEARS = (30, 50, 100, 200, 300)
MULTS = (1.0, 1.5, 2.0, 3.0)                    # the break-even fund F*: the share of paths with the fund above k times F*
GDPS = (100.0, 200.0, 300.0, 500.0)             # and above these shares of GDP (100 = one times GDP)
QS = (10, 25, 50, 75, 90, 99)
IDN_MIN = 1e-6                                  # F* below this (in % of GDP) is zero: any positive fund is above every multiple of it (436c's rule, written out)


def pq(v, p):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return float(np.percentile(v, p)) if v.size else float('nan')


def identity(D, m1a, m1b, rg):
    """F* (% of GDP) by year and path: max(D - (M1a + M1b), 0) / max(rg - 0.002, RG_MIN), as 436c (`results/fund-rules/run.py`, `extra`). D, m1a, m1b are (T, P) in % of GDP, rg is (T,) the year's median return less growth, already floored by the caller's RG_MIN."""
    D, m1a, m1b, rg = (np.asarray(x, float) for x in (D, m1a, m1b, rg))
    return np.maximum(D - (m1a + m1b), 0.0) / np.maximum(rg - 0.002, 0.01)[:, None]


def fund_record(stock, gdp, idn):
    """R3: the fund as a share of GDP and as a multiple of F* at years 30, 50, 100, 200, 300 and at each path's peak. stock, gdp, idn are (T, P) (idn in % of GDP). Returns (row, arrays): row has the 5th, 50th and 95th percentiles of the fund (% GDP), of F* and of the multiple (paths with F* above IDN_MIN),
    and the share of paths above k times F* and above each GDP share; arrays are (6, P) float32 for the fund and F*, in the order of `labels`. No threshold is chosen here and none enters a success flag."""
    stock, gdp, idn = (np.asarray(x, float) for x in (stock, gdp, idn))
    T, P = gdp.shape
    s_all = 100.0 * stock / gdp
    labels = [y for y in FYEARS if y <= T] + ['peak']
    S, I = [], []
    py = s_all.argmax(axis=0)
    for lab in labels:
        if lab == 'peak':
            S.append(s_all.max(axis=0))
            I.append(idn[py, np.arange(P)])
        else:
            S.append(s_all[lab - 1])
            I.append(idn[lab - 1])
    row = {}
    for lab, s, i in zip(labels, S, I):
        t = f'y{lab}' if lab != 'peak' else 'peak'
        mult = np.where(i > IDN_MIN, s / np.where(i > IDN_MIN, i, 1.0), np.nan)
        for p in (5, 50, 95):
            row[f'r3_fund_gdp_p{p}_{t}'], row[f'r3_fstar_gdp_p{p}_{t}'], row[f'r3_mult_p{p}_{t}'] = pq(s, p), pq(i, p), pq(mult, p)
        row[f'r3_fstar_zero_pct_{t}'] = 100.0 * float((i <= IDN_MIN).mean())
        for k in MULTS:
            row[f'r3_gt_{k:g}xFstar_pct_{t}'] = 100.0 * float((s > k * i).mean())
        for g in GDPS:
            row[f'r3_gt_{g:g}pctgdp_pct_{t}'] = 100.0 * float((s > g).mean())
    row['r3_peak_year_p50'] = float(np.median(py + 1))
    return row, dict(r3_fund=np.array(S, np.float32), r3_fstar=np.array(I, np.float32), r3_labels=np.array([str(x) for x in labels]))


def wquantile(v, w, qs=QS):
    """Weighted percentiles (the weight is a mass at each value; linear on the cumulative mid-points), NaN values dropped. Returns a list in the order of qs; NaN when nothing is left."""
    v, w = np.asarray(v, float).ravel(), np.asarray(w, float).ravel()
    ok = np.isfinite(v) & (w > 0)
    if not ok.any():
        return [float('nan')] * len(qs)
    v, w = v[ok], w[ok]
    o = np.argsort(v, kind='stable')
    v, w = v[o], w[o]
    c = (np.cumsum(w) - 0.5 * w) / w.sum()
    return [float(np.interp(q / 100.0, c, v)) for q in qs]


def burden_stats(net, death, w0, income, idx, years=(10, 30, 100)):
    """R1's per-line series. net, death, w0 are (T, N, P) (net WDT paid with refunds negative, the part a death triggers, start-of-year total wealth), income (N,) and idx (T, P) the income index. Returns {stat: (N, P)} in percent: the annual net cash over start-of-year wealth at the given years, the
    multi-year means (years 1 to 30 and 31 to 100) of the net, the gross assessed (the positive part of the year's net, before refunds), the refunds (the negative part, sign dropped) and the in-life net (the death part left out) over wealth, and the net over gross income. A year with no wealth is
    left out of a mean (NaN)."""
    net, death, w0 = (np.asarray(x, float) for x in (net, death, w0))
    T = net.shape[0]
    with np.errstate(divide='ignore', invalid='ignore'):
        pos = w0 > 0
        inc = np.asarray(income, float)[None, :, None] * np.asarray(idx, float)[:, None, :]
        r = lambda x: np.where(pos, 100.0 * x / np.where(pos, w0, 1.0), np.nan)
        ri = lambda x: np.where(inc > 0, 100.0 * x / np.where(inc > 0, inc, 1.0), np.nan)
        nw, gw, fw, lw, ni = r(net), r(np.maximum(net, 0.0)), r(np.maximum(-net, 0.0)), r(net - death), ri(net)
    out = {}
    for y in years:
        if y <= T:
            out[f'net_wealth_y{y}'] = nw[y - 1]
    for lo, hi in ((1, 30), (31, 100)):
        if hi <= T:
            s = slice(lo - 1, hi)
            for name, a in (('net_wealth', nw), ('gross_wealth', gw), ('refund_wealth', fw), ('life_wealth', lw), ('net_income', ni)):
                out[f'{name}_m{lo}_{hi}'] = _nanmean0(a[s])
    return out


def _nanmean0(a):
    n = np.isfinite(a).sum(axis=0)
    return np.where(n > 0, np.nansum(np.where(np.isfinite(a), a, 0.0), axis=0) / np.maximum(n, 1), np.nan)


def r1_rows(stats, wt, band, kept, meta, qs=QS, line=None):
    """Long rows of R1: for each group (all lines, and each wealth line's band) and each filter (all paths, the paths that kept the success filter), the weighted percentiles of each stat across the lines (weight wt, per line) and paths. stats is {name: (N, P)}, wt (N,), band (N,) labels,
    kept (P,) bool. These are lines of the household arm weighted by adults, NOT individual payers: the model has one household a line and the within-line spread is not modelled."""
    wt, band, kept = np.asarray(wt, float), np.asarray(band).astype(str), np.asarray(kept, bool)
    band = np.where(band == '', 'D1-3', band)                                            # the pack's bands D1 to D3 carry no band label in the walk
    rows = []
    groups = [('all', np.ones(len(band), bool))] + [(b, band == b) for b in dict.fromkeys(band.tolist())]
    if line is not None:
        line = np.asarray(line).astype(str)
        groups += [(f'line {b}', line == b) for b in dict.fromkeys(line.tolist())]
    for gname, gm in groups:
        for fname, pm in (('all_paths', np.ones(len(kept), bool)), ('kept_paths', kept)):
            if not pm.any():
                continue
            for sname, a in stats.items():
                v = a[gm][:, pm]
                w = np.broadcast_to(wt[gm][:, None], v.shape)
                row = dict(meta, group=gname, filter=fname, stat=sname, lines=int(gm.sum()), paths=int(pm.sum()), kept_share_pct=100.0 * float(kept.mean()))
                row.update({f'p{q}': x for q, x in zip(qs, wquantile(v, w, qs))})
                rows.append(row)
    return rows


NUM_SKIP = ('seconds', 'job', 'rss_mb', 'paths_run')
KEYS = ('arm', 'sit', 'x', 'levy', 'seed', 'a', 'n', 'W', 'R', 'z', 'gross', 'req', 'rows', 'coupled', 'thr', 'p2_f', 'p2_year', 'ctl_lag')


def norm(v):
    if v is None or v == '':
        return ''
    if isinstance(v, (bool, np.bool_)):
        return str(bool(v))
    if isinstance(v, str) and v in ('True', 'False'):
        return v
    try:
        return f'{float(v):g}'
    except (TypeError, ValueError):
        return str(v)


def pair_key(row):
    return tuple(norm(row.get(k, '')) for k in KEYS)


def digit_compare(new_rows, old_rows, tol=1e-9):
    """Pair run 11's rows with run 10's by `pair_key` and compare every numeric column both have. Returns a summary: pairs, unpaired both ways, the largest relative difference overall and by arm, the columns that differ by more than tol, and the worst cell."""
    old = {pair_key(r): r for r in old_rows}
    out = dict(pairs=0, new_unpaired=0, old_unpaired=0, max_rel=0.0, by_arm={}, differing_columns={}, worst=None)
    seen = set()
    for r in new_rows:
        k = pair_key(r)
        o = old.get(k)
        if o is None:
            out['new_unpaired'] += 1
            continue
        seen.add(k)
        out['pairs'] += 1
        for c, v in r.items():
            if c in NUM_SKIP or c not in o or c in KEYS:
                continue
            try:
                a, b = float(v), float(o[c])
            except (TypeError, ValueError):
                continue
            if a != a and b != b:
                continue
            d = abs(a - b) / max(abs(a), abs(b), 1e-12) if (a == a and b == b) else float('inf')
            if d > out['by_arm'].get(r['arm'], 0.0):
                out['by_arm'][r['arm']] = d
            if d > out['max_rel']:
                out['max_rel'], out['worst'] = d, dict(key=list(k), column=c, new=a, old=b)
            if d > tol:
                out['differing_columns'][c] = out['differing_columns'].get(c, 0) + 1
    out['old_unpaired'] = len(old) - len(seen)
    return out

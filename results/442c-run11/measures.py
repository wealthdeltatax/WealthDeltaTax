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
    """F* (% of GDP) by year and path: max(D - (M1a + M1b), 0) / max(rg - 0.002, RG_MIN), as 436c (`results/436c-fund-rules/run.py`, `extra`). D, m1a, m1b are (T, P) in % of GDP, rg is (T,) the year's median return less growth, already floored by the caller's RG_MIN."""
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
            # 472c: the cumulative-period ratio (not an annual rate): 100 x the sum of the window's net (refunds negative, the death part in) over the window's mean start-of-year wealth (zero-wealth years stay in the mean); missing where the mean is 0
            mw = w0[s].mean(axis=0)
            out[f'net_cumulative_wealth_m{lo}_{hi}'] = np.where(mw > 0, 100.0 * net[s].sum(axis=0) / np.where(mw > 0, mw, 1.0), np.nan)
    return out


CUMULATIVE = ('net_cumulative_wealth_m1_30', 'net_cumulative_wealth_m31_100')


LIFE_YEARS = (1, 5, 10, 20, 30, 60, 100)


def is_denominator_stat(name):
    """473c: the statistics that belong to the denominator study (their own export file), apart from R1's and 472c's."""
    return name.startswith(('cum_', 'wealth_', 'life1_', 'net_chg_')) or name in ('net_wealth_y1', 'net_wealth_y5', 'net_wealth_y20', 'net_wealth_y60')


def death_years(n_blocks, T, G=30):
    """The death year of each phase block and the later ones below T: block i dies in year ceil((i + 1) G / n_blocks), then every G years (the walk's rule, core/burden.py). Returns {block: [years]}."""
    return {i: [int(np.ceil((i + 1) * G / n_blocks)) + G * k for k in range(T) if int(np.ceil((i + 1) * G / n_blocks)) + G * k < T] for i in range(n_blocks)}


def death_years_ok(death, n_blocks, G=30):
    """473c's structural check: every line's death part is zero outside the block's death years and the last year (the terminal settlement). Returns the count of (year, line, path) cells that break it."""
    d = np.asarray(death, float)
    T, N = d.shape[0], d.shape[1]
    L = N // n_blocks
    bad = 0
    for b, ys in death_years(n_blocks, T, G).items():
        m = np.ones(T, bool)
        m[[y - 1 for y in ys]] = False
        m[-1] = False                                                                   # the horizon's terminal settlement is in the death part too
        bad += int((np.abs(d[m][:, b * L:(b + 1) * L]) > 1e-12).sum())
    return bad


def _cr(num, den):
    """Percent, missing where the denominator is not positive."""
    with np.errstate(divide='ignore', invalid='ignore'):
        return np.where(den > 0, 100.0 * num / np.where(den > 0, den, 1.0), np.nan)


def denominator_stats(net, death, heir, assess, w0, n_blocks, G=30):
    """473c: the same payments over other denominators, per line and path (N, P), percent. net, death, heir, assess, w0 are (T, N, P); lines are block-major (N = n_blocks x lines), block i the death phase i.
    The payment kinds: `all` is net as R1 has it (death part and the heir's tax in); `own` is net less the heir's tax (the line's own: in life, the settlement of the deferred balances and the fresh assessment at death); the heir's tax is only ever shown on its own (`heir`). `settle` is death less heir and assess.
    Denominators over a window (lo, hi): `start` the wealth at the start of year lo, `mean` the mean start-of-year wealth, `end` the wealth at the start of year hi + 1, `peak` the highest start-of-year wealth in the window, `chg` the cumulative change in net worth before this tax
    (income-tax equivalent): w0[t + 1] - w0[t] + net[t], the model's own flow, so return plus saving less consumption; missing where the window total is not positive. The wealth path: `wealth_end_start` (end over start, percent) and `wealth_growth_pa` (mean annual growth, percent).
    By year: net over that year's wealth (years 1, 5, 20, 60 added to R1's 10, 30, 100) and over that year's change in net worth (missing where it is not positive). `life1_*_m{lo}_{hi}`: the first complete lifetime inside the window (the heir's years d1 + 1 to d2, both deaths d1 - 1 or later and d2 within the window; missing where none falls in it, as the whole of years 1 to 30),
    the own payments over the wealth at death (the start of year d2), over the lifetime's peak wealth and over its change in net worth; `life1_heir_start` the heir's tax at d1 over the wealth at the start of that year; `life1_wealth_end_start` the wealth at death over the wealth at the heir's start."""
    net, death, heir, assess, w0 = (np.asarray(x, float) for x in (net, death, heir, assess, w0))
    T = net.shape[0]
    own, settle, life = net - heir, death - heir - assess, net - death
    chg = w0[1:] - w0[:-1] + net[:-1]
    out = {}
    for lo, hi in ((1, 30), (31, 100)):
        if hi >= T:
            continue
        sl, k = slice(lo - 1, hi), f'm{lo}_{hi}'
        st, mean, end, peak = w0[lo - 1], w0[sl].mean(axis=0), w0[hi], w0[sl].max(axis=0)
        cg = chg[sl].sum(axis=0)
        den = dict(start=st, mean=mean, end=end, peak=peak, chg=cg)
        for d, v in den.items():
            if d != 'mean':
                out[f'cum_all_{d}_{k}'] = _cr(net[sl].sum(axis=0), v)
            out[f'cum_own_{d}_{k}'] = _cr(own[sl].sum(axis=0), v)
        for name, a in (('life', life), ('settle', settle), ('assess', assess), ('heir', heir)):
            out[f'cum_{name}_mean_{k}'] = _cr(a[sl].sum(axis=0), mean)
        out[f'wealth_end_start_{k}'] = _cr(end, st)
        with np.errstate(divide='ignore', invalid='ignore'):
            out[f'wealth_growth_pa_{k}'] = np.where((st > 0) & (end > 0), 100.0 * ((end / np.where(st > 0, st, 1.0)) ** (1.0 / (hi - lo + 1)) - 1.0), np.nan)
    for y in LIFE_YEARS:
        if y <= T:
            if y not in (10, 30, 100):
                out[f'net_wealth_y{y}'] = _cr(net[y - 1], w0[y - 1])
            if y <= T - 1:
                out[f'net_chg_y{y}'] = _cr(net[y - 1], chg[y - 1])
    L = net.shape[1] // n_blocks
    keys = ('life1_own_death_wealth', 'life1_own_peak_wealth', 'life1_own_chg', 'life1_heir_start', 'life1_wealth_end_start')
    for lo, hi in ((1, 30), (31, 100)):
        if hi >= T:
            continue
        res = {f'{q}_m{lo}_{hi}': np.full(net.shape[1:], np.nan) for q in keys}                # missing where no complete lifetime falls in the window
        for b, ys in death_years(n_blocks, T, G).items():
            ok = [j for j in range(len(ys) - 1) if ys[j] >= lo - 1 and ys[j + 1] <= hi and ys[j + 1] <= T - 1]
            if not ok:
                continue
            d1, d2, bs = ys[ok[0]], ys[ok[0] + 1], slice(b * L, (b + 1) * L)
            osum, wd, pk, cc = own[d1:d2, bs].sum(axis=0), w0[d2 - 1, bs], w0[d1:d2, bs].max(axis=0), chg[d1:d2, bs].sum(axis=0)
            for q, v in (('life1_own_death_wealth', _cr(osum, wd)), ('life1_own_peak_wealth', _cr(osum, pk)), ('life1_own_chg', _cr(osum, cc)),
                         ('life1_heir_start', _cr(heir[d1 - 1, bs], w0[d1 - 1, bs])), ('life1_wealth_end_start', _cr(wd, w0[d1, bs]))):
                res[f'{q}_m{lo}_{hi}'][bs] = v
        out.update(res)
    return out


def r1_compare(new_rows, old_rows, tol=1e-9):
    """472c's early check: pair the re-extracted R1 rows with the stored ones (arm, sit, x, seed, return, group, filter, stat) and compare every numeric column; 473c: the CUMULATIVE stats are stored now (472c) and pair like the rest. Returns pairs, new_unpaired (re-extracted old-stat rows with no stored twin), old_unpaired (stored rows of the same cells with no re-extracted twin), max_rel, differing_columns and the worst row."""
    num = ('lines', 'paths', 'kept_share_pct', 'p10', 'p25', 'p50', 'p75', 'p90', 'p99')
    key = lambda r: (str(r['arm']), str(r['sit']), float(r['x']), int(float(r['seed'])), float(r['ret']), str(r['group']), str(r['filter']), str(r['stat']))
    old = {key(r): r for r in old_rows}
    new = {key(r): r for r in new_rows}
    cells = {k[:5] for k in new}
    old_cells = {k: r for k, r in old.items() if k[:5] in cells}
    worst, bad, mx = None, {}, 0.0
    for k, r in new.items():
        o = old.get(k)
        if o is None:
            continue
        for c in num:
            a, b = float(r[c]), float(o[c])
            if a != a and b != b:
                continue
            rel = float('inf') if (a != a) != (b != b) else abs(a - b) / max(abs(b), 1e-12) if abs(a - b) > 0 else 0.0
            if rel > tol:
                bad[c] = bad.get(c, 0) + 1
            if rel > mx:
                mx, worst = rel, dict(key=list(k), column=c, new=a, old=b)
    return dict(pairs=sum(1 for k in new if k in old), new_unpaired=sum(1 for k in new if k not in old), old_unpaired=sum(1 for k in old_cells if k not in new), max_rel=mx, differing_columns=bad, worst=worst)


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
        return repr(float(v))                      # exact: `:g` kept six figures, so seeds 20261118 and 20261201 both became 2.02612e+07 and the digit check paired a seed with another seed's row (found at the first digit run)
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


# ---------------------------------------------------------------- R5: the chart series (tidy long, P10 P50 P90 per year, pooled over a cell's seeds)
SER_YEARS = tuple(range(1, 101)) + tuple(range(105, 301, 5))     # the model's year y is array row y - 1; the model has no year 0 (its first year is year 1), so the brief's year 0 is not written
SER_LEVELS = tuple(range(5, 16)) + tuple(range(45, 56)) + tuple(range(85, 96))   # per-seed percentile levels kept around the three reported ones: a job cannot hand its paths on, so the pooled P10, P50, P90 are read from these (an approximation, see `pool_sketches`)
SER_P = (10, 50, 90)
BREACH = 0.01                                                    # % of GDP of unmet replacement in a year: 288c's materiality tier, as `fail_pct` (results/364c-proactive-council/run.py)
# quantity -> (unit, source array, how). `f` is raw.r['fund'] (the waterfall's view), `r` raw.r, `hk` the replacement hook, idn the 436c identity from `combined`.
QUANTITIES = {
    'fund': ('% of GDP', "f['stock'] (S + L) / gdp", 'p'),
    'refund_reserve_S': ('% of GDP', "f['S_short'] (the short reserve; f['S'] is the whole stock in the view) / gdp", 'p'),
    'replacement_commitment_L': ('% of GDP', "f['L'] / gdp", 'p'),
    'breakeven_fund_Fstar': ('% of GDP', "idn = max(D - (M1a + M1b), 0) / max(rg - 0.002, 0.01), r['M1d'] for D (the 436c identity, as `combined2`)", 'p'),
    'receipts': ('% of GDP', "r['M1a'] + r['M1b'] (the WDT and the levy, net of refunds as the model reports them)", 'p'),
    'refunds_due': ('% of GDP', "f['due'] / gdp (the refunds due in the year)", 'p'),
    'refunds_paid': ('% of GDP', "(f['paidS'] + f['paidL']) / gdp (paid by the fund)", 'p'),
    'refunds_paid_cumulative': ('% of GDP-years', "cumulative sum over years of 100 (f['paidS'] + f['paidL']) / gdp", 'p'),
    'nine_replaced_share_of_revenue': ('% of the nine taxes\' base revenue', 'hk.phi_group(None) (T, P) x 100', 'p'),
    'nine_replaced_gdp': ('% of GDP', "r['M1d'] (D_t / GDP_t, forgone receipts)", 'p'),
    'gap_unmet': ('% of GDP', "f['unmet'] / gdp (replaced revenue not raised)", 'p'),
    'treasury_draw': ('% of GDP', "f['gov_draw'] / gdp (the backstop's draw; 0 when the cell has no backstop regime)", 'p'),
    'block_share': ('% of households', "hl.extract(...)['series']['bloc'] x 100 (support.bloc); ONLY on the cells run 10 extracts: arms U, C and CHK_pay at paces 10, 30, 100 (the extract costs about two thirds of a cell)", 'p'),
    'breach_cumulative': ('% of paths', "first year with f['unmet'] / gdp above BREACH = 0.01 % of GDP; the share of paths whose first breach is at or before the year (one value: in the p50 column, p10 and p90 empty)", 'b'),
}
TAX_QUANTITY = 'replaced_share_'                                 # + the tax name: hk.PHI[:, i, :] x 100, the nine taxes, % of the tax's base revenue


def ser_arrays(r, f, hk, idn, gdp, bloc=None):
    """R5: the (T, P) arrays of every quantity named in QUANTITIES (and the nine taxes), as percentages, each from the one source named there. Returns ({name: (T, P)}, first breach year (P,)); nothing here changes a model number."""
    g = lambda k: np.asarray(f[k], float)
    gdp = np.asarray(gdp, float)
    pct = lambda k: 100.0 * g(k) / gdp
    out = dict(fund=pct('stock'), refund_reserve_S=pct('S_short'), replacement_commitment_L=pct('L'), breakeven_fund_Fstar=np.asarray(idn, float),
               receipts=np.asarray(r['M1a'], float) + np.asarray(r['M1b'], float), refunds_due=pct('due'), refunds_paid=100.0 * (g('paidS') + g('paidL')) / gdp)
    out['refunds_paid_cumulative'] = np.cumsum(out['refunds_paid'], axis=0)
    out['nine_replaced_share_of_revenue'] = 100.0 * np.asarray(hk.phi_group(None), float)
    out['nine_replaced_gdp'] = np.asarray(r['M1d'], float)
    out['gap_unmet'] = pct('unmet')
    out['treasury_draw'] = pct('gov_draw') if 'gov_draw' in f else np.zeros_like(gdp)
    if bloc is not None:
        out['block_share'] = 100.0 * np.asarray(bloc, float)
    for i, k in enumerate(list(hk.names)[:9]):
        out[TAX_QUANTITY + str(k)] = 100.0 * np.asarray(hk.PHI, float)[:, i, :]
    br = out['gap_unmet'] > BREACH
    return out, np.where(br.any(axis=0), br.argmax(axis=0) + 1, 0)


def sketch(a, years=SER_YEARS, levels=SER_LEVELS):
    """(Y, len(levels)) float32: the per-year percentile levels of a (T, P) array read at the series years (year y is row y - 1; a year past the horizon is dropped by the caller)."""
    rows = [y - 1 for y in years if y <= a.shape[0]]
    v = np.asarray(a, float)[rows]
    return np.nanpercentile(v, levels, axis=1).T.astype(np.float32)


def breach_curve(first, years=SER_YEARS):
    """(Y,) the share of paths (percent) whose first breach is at or before each year."""
    first = np.asarray(first)
    return np.array([100.0 * float(((first > 0) & (first <= y)).mean()) for y in years], np.float32)


def pool_sketches(sk, ps=SER_P, levels=SER_LEVELS):
    """The P10, P50, P90 of the equal-weight mixture of several seeds' paths, from each seed's sketch `sk` (list of (Y, L)): the value v at which the mean of the seeds' CDFs is p/100, each CDF read by linear interpolation between its kept levels
    (clamped to the kept range, so a seed whose p-th percentile lies more than 5 levels from the pooled one is biased: the dry run and the test report how far the pooled value is from the exact one). One seed returns its own percentile exactly."""
    sk = [np.asarray(s, float) for s in sk]
    lv = np.asarray(levels, float)
    out = np.empty((sk[0].shape[0], len(ps)))
    for yi in range(sk[0].shape[0]):
        for pi, p in enumerate(ps):
            if len(sk) == 1:
                out[yi, pi] = sk[0][yi, list(levels).index(p)]
                continue
            lo, hi = min(s[yi].min() for s in sk), max(s[yi].max() for s in sk)
            a, b = lo, hi
            for _ in range(60):
                m = 0.5 * (a + b)
                F = np.mean([np.interp(m, s[yi], lv, left=lv[0], right=lv[-1]) for s in sk])
                a, b = (m, b) if F < p else (a, m)
            out[yi, pi] = 0.5 * (a + b)
    return out

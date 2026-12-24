"""398c S1: what funds the replaced taxes, by decade. Analysis only: no model file, default or register row changes. The cell is the headline run's own (288c: `results/292c-headline/run.py` `cell`, `run_cell`; as 383c's fund-size study): the 268c council, the household arm,
cohort lines, the external anchor, backstop unlimited, `pace_carry` on, the nine taxes, the fund A2 s 6 with the cap flag off, tranche levy N1, 300 years, seed 20261118 (one seed; 1,000 paths here, the headline point has 10,000). The unreactive baseline.
Sources of the relief (the run's own M-series, % of GDP a year, never floored): M1a the individual take net of refunds, M1b the corporate levy, M1c the fund's income net of retention (S(-1) r - (S - S(-1)) less a rebate); M1d the replaced revenue D; M1 = M1a + M1b + M1c - M1d.
By decade: the mean annual M-series as % of GDP, and each source's share of D (the decade's sums, GDP weighted, per path), as the median and P10 and P90 over paths and exactly for the P10, P50 and P90 paths by L/GDP at year 100 (as 383c). The fund's gross return and the running cost.
The take factored as 235c does: M1a / 100 = F1 x F2 x F3 x F4 (payer wealth over GDP, the average rate on the pre-tax gains of the payer lines, gain over wealth, the net settlement), the net rate on gains (wdt / gain = F2 x F4) and the share of adults paying (B1a).
Three tests, in summary_<tag>.json: (1) the take against private wealth; (2) the steady-state identity L/GDP = (D - take) / (r - g) against each path's L/GDP at years 100 and 200, by whether the path has a breach (a year with the shortfall above 0.01% of GDP); (3) the share of D the fund return carries at years 50, 100, 200.
Usage (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/398c-funding-decomposition/run.py --sit a --x 10 --paths 1000 --out out     (--smoke: 50 paths, 30 years)"""
import sys, os, csv, json, argparse, importlib.util
ap = argparse.ArgumentParser()
ap.add_argument('--sit', default='a', choices=('a', 'b'))
ap.add_argument('--x', type=float, default=10.0)
ap.add_argument('--levy', default='N1')
ap.add_argument('--paths', type=int, default=1000)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--out', default='out')
A_ = ap.parse_args()
sys.argv = ['x', '--mode', 'full', '--confirm-full', '288c', '--workers', '1']
sys.path.insert(0, 'model')
_s = importlib.util.spec_from_file_location('hl288', 'results/292c-headline/run.py')
hl = importlib.util.module_from_spec(_s)
sys.modules['hl288'] = hl
_s.loader.exec_module(hl)
import numpy as np

SEED = 20261118
DECADE = 10
D_MIN = 0.05                                                   # % of GDP: a share of D is read only where the decade's mean D is at least this (before it the shares divide by about nothing; written as n/m)
BREACH = 0.01                                                  # % of GDP: the 288c materiality tier the three axes use
YEARS = (50, 100, 200)
WINDOWS = ((1, 10), (11, 50), (51, 100), (101, 200), (201, 300))
RES_TOL = 1e-6                                                 # % of GDP: the acceptance bound on the sources' identity
TERMS = ('return', 'receipts', 'refunds_paid', 'costs_paid', 'replacement_paid', 'release_and_repaid', 'cap_cut_and_rebate', 'planned_draw')          # 383c's stock identity, results/383c-fund-size/run.py `terms`
SIGN = dict(zip(TERMS, (1, 1, -1, -1, -1, -1, -1, -1)))
CHUNK = 50


def decades(T):
    return [(a, min(a + DECADE - 1, T)) for a in range(1, T + 1, DECADE)]


def series(raw, seed_pct):
    """The (T, P) records the tables read. Nothing is a model input; each is read from the run's record, the take factors rebuilt as `results/235c-rate-trace/trace.py` does (and checked against the run's own wgain)."""
    r, f, fl, run = raw.r, raw.r['fund'], raw.fl, raw.run
    g = lambda k: np.asarray(f[k], float)
    gdp = np.asarray(r['gdp'], float)
    shift = lambda v: np.vstack([np.zeros((1, v.shape[1])), v[:-1]])
    stock, rr = g('stock'), g('rr')
    prev0 = shift(stock)
    prev0[0] = seed_pct / 100.0 * gdp[0]
    s = {k: np.asarray(r[k], float) for k in ('M1a', 'M1b', 'M1c', 'M1d', 'M1', 'wdt_bn')}
    s.update(gdp=gdp, stock=stock, rr=rr, ret_pct=100.0 * rr * prev0 / gdp, cost_pct=100.0 * g('cost_paid') / gdp, unmet_pct=100.0 * g('unmet') / gdp,
             payers_pct=np.asarray(r['B1a'], float), wbase=np.asarray(run['wbase'], float), wgain=np.asarray(run['wgain'], float))
    il, wt, A = fl['idx'], fl['wt'], fl['adults_k']
    T, P = gdp.shape
    gain, wg = np.zeros((T, P)), np.zeros((T, P))
    for a in range(0, T, CHUNK):                                                      # the gain of the payer lines (rate-trace's reconstruction), a chunk of years at a time: the (T, N, P) arrays are large
        b = min(a + CHUNK, T)
        W0 = fl['w0'][a:b]
        W1 = W0 + fl['delta'][a:b]
        pay1 = W1 >= fl['w_min'] * il[a:b][:, None, :]
        gl = np.where(pay1 & (W0 > 0), np.maximum(W1 - W0, 0.0), 0.0)
        gain[a:b] = (wt[None, :, None] * gl).sum(axis=1) * A
        if hasattr(raw, 'rate'):
            wg[a:b] = (wt[None, :, None] * np.where(pay1 & (W0 > 0), raw.rate(W1 / il[a:b][:, None, :]) * gl, 0.0)).sum(axis=1) * A
    s['gain'] = gain
    s['recon_err'] = float(np.abs(wg - s['wgain']).max() / max(np.abs(s['wgain']).max(), 1e-30)) if hasattr(raw, 'rate') else None          # the rebuilt rate x gain against the run's own wgain (rate-trace asserts 1e-9)
    s['resid_sources'] = np.abs(s['M1a'] + s['M1b'] + s['M1c'] - s['M1d'] - s['M1'])
    zero = np.zeros_like(gdp)
    draw, rep_ = (g(k) if k in f else zero for k in ('gov_draw', 'gov_repaid'))
    carried_prev = shift(g('unpaid') - g('carried_paid'))
    leave = (g('release') + rep_) if bool(f['cap_on']) else (g('extra_used') + rep_)
    t = dict(**{'return': rr * prev0}, receipts=(s['M1a'] + s['M1b']) / 100.0 * gdp + (g('due') - carried_prev), refunds_paid=g('paidS') + g('paidL') + g('carried_paid'), costs_paid=g('cost_paid'), replacement_paid=g('repl_paid'),
             release_and_repaid=leave, cap_cut_and_rebate=(g('cap_cut') + g('rebate')) if 'cap_cut' in f else zero, planned_draw=g('dC_plan') + g('dL_plan'))
    s['resid_383c'] = 100.0 * np.abs((stock - prev0) - sum(SIGN[k] * t[k] for k in TERMS)) / gdp                                  # the 383c stock identity closed in pounds, as % of the year's GDP
    Sp = shift(stock)                                                                                                        # revenue.py's own Sp (no seed in year 1): M1c = 100 (Sp rr - (S - Sp) - rebate) / gdp
    s['resid_m1c'] = np.abs(s['M1c'] - 100.0 * (Sp * rr - (stock - Sp) - (g('rebate') if 'rebate' in f else zero)) / gdp)
    return s


def dsum(a, lo, hi):
    return a[lo - 1:hi].sum(axis=0)


def measures(s, gl, lo, hi):
    """Per path (P,), for years lo..hi: mean annual % of GDP of each series, and the shares of D (GDP-weighted sums)."""
    sl = slice(lo - 1, hi)
    m = {k: s[k][sl].mean(axis=0) for k in ('M1a', 'M1b', 'M1c', 'M1d', 'M1', 'ret_pct', 'cost_pct', 'payers_pct')}
    d = dsum(s['M1d'] * s['gdp'], lo, hi)
    big = m['M1d'] >= D_MIN
    with np.errstate(all='ignore'):
        sh = lambda v: np.where(big, dsum(v, lo, hi) / d, np.nan)
        m.update(sh_take=sh(s['M1a'] * s['gdp']), sh_levy=sh(s['M1b'] * s['gdp']), sh_fund=sh(s['M1c'] * s['gdp']), sh_gap=sh(-s['M1'] * s['gdp']), sh_return=sh(s['ret_pct'] * s['gdp']),
                 F1=dsum(s['wbase'], lo, hi) / dsum(s['gdp'], lo, hi), F2=dsum(s['wgain'], lo, hi) / dsum(s['gain'], lo, hi), net_rate=dsum(s['wdt_bn'], lo, hi) / dsum(s['gain'], lo, hi), F4=dsum(s['wdt_bn'], lo, hi) / dsum(s['wgain'], lo, hi),
                 gain_over_wealth=dsum(s['gain'], lo, hi) / dsum(s['wbase'], lo, hi))
    return m


def pct(v, q):
    v = v[np.isfinite(v)]
    return float(np.percentile(v, q)) if v.size else None


def cell(sit, x, levy, P):
    c = hl.cell(sit, levy=levy, x=x)
    raw, hk, ctx0, th2, xs = hl.run_cell(c, SEED, 0, P)
    s = series(raw, c['seed_pct'])
    T, Pn = s['gdp'].shape
    Lp = 100.0 * s['stock'] / s['gdp']
    yr = min(100, T)
    order = np.argsort(Lp[yr - 1], kind='stable')
    pick = {'P10': int(order[int(0.10 * (Pn - 1))]), 'P50': int(order[(Pn - 1) // 2]), 'P90': int(order[int(0.90 * (Pn - 1))])}
    med, pth = [], []
    for (a, b) in decades(T):
        m = measures(s, None, a, b)
        row = dict(situation=sit, x=x, levy=levy, decade=f'{a}-{b}', L_close_p10=pct(Lp[b - 1], 10), L_close_median=pct(Lp[b - 1], 50), L_close_p90=pct(Lp[b - 1], 90),
                   max_abs_resid_sources=float(dsum(s['resid_sources'], a, b).max() / (b - a + 1)))
        for k, v in m.items():
            row[k + '_median'] = pct(v, 50)
            if k.startswith('sh_') or k in ('F1', 'M1a', 'M1c', 'ret_pct'):
                row[k + '_p10'], row[k + '_p90'] = pct(v, 10), pct(v, 90)
        med.append(row)
        for lab, p in pick.items():
            pth.append(dict(situation=sit, x=x, levy=levy, path=lab, path_index=p, decade=f'{a}-{b}', L_close_pct_gdp=float(Lp[b - 1, p]), **{k: float(v[p]) for k, v in m.items()},
                            share_sum_check=float(m['sh_take'][p] + m['sh_levy'][p] + m['sh_fund'][p] + m['sh_gap'][p] - 1.0) if np.isfinite(m['sh_take'][p]) else None))
    br = (s['unmet_pct'] > BREACH).any(axis=0)
    out = dict(situation=sit, x=x, levy=levy, paths=int(Pn), horizon=int(T), solved_x=float(xs), picks=pick, paths_with_breach_share=float(br.mean()),
               max_abs_resid_sources_pct_gdp=float(s['resid_sources'].max()), gain_reconstruction_rel_err=s['recon_err'], sources_identity_ok=bool(s['resid_sources'].max() < RES_TOL), max_abs_resid_383c_pct_gdp=float(s['resid_383c'].max()), max_abs_resid_m1c_pct_gdp=float(s['resid_m1c'].max()),
               stock_identity_ok=bool(max(s['resid_383c'].max(), s['resid_m1c'].max()) < RES_TOL))
    t1 = []                                                                                    # test 1: the take against private wealth, by window
    for (a, b) in WINDOWS:
        if a > T:
            continue
        m = measures(s, None, a, min(b, T))
        t1.append(dict(window=f'{a}-{min(b, T)}', **{k: pct(m[k], 50) for k in ('M1a', 'F1', 'F2', 'F4', 'net_rate', 'gain_over_wealth', 'payers_pct', 'M1b', 'M1d')}))
    out['test1_take_by_window'] = t1
    t2 = []                                                                                    # test 2: L/GDP* = (D - take) / (r - g), take = M1a + M1b, on the ten years ending at Y
    for Y in (100, 200):
        if Y > T:
            continue
        m = measures(s, None, Y - 9, Y)
        gg = (s['gdp'][Y - 10:Y] / s['gdp'][Y - 11:Y - 1] - 1.0).mean(axis=0) if Y > 10 else np.nan
        rm = s['rr'][Y - 10:Y].mean(axis=0)
        with np.errstate(all='ignore'):
            star = np.where(rm - gg > 1e-9, (m['M1d'] - m['M1a'] - m['M1b']) / (rm - gg), np.nan)
            star2 = np.where(rm - gg > 1e-9, (m['M1d'] - m['M1a']) / (rm - gg), np.nan)                   # the take alone, the levy counted with the fund
        act = Lp[Y - 1]
        ok = np.isfinite(star)
        row = dict(year=Y, identity_defined_share=float(ok.mean()), L_actual_median=pct(act, 50), L_identity_median=pct(star, 50), share_L_at_or_above_identity=float((act[ok] >= star[ok]).mean()) if ok.any() else None,
                   L_identity_take_only_median=pct(star2, 50), share_L_at_or_above_identity_take_only=float((act[np.isfinite(star2)] >= star2[np.isfinite(star2)]).mean()) if np.isfinite(star2).any() else None)
        for lab, sel in (('breach', br), ('no_breach', ~br)):
            q = ok & sel
            row[f'{lab}_paths'] = int(sel.sum())
            row[f'{lab}_share_L_below_identity'] = float((act[q] < star[q]).mean()) if q.any() else None
            row[f'{lab}_L_actual_median'], row[f'{lab}_L_identity_median'] = pct(act[sel], 50), pct(star[sel], 50)
        t2.append(row)
    out['test2_identity'] = t2
    t3 = []                                                                                    # test 3: the share of D the fund return carries, the five years ending at Y
    for Y in YEARS:
        if Y > T:
            continue
        m = measures(s, None, max(Y - 4, 1), Y)
        t3.append(dict(year=Y, sh_return_p10=pct(m['sh_return'], 10), sh_return_median=pct(m['sh_return'], 50), sh_return_p90=pct(m['sh_return'], 90), sh_fund_net_median=pct(m['sh_fund'], 50), sh_take_median=pct(m['sh_take'], 50),
                       sh_levy_median=pct(m['sh_levy'], 50), D_pct_gdp_median=pct(m['M1d'], 50)))
    out['test3_return_share_of_D'] = t3
    return med, pth, out


def wcsv(path, rows):
    if rows:
        keys = []
        for q in rows:
            keys += [k for k in q if k not in keys]
        with open(path, 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=keys)
            w.writeheader()
            w.writerows(rows)


def main():
    os.makedirs(A_.out, exist_ok=True)
    P = 50 if A_.smoke else A_.paths
    if A_.smoke:
        hl.H = 30
    med, pth, info = cell(A_.sit, A_.x, A_.levy, P)
    tag = f'{A_.sit}_x{A_.x:g}'
    wcsv(f'{A_.out}/decade_median_{tag}.csv', med)
    wcsv(f'{A_.out}/decade_paths_{tag}.csv', pth)
    json.dump(info, open(f'{A_.out}/summary_{tag}.json', 'w'), indent=1)
    print(json.dumps({k: v for k, v in info.items() if not k.startswith('test')}), flush=True)


if __name__ == '__main__':
    main()

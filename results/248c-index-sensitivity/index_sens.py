"""248c: does the schedule's index explain the falling rate? The wealth thresholds indexed six ways. A study driver; NO change under `model/`.
The rate function reads W / il, `il` the threshold index. `revenue.run_lines` builds it as idx = cumprod(1 + gdp_g) ('gdp_pc') or, for index='none', `np.ones_like(yy)`; `yy` is also the model's GDP index (returned and read for GDP), so it is not touched.
For a case other than (a) the driver (i) forces index='none' (a wrapper on `run_lines`, restored after), (ii) puts a proxy in place of `numpy` inside `revenue` whose only change is that `ones_like` returns a live index object `Dyn`
(`Dyn[t-1]` is read at the start of year t, before the year's step, the one place `idx` is read), and (iii) patches `kernel.Book` to remember the book being walked, so `Dyn` can read the paths' wealth the year it is asked for.
Cases (il at year 1 equals case (a)'s, so year 1 is the same in every case; later years move as stated):
  a  GDP per head (the model, run with NO patch at all)        b  mean wealth per adult of the path (all adults, headcount-weighted over the lines and death phases), il_t = yy_1 x Wbar_t / Wbar_1
  c  median wealth per adult of the path (weighted median of the lines, interpolated), same form           d  no indexation: il = 1 (fixed real pounds)
  e  prices only: the model is in real terms, so a constant real index; run through `Dyn` to show it equals (d) number for number
  f  GDP per head x max(1, rho_t), rho_t = (Wbar_t / Wbar_1) / (yy_t / yy_1): follows wealth when wealth outgrows GDP per head, never falls below (a)
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/248c-index-sensitivity/index_sens.py [--smoke] [--paths 200]"""
import sys, json, csv, time, argparse, importlib.util, subprocess
sys.path.insert(0, 'model'); _argv = sys.argv; sys.argv = ['x', '--arm', 'household']
def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
sw = _load('sw', 'results/217c-screening/sweep.py'); s2 = _load('s2', 'results/217c-screening/sweep_series2.py'); s3 = _load('s3', 'results/217c-screening/sweep_series3.py'); s4 = _load('s4', 'results/217c-screening/sweep_series4.py')
tr = _load('tr', 'results/235c-rate-trace/trace.py')
sys.argv = _argv
from dataclasses import replace
import numpy as np
from model_v3.core import revenue as rv, kernel as K
from model_v3.runner import runner as R, fund_switches as fs

OUT = 'results/248c-index-sensitivity'
CASES = {'a': 'GDP per head (now)', 'b': 'mean wealth per adult', 'c': 'median wealth per adult', 'd': 'no indexation (fixed real pounds)', 'e': 'prices only (constant real index, via Dyn)', 'f': 'GDP per head x max(1, wealth over GDP drift)'}
XS = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
STATE = dict(case=None, base=None, dyn=None, book=None)
ORIG_RUN, ORIG_BOOK = rv.run_lines, K.Book
NP = rv.np


class BookKeep(ORIG_BOOK):
    def __init__(self, *a, **k):
        super().__init__(*a, **k); STATE['book'] = self


class Dyn:
    """The live threshold index: Dyn[t-1] is the (P,) index of year t, from the wealth the book holds at the start of that year. `used` keeps what was read."""
    def __init__(self, yy):
        self.yy, self.shape = np.asarray(yy), np.asarray(yy).shape
        self.T, self.P = self.shape
        self.used, self.m1, self.rho = np.full(self.shape, np.nan), None, np.full(self.shape, np.nan)
        STATE['dyn'] = self

    def _wealth(self):
        base, L, P = STATE['base'], len(STATE['base'].labels), self.P
        W = (STATE['book'].family_true() + STATE['book'].pen).reshape(-1, P, L)            # (phases, paths, lines)
        ak = np.asarray(base.adults_k, float)
        return W, ak

    def mean(self):
        W, ak = self._wealth()
        return (W * ak).sum(axis=(0, 2)) / (W.shape[0] * ak.sum())

    def median(self):
        W, ak = self._wealth()
        V, P, L = W.shape
        x = W.transpose(1, 0, 2).reshape(P, V * L)
        w = np.tile(ak, V) / V
        o = np.argsort(x, axis=1)
        xs, ws = np.take_along_axis(x, o, axis=1), w[o]
        cum = (np.cumsum(ws, axis=1) - ws / 2) / ws.sum(axis=1, keepdims=True)              # midpoint cumulative weight: the weighted median, interpolated between lines
        j = np.clip((cum < 0.5).sum(axis=1), 1, V * L - 1)
        r = np.arange(P)
        c0, c1, x0, x1 = cum[r, j - 1], cum[r, j], xs[r, j - 1], xs[r, j]
        return x0 + (0.5 - c0) / np.where(c1 > c0, c1 - c0, 1.0) * (x1 - x0)

    def __getitem__(self, i):
        case, yy = STATE['case'], self.yy
        if case == 'e':
            row = np.ones(self.P)                                                           # constant real index
        elif case in ('b', 'c', 'f'):
            m = self.median() if case == 'c' else self.mean()
            if i == 0:
                self.m1 = m.copy()                                                          # the start of year 1: every case's year 1 is the model's
            ratio = m / self.m1
            self.rho[i] = ratio / (yy[i] / yy[0])
            row = yy[0] * ratio if case in ('b', 'c') else yy[i] * np.maximum(1.0, self.rho[i])
        else:
            raise ValueError(case)
        self.used[i] = row
        return row


class Proxy:
    """`numpy` as `revenue` sees it, with one change: ones_like(yy) is the live index while a case is on."""
    def __getattr__(self, k): return getattr(np, k)
    def ones_like(self, x, *a, **k):
        return Dyn(x) if STATE['case'] in ('b', 'c', 'e', 'f') and np.ndim(x) == 2 and not a and not k else np.ones_like(x, *a, **k)


def run_lines_w(base, *a, **k):
    STATE['base'] = base
    if STATE['case'] in ('b', 'c', 'd', 'e', 'f'):
        k['index'] = 'none'; k['batch'] = True                                      # 200c: the phases walk as one book (bit for bit the same), so the path's wealth is read over all phases at once; at 200 paths the default would be phase by phase
    return ORIG_RUN(base, *a, **k)


def run(ctx, th, gr, gd, x, case, n=3, p=0.75, o=20.0):
    """One core_run (full=True, as sweep.py `one`) of one index case at replacement step x percent; returns (raw, the (T, P) index the rate function read)."""
    STATE.update(case=case, dyn=None)
    if case != 'a':
        rv.run_lines, rv.np, K.Book = run_lines_w, Proxy(), BookKeep
    try:
        rows = {'I-D8o': x / 100.0, 'I-D8l': float(n), 'I-D8s': 0, 'I-D8q': p, 'I-D8m': o}
        raw = R.core_run(replace(ctx, fund=fs.setting('waterfall', sw.TAXES, rows)), th, sw.SPEC, gr, gd, full=True)
    finally:
        rv.run_lines, rv.np, K.Book = ORIG_RUN, NP, ORIG_BOOK
        STATE['case'] = None
    gdp_idx = np.asarray(raw.run['gdp_index'])
    il = {'a': gdp_idx, 'd': np.ones_like(gdp_idx)}.get(case)
    if il is None:
        il = STATE['dyn'].used
    return raw, il


def equality(ctx, th, gr, gd):
    """Case (a), x 5 and x 1 (n 3, E0, p 0.75, o 20): the unpatched run against the saved household_series*.npz (exact equality, every stored field of the point)."""
    stored = {k: np.load(f'results/217c-screening/household_series{s}.npz') for k, s in (('', ''), ('2', '2'), ('3', '3'), ('4', '4'))}
    res = {}
    for x in (5, 1):
        raw, il = run(ctx, th, gr, gd, x, 'a')
        key = f'x{x}_n3_E0_p0.75_o20'
        fields = {**{f'full/{key}/{k}': v for k, v in sw.series(raw, gr).items()}, **{f'full/{key}/{k}': v for k, v in s2.new_series(raw, ctx)[0].items()}, **{f'full/{key}/{k}': v for k, v in s3.series3(raw, gr)[0].items()}}
        sizes = s4.size4(raw)[0]
        pairs = [(stored[k], fk, v) for fk, v in fields.items() for k in ('', '2', '3') if fk in stored[k].files] + [(stored['4'], f'path/{key}/{k}', v) for k, v in sizes.items()]
        bad = [fk for z, fk, v in pairs if not np.array_equal(z[fk], v, equal_nan=True)]
        res[f'x{x}'] = dict(fields_compared=len(pairs), differences=len(bad), differing=bad[:5])
    return res



DECADES, YEARS, QS = tr.DECADES, tr.YEARS, tr.QS
BANDS = ((0.15, 0.3), (0.3, 0.75), (0.75, 1.5), (1.5, 3.0), (3.0, 15.0), (15.0, 1e18))           # real base-year pounds m per adult (W_min is 0.15)
WBANDS = ((1, 2), (2, 5), (5, 20), (20, 100), (100, 1e18))                                        # in units of W_min x il (the rate function's argument), as 235c


def point(raw, il):
    """The 235c reconstruction (trace.run_point) with the index the rate function READ (`il`, (T, P)) in place of the tap's GDP index. The rebuilt wgain is checked against the run's own: a wrong `il` fails there."""
    run, r, fl = raw.run, raw.r, raw.fl
    il3, W0 = np.asarray(il)[:, None, :], fl['w0']
    W1 = W0 + fl['delta']
    pay1 = W1 >= fl['w_min'] * il3
    rate1 = raw.rate(W1 / il3)
    wt, A = fl['wt'][None, :, None], fl['adults_k']
    gain = np.where(pay1 & (W0 > 0), np.maximum(W1 - W0, 0.0), 0.0)
    agg = lambda v: (wt * v).sum(axis=1) * A
    ts = {k: np.asarray(run[k]) for k in ('tax', 'refund', 'death_tax', 'heir', 'death_B', 'death_D', 'assessed', 'payers', 'wbase', 'wtau', 'wgain')}
    ts |= {k: np.asarray(r[k]) for k in ('M1a', 'M1b', 'M1c', 'M1d', 'M1', 'wdt_bn', 'gdp')}
    ts |= dict(gain=agg(gain), wall=agg(W0), L=np.asarray(r['fund']['L']), S=np.asarray(r['fund']['S']))
    err = np.abs(agg(np.where(pay1 & (W0 > 0), rate1 * gain, 0.0)) - ts['wgain']).max() / np.abs(ts['wgain']).max()
    assert err < 1e-9, f'rebuilt wgain differs from the run: {err}'
    return dict(ts=ts, W0=W0, W1=W1, il=il3, pay1=pay1, rate1=rate1, gain=gain, wt=fl['wt'], A=A, w_min=fl['w_min'], err=float(err), raw=raw)


def r4(v, k=4):
    return None if v is None else round(float(v), k)


def tables(p, case, x):
    """The brief's tables for one case at one x."""
    ts, wt, W0, W1, il, rate1, pay1, gain, wmin = p['ts'], p['wt'], p['W0'], p['W1'], p['il'], p['rate1'], p['pay1'], p['gain'], p['w_min']
    out = dict(case=case, x=x, wgain_rebuild_err=p['err'])
    # factors by decade (pooled over paths: ratio of sums), the identity of 235c
    rows = []
    for d, (lo, hi) in enumerate(DECADES):
        s = {k: ts[k][lo:hi].sum() for k in ('wbase', 'wgain', 'gain', 'wdt_bn', 'gdp')}
        F = dict(F1=s['wbase'] / s['gdp'], F2=s['wgain'] / s['gain'], F3=s['gain'] / s['wbase'], F4=s['wdt_bn'] / s['wgain'])
        rows.append(dict(decade=d + 1, M1a_pct_gdp_pooled=r4(100 * s['wdt_bn'] / s['gdp']), M1a_pct_gdp_mean=r4(ts['M1a'][lo:hi].mean()), M1a_pct_gdp_median_path=r4(np.median(ts['M1a'][lo:hi].mean(axis=0))), **{k: r4(v, 5) for k, v in F.items()},
                         product_pct=r4(100 * F['F1'] * F['F2'] * F['F3'] * F['F4']), wtau_over_wbase=r4(ts['wtau'][lo:hi].sum() / ts['wbase'][lo:hi].sum()), payers_m=r4(ts['payers'][lo:hi].mean() / 1000.0, 2)))
    out['factors'] = rows
    # fund and receipts by decade (percent of GDP), and L (median, p10, p90 over paths, share of path-years at zero)
    L, gdp = ts['L'], ts['gdp']
    frows = []
    for d, (lo, hi) in enumerate(DECADES):
        Lp = 100 * L[lo:hi] / gdp[lo:hi]
        frows.append(dict(decade=d + 1, M1a=r4(ts['M1a'][lo:hi].mean(), 3), receipts_M1a_M1b_M1c=r4((ts['M1a'] + ts['M1b'] + ts['M1c'])[lo:hi].mean(), 3), D_M1d=r4(ts['M1d'][lo:hi].mean(), 3), net_M1=r4(ts['M1'][lo:hi].mean(), 3),
                          L_pct_gdp_median=r4(np.median(Lp), 2), L_pct_gdp_p10=r4(np.percentile(Lp, 10), 2), L_pct_gdp_p90=r4(np.percentile(Lp, 90), 2), L_zero_share=r4((L[lo:hi] < 1e-9).mean(), 3)))
    out['fund'] = frows
    out['L_year'] = {y: dict(median=r4(np.median(100 * L[y - 1] / gdp[y - 1]), 2), p10=r4(np.percentile(100 * L[y - 1] / gdp[y - 1], 10), 2), p90=r4(np.percentile(100 * L[y - 1] / gdp[y - 1], 90), 2), zero_share=r4((L[y - 1] < 1e-9).mean(), 3)) for y in YEARS}
    # the rate distribution at years 1, 10, 30, 60, 100 (as 235c): W1 / il over payer lines, headcount weighted, pooled over paths
    arg, rrows, wrows = W1 / il, [], []
    for y in YEARS:
        t = y - 1
        m = pay1[t]; v = arg[t][m]; w = np.broadcast_to(wt[0], m.shape)[m]
        q = tr.wq(v, w, QS); rq = [float(p['raw'].rate(np.array(a))) for a in q]
        u = np.where(m, wt[0] * W0[t], 0.0); tot = u.sum()
        band = lambda lo, hi: float(u[(arg[t] >= lo * wmin) & (arg[t] < hi * wmin)].sum() / tot)
        rrows.append(dict(year=y, payers_m=r4(ts['payers'][t].mean() / 1000.0, 2), **{f'arg_q{int(100 * a)}': r4(b) for a, b in zip(QS, q)}, **{f'rate_q{int(100 * a)}': r4(b) for a, b in zip(QS, rq)},
                          head_mean_rate=r4((w * rate1[t][m]).sum() / w.sum()), wealth_wtd_rate=r4((u * rate1[t]).sum() / tot), **{f'wealth_share_{lo}_{hi if hi < 1e17 else "up"}': r4(band(lo, hi)) for lo, hi in WBANDS}))
        # who pays: by real-pound band of payer wealth (W0 base-year pounds m per adult), and the top 1% / 10% of payers by wealth
        g, W = gain[t], W0[t]
        assessed = np.where(m & (W > 0), rate1[t] * g, 0.0)
        wsum = lambda a, mk: float((np.broadcast_to(wt[0], mk.shape) * a)[mk].sum())
        tw = wsum(np.ones_like(W), m); tax_tot = wsum(assessed, m); wealth_tot = wsum(W, m)
        for lo, hi in BANDS:
            mk = m & (W >= lo) & (W < hi)
            gsum = wsum(g, mk)
            wrows.append(dict(year=y, band_gbp_m=f'{lo:g}-{hi:g}' if hi < 1e17 else f'{lo:g}+', payers_share=r4(wsum(np.ones_like(W), mk) / tw), wealth_share=r4(wsum(W, mk) / wealth_tot), avg_rate_on_gains=r4(wsum(assessed, mk) / gsum) if gsum > 0 else None,
                              tax_share=r4(wsum(assessed, mk) / tax_tot)))
        order = np.argsort(-np.where(m, W, -np.inf), axis=None)
        wf, af, wlf, mf = np.broadcast_to(wt[0], m.shape).ravel()[order], assessed.ravel()[order], W.ravel()[order], m.ravel()[order]
        wf, af, wlf = wf * mf, af * mf, wlf * mf
        cumw = np.cumsum(wf) / wf.sum()
        for share in (0.01, 0.10):
            frac = np.clip((share - (cumw - wf / wf.sum())) / (wf / wf.sum() + 1e-300), 0.0, 1.0)             # the line that crosses the cut is taken in part
            wrows.append(dict(year=y, band_gbp_m=f'top {int(share * 100)}% of payers by wealth', payers_share=share, wealth_share=r4((frac * wf * wlf).sum() / (wf * wlf).sum()),
                              tax_share=r4((frac * wf * af).sum() / (wf * af).sum())))
    out['rate'], out['who'] = rrows, wrows
    return out


def success_row(raw, case, x):
    sz = s4.size4(raw)[0]
    f = raw.r['fund']
    return dict(case=case, x=x, political_success=r4(1 - (sz['unmet_years'] > 0).mean()), unmet_pct_gdp_years=r4(sz['unmet_pct_gdp_years'].mean(), 2), unmet_share=r4(sz['unmet_share'].mean()), M1a_mean=r4(np.asarray(raw.r['M1a']).mean(), 4),
                L_zero_at_100_share=r4((np.asarray(f['L'])[-1] < 1e-9).mean(), 3))


def boundary(xs, succ, line=0.75):
    xs, succ = list(xs), list(succ)
    if succ[0] < line:
        return f'<{xs[0]}'
    for i in range(1, len(xs)):
        if succ[i] < line:
            return round(xs[i - 1] + (succ[i - 1] - line) / (succ[i - 1] - succ[i]) * (xs[i] - xs[i - 1]), 2)
    return f'>{xs[-1]}'


def wcsv(name, rows):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(f'{OUT}/{name}', 'w', newline='') as f:
        w = csv.DictWriter(f, keys, restval=''); w.writeheader(); w.writerows(rows)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--paths', type=int, default=200); ap.add_argument('--smoke', action='store_true'); ap.add_argument('--xs', default=','.join(map(str, XS))); a = ap.parse_args(_argv[1:])
    t0 = time.time()
    log = lambda s: print(f'[{time.time() - t0:5.0f} s] {s}', flush=True)
    ctx, th, gr, gd = sw.setup('household', a.paths)
    xs = [int(v) for v in a.xs.split(',')]
    res = dict(meta=dict(commit=subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip(), paths=a.paths, seed=sw.SEED, schedule=sw.SPEC, gdp_growth=float(np.mean(gd)), cases=CASES, xs=xs))
    res['equality'] = equality(ctx, th, gr, gd); log(f"equality (current main): {res['equality']}")
    succ, tabs, idxs, m1a_by_x = [], {}, {}, {}
    e_vs_d = None
    for case in CASES:
        for x in xs:
            raw, il = run(ctx, th, gr, gd, x, case)
            succ.append(success_row(raw, case, x))
            m1a_by_x.setdefault(case, {})[x] = np.asarray(raw.r['M1a'])
            if x in (5, 1):
                tabs[f'{case}/x{x}'] = tables(point(raw, il), case, x)
                dy = STATE['dyn'] if case in ('b', 'c', 'e', 'f') else None
                idxs[f'{case}/x{x}'] = dict(il_mean={y: r4(np.mean(il[y - 1]), 3) for y in YEARS}, il_median={y: r4(np.median(il[y - 1]), 3) for y in YEARS}, il_over_gdp_index_mean={y: r4(np.mean(il[y - 1] / np.asarray(raw.run['gdp_index'])[y - 1]), 3) for y in YEARS},
                                            rho_p10_p50_p90={y: [r4(v, 3) for v in np.percentile(dy.rho[y - 1], (10, 50, 90))] for y in YEARS} if dy is not None and np.isfinite(dy.rho).any() else None)
                if x == 5:
                    if case == 'd': dil, dM = il.copy(), np.asarray(raw.r['M1a']).copy()
                    if case == 'e': e_vs_d = dict(index_equal=bool(np.array_equal(il, dil)), M1a_equal=bool(np.array_equal(np.asarray(raw.r['M1a']), dM)), L_equal=bool(np.array_equal(np.asarray(raw.r['fund']['L']), LD)))
                    if case == 'd': LD = np.asarray(raw.r['fund']['L']).copy()
        log(f'case {case} done')
    res['success'], res['tables'], res['index'], res['e_vs_d'] = succ, tabs, idxs, e_vs_d
    res['M1a_across_x_max_abs_diff'] = {c: max(float(np.abs(m1a_by_x[c][x] - m1a_by_x[c][xs[0]]).max()) for x in xs) for c in CASES}
    res['boundary_x_at_75'] = {c: boundary(xs, [r['political_success'] for r in succ if r['case'] == c]) for c in CASES}
    json.dump(res, open(f'{OUT}/results.json', 'w'), indent=1, default=float)
    log(f"boundary {res['boundary_x_at_75']}; e vs d {e_vs_d}; M1a across x {res['M1a_across_x_max_abs_diff']}")

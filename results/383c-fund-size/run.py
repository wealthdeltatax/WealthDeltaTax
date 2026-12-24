"""383c S1: why the fund stock L grows. Analysis only: no model file, default or register row changes. The cells are the headline run's own (288c: `results/292c-headline/run.py` `cell`, `run_cell`), unchanged: the 268c council, the household arm, cohort lines,
the external anchor, backstop unlimited, `pace_carry` on, the nine taxes, the fund A2 s 6 with the cap flag off (a labelled choice), no `fund_cap`, tranche levy N1 to N3, 300 years, seed 20261118 (one seed; the headline point has 10,000 paths, these cells 1,000).
Per path and year the stock identity of `results/292c-headline/run.py` `flows` is closed in pounds (opening stock, return, receipts, refunds, costs, replacement paid, release and repayment, cap cut and rebate, planned draw) and summed by decade; each decade's terms are divided by
the GDP of the year before the decade (year 1: the year-1 GDP), so the terms add to the decade's change in L as % of that GDP (the residual is written, not hidden). Paths: the P10, P50 and P90 paths by L/GDP at year 100 (exact identity per path), and the median over paths of each term
(not additive). Crossings: the first year each path, and the median path, reaches 100, 300 and 1,000% of GDP. Pauses: the share of path-years the council's pause rule held the cuts.
Usage (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/383c-fund-size/run.py --sit a --x 10 --nets N1,N2,N3 --paths 1000 --out out     (--smoke: 50 paths, 30 years, N1)"""
import sys, os, csv, json, argparse, importlib.util, io
ap = argparse.ArgumentParser()
ap.add_argument('--sit', default='a', choices=('a', 'b'))
ap.add_argument('--x', type=float, default=10.0)
ap.add_argument('--nets', default='N1,N2,N3')
ap.add_argument('--paths', type=int, default=1000)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--out', default='out')
A_ = ap.parse_args()
sys.argv = ['x', '--mode', 'full', '--confirm-full', '288c', '--workers', '1']          # the headline driver parses its own arguments at import; its run sits under __main__
sys.path.insert(0, 'model')
_s = importlib.util.spec_from_file_location('hl288', 'results/292c-headline/run.py')
hl = importlib.util.module_from_spec(_s)
sys.modules['hl288'] = hl
_s.loader.exec_module(hl)
import numpy as np

SEED = 20261118
DECADE = 10
THRESH = (100.0, 300.0, 1000.0)
GBR = 'data/country-packs/GBR/'
RECEIPTS_PCT_GDP = next(float(r['pct_gdp']) for r in csv.DictReader(open(GBR + 'receipts.csv')) if r['line'] == 'total_current')              # the pack: total current receipts, 2025-26 forecast, % of GDP (a constant share of GDP in these cells: the model carries no path of it)
SPEND_PCT_GDP = next(float(r['pct_gdp']) for r in csv.DictReader(open(GBR + 'public_expenditure.csv')) if r['function'] == 'total')           # the pack: total public expenditure, 2019 outturn, % of GDP (constant share here, as the receipts)
LISTED_PCT_GDP = 84.1                                    # UK listed-company market capitalisation, Dec 2024, % of GDP: OECD Corporate Governance Factbook 2025 as reported by OA-20261212-01 (unverified; not read at source); held at a constant share of GDP (an assumption)
PAYMENT_MARKS = (55.0, 66.0)                             # Alaska POMV draw as % of general-fund revenue, as reported by OA-20261212-01 (two APFC pages that do not reconcile): comparators, not thresholds
LEVELS = (10.0, 30.0, 100.0, 300.0, 1000.0)
YEARS = (25, 50, 100, 200, 300)
TERMS = ('return', 'receipts', 'refunds_paid', 'costs_paid', 'replacement_paid', 'release_and_repaid', 'cap_cut_and_rebate', 'planned_draw')
SIGN = dict(zip(TERMS, (1, 1, -1, -1, -1, -1, -1, -1)))


def terms(r, seed_pct):
    """Per path and year (T, P), in pounds: the signed terms of the stock identity and the closing stock, as `results/292c-headline/run.py` `flows`; the residual is the identity's check."""
    f = r['fund']
    g = lambda k: np.asarray(f[k], float)
    gdp = np.asarray(r['gdp'], float)
    z = np.zeros_like(gdp)
    shift = lambda v: np.vstack([np.zeros((1, v.shape[1])), v[:-1]])
    stock, rr = g('stock'), g('rr')
    prev0 = shift(stock)
    prev0[0] = seed_pct / 100.0 * gdp[0]
    draw, rep = (g(k) if k in f else z for k in ('gov_draw', 'gov_repaid'))
    carried_prev = shift(g('unpaid') - g('carried_paid'))
    rec = (np.asarray(r['M1a'], float) + np.asarray(r['M1b'], float)) / 100.0 * gdp + (g('due') - carried_prev)
    leave = (g('release') + rep) if bool(f['cap_on']) else (g('extra_used') + rep)
    cutrb = g('cap_cut') + g('rebate') if 'cap_cut' in f else z
    t = dict(**{'return': rr * prev0}, receipts=rec, refunds_paid=g('paidS') + g('paidL') + g('carried_paid'), costs_paid=g('cost_paid'), replacement_paid=g('repl_paid'), release_and_repaid=leave,
             cap_cut_and_rebate=cutrb, planned_draw=g('dC_plan') + g('dL_plan'))
    resid = (stock - prev0) - sum(SIGN[k] * t[k] for k in TERMS)
    return t, stock, prev0, gdp, resid, rr


def decades(T):
    return [(a, min(a + DECADE - 1, T)) for a in range(1, T + 1, DECADE)]


def cell_rows(sit, x, levy, P):
    c = hl.cell(sit, levy=levy, x=x)
    raw, hk, ctx0, th2, xs = hl.run_cell(c, SEED, 0, P)
    t, stock, prev0, gdp, resid, rr = terms(raw.r, c['seed_pct'])
    T = gdp.shape[0]
    Lp = 100.0 * stock / gdp
    paused, started = np.asarray(hk.PAUSED, bool), np.asarray(hk.STARTED, bool)
    gg = np.vstack([np.full((1, gdp.shape[1]), np.nan), gdp[1:] / gdp[:-1] - 1.0])
    yr = min(100, T)
    order = np.argsort(Lp[yr - 1], kind='stable')
    pick = {'P10': int(order[int(0.10 * (P - 1))]), 'P50': int(order[(P - 1) // 2]), 'P90': int(order[int(0.90 * (P - 1))])}
    path_rows, med_rows = [], []
    for (a, b) in decades(T):
        i0, i1 = a - 1, b
        gopen = gdp[max(a - 2, 0)]                                                          # GDP of the year before the decade (year 1: the year-1 GDP)
        dec = {k: 100.0 * t[k][i0:i1].sum(axis=0) / gopen for k in TERMS}                    # (P,) % of the opening GDP
        lopen, lclose = 100.0 * prev0[i0] / gopen, 100.0 * stock[i1 - 1] / gopen
        delta = lclose - lopen
        res = delta - sum(SIGN[k] * dec[k] for k in TERMS)
        pz = paused[i0:i1].mean(axis=0)
        sv = started[i0:i1].mean(axis=0)
        for lab, p in pick.items():
            path_rows.append(dict(situation=sit, x=x, levy=levy, path=lab, path_index=p, decade=f'{a}-{b}', L_open=lopen[p], L_close_pct_of_opening_gdp=lclose[p], L_close_pct_gdp=100.0 * stock[i1 - 1, p] / gdp[i1 - 1, p],
                                  **{k: SIGN[k] * dec[k][p] for k in TERMS}, change=delta[p], residual=res[p], paused_share=pz[p], started_share=sv[p], return_rate=float(np.median(rr[i0:i1, p])), gdp_growth=float(np.nanmedian(gg[i0:i1, p]))))
        med_rows.append(dict(situation=sit, x=x, levy=levy, decade=f'{a}-{b}', L_open_median=float(np.median(lopen)), L_close_p10=float(np.percentile(100.0 * stock[i1 - 1] / gdp[i1 - 1], 10)),
                             L_close_median=float(np.median(100.0 * stock[i1 - 1] / gdp[i1 - 1])), L_close_p90=float(np.percentile(100.0 * stock[i1 - 1] / gdp[i1 - 1], 90)),
                             **{k: float(np.median(SIGN[k] * dec[k])) for k in TERMS}, change_median=float(np.median(delta)), paused_share=float(pz.mean()), started_share=float(sv.mean()),
                             return_rate_median=float(np.median(rr[i0:i1])), gdp_growth_median=float(np.nanmedian(gg[i0:i1])), max_abs_residual=float(np.abs(res).max())))
    cross_rows = []
    med_curve = np.median(Lp, axis=1)
    for th in THRESH:
        hit = Lp >= th
        anyp = hit.any(axis=0)
        first = np.where(anyp, hit.argmax(axis=0) + 1, 0)
        mh = np.nonzero(med_curve >= th)[0]
        cross_rows.append(dict(situation=sit, x=x, levy=levy, threshold_pct_gdp=th, share_of_paths_crossing=float(anyp.mean()), first_year_p10=float(np.percentile(first[anyp], 10)) if anyp.any() else None,
                               first_year_median=float(np.median(first[anyp])) if anyp.any() else None, first_year_p90=float(np.percentile(first[anyp], 90)) if anyp.any() else None, median_path_first_year=int(mh[0] + 1) if len(mh) else None))
    fl = raw.fl
    W = np.einsum('tnp,n->tp', fl['w0'], fl['wt']) * fl['adults_k']                       # household wealth (as `revenue.follow`: lines x weights x adults), the run's own path, in the units of the GDP
    pay = t['replacement_paid']
    meas = lambda idx, tt: dict(L_pct_gdp=Lp[tt, idx], L_pct_wealth=100.0 * stock[tt, idx] / W[tt, idx], L_x_receipts=Lp[tt, idx] / RECEIPTS_PCT_GDP, L_x_expenditure=Lp[tt, idx] / SPEND_PCT_GDP,
                                L_pct_listed=Lp[tt, idx] / LISTED_PCT_GDP * 100.0, payment_pct_receipts=100.0 * pay[tt, idx] / gdp[tt, idx] / (RECEIPTS_PCT_GDP / 100.0))
    brow = []
    ar = np.arange(Lp.shape[1])
    for th in LEVELS:
        hit = Lp >= th
        anyp = hit.any(axis=0)
        first = np.where(anyp, hit.argmax(axis=0), 0)
        if anyp.any():
            m = meas(ar[anyp], first[anyp])
            brow.append(dict(situation=sit, x=x, levy=levy, kind='level', key=f'L reaches {th:g}% of GDP', paths_pct=100.0 * anyp.mean(), year_median=float(np.median(first[anyp] + 1)), **{k: float(np.median(v)) for k, v in m.items()}))
        else:
            brow.append(dict(situation=sit, x=x, levy=levy, kind='level', key=f'L reaches {th:g}% of GDP', paths_pct=0.0))
    for y in YEARS:
        if y <= T:
            m = meas(ar, np.full(ar.shape, y - 1))
            brow.append(dict(situation=sit, x=x, levy=levy, kind='year', key=f'year {y}', paths_pct=100.0, year_median=float(y), **{k: float(np.median(v)) for k, v in m.items()}))
    ratio = 100.0 * pay / gdp / (RECEIPTS_PCT_GDP / 100.0)
    for mk in PAYMENT_MARKS:
        hit = ratio >= mk
        anyp = hit.any(axis=0)
        first = np.where(anyp, hit.argmax(axis=0), 0)
        brow.append(dict(situation=sit, x=x, levy=levy, kind='payment', key=f'payments reach {mk:g}% of receipts', paths_pct=100.0 * anyp.mean(), year_median=float(np.median(first[anyp] + 1)) if anyp.any() else None))
    brow.append(dict(situation=sit, x=x, levy=levy, kind='payment', key='peak payments, % of receipts (median over paths)', paths_pct=100.0, payment_pct_receipts=float(np.median(ratio.max(axis=0)))))
    wealth_ratio_y1 = float(np.median(W[0] / gdp[0]))
    L_years = {y: float(np.median(Lp[y - 1])) for y in (10, 25, 50, 100, 200, 300) if y <= T}
    return path_rows, med_rows, cross_rows, brow, dict(wealth_to_gdp_year1=wealth_ratio_y1, receipts_pct_gdp=RECEIPTS_PCT_GDP, spend_pct_gdp=SPEND_PCT_GDP, listed_pct_gdp=LISTED_PCT_GDP, situation=sit, x=x, levy=levy, solved_x=float(xs), paths=int(P), horizon=int(T), picks=pick, median_L_pct_gdp=L_years, max_abs_residual_pct_gdp=float(np.abs(100.0 * resid / gdp).max()),
                                                  cap_on=bool(raw.r['fund']['cap_on']), release_max=float(np.abs(np.asarray(raw.r['fund']['release'], float)).max()), return_rate_median=float(np.median(rr)),
                                                  gdp_growth_median=float(np.nanmedian(gg)))


def wcsv(path, rows):
    if rows:
        with open(path, 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)


def main():
    os.makedirs(A_.out, exist_ok=True)
    P = 50 if A_.smoke else A_.paths
    if A_.smoke:
        hl.H = 30
    nets = A_.nets.split(',')[:1] if A_.smoke else A_.nets.split(',')
    pr, mr, cr, br, info = [], [], [], [], []
    for n in nets:
        a, b, c, e, d = cell_rows(A_.sit, A_.x, n, P)
        pr += a; mr += b; cr += c; br += e; info.append(d)
        print(json.dumps(d), flush=True)
    tag = f'{A_.sit}_x{A_.x:g}'
    wcsv(f'{A_.out}/decade_paths_{tag}.csv', pr)
    wcsv(f'{A_.out}/decade_median_{tag}.csv', mr)
    wcsv(f'{A_.out}/crossings_{tag}.csv', cr)
    allk = []
    for q in br:
        allk += [k for k in q if k not in allk]
    wcsv(f'{A_.out}/bases_{tag}.csv', [{k: q.get(k) for k in allk} for q in br])
    json.dump(info, open(f'{A_.out}/info_{tag}.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

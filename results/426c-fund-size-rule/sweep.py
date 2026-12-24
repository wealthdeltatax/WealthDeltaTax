"""426c S3: the fund-size rule on the 14 council cells. Run only after 425c (the lien) is merged: the sweep must run on the lien-fixed model, switch on (brief 426c).
Cells: run 9's council cells (as run.py): proactive council (364c base control, lag 1), 288c headline cell, tranche levy N1, situations a and b at x 5, 10, 20, 30, 40, 50, 70. Each against the unconstrained council (no cap) and the rule at confidence 1-in-6, 20, 200 x horizon 1, 5 years x commit_share 0, 0.5, 1 (cap_release replace).
Seeds 20261118 to 20261120, 500 paths, 300 years. Per run: fund % of GDP at year 100 (median, P90), the three axes (paths with breach, severity bands), years to the six and the nine (median) and the share that never gets there (headline `aggregates`), and the binding term by decade (the share of T of each of a, b, c, d, median over paths and the decade's years; `binding` the largest).
Amended 2026-12-16 (brief 426c S3, OA-20261216-01): the first S3 (report_s3.md, 18 settings, `as_built`) is read again with a diagnostic table, and two labelled commitment bases are added: `full` (the whole planned schedule's commitment from launch) and `incremental` (the revenue replaced so far, with a release that keeps the next step's commitment free). Settings per cell and seed: the unconstrained council; `as_built` at (1-in-20, 1 year, share 0.5) and (1-in-200, 5 years, share 1); `full` and `incremental` at confidence 1-in-20 and 1-in-200 x horizon 1 and 5 x share 0.5 and 1 (16).
Diagnostics for every arm: the political shortfall (the breach share, the share of path-years in breach, the cumulative gap in % of GDP-years); unpaid refunds and unpaid costs after S and L (share of paths, the median path's peak and the mean cumulative, % of GDP); the years L backstops S; by decade the share of path-years the fund holds at least the accrued provisions (a) and at least the refund-and-stress requirement T0 (the target at commit_share 0: a + b + stress; at 1-in-20, 1 year for the unconstrained arm, the arm's own confidence and horizon otherwise).
Usage (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/426c-fund-size-rule/sweep.py --workers 4 --out out     (--smoke: 50 paths, 25 years, one seed, x 10 and 30, three settings)"""
import sys, os, csv, json, argparse, importlib.util
from multiprocessing import Pool
ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=500)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--out', default='out')
A_ = ap.parse_args()
XS, SITS, SEEDS = (5, 10, 20, 30, 40, 50, 70), ('a', 'b'), (20261118, 20261119, 20261120)
HS = (1, 5)


def load(name, path, argv):
    old = sys.argv
    sys.argv = argv
    try:
        s = importlib.util.spec_from_file_location(name, path)
        m = importlib.util.module_from_spec(s)
        sys.modules[name] = m
        s.loader.exec_module(m)
    finally:
        sys.argv = old
    return m


sys.path.insert(0, 'model')
sys.path.insert(0, 'results/292c-headline')
fd = load('fd398', 'results/398c-funding-decomposition/run.py', ['x', '--smoke'] if A_.smoke else ['x'])
hl = fd.hl
import numpy as np
import arms9
from model_v3.core import fund_size as fz, waterfall as wf
arms9.install(hl)
BASE = dict(arms9.BASE_CTL, lag=1)
H = 25 if A_.smoke else 300
hl.H = H
DECADES = tuple(range(1, 4 if A_.smoke else 11))


def settings():
    s = [dict(rule='off'), dict(rule='on', basis='as_built', n=20, h=1, share=0.5), dict(rule='on', basis='as_built', n=200, h=5, share=1.0)]
    if A_.smoke:
        return s + [dict(rule='on', basis=b, n=20, h=1, share=0.5) for b in ('full', 'incremental')]
    return s + [dict(rule='on', basis=b, n=n, h=h, share=sh) for b in ('full', 'incremental') for n in (20, 200) for h in HS for sh in (0.5, 1.0)]


def cell(job):
    sit, x, seed, st, P = job
    c = hl.cell(sit, levy='N1', x=x)
    if st['rule'] == 'on':
        c = dict(c, fcap=wf.cap_setting(dict(fund_size_rule='on', fund_size_confidence=st['n'], fund_size_horizon=st['h'], commit_share=st['share'], commit_basis=st['basis'], cap_release='replace')))
    arms9.CTL[0] = dict(BASE)
    try:
        raw, hk, ctx0, th2, xs = hl.run_cell(c, seed, 0, P)
    finally:
        arms9.CTL[0] = None
    if type(hk).__name__ != 'ProCouncil' or hk.ctl is None:
        raise RuntimeError('the run did not build the study hook with the control')
    f = raw.r['fund']
    ex = hl.extract(c, raw, hk, ctx0, th2, full=False)
    s, t = ex['series'], ex['times']
    ag = hl.aggregates({k: np.asarray(v, float) for k, v in s.items()}, t)
    fund = np.asarray(s['fund_pct_gdp'], float)
    y = min(100, fund.shape[0]) - 1
    ax = ag['axes']
    g = lambda k: np.asarray(f[k], float)
    gdp, stock, rr = np.asarray(raw.r['gdp'], float), g('stock'), g('rr')
    pct = lambda v: 100.0 * v / gdp
    unmet, ru, cu = pct(g('unmet')), pct(g('unpaid')), pct(g('cost_unpaid'))
    pk = lambda v: float(np.median(v.max(axis=0)))
    row = dict(situation=sit, x=x, seed=seed, rule=st['rule'], basis=st.get('basis', ''), n=st.get('n', ''), h=st.get('h', ''), share=st.get('share', ''), paths=int(fund.shape[1]), fund_y100_p50=float(np.median(fund[y])), fund_y100_p90=float(np.percentile(fund[y], 90)),
               breach=ax['paths_with_breach'], sev_bands=json.dumps(ax['severity']), six_median=ag['six']['median'], nine_median=ag['nine']['median'], six_never=ag['six']['never'], nine_never=ag['nine']['never'],
               pol_annual=float((unmet > fd.BREACH).mean()), pol_cum=float(unmet.sum(axis=0).mean()),
               ref_unpaid_paths=float((ru > 1e-6).any(axis=0).mean()), ref_unpaid_peak=pk(ru), ref_unpaid_cum=float(ru.sum(axis=0).mean()),
               cost_unpaid_paths=float((cu > 1e-6).any(axis=0).mean()), cost_unpaid_peak=pk(cu), cost_unpaid_cum=float(cu.sum(axis=0).mean()),
               l_backstop_years=float(np.asarray(f['l_backstop_n'], float).mean()))
    shift = lambda v: np.vstack([np.zeros((1, v.shape[1])), v[:-1]])
    ref = g('due') - shift(g('unpaid') - g('carried_paid'))
    take = np.maximum((np.asarray(raw.r['M1a'], float) + np.asarray(raw.r['M1b'], float)) / 100.0 * gdp - ref, 0.0)
    lam, shock, rg = fz.stress(rr, ref, gdp, st.get('n', 20), st.get('h', 1))
    tm = fz.terms(ref, g('unpaid'), g('cost_due'), g('dC_plan') + g('dL_plan'), g('D'), take, gdp, lam[:, None], shock[:, None], rg[:, None], 0.0)
    for b in DECADES:
        lo, hi = (b - 1) * 10, min(b * 10, stock.shape[0])
        row[f'dec{b}_ge_a'], row[f'dec{b}_ge_T0'] = float((stock[lo:hi] >= tm['a'][lo:hi]).mean()), float((stock[lo:hi] >= tm['T'][lo:hi]).mean())
    if st['rule'] == 'on':
        rec = {k: np.asarray(f[f'size_{k}'], float) for k in 'abcdT'}
        den = np.maximum(rec['T'], 1e-300)
        for b in DECADES:
            lo, hi = (b - 1) * 10, min(b * 10, rec['T'].shape[0])
            part = {k: float(np.median((rec[k][lo:hi] / den[lo:hi]))) for k in 'abcd'}
            row.update({f'dec{b}_{k}': v for k, v in part.items()})
            row[f'dec{b}_binding'] = max(part, key=part.get)
        row['skipped_share_of_years'] = float((np.asarray(f['cap_skipped']) > 0).mean()) if 'cap_skipped' in f else ''
    return row


def main():
    os.makedirs(A_.out, exist_ok=True)
    P = 50 if A_.smoke else A_.paths
    sd = SEEDS[:1] if A_.smoke else SEEDS
    jobs = [(sit, x, seed, st, P) for sit in SITS for x in ((10, 30) if A_.smoke else XS) for seed in sd for st in settings()]
    if A_.workers > 1:
        with Pool(min(A_.workers, len(jobs))) as pool:
            rows = pool.map(cell, jobs, chunksize=1)
    else:
        rows = [cell(j) for j in jobs]
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(f'{A_.out}/runs.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)
    json.dump(dict(brief='426c', stage='S3', smoke=A_.smoke, horizon=H, paths=P, seeds=list(sd), control=BASE, runs=len(rows), settings=len(settings())), open(f'{A_.out}/meta.json', 'w'), indent=1, sort_keys=True)
    print(json.dumps(dict(runs=len(rows))), flush=True)


if __name__ == '__main__':
    main()

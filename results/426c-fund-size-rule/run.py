"""426c S1: where the fund's 18 to 31 times GDP comes from, against the four actuarial terms of core/fund_size.py. Analysis only: no model file, default or register row changes.
The cells are run 9's council cells (392c, as results/409c-limits-of-the-nine/run.py): the proactive council (364c base control, lag 1), 288c headline cell, tranche levy N1, seed 20261118, the situations a and b at the paces x 5, 10, 20, 30, 40, 50, 70 (14 cells). No fund_cap is set (read from the cell: `fcap` is None).
Beside them the unreactive council at x 10 (401c's fixed-return cell, `council` unreactive): the brief's early check, a fund of 18 (a) and 31 (b) times GDP at year 100 (401c / 398c: 1,810% and 3,140%).
The run is 105 years (the stress windows of years up to 100 look 5 years on). For years 20, 50 and 100 and, on every path, each term as % of the year's GDP, from the run's own records (refund claims = due less the carried unpaid, costs due, planned draw, D, receipts M1a + M1b, the earned return, GDP):
a accrued refund provisions, b 12-month liquidity, d the replacement commitment (full, share 1), the stress parts (the refund shock and lam) for confidence 1-in-6, 20, 100, 200 and horizon 1, 5 years, and the target T for commit_share 0, 0.5, 1. Checks: a + b + c + share x d = T on every path; the fund S + L = stock.
Usage (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/426c-fund-size-rule/run.py --workers 4 --out out     (--smoke: 50 paths, 25 years, x 10 and 30, year 20 only)"""
import sys, os, csv, json, argparse, importlib.util
from multiprocessing import Pool
ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=1000)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--out', default='out')
A_ = ap.parse_args()
H, XS, SITS, YEARS = 105, (5, 10, 20, 30, 40, 50, 70), ('a', 'b'), (20, 50, 100)
NS, HS, SHARES = (6, 20, 100, 200), (1, 5), (0.0, 0.5, 1.0)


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
from model_v3.core import fund_size as fz
arms9.install(hl)
BASE = dict(arms9.BASE_CTL, lag=1)
if A_.smoke:
    H, YEARS = 25, (20,)
hl.H = H
SEED = fd.SEED
pc = lambda v, q: float(np.percentile(np.asarray(v, float), q))


def cell(job):
    sit, x, P, council = job
    c = hl.cell(sit, levy='N1', x=x)
    arms9.CTL[0] = dict(BASE) if council == 'proactive' else None
    try:
        raw, hk, ctx0, th2, xs = hl.run_cell(c, SEED, 0, P)
    finally:
        arms9.CTL[0] = None
    if council == 'proactive' and (hk.ctl is None or type(hk).__name__ != 'ProCouncil'):
        raise RuntimeError(f'the run built {type(hk).__mro__[:4]}, not the study hook with the control')
    if c['fcap'] is not None:
        raise RuntimeError('a fund_cap is on in the cell')
    r, f = raw.r, raw.r['fund']
    g = lambda k: np.asarray(f[k], float)
    gdp, stock, rr = np.asarray(r['gdp'], float), g('stock'), g('rr')
    shift = lambda v: np.vstack([np.zeros((1, v.shape[1])), v[:-1]])
    ref = g('due') - shift(g('unpaid') - g('carried_paid'))                                    # the year's refund claims (due holds the carried unpaid too)
    unpaid, cost, planned, D = g('unpaid'), g('cost_due'), g('dC_plan') + g('dL_plan'), g('D')
    take = np.maximum((np.asarray(r['M1a'], float) + np.asarray(r['M1b'], float)) / 100.0 * gdp - ref, 0.0)     # the year's receipts net of the refund claims
    chk = float(np.abs(g('S_short') + g('L') - stock).max() / max(np.abs(stock).max(), 1e-30))
    rows, dev = [], 0.0
    for n in NS:
        for h in HS:
            lam, shock, rg = fz.stress(rr, ref, gdp, n, h)
            for y in YEARS:
                i = y - 1
                row = dict(council=council, situation=sit, x=x, n=n, h=h, year=y, paths=int(gdp.shape[1]), lam=float(lam[i]), shock_pct_gdp=100.0 * float(shock[i]), rg=float(rg[i]))
                fund = 100.0 * stock[i] / gdp[i]
                floor = 100.0 * (g('S_target')[i] + g('L_target')[i]) / gdp[i]                           # S* + L*: what the fund keeps whatever the rule says
                row.update(fund_p50=pc(fund, 50), fund_p90=pc(fund, 90), fund_mean=float(fund.mean()), floor_p50=pc(floor, 50))
                for sh in SHARES:
                    tm = fz.terms(ref[i], unpaid[i], cost[i], planned[i], D[i], take[i], gdp[i], lam[i], shock[i], rg[i], sh)
                    dev = max(dev, float(np.abs(tm['a'] + tm['b'] + tm['c'] + sh * tm['d'] - tm['T']).max() / max(np.abs(tm['T']).max(), 1e-30)))
                    pct = lambda v: 100.0 * v / gdp[i]
                    if sh == 0.0:
                        row.update(a_p50=pc(pct(tm['a']), 50), b_p50=pc(pct(tm['b']), 50), d_p50=pc(pct(tm['d']), 50), d_p90=pc(pct(tm['d']), 90))
                    row.update({f'T{sh:g}_p50': pc(pct(tm['T']), 50), f'T{sh:g}_p90': pc(pct(tm['T']), 90), f'c{sh:g}_p50': pc(pct(tm['c']), 50), f'over{sh:g}_p50': pc(stock[i] / np.maximum(tm['T'], 1e-300), 50), f'above{sh:g}': float((stock[i] > tm['T']).mean())})
                row.update(above_a=float((stock[i] > ref[i] * fz.SETTLE + unpaid[i]).mean()), above_ab=float((stock[i] > tm['a'] + tm['b']).mean()), above_d=float((stock[i] > tm['d']).mean()))
                rows.append(row)
    info = dict(council=council, situation=sit, x=x, paths=int(gdp.shape[1]), horizon=int(gdp.shape[0]), fund_cap_on=False, stock_vs_S_plus_L_rel_err=chk, parts_sum_max_rel_dev=dev, breach_share=float((100.0 * g('unmet') / gdp > fd.BREACH).any(axis=0).mean()))
    return rows, info


def main():
    os.makedirs(A_.out, exist_ok=True)
    P = 50 if A_.smoke else A_.paths
    jobs = [(sit, x, P, 'proactive') for sit in SITS for x in ((10, 30) if A_.smoke else XS)] + [(sit, 10, P, 'unreactive') for sit in SITS]
    if A_.workers > 1:
        with Pool(min(A_.workers, len(jobs))) as pool:
            res = pool.map(cell, jobs, chunksize=1)
    else:
        res = [cell(j) for j in jobs]
    rows = [r for rs, _ in res for r in rs]
    infos = [i for _, i in res]
    with open(f'{A_.out}/terms.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    ok = all(i['stock_vs_S_plus_L_rel_err'] < 1e-9 and i['parts_sum_max_rel_dev'] < 1e-9 and not i['fund_cap_on'] for i in infos)
    json.dump(dict(cells=infos, all_checks_ok=ok, smoke=A_.smoke), open(f'{A_.out}/summary.json', 'w'), indent=1)
    json.dump(dict(brief='426c', stage='S1', smoke=A_.smoke, horizon=hl.H, paths=P, seed=SEED, control=BASE, years=YEARS, confidences=NS, horizons=HS, shares=SHARES,
                   constants=dict(SETTLE=fz.SETTLE, BUFFER=fz.BUFFER, LAM_MAX=fz.LAM_MAX, RG_MIN=fz.RG_MIN)), open(f'{A_.out}/meta.json', 'w'), indent=1, sort_keys=True)
    print(json.dumps(dict(all_checks_ok=ok, cells=len(infos))), flush=True)


if __name__ == '__main__':
    main()

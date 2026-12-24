"""409c S1: what limits the nine under the proactive council, years 1 to 50 by decade. Analysis only: no model file, default or register row changes.
The cells are run 9's council cells (392c): the proactive council (364c base control, lag 1) on the 288c headline cell, tranche levy N1, 1,000 paths, seed 20261118, the two situations (a, b) at the paces x 5, 10, 20, 30, 40, 50, 70 (14 cells, never pooled). The control is put on the run's council
classes as `results/292c-headline/arms9.py` `install` does it. The horizon is 50 years (the run is causal: years 1 to 50 equal those of a 300-year run, so the shorter run is the same numbers for them).
The decade is read with 398c's own functions (`results/398c-funding-decomposition/run.py` `series`, `measures`, loaded here, not copied): what funds the replaced revenue D (M1d), as shares of D from the take (M1a), the corporate levy (M1b), the fund's net income (M1c, and its return) and the gap.
Beside it, from the control's own record: the pace (the mean level f = j / h of the cap, the share of years at the top level, throttled below it, reversing), the share of the nine replaced at the decade's close (phi), and the fund over GDP.
THE BINDING CONSTRAINT of a decade (a label, thresholds below, read on the median path): `pace` when the control sits at the top level in at least TOP_PACE of the decade's years (the planned step at the cap x binds: only a faster x shortens the nine),
`runway` when it sits at the top in under TOP_RUN of them (the fund's runway throttles the pace: a bigger or faster-growing fund would), `mixed` between, `done` when the nine are replaced at the close of the previous decade, `n/a` before the cuts start.
Checks (summary.json): the decade sums equal the 50-year sums (D, take, levy, fund income); the shares of D sum to one; 398c's sources identity and 383c's stock identity close; the years at each level sum to the started years.
Usage (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/409c-limits-of-the-nine/run.py --workers 4 --out out     (--smoke: 50 paths, 20 years, x 10 and 30)"""
import sys, os, csv, json, argparse, importlib.util
from multiprocessing import Pool
ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=1000)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--out', default='out')
A_ = ap.parse_args()
HORIZON, XS, SITS = 50, (5, 10, 20, 30, 40, 50, 70), ('a', 'b')
TOP_PACE, TOP_RUN = 0.8, 0.5
CTL = None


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
arms9.install(hl)
BASE = dict(arms9.BASE_CTL, lag=1)
hl.H = 20 if A_.smoke else HORIZON
SEED = fd.SEED


def label(top, phi_prev, started):
    if started == 0:
        return 'n/a'
    if phi_prev is not None and phi_prev >= 1.0 - 1e-9:
        return 'done'
    return 'pace' if top >= TOP_PACE else ('runway' if top < TOP_RUN else 'mixed')


def cell(job):
    sit, x, P = job
    c = hl.cell(sit, levy='N1', x=x)
    arms9.CTL[0] = dict(BASE)
    try:
        raw, hk, ctx0, th2, xs = hl.run_cell(c, SEED, 0, P)
    finally:
        arms9.CTL[0] = None
    if hk.ctl is None or type(hk).__name__ != 'ProCouncil':
        raise RuntimeError(f'the run built {type(hk).__mro__[:4]}, not the study hook with the control')
    s = fd.series(raw, c['seed_pct'])
    T, Pn = s['gdp'].shape
    lv, started = np.asarray(hk.ctl.LEVEL), np.asarray(hk.STARTED, bool)
    h = hk.ctl.h
    phi = np.asarray(hk.phi_group(None), float)
    Lp = 100.0 * s['stock'] / s['gdp']
    rows, phi_prev = [], None
    chk = dict(D=0.0, take=0.0, levy=0.0, fund=0.0)
    dev = 0.0
    tot = {k: 0.0 for k in chk}
    for (a, b) in fd.decades(T):
        sl = slice(a - 1, b)
        m = fd.measures(s, None, a, b)
        ys = started[sl].sum(axis=0)
        top = np.where(ys > 0, (started[sl] & (lv[sl] == h)).sum(axis=0) / np.maximum(ys, 1), np.nan)
        thr = np.where(ys > 0, (started[sl] & (lv[sl] < h) & (lv[sl] >= 0)).sum(axis=0) / np.maximum(ys, 1), np.nan)
        rev = np.where(ys > 0, (started[sl] & (lv[sl] < 0)).sum(axis=0) / np.maximum(ys, 1), np.nan)
        fm = np.where(ys > 0, (np.maximum(lv[sl], 0) / h * started[sl]).sum(axis=0) / np.maximum(ys, 1), np.nan)
        med = lambda v: fd.pct(v, 50)
        tot_sh = m['sh_take'] + m['sh_levy'] + m['sh_fund'] + m['sh_gap'] - 1.0                         # per path (the medians of the parts do not add to one)
        dev = max(dev, float(np.nanmax(np.abs(tot_sh))) if np.isfinite(tot_sh).any() else 0.0)
        phi_med = med(phi[b - 1])
        rows.append(dict(situation=sit, x=x, decade=f'{a}-{b}', paths=int(Pn), started_share=float((ys > 0).mean()), D_pct_gdp=med(m['M1d']), sh_take=med(m['sh_take']), sh_levy=med(m['sh_levy']), sh_fund=med(m['sh_fund']), sh_return=med(m['sh_return']),
                         sh_gap=med(m['sh_gap']), L_close_pct_gdp=med(Lp[b - 1]), level_f_mean=med(fm), top_share=med(top), throttled_share=med(thr), reversing_share=med(rev), phi_nine_close=phi_med, phi_nine_close_p10=fd.pct(phi[b - 1], 10),
                         phi_nine_close_p90=fd.pct(phi[b - 1], 90), binding=label(med(top) if med(top) is not None else 0.0, phi_prev, int((ys > 0).sum()))))
        phi_prev = phi_med
        g = s['gdp']
        for k, v in (('D', s['M1d']), ('take', s['M1a']), ('levy', s['M1b']), ('fund', s['M1c'])):
            chk[k] += float(fd.dsum(v * g, a, b).sum())
    for k, v in (('D', s['M1d']), ('take', s['M1a']), ('levy', s['M1b']), ('fund', s['M1c'])):
        tot[k] = float((v * s['gdp'])[:T].sum())
    info = dict(situation=sit, x=x, paths=int(Pn), horizon=int(T), decade_sums_rel_err=max(abs(chk[k] - tot[k]) / max(abs(tot[k]), 1e-30) for k in chk), sources_identity_ok=bool(s['resid_sources'].max() < fd.RES_TOL),
                stock_identity_ok=bool(max(s['resid_383c'].max(), s['resid_m1c'].max()) < fd.RES_TOL), years_at_ok=bool(int(started.sum()) == int(sum(((started & (lv == v)).sum()) for v in range(-h, h + 1)))),
                share_sum_max_dev=dev, breach_share=float((s['unmet_pct'] > fd.BREACH).any(axis=0).mean()))
    return rows, info


def main():
    os.makedirs(A_.out, exist_ok=True)
    P = 50 if A_.smoke else A_.paths
    jobs = [(sit, x, P) for sit in SITS for x in ((10, 30) if A_.smoke else XS)]
    if A_.workers > 1:
        with Pool(min(A_.workers, len(jobs))) as pool:
            res = pool.map(cell, jobs, chunksize=1)
    else:
        res = [cell(j) for j in jobs]
    rows = [r for rs, _ in res for r in rs]
    infos = [i for _, i in res]
    keys = list(rows[0])
    with open(f'{A_.out}/decades.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)
    ok = all(i['decade_sums_rel_err'] < 1e-9 and i['sources_identity_ok'] and i['stock_identity_ok'] and i['years_at_ok'] and i['share_sum_max_dev'] < 1e-6 for i in infos)
    json.dump(dict(cells=infos, all_checks_ok=ok, smoke=A_.smoke), open(f'{A_.out}/summary.json', 'w'), indent=1)
    json.dump(dict(all_checks_ok=ok), open(f'{A_.out}/checks.json', 'w'))
    json.dump(dict(brief='409c', stage='S1', smoke=A_.smoke, horizon=hl.H, paths=P, seed=SEED, control=BASE, cells=len(jobs), thresholds=dict(top_pace=TOP_PACE, top_runway=TOP_RUN)), open(f'{A_.out}/meta.json', 'w'), indent=1, sort_keys=True)
    print(json.dumps(dict(all_checks_ok=ok, cells=len(infos))), flush=True)


if __name__ == '__main__':
    main()

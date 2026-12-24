"""425c S3: what the pension-gain lien does (brief 425c; follows 421c, results/421c-receipts-trace/). The 419c cells (situation a, levy coupled to retirement (411c), holder settings central, x 10, end threshold GBP 150k, 1,000 paths, seed 20261118) with the switch
`pension_gain_lien` off and on: productivity none and p10 (10%, capital share 0.4, asset pass 0.5) x the payment threshold's index gdp_pc, asset (424c) and none (held in pounds) = 12 cells. 421c's driver is loaded for its patches (the burden Tap spy, route and assessment
counters), not copied; this one adds the switch (`Ctx.pglien`, set through the cell's `replace`), the threshold index, and counts what the kernel hands to the lien callback by itself: the lien carried for a unit-free line is the callback's total in an assessment less the routes' excess (`kernel._cap`).
Per cell, mean over years 91 to 100 and paths (billions of pounds a year unless said): the gain tax assessed, charged to a route, carried to the lien for a unit-free line, charged to nothing (assessed less the other two); the lien ledger (new, accrued, settled at deaths, written off; the balance as % of GDP at year 100); the receipts; the fund at year 100 (% of GDP);
the breach share (a year with unmet over 1% of GDP), the severity (the mean, over the paths that breach, of the worst year's unmet, % of GDP) and the payers (% of adults). Early check (421c): off, index gdp_pc, none: assessed 699.1, charged to no route 294.0; and (419c) the breach shares 22.7 (none), 25.7 (p10), else the run stops after writing its files.
Actions only (but --smoke: 20 paths, 150 years): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/425c-pension-lien/run.py --workers N --out out [--smoke]   (by hand: PYTHONPATH=model, no -I)"""
import sys, os, csv, json, time, argparse, importlib.util
from multiprocessing import Pool
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='20 paths, 150 years: a check of the driver, not the study')
ARGS = ap.parse_args()
sys.path.insert(0, 'model')
sys.path.insert(0, 'results/421c-receipts-trace')
_argv = sys.argv
sys.argv = ['x', '--workers', '1', '--out', '/tmp/_rc_unused'] + (['--smoke'] if ARGS.smoke else [])                    # 421c's driver parses its own arguments at import; its main() does not run
_s = importlib.util.spec_from_file_location('rc421', 'results/421c-receipts-trace/run.py')
rc = importlib.util.module_from_spec(_s)
sys.modules['rc421'] = rc
_s.loader.exec_module(rc)
sys.argv = _argv
import numpy as np
import chain as ch

hr, K, bd = rc.hr, rc._K, rc._bd
SEED, N, LO, HI, BREACH = rc.SEED, rc.N, rc.LO, rc.HI, 0.01
PG, IDX, EXR = [None], ['gdp_pc'], [0.0]
_replace = hr.replace
hr.replace = lambda ctx, **kw: _replace(ctx, **kw, pglien=PG[0])                                                  # the switch reaches run_cell's context (a field of Ctx, 425c)
rc._rv.run_lines = lambda *a, **k: (lambda out: (rc.CAP.append((out, k.get('tap'), a[0])), out)[1])(rc._run_lines(*a, **{**k, 'index': IDX[0]}))     # 421c's tap capture with the threshold index of the cell
_cap0 = K._cap


def _cap(book, Lp, hold):
    pay = _cap0(book, Lp, hold)
    if book.cap_cb is not None:
        EXR[0] = EXR[0] + np.maximum(Lp - pay, 0.0)                                                                   # the routes' excess handed to the callback (133c)
    return pay


def _assess(book, *a, **k):
    EXR[0], seen, cb = 0.0, [0.0], book.cap_cb
    if cb is not None:
        def rec(b, ex):
            seen[0] = seen[0] + ex
            return cb(b, ex)
        book.cap_cb = rec
    try:
        fl = rc._spy_assess(book, *a, **k)
    finally:
        book.cap_cb = cb
    tap, pre = rc.SPY[-1], 'd_' if rc.DEATH[0] else ''
    pg = np.maximum(seen[0] - EXR[0], 0.0) * np.ones(book.n)                                                      # what the kernel handed over for a unit-free line: the callback's total less the routes' excess
    rc.PEND[f'{pre}PGL_carried'] = rc.PEND.get(f'{pre}PGL_carried', 0.0) + rc._agg(pg, tap)
    rc.PEND[f'{pre}ROUTE_excess'] = rc.PEND.get(f'{pre}ROUTE_excess', 0.0) + rc._agg(np.asarray(EXR[0], float) * np.ones(book.n), tap)
    return fl


K._cap, K.assess = _cap, _assess
P10 = rc.P10
CELLS = [dict(name=f'{e}_{ix}_{sw}', eff=({} if e == 'none' else P10), ix=ix, pg=(True if sw == 'on' else None)) for e in ('none', 'p10') for ix in ('gdp_pc', 'asset', 'none') for sw in ('off', 'on')]
EXPECT = {'none_gdp_pc_off': 22.7, 'p10_gdp_pc_off': 25.7}


def run(c):
    t0 = time.time()
    PG[0], IDX[0] = c['pg'], c['ix']
    rc.CAP[:], rc.SPY[:] = [], []
    raw, hk, ctx0, th2, x = hr.run_cell(hr.cell('a', eff=c['eff']), SEED, 0, N)
    run_d, tap, base = rc.CAP[-1]
    r, fund = raw.r, raw.r['fund']
    gdp = np.asarray(r['gdp'], float)
    T, P = gdp.shape
    y = min(100, T)
    f = ch.chain(run_d, LO, HI, r['wdt_bn'])
    rt = {k: float(v[LO - 1:HI].mean()) for k, v in tap.routes.items()}
    routes = sum(rt.get(f'{r}_assessed', 0.0) for r in ('A', 'B', 'C', 'Cv', 'D'))                                  # the gain tax charged to a route (the tap's route record, positive assessments)
    allq, pgl = rt['ALL_assessed'], rt.get('PGL_carried', 0.0)
    led = (run_d.get('ledger') or {}).get('rec', {})
    lien = {f'lien_{k}': float(np.mean(np.asarray(v, float)[LO - 1:HI])) for k, v in led.items() if k != 'bal'}
    bal = np.asarray(led['bal'], float).reshape(T, -1).mean(axis=1) if 'bal' in led else None              # the balance by year, billions (the mean over paths)
    gm = gdp.mean(axis=1)
    unmet = 100.0 * np.asarray(fund['unmet'], float) / gdp
    br = (unmet > BREACH).any(axis=0)
    st = np.asarray(fund['stock'], float)
    gbn = float(gdp[LO - 1:HI].mean())
    row = dict(cell=c['name'], effect='none' if not c['eff'] else 'p10', index=c['ix'], switch='on' if c['pg'] else 'off', paths=P, years=T, assessed_bn=allq, charged_routes_bn=routes, pgl_carried_bn=pgl, charged_to_nothing_bn=allq - routes - pgl,
               unalloc_nounits_bn=rt.get('UNALLOC_nounits', float('nan')), route_excess_bn=rt.get('ROUTE_excess', 0.0), receipts_bn=f['receipts'], assessed_net_bn=f['assessed_net'], payers_k=f['payers'], payers_pct_adults=100.0 * f['payers'] / float(np.asarray(run_d['adults_k'], float).sum()),
               lien_bal_y100_pct_gdp=float(100.0 * bal[y - 1] / gm[y - 1]) if bal is not None else float('nan'), lien_bal_91_100_pct_gdp=float(100.0 * (bal[LO - 1:HI] / gm[LO - 1:HI]).mean()) if bal is not None else float('nan'), gdp_bn=gbn,
               breach_pct=100.0 * br.mean(), severity_pct_gdp=float(unmet.max(axis=0)[br].mean()) if br.any() else 0.0, fund_y100_pct_gdp=float((100.0 * st[y - 1] / gdp[y - 1]).mean()), **lien)
    row['wall_s'] = round(time.time() - t0, 1)
    print('done', c['name'], f"{row['wall_s']} s breach {row['breach_pct']:.1f} assessed {allq:.1f} to nothing {row['charged_to_nothing_bn']:.1f}", flush=True)
    return row


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    t0 = time.time()
    if ARGS.workers > 1:
        with Pool(min(ARGS.workers, len(CELLS))) as pool:
            rows = pool.map(run, CELLS, chunksize=1)
    else:
        rows = [run(c) for c in CELLS]
    keys = list(rows[0])
    with open(f'{ARGS.out}/cells.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        for r in rows:
            w.writerow({k: (f'{v:.10g}' if isinstance(v, (float, np.floating)) else v) for k, v in r.items()})
    by = {r['cell']: r for r in rows}
    off = by['none_gdp_pc_off']
    on_tol = max(abs(r['charged_to_nothing_bn']) / max(r['assessed_bn'], 1e-30) for r in rows if r['switch'] == 'on')
    off_same = {n: (r['charged_to_nothing_bn'] + r['pgl_carried_bn']) / r['assessed_bn'] for n, r in by.items() if r['switch'] == 'off'}
    meta = dict(cells=len(rows), paths=N, seed=SEED, smoke=ARGS.smoke, wall_s=round(time.time() - t0), early=dict(assessed=round(off['assessed_bn'], 1), uncharged=round(off['charged_to_nothing_bn'], 1), breach={n: round(by[n]['breach_pct'], 1) for n in EXPECT}),
                on_uncharged_share_max=on_tol, off_pgl_carried_max=max(r['pgl_carried_bn'] for r in rows if r['switch'] == 'off'))
    json.dump(meta, open(f'{ARGS.out}/meta.json', 'w'), indent=1)
    if not ARGS.smoke:
        bad = {}
        if abs(round(off['assessed_bn'], 1) - 699.1) > 0.15 or abs(round(off['charged_to_nothing_bn'], 1) - 294.0) > 0.15:
            bad['421c'] = (off['assessed_bn'], off['charged_to_nothing_bn'])
        bad.update({n: by[n]['breach_pct'] for n in EXPECT if abs(round(by[n]['breach_pct'], 1) - EXPECT[n]) > 0.05})
        if bad:
            sys.exit(f'EARLY CHECK FAILED: {bad} against 421c (699.1 assessed, 294.0 to nothing) and 419c breach {EXPECT}')
        if on_tol > 1e-8 or meta['off_pgl_carried_max'] != 0.0:
            sys.exit(f'FAIL: with the switch on the uncharged share of the assessed tax is {on_tol:.2e} (must be under 1e-8), or off carried {meta["off_pgl_carried_max"]}')


if __name__ == '__main__':
    main()

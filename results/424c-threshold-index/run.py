"""424c: the payment threshold indexed to GDP per head (`gdp_pc`, the default), to the lines' asset values (`asset`) or held in pounds (`none`), side by side (brief 424c; model-specs/phased-threshold-plan.md, Index of the threshold).
READ-ONLY on the model: 288c's `cell()` and `run_cell()` (results/292c-headline/run.py), imported as 411c and 419c do: situation a, levy coupled to retirement (411c), holder settings central, x 10, end threshold GBP 150k, productivity none and
10% (419c's p10: capital share 0.4, asset pass 0.5), the index set through the lever `threshold_path` `index`. Six cells; each a scenario, not a recommendation, NO setting is chosen.
Early check: with `gdp_pc` the breach shares must be 22.7 (none) and 25.7 (p10), the 419c cells, else the run stops. Read, not a stop: `asset` with productivity none should be near 22.7.
Actions only (but --smoke: 20 paths, 150 years): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/424c-threshold-index/run.py --workers N --out out [--smoke]"""
import sys, os, csv, json, time, argparse, importlib.util
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='20 paths, 150 years: a check of the driver, not the study')
ARGS = ap.parse_args()
sys.path.insert(0, 'model')
_argv = sys.argv
sys.argv = ['x', '--mode', 'full', '--confirm-full', '288c', '--workers', '1', '--out', '/tmp/_hr_unused']          # 288c's driver parses its own arguments at import; its main() does not run
_s = importlib.util.spec_from_file_location('hr', 'results/292c-headline/run.py')
hr = importlib.util.module_from_spec(_s)
sys.modules['hr'] = hr
_s.loader.exec_module(hr)
sys.argv = _argv
import numpy as np

if ARGS.smoke:
    hr.H = 150
    hr.cs.ARGS.horizon = 150
N = 20 if ARGS.smoke else 1000
SEED = hr.SEEDS[0]
SEED_PCT = hr.BASE['seed_pct']                                                           # the opening reserve, % of year-1 GDP
CT, BR, BREACH, Y = 'corporation_tax', 'business_rates', 0.01, 100
ROWS = (15.0, 2.0, 50.0, 41.2)                                                       # holder settings central: tau_f %, tau_h / tau_f, attributed %, native %
_theta, _cfg = hr.lt.theta_for, hr.lt.levy_cfg


def theta_for(spec, th):
    out = _theta(spec, th)
    out.update(zip(('I-D7g', 'I-D7h', 'I-D7i', 'I-D7j'), ROWS))
    return out


hr.lt.theta_for, hr.lt.levy_cfg = theta_for, lambda spec: {**_cfg(spec), 'couple': (CT, BR)}
P10 = dict(effect_productivity_pct=10.0, effect_capital_share=0.4, effect_asset_pass=0.5)
CELLS = [dict(name=f'{p}_{ix}', prod=p, index=ix, eff=P10 if p == 'p10' else {}) for p in ('none', 'p10') for ix in ('gdp_pc', 'asset', 'none')]
EXPECT = {'none_gdp_pc': 22.7, 'p10_gdp_pc': 25.7}


def run(c):
    t0 = time.time()
    thr = None if c['index'] == 'gdp_pc' else {'path': 'fixed', 'index': c['index']}
    raw, hk, ctx0, th2, x = hr.run_cell(hr.cell('a', eff=c['eff'], thr=thr), SEED, 0, N)
    r, f = raw.r, raw.r['fund']
    gdp = np.asarray(r['gdp'], float)
    T, P = gdp.shape
    y = min(Y, T)
    st = np.asarray(f['stock'], float)
    unmet = 100.0 * np.asarray(f['unmet'], float) / gdp
    br = unmet > BREACH
    names = list(hk.names)
    done = lambda g: np.where((t := hk.time(1.0, g)) > 0, t, np.nan).astype(float)
    six, nine = done(names[:6]), done(None)
    pay = np.asarray(raw.run['payers'], float)
    q = lambda v, p: float(np.percentile(np.where(np.isnan(v), T + 1, v), p))
    row = dict(cell=c['name'], prod=c['prod'], index=c['index'], paths=P, years=T, breach_pct=100.0 * br.any(axis=0).mean(), sev20_pct=100.0 * (unmet.max(axis=0) >= 20.0).mean(),
               fund_y100_pct_gdp=float((100.0 * st[y - 1] / gdp[y - 1]).mean()), payers_y100_k=float(pay[y - 1].mean()), payers_y1_k=float(pay[0].mean()), payers_y50_k=float(pay[min(49, T - 1)].mean()),
               wdt_pct_gdp_91_100=float(np.mean(np.asarray(r['M1a'], float)[y - 10:y])), levy_pct_gdp_91_100=float(np.mean(np.asarray(r['M1b'], float)[y - 10:y])),
               gdp_y100_over_y1=float((gdp[y - 1] / gdp[0]).mean()), stock_y100_pounds=float(st[y - 1].mean()), six_median=q(six, 50), nine_median=q(nine, 50), six_never_pct=100.0 * np.isnan(six).mean())
    row['wall_s'] = round(time.time() - t0, 1)
    print('done', c['name'], f"{row['wall_s']} s breach {row['breach_pct']:.1f}", flush=True)
    return row


def write(path, rows):
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({k: (f'{v:.8g}' if isinstance(v, (float, np.floating)) else v) for k, v in r.items()})


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    t0 = time.time()
    rows = [run(c) for c in CELLS]                                                   # one core: six cells of 1,000 paths
    write(f'{ARGS.out}/cells.csv', rows)
    json.dump(dict(cells=len(rows), paths=N, seed=SEED, wall_s=round(time.time() - t0)), open(f'{ARGS.out}/meta.json', 'w'), indent=1)
    if not ARGS.smoke:
        bad = {r['cell']: r['breach_pct'] for r in rows if r['cell'] in EXPECT and abs(round(r['breach_pct'], 1) - EXPECT[r['cell']]) > 0.05}
        if bad:
            sys.exit(f'EARLY CHECK FAILED: breach shares {bad} against 419c {EXPECT}')


if __name__ == '__main__':
    main()

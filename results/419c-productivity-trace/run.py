"""419c: why an assumed productivity gain lowers the fund (brief 419c; model-specs/effects.md). READ-ONLY on the model: 288c's `cell()` and `run_cell()` (results/292c-headline/run.py), imported as 411c does, in situation a with the
levy coupled to retirement (411c, holder settings central), productivity none against 10% (E3, capital share 0.4, asset pass 0.5, the 411c cells), and 10% with capital share 1 and asset pass 1 (the output gain shows fully in asset values); and the same none and 10% with the payment threshold held in pounds (`none_flat`, `p10_flat`: revenue.run_lines scales the threshold by the GDP index, a design property this pair tests, not a setting).
Early check: the breach shares of the first two cells must be 22.7 and 25.7 (411c's), else the run stops. Per cell: the year-100 fund and its terms (decompose.py, exact), the ratios of each line, the stock-flow ratio, the breach flips.
Actions only (but --smoke: 20 paths, 150 years): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/419c-productivity-trace/run.py --workers N --out out [--smoke]"""
import sys, os, csv, json, time, argparse, importlib.util
sys.path.insert(0, 'results/419c-productivity-trace')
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
import decompose as dc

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


FLAT = dict(on=False)
_rv = sys.modules['model_v3.core.revenue']
_run_lines = _rv.run_lines
_rv.run_lines = lambda *a, **k: _run_lines(*a, **({**k, 'index': 'flat'} if FLAT['on'] else k))   # the payment threshold held in pounds: revenue.run_lines scales it by the GDP index unless `index` is not 'gdp_pc'
hr.lt.theta_for, hr.lt.levy_cfg = theta_for, lambda spec: {**_cfg(spec), 'couple': (CT, BR)}
CELLS = [dict(name='none', eff={}), dict(name='p10', eff=dict(effect_productivity_pct=10.0, effect_capital_share=0.4, effect_asset_pass=0.5)),
         dict(name='p10_full_pass', eff=dict(effect_productivity_pct=10.0, effect_capital_share=1.0, effect_asset_pass=1.0)),
         dict(name='none_flat', eff={}, flat=True), dict(name='p10_flat', eff=dict(effect_productivity_pct=10.0, effect_capital_share=0.4, effect_asset_pass=0.5), flat=True)]
RATIOS = ('gdp', 'stock', 'wdt', 'levy', 'D', 'repl_paid', 'due', 'cost_paid')
EXPECT = {'none': 22.7, 'p10': 25.7}


def run(c):
    t0 = time.time()
    FLAT['on'] = bool(c.get('flat'))
    raw, hk, ctx0, th2, x = hr.run_cell(hr.cell('a', eff=c['eff']), SEED, 0, N)
    r, f = raw.r, raw.r['fund']
    gdp = np.asarray(r['gdp'], float)
    T, P = gdp.shape
    y = min(Y, T)
    tm = dc.terms(f, r['M1a'], r['M1b'], gdp, SEED_PCT)
    res = dc.residual(f, r['M1a'], r['M1b'], gdp, SEED_PCT)
    unmet = 100.0 * np.asarray(f['unmet'], float) / gdp
    br = unmet > BREACH
    comp = {k: v[:y].sum(axis=0) for k, v in tm.items()}
    st = np.asarray(f['stock'], float)
    row = dict(cell=c['name'], paths=P, years=T, breach_pct=100.0 * br.any(axis=0).mean(), fund_y100_pct_gdp=float((100.0 * st[y - 1] / gdp[y - 1]).mean()),
               resid_max_pct_gdp=float((100.0 * np.abs(res) / gdp).max()), resid_rel_max=float((np.abs(res) / (np.abs(st) + gdp)).max()), resid_y100_pct_gdp=float((100.0 * np.abs(res[y - 1]) / gdp[y - 1]).max()), sum_check=float(np.abs(sum(comp.values()) - st[y - 1]).max() / gdp[y - 1].mean()))
    for k, v in comp.items():
        row[f'y100_{k}_pct_gdp'] = float((100.0 * v / gdp[y - 1]).mean())
    pounds = dict(gdp=gdp, stock=st, wdt=tm['wdt'], levy=tm['levy'], D=np.asarray(f['D'], float), repl_paid=np.asarray(f['repl_paid'], float), due=np.asarray(f['due'], float), cost_paid=np.asarray(f['cost_paid'], float))
    for k, v in pounds.items():
        row[f'pounds_{k}_91_100'] = float(v[y - 10:y].mean())                         # mean over paths and years 91 to 100, pounds (a ratio of two cells is read in tables.py)
    s = slice(y - 20, y)
    row.update(g_81_100=float(np.mean(gdp[s][1:] / gdp[s][:-1] - 1.0)), rr_81_100=float(np.mean(np.asarray(f['rr'], float)[s])), g_1_20=float(np.mean(gdp[1:20] / gdp[:19] - 1.0)), rr_1_20=float(np.mean(np.asarray(f['rr'], float)[:20])))
    for k in ('wdt', 'levy', 'D', 'repl_paid', 'cost_paid'):
        row[f'pct_{k}_1_100'] = float(np.mean(100.0 * pounds[k][:y] / gdp[:y]))
        row[f'pct_{k}_91_100'] = float(np.mean(100.0 * pounds[k][y - 10:y] / gdp[y - 10:y]))
    row['wall_s'] = round(time.time() - t0, 1)
    print('done', c['name'], f"{row['wall_s']} s breach {row['breach_pct']:.1f}", flush=True)
    keep = dict(unmet=unmet.astype(np.float32), stock_pct=(100.0 * st / gdp).astype(np.float32), line_pct=(100.0 * (tm['wdt'] + tm['levy']) / gdp).astype(np.float32), D_pct=(100.0 * pounds['D'] / gdp).astype(np.float32))
    return row, keep


def write(path, rows):
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({k: (f'{v:.8g}' if isinstance(v, (float, np.floating)) else v) for k, v in r.items()})


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    t0 = time.time()
    res = [run(c) for c in CELLS]                                                    # one core: three cells of 1,000 paths
    rows = [r for r, _ in res]
    write(f'{ARGS.out}/cells.csv', rows)
    k0, k1 = res[0][1], res[1][1]
    b0, b1 = (k0['unmet'] > BREACH).any(axis=0), (k1['unmet'] > BREACH).any(axis=0)
    first = lambda k, m: np.where(m, (k['unmet'] > BREACH).argmax(axis=0) + 1, 0)
    flips = []
    for name, sel in (('both', b0 & b1), ('none_only', b0 & ~b1), ('p10_only', ~b0 & b1), ('neither', ~b0 & ~b1)):
        n = int(sel.sum())
        row = dict(group=name, paths=n)
        if n and name in ('p10_only', 'none_only', 'both'):
            ty = np.clip(first(k1 if name != 'none_only' else k0, sel)[sel] - 1, 0, None)     # the year before the first breach, in the cell that breaches
            ix = np.where(sel)[0]
            for lab, k in (('none', k0), ('p10', k1)):
                row[f'first_breach_year_median'] = float(np.median(ty + 1))
                for key in ('stock_pct', 'line_pct', 'D_pct'):
                    row[f'{lab}_{key}_before'] = float(np.mean([k[key][t, i] for t, i in zip(ty, ix)]))
        flips.append(row)
    for r in flips:
        r.setdefault('first_breach_year_median', float('nan'))
    cols = list(dict.fromkeys(k for r in flips for k in r))
    write(f'{ARGS.out}/flips.csv', [{k: r.get(k, float('nan')) for k in cols} for r in flips])
    json.dump(dict(cells=len(rows), paths=N, seed=SEED, wall_s=round(time.time() - t0), max_resid_pct_gdp=max(r['resid_max_pct_gdp'] for r in rows), max_resid_rel=max(r['resid_rel_max'] for r in rows), max_resid_y100_pct_gdp=max(r['resid_y100_pct_gdp'] for r in rows)), open(f'{ARGS.out}/meta.json', 'w'), indent=1)
    if not ARGS.smoke:
        bad = {r['cell']: r['breach_pct'] for r in rows if r['cell'] in EXPECT and abs(round(r['breach_pct'], 1) - EXPECT[r['cell']]) > 0.05}
        if bad:
            sys.exit(f'EARLY CHECK FAILED: breach shares {bad} against 411c {EXPECT}')
    if max(r['resid_rel_max'] for r in rows) > 1e-8 or max(r['resid_y100_pct_gdp'] for r in rows) > 1e-8:
        sys.exit('FAIL: the stock identity does not close to 1e-8 (year 100 in % of GDP; every year relative to the stock plus GDP)')


if __name__ == '__main__':
    main()

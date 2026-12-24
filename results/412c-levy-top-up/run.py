"""412c: what the council's temporary top-up of tau_h (and tau_f) after a shortfall does (model-specs/corporate-levy.md, Top-up).
READ-ONLY on the model: every cell is 288c's `cell()` and `run_cell()` (results/292c-headline/run.py: household arm, 268c council, x 10, end threshold GBP 150,000, situations a and b), imported as 411c does, with the levy's holder rows,
`levy_phase` and the `levy_top_up` dict set per cell. NO setting is chosen. One-at-a-time sweeps round the default (step 0.22, ceiling 0.9, trigger 0, dwell 1, tau_f false) on holder settings central and attr0, phase with_retirement (and fixed at the default).
Per cell: breach and severity as 411c, borrowing (gov_draw, % of GDP, summed over the horizon), the top-up's receipt, the share of years topped up, and `arr_<id>.npz` (shortfall and receipt, years x paths) for the paired reading in tables.py.
Actions only (but --smoke: 4 cells, 20 paths, 150 years): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/412c-levy-top-up/run.py --workers N --out out [--smoke]"""
import sys, os, csv, json, time, argparse, importlib.util, multiprocessing as mp
from dataclasses import replace

ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='4 cells, 20 paths, 150 years: a check of the driver, not the study')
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
PROFIT = 20.4                                                     # gross operating surplus, % of GDP (284c's proxy)
CT, BR = 'corporation_tax', 'business_rates'
BREACH = 0.01
# holder settings: register rows (tau_f %, ratio tau_h / tau_f, attributed share a %, native share n %); None keeps the headline's N1 rows
SETTINGS = {'central': (15.0, 2.0, 50.0, 41.2), 'native46': (15.0, 2.0, 50.0, 46.3), 'attr0': (15.0, 2.0, 0.0, 41.2), 'attr100': (15.0, 2.0, 100.0, 41.2),
            'native100': (15.0, 2.0, 50.0, 100.0), 'high_tau_h': (15.0, 6.0, 50.0, 41.2), 'headline_N1': None}
NOW = dict(rows=None, coupled=True, top=None)
_theta, _cfg = hr.lt.theta_for, hr.lt.levy_cfg
SEEN = {}


def theta_for(spec, th):
    out = _theta(spec, th)
    if NOW['rows'] is not None:
        out.update(zip(('I-D7g', 'I-D7h', 'I-D7i', 'I-D7j'), NOW['rows']))
    SEEN['theta'] = out
    return out


def levy_cfg(spec):
    c = _cfg(spec)
    c = {**c, 'couple': (CT, BR)} if NOW['coupled'] else dict(c)
    if NOW['top'] is not None:
        c['topup'] = dict(NOW['top'])
    return c


hr.lt.theta_for, hr.lt.levy_cfg = theta_for, levy_cfg
DEFAULT = dict(step=0.22, ceiling=0.9, trigger=0.0, dwell=1, tau_f=False)


def cells():
    out, seen = [], set()
    def add(sit, setting, phase, top, sweep):
        key = (sit, setting, phase, None if top is None else tuple(sorted(top.items())))
        if key not in seen:
            seen.add(key)
            out.append(dict(sit=sit, setting=setting, phase=phase, top=top, sweep=sweep))
    for sit in 'ab':
        for setting in ('central', 'attr0'):
            add(sit, setting, 'with_retirement', None, 'off')
            add(sit, setting, 'with_retirement', dict(DEFAULT), 'default')
            for k, vs in (('step', (0.05, 0.1, 0.22, 0.5)), ('ceiling', (0.5, 0.7, 0.9)), ('trigger', (0.0, 1.0, 5.0)), ('dwell', (0, 1, 3, 10)), ('tau_f', (False, True))):
                for v in vs:
                    add(sit, setting, 'with_retirement', {**DEFAULT, k: v}, k)
            add(sit, setting, 'fixed', None, 'off')
            add(sit, setting, 'fixed', dict(DEFAULT), 'default')
    return out


def cid(c):
    t = 'off' if c['top'] is None else '_'.join(f"{k}{v}" for k, v in c['top'].items())
    return f"{c['sit']}_{c['setting']}_{c['phase']}_{t}"


def q(v, p):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return float(np.percentile(v, p)) if v.size else float('nan')


def run(c):
    t0 = time.time()
    NOW.update(rows=SETTINGS[c['setting']], coupled=c['phase'] == 'with_retirement', top=c['top'])
    raw, hk, ctx0, th2, x = hr.run_cell(hr.cell(c['sit']), SEED, 0, N)
    r, f = raw.r, raw.r['fund']
    gdp = np.asarray(r['gdp'], float)
    T, P = gdp.shape
    names = list(hk.names)
    unmet = 100.0 * np.asarray(f['unmet'], float) / gdp
    draw = 100.0 * np.asarray(f.get('gov_draw', 0.0 * gdp), float) / gdp
    unpaid = 100.0 * np.asarray(f.get('unpaid', 0.0 * gdp), float) / gdp
    short = unmet + unpaid + draw
    br = unmet > BREACH
    done = lambda g: np.where((t := hk.time(1.0, g)) > 0, t, np.nan).astype(float)
    six, nine = done(names[:6]), done(None)
    extra = np.asarray(r.get('levy_topup', 0.0 * gdp), float)
    level = np.asarray(r.get('levy_topup_level', np.zeros((T, P))), float)
    topped = level > 0
    row = dict(sit=c['sit'], setting=c['setting'], phase=c['phase'], sweep=c['sweep'], **{k: (DEFAULT[k] if c['top'] is None else c['top'][k]) for k in DEFAULT}, on=int(c['top'] is not None), x=float(x), paths=P, years=T,
               six_median=q(np.where(np.isnan(six), T + 1, six), 50), six_never_pct=100.0 * np.isnan(six).mean(), nine_median=q(np.where(np.isnan(nine), T + 1, nine), 50), nine_never_pct=100.0 * np.isnan(nine).mean(),
               breach_pct=100.0 * br.any(axis=0).mean(), sev5_pct=100.0 * (unmet.max(axis=0) >= 5.0).mean(), sev20_pct=100.0 * (unmet.max(axis=0) >= 20.0).mean(), breach_years_mean=float(br.sum(axis=0).mean()),
               draw_sum_mean=float(draw.sum(axis=0).mean()), borrowed_pct=100.0 * (draw > 1e-9).any(axis=0).mean(), short_years_mean=float((short > 0).sum(axis=0).mean()),
               topup_mean=float(extra.mean()), topped_years_pct=100.0 * float(topped.mean()), topped_receipt_mean=float(extra[topped].mean()) if topped.any() else 0.0,
               topup_in_short_mean=float(extra[1:][short[:-1] > 0].mean()) if (short[:-1] > 0).any() and topped.any() else 0.0, level_max=int(level.max()),
               fund_y100=float(np.mean(100.0 * np.asarray(f['stock'])[min(100, T) - 1] / gdp[min(100, T) - 1])), net_levy_1_100=float(np.mean(r['M1b'][:100])))
    np.savez_compressed(f"{ARGS.out}/arr_{cid(c)}.npz", short=short.astype(np.float32), extra=extra.astype(np.float32), unmet=unmet.astype(np.float32))
    row['id'] = cid(c)
    row['wall_s'] = round(time.time() - t0, 1)
    print('done', row['id'], f"{row['wall_s']} s", flush=True)
    return row


def write(path, rows):
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({k: (f'{v:.6g}' if isinstance(v, (float, np.floating)) else v) for k, v in r.items()})


def main():
    us = cells()
    if ARGS.smoke:
        us = [u for u in us if u['sit'] == 'a' and u['setting'] == 'central' and u['phase'] == 'with_retirement' and u['sweep'] in ('off', 'default', 'tau_f')][:4]
    os.makedirs(ARGS.out, exist_ok=True)
    t0 = time.time()
    if ARGS.workers > 1:
        with mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1) as pool:
            res = pool.map(run, us, chunksize=1)
    else:
        res = [run(u) for u in us]
    write(f'{ARGS.out}/cells.csv', res)
    json.dump(dict(cells=len(res), paths=N, seed=SEED, wall_s=round(time.time() - t0)), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

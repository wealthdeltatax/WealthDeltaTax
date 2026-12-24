"""411c S2 and S3: what the corporate levy costs a company once corporation tax and business rates are retired, and an assumed productivity effect on top (model-specs/corporate-levy.md, Coupled to retirement).
READ-ONLY on the model: every cell is 288c's `cell()` and `run_cell()` (results/292c-headline/run.py: household arm, 268c council, x 10, end threshold GBP 150,000, situations a and b), imported as 385c does, with the levy's
holder rows, `levy_phase` with_retirement and the 311c effect levers set per cell. NO setting is chosen; every effect size is ASSUMED.
Cells: `burden` holder settings x phase {with_retirement, fixed}; `effects` productivity size x capital share (and one with asset pass 1); `nocorp` the counterfactual in which the fund never has to raise corporation
tax and business rates (their receipts set to 1e-9 % of GDP; the levy's scale then reaches 1 as soon as replacement starts, so only native100, where the net levy is nil, is free of that).
Company bill change in year t, % of GDP: (rate / tau_prov) x gross levy_t - R_t, R_t the two taxes retired before year t; divided by the profit base (gross operating surplus, 20.4% of GDP, a PROXY, not a register row).
Actions only (but --smoke: 5 cells, 20 paths, 150 years): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/411c-corporate-burden/run.py --workers N --out out [--smoke]"""
import sys, os, csv, json, time, argparse, importlib.util, multiprocessing as mp
from dataclasses import replace

ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='5 cells, 20 paths, 150 years: a check of the driver, not the study')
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
NOW = dict(rows=None, coupled=False, nocorp=False)
_theta, _cfg, _ctx, SEEN = hr.lt.theta_for, hr.lt.levy_cfg, hr.cs.context, {}


def theta_for(spec, th):
    out = _theta(spec, th)
    if NOW['rows'] is not None:
        out.update(zip(('I-D7g', 'I-D7h', 'I-D7i', 'I-D7j'), NOW['rows']))
    SEEN['theta'] = out
    return out


def levy_cfg(spec):
    c = _cfg(spec)
    SEEN['tau0'] = c['tau']
    return {**c, 'couple': (CT, BR)} if NOW['coupled'] else c


def context(seed, n):
    ctx, th, gr, gd = _ctx(seed, n)
    SEEN['base'] = (ctx.rec[CT], ctx.rec[BR])
    if NOW['nocorp']:
        ctx = replace(ctx, rec={**ctx.rec, CT: 1e-9, BR: 1e-9})
    return ctx, th, gr, gd


hr.lt.theta_for, hr.lt.levy_cfg, hr.cs.context = theta_for, levy_cfg, context


def cells():
    out = []
    add = lambda kind, sit, setting, phase='with_retirement', p=0.0, share=0.4, ap_=0.5: out.append(dict(kind=kind, sit=sit, setting=setting, phase=phase, p=p, share=share, asset_pass=ap_))
    for sit in 'ab':
        for s in SETTINGS:
            for phase in ('with_retirement', 'fixed'):
                add('burden', sit, s, phase)
        for s in ('central', 'native100'):
            for p in (2.0, 5.0, 10.0):
                for share in (0.4, 1.0):
                    add('effects', sit, s, p=p, share=share)
            add('effects', sit, s, p=10.0, share=1.0, ap_=1.0)
            add('nocorp', sit, s)
    return out


def q(v, p):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return float(np.percentile(v, p)) if v.size else float('nan')


def run(c):
    t0 = time.time()
    NOW.update(rows=SETTINGS[c['setting']], coupled=c['phase'] == 'with_retirement', nocorp=c['kind'] == 'nocorp')
    eff = {} if not c['p'] else dict(effect_productivity_pct=c['p'], effect_capital_share=c['share'], effect_asset_pass=c['asset_pass'])
    raw, hk, ctx0, th2, x = hr.run_cell(hr.cell(c['sit'], eff=eff), SEED, 0, N)
    r, f = raw.r, raw.r['fund']
    gdp = np.asarray(r['gdp'], float)
    T, P = gdp.shape
    names = list(hk.names)
    unmet = 100.0 * np.asarray(f['unmet'], float) / gdp
    br = unmet > BREACH
    done = lambda g: np.where((t := hk.time(1.0, g)) > 0, t, np.nan).astype(float)
    six, nine = done(names[:6]), done(None)
    six_never, nine_never = np.isnan(six), np.isnan(nine)
    row = dict(c, x=float(x), paths=P, years=T,
               six_median=q(np.where(six_never, T + 1, six), 50), six_never_pct=100.0 * six_never.mean(), nine_median=q(np.where(nine_never, T + 1, nine), 50), nine_never_pct=100.0 * nine_never.mean(),
               breach_pct=100.0 * br.any(axis=0).mean(), sev5_pct=100.0 * (unmet.max(axis=0) >= 5.0).mean(), sev20_pct=100.0 * (unmet.max(axis=0) >= 20.0).mean(), breach_years_mean=float(br.sum(axis=0).mean()),
               borrowed_pct=100.0 * (np.asarray(f.get('gov_draw', 0.0 * gdp)) > 1e-9).any(axis=0).mean(), fund_y100=float(np.mean(100.0 * np.asarray(f['stock'])[min(100, T) - 1] / gdp[min(100, T) - 1])),
               net_levy_1_100=float(np.mean(r['M1b'][:100])), wdt_1_100=float(np.mean(r['M1a'][:100])))
    # the company's bill
    ct_b, br_b = SEEN['base']
    cut = r['M1e'][CT] + r['M1e'][BR]
    R = np.vstack([np.zeros((1, P)), cut[:-1]])                        # retired before year t: what the company no longer pays in year t
    if NOW['nocorp']:
        R = (r['levy_scale'] if 'levy_scale' in r else 0.0 * gdp) * (ct_b + br_b)
    G, C, net = (np.asarray(r[k], float) for k in ('levy_gross', 'levy_credit', 'M1b'))
    th = SEEN['theta']
    n, a, tf = th['I-D7j'] / 100.0, th['I-D7i'] / 100.0, th['I-D7g'] / 100.0
    th_, tau0 = tf * th['I-D7h'], SEEN['tau0']
    prov = n * tau0 + (1.0 - n) * (a * tf + (1.0 - a) * th_)
    U = G / prov
    share = R / (ct_b + br_b) if NOW['coupled'] else np.ones_like(G)
    U_full = U[(share > 0) & (U > 0)] / share[(share > 0) & (U > 0)]      # the levy's base before the coupling's scale
    types = dict(all_cash=G - R, all_after_reclaim=net - R, native_cash=tau0 * U - R, native_after_reclaim=-R, foreign_attributed=tf * U - R, unattributed=th_ * U - R)
    mix = n * types['native_cash'] + (1.0 - n) * (a * types['foreign_attributed'] + (1.0 - a) * types['unattributed'])
    row.update(tau_prov_pct=100.0 * prov, tau_f_pct=100.0 * tf, tau_h_pct=100.0 * th_, resid_sum=float(np.abs(mix - types['all_cash']).max()), resid_net=float(np.abs(G - C - net).max()),
               resid_scale=float(np.abs(R - r['levy_scale'] * (ct_b + br_b)).max()) if 'levy_scale' in r else 0.0, base_ct_br=ct_b + br_b,
               breakeven_rate_pct=float(100.0 * (ct_b + br_b) / U_full.mean()) if U_full.size else float('nan'))
    for k, v in types.items():
        row[f'{k}_1_100'] = float(v[:100].mean() * 100.0 / PROFIT)      # % of the profit base
        row[f'{k}_101_end'] = float(v[100:].mean() * 100.0 / PROFIT) if T > 100 else float('nan')
    years, decades = [], []
    if c['kind'] == 'burden':
        for t in range(T):
            years.append(dict(sit=c['sit'], setting=c['setting'], phase=c['phase'], year=t + 1, retired_pct_gdp=R[t].mean(), gross_pct_gdp=G[t].mean(), reclaim_pct_gdp=C[t].mean(), net_pct_gdp=net[t].mean(),
                              **{f'{k}_pct_profit': float(v[t].mean() * 100.0 / PROFIT) for k, v in types.items()}))
        for d in range(T // 10):
            s = slice(10 * d, 10 * d + 10)
            decades.append(dict(sit=c['sit'], setting=c['setting'], phase=c['phase'], decade=d + 1, retired_pct_gdp=R[s].mean(), gross_pct_gdp=G[s].mean(), reclaim_pct_gdp=C[s].mean(), net_pct_gdp=net[s].mean(),
                                **{f'{k}_pct_profit': float(v[s].mean() * 100.0 / PROFIT) for k, v in types.items()},
                                **{f'{k}_rises_paths_pct': 100.0 * float((v[s].mean(axis=0) > 1e-9).mean()) for k, v in types.items()}))
    row['wall_s'] = round(time.time() - t0, 1)
    print('done', c['kind'], c['sit'], c['setting'], c['phase'], c['p'], c['share'], c['asset_pass'], f"{row['wall_s']} s", flush=True)
    return row, years, decades


def write(path, rows):
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({k: (f'{v:.6g}' if isinstance(v, (float, np.floating)) else v) for k, v in r.items()})


def main():
    us = cells()
    if ARGS.smoke:
        us = [u for u in us if u['sit'] == 'a' and (u['kind'], u['setting'], u['phase'], u['p']) in (('burden', 'central', 'with_retirement', 0.0), ('burden', 'native100', 'fixed', 0.0), ('effects', 'central', 'with_retirement', 5.0), ('nocorp', 'central', 'with_retirement', 0.0))][:5]
    os.makedirs(ARGS.out, exist_ok=True)
    t0 = time.time()
    if ARGS.workers > 1:
        with mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1) as pool:
            res = pool.map(run, us, chunksize=1)
    else:
        res = [run(u) for u in us]
    write(f'{ARGS.out}/cells.csv', [r for r, _, _ in res])
    write(f'{ARGS.out}/years.csv', [y for _, ys, _ in res for y in ys])
    write(f'{ARGS.out}/decades.csv', [d for _, _, ds in res for d in ds])
    worst = {k: max(r[k] for r, _, _ in res) for k in ('resid_sum', 'resid_net', 'resid_scale')}
    json.dump(dict(cells=len(res), paths=N, seed=SEED, wall_s=round(time.time() - t0), max_residual_pct_gdp=worst), open(f'{ARGS.out}/meta.json', 'w'), indent=1)
    print(json.dumps(worst))
    if max(worst.values()) > 1e-9:
        sys.exit('FAIL: the bill identities do not close')


if __name__ == '__main__':
    main()

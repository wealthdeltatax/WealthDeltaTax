"""340c: how the fund's targets are sized, how often S is short, and why L* grows. ANALYSIS ONLY: nothing under `model/` changes (no recorder is needed: `waterfall_fund` already returns S, L, the targets, A and the events).
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/340c-fund-targets/run.py --stage a --workers 4 --out out    (--smoke: 20 paths, one seed, 100 years)
Stages: the situation a or b. Cells per stage: levy tranche N 3, 2, 1 x `line_growth` persons and cohort (338c) x three seeds.
Settings (the author's point, 319c's): the 268c council, household arm, the FIXED threshold (GBP 150,000), `pace_carry` on at 293c's stored pace for the levy (`x_solved`), `incidence: etb` (315c), `fund_cost: government` share 1, 20 years, cooperates,
opening reserve 0.5% of year-1 GDP, the fund cap off, 200 paths by seeds 20261118 to 20261120, 300 years. The waterfall's defaults: s = 3, l = 3, w = 5 (A2), n = I-D8l, o = I-D8m (the report states them from the run's own record).
Per run, at the YEARS: the series below across the paths (so a table can pool the seeds), and per path the events: S below S* at the year's end, L tops S up, S empty at the refunds, L pays a refund, their first year and years, the sums (% of GDP and as a multiple of S*)."""
import sys, os, json, time, argparse, importlib.util, subprocess, multiprocessing as mp
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--stage', required=True, choices=('a', 'b'))
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--horizon', type=int, default=300)
ap.add_argument('--paths', type=int, default=200)
ARGS = ap.parse_args()
SIT = ARGS.stage
_argv = sys.argv
sys.argv = ['x', '--workers', '1', '--stage', 'smoke', '--paths', '40']
_s = importlib.util.spec_from_file_location('pd', 'results/299c-phased-design/run.py')
pd = importlib.util.module_from_spec(_s)
sys.modules['pd'] = pd
_s.loader.exec_module(pd)
sys.argv = _argv
import numpy as np
from model_v3.runner import fund_switches as fs

cs, lt, ct = pd.cs, pd.lt, pd.cs.ct
H = 100 if ARGS.smoke else ARGS.horizon
cs.ARGS.horizon = H
SEEDS = (20261118,) if ARGS.smoke else (20261118, 20261119, 20261120)
N = 20 if ARGS.smoke else ARGS.paths
YEARS = [y for y in (1, 5, 10, 25, 50, 75, 100, 150, 200, 250, 300) if y <= H]
LEV = json.load(open('model/model_v3/levers.json'))
GOV = fs.cost({**LEV, 'fund_cost': 'government', 'gov_cost_share': 1.0, 'gov_cost_years': 20, 'gov_cost_floor': 0.0, 'gov_cooperates': True})
RESERVE_PCT = 0.5
LEVY_N = {'N3': 3.0, 'N2': 2.0, 'N1': 1.0}
CELLS = [(lv, ln) for lv in LEVY_N for ln in ('persons', 'cohort')]
ARR = ('gdp_bn', 'payers_pct', 'wbase_gdp', 'wealth_gdp', 'wealth_growth10', 'gdp_growth10', 'gross_gdp', 'rate_on_base', 'A_gdp', 'S_t_gdp', 'L_t_gdp', 'l_part_gdp', 'n_part_gdp', 'delta_in_L_gdp', 'S_gdp', 'L_gdp', 'S_over_t', 'L_over_t', 'stock_gdp')


def med(v):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return float(np.median(v)) if v.size else None


def run_cell(levy, lines, seed):
    ctx0, t_, gr, gd = cs.context(seed, N)
    cs.set_sit(SIT, ctx0)
    object.__setattr__(ctx0, 'lines', lines)                                       # 338c's lever, set on the cached context as 338c's study does; reset below
    try:
        ct.ODD[0] = 0
        with pd.seeded(RESERVE_PCT):
            spec = dict(levy='tranche', K=LEVY_N[levy] / pd.NET_PER_K)
            x = pd.x_solved(SIT, spec['K'])
            ctx = replace(ctx0, levy=lt.levy_cfg(spec), gov=GOV)
            raw = ct.core(ctx, lt.theta_for(spec, t_), gr, gd, x, rows=H, council=dict(cs.COUNCIL, carry=True), adv=None, spec=dict(cs.sw.SPEC, ratio=pd.RATIO(pd.END_GBP)))
        return raw, ct.HOOK[0], x
    finally:
        object.__setattr__(ctx0, 'lines', 'persons')


def job(item):
    levy, lines, seed = item
    t0 = time.time()
    try:
        raw, hk, x = run_cell(levy, lines, seed)
        r, f, run, fl = raw.r, raw.r['fund'], raw.run, raw.fl
        gdp = np.asarray(r['gdp'], float)
        T, P = gdp.shape
        pct = lambda v: 100.0 * np.asarray(v, float) / gdp
        W = np.einsum('tnp,n->tp', fl['w0'], fl['wt']) * float(run['adults_k'])
        gross = (np.asarray(r['wdt_bn'], float) - np.asarray(run['refund'], float))
        wb = np.asarray(run['wbase'], float)
        A, St, Lt, S, L = (np.asarray(f[k], float) for k in ('A', 'S_target', 'L_target', 'S_short', 'L'))      # the view's 'S' is the whole stock; 'S_short' is S
        lA = f['design']['l'] * A
        D = np.asarray(f['D'], float)
        g10 = lambda v: np.vstack([np.full((10, P), np.nan), (v[10:] / v[:-10]) ** 0.1 - 1.0]) * 100.0
        ser = dict(gdp_bn=gdp, payers_pct=np.asarray(r['B1a']), wbase_gdp=wb / gdp, wealth_gdp=W / gdp, wealth_growth10=g10(W), gdp_growth10=g10(gdp), gross_gdp=pct(gross), rate_on_base=100.0 * gross / np.where(wb > 0, wb, np.nan),
                   A_gdp=pct(A), S_t_gdp=pct(St), L_t_gdp=pct(Lt), l_part_gdp=pct(lA), n_part_gdp=pct(f['n'] * D), delta_in_L_gdp=pct(np.where(Lt > lA + 1e-12, Lt - f['n'] * D, np.nan)), S_gdp=pct(S), L_gdp=pct(L), S_over_t=S / np.where(St > 0, St, np.nan), L_over_t=L / np.where(Lt > 0, Lt, np.nan), stock_gdp=pct(S + L))
        iy = [y - 1 for y in YEARS]
        live = A > 0
        ev = {}
        yr1 = np.arange(1, T + 1)[:, None]
        sf, lf = np.asarray(f['s_fill']), np.asarray(f['l_fill'])
        after_s, after_l = (sf > 0) & (yr1 > sf), (lf > 0) & (yr1 > lf)                      # the years after S (or L) first reached its target: the opening years' shortfall is the fill, not a shortage
        for k, mask, name in (('s_below', None, 's_below'), ('l_tops_s', None, 'l_tops_s'), ('s_zero_after_refunds', None, 's_zero_after_refunds'), ('l_backstop', None, 'l_backstop'), ('l_below', None, 'l_below'),
                              ('s_below', after_s, 's_below_after_fill'), ('l_tops_s', after_s, 'l_tops_s_after_fill'), ('l_below', after_l, 'l_below_after_fill')):
            fl_ = np.asarray(f[f'{k}_flag'], bool) & (live if mask is None else live & mask)
            dom = live if mask is None else live & mask
            first = np.where(fl_.any(axis=0), fl_.argmax(axis=0) + 1, 0)
            ev[name] = dict(paths=int(fl_.any(axis=0).sum()), first_year=first.tolist(), years=fl_.sum(axis=0).tolist(), share_py=float(fl_[dom].mean()) if dom.any() else None)
        top = np.where(after_s, np.asarray(f['dL_S'], float), 0.0)
        short = np.where(live & after_s & (S < St - 1e-9), St - S, 0.0)
        amt = dict(topup_gdp_sum=pct(top).sum(axis=0).tolist(), topup_mult_max=np.nanmax(np.where(St > 0, top / np.where(St > 0, St, 1.0), 0.0), axis=0).tolist(), short_gdp_max=pct(short).max(axis=0).tolist(),
                   short_mult_max=np.nanmax(np.where(St > 0, short / np.where(St > 0, St, 1.0), 0.0), axis=0).tolist(), paid_L_gdp_sum=pct(np.asarray(f['paidL'], float)).sum(axis=0).tolist())
        binds = (lA >= np.asarray(f['n']) * D)
        rec = dict(sit=SIT, levy=levy, lines=lines, seed=seed, n=P, x=x, T=T, years=YEARS, s=f['design']['s'], l=f['design']['l'], w=f['design']['w'], a=f['design']['a'], n_param=float(f['n']), o_param=float(f['o']), cap_on=bool(f['cap_on']),
                   series={k: [[float(f'{v:.5g}') if np.isfinite(v) else None for v in ser[k][i]] for i in iy] for k in ARR}, events=ev, amounts=amt, l_part_binds_share=float(binds[live].mean()) if live.any() else None,
                   fill=np.asarray(f['fill']).tolist(), refund_unpaid=np.asarray(f['refund_unpaid_year']).tolist(), political=np.asarray(f['political_n']).tolist(), unfilled=np.asarray(f['unfilled']).tolist(),
                   y6=np.where((hk.phi_group(hk.names[:6]) >= 1 - 1e-9).any(axis=0), (hk.phi_group(hk.names[:6]) >= 1 - 1e-9).argmax(axis=0) + 1, 0).tolist(), mins=round((time.time() - t0) / 60, 2),
                   units=dict(w_gdp_year1=med(W[0] / gdp[0]), wbase_gdp_year1=med(wb[0] / gdp[0]), gdp1=med(gdp[0])))
        print('done', SIT, levy, lines, seed, f'{time.time() - t0:.0f} s', flush=True)
        return rec, None
    except Exception:
        import traceback
        print('FAILED', levy, lines, seed, traceback.format_exc()[-900:], flush=True)
        return None, f'{levy} {lines} {seed}'


def main():
    t0 = time.time()
    os.makedirs(ARGS.out, exist_ok=True)
    commit = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()[:8]
    print('340c fund-targets, commit', commit, 'situation', SIT, 'workers', ARGS.workers, 'horizon', H, 'paths', N, flush=True)
    for sd in SEEDS:
        cs.context(sd, N)
    items = [(lv, ln, sd) for lv, ln in CELLS for sd in SEEDS]
    failed = []
    with mp.get_context('fork').Pool(max(1, ARGS.workers)) as p, open(f'{ARGS.out}/runs.jsonl', 'w') as fh:
        for rec, err in p.imap_unordered(job, items, chunksize=1):
            if err:
                failed.append(err)
            else:
                fh.write(json.dumps(rec) + '\n')
                fh.flush()
    json.dump(dict(brief='340c', commit=commit, situation=SIT, horizon=H, paths=N, seeds=list(SEEDS), years=YEARS, reserve_pct=RESERVE_PCT, gov_years=GOV['years'], failed=failed, minutes=round((time.time() - t0) / 60, 1), smoke=ARGS.smoke), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

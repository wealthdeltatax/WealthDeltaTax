"""350c S1: the middle path: S on A2 at s 6, `fund_cap` at 1, 2, 3 and 5 times L* (release `replace` and `rebate`), L* bounded at 1, 2 and 3 x GDP, the cap flag off, every cell under the promise regime `backstop` with the ceiling unlimited
(339c; the author ruling of 2026-12-09: the refund promise may fail, the failure is measured as the government's borrowing). Settings only: no new lever, defaults unchanged. Built on 349c's driver (`results/349c-fund-calibration/run.py`) and 336c's.
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/350c-fund-middle-path/run.py --stage a --workers 4 --out out    (--smoke: 50 paths, one seed, 30 years, four cells: the S1 dry run)
Basis as 349c: the 268c council, household arm, `line_growth: cohort`, the fixed threshold, `pace_carry` on, tranche levy N 3, `fund_cost: government` share 1, 20 years, cooperates, opening reserve 0.5% of year-1 GDP, 200 paths by three seeds, 300 years,
S2 (the study, 341c merged): `line_anchor: external` (the GDP index plus 1.1% a, 2.1% b) in every cell, and the pace x a council parameter swept at 5, 10, 20 and 30 (`--x`), one job per x and situation. Without `--x` the 268c solved x and the arm's own anchor (the S1 dry run).
Cells (28): 24 middle-path cells (c in {1, 2, 3, 5} x use {replace, rebate} x l_bound {1, 2, 3} x GDP) and four comparisons: the base (A2 s 3, nothing else), A2 s 6 alone, A2 s 6 with the cap flag on, A2 s 6 with the cap flag on and l_bound 2.
Per run: 349c's events and series (S below S*, S zero after the refunds, L tops S up, a refund unpaid; S, L and S + L over GDP), the six and the nine, political failure, where the release goes (release, extra, cap cut, rebate), and the government's borrowing."""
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
ap.add_argument('--x', type=float, default=None, help='350c S2: the pace x of the run (the council parameter swept at 5, 10, 20, 30); omitted: the 268c solved x, as the S1 dry run')
ap.add_argument('--net', type=float, default=3.0, help='359c: the tranche levy N (net, % of GDP); 3, as 350c, by default')
ap.add_argument('--cells', choices=('all', 'rank'), default='all', help='359c: rank = only the three comparison cells base, A2 s 6 alone, A2 s 6 with the cap flag on')
ARGS = ap.parse_args()
SIT = ARGS.stage
TARGET = {'a': 0.011, 'b': 0.021}                 # 341c line_anchor external: the GDP index plus the situation's growth, as results/341c-line-anchor/run.py
ANCHOR = None if ARGS.x is None else TARGET[SIT]      # S1's dry run (no --x) ran under the arm's own anchor; every S2 run (with --x) is under `external`
_argv = sys.argv
sys.argv = ['x', '--workers', '1', '--stage', 'smoke', '--paths', '40']
_s = importlib.util.spec_from_file_location('pd', 'results/299c-phased-design/run.py')
pd = importlib.util.module_from_spec(_s)
sys.modules['pd'] = pd
_s.loader.exec_module(pd)
sys.argv = _argv
import numpy as np
from model_v3.core import waterfall as wf
from model_v3.runner import fund_switches as fs

cs, lt, ct = pd.cs, pd.lt, pd.cs.ct
H = 30 if ARGS.smoke else ARGS.horizon
cs.ARGS.horizon = H
SEEDS = (20261118,) if ARGS.smoke else (20261118, 20261119, 20261120)
N = 50 if ARGS.smoke else ARGS.paths
YEARS = [y for y in (1, 5, 10, 25, 50, 100, 150, 200, 300) if y <= H]
BORROW_YEARS = (10, 25, 50, 100, 150, 300)
LEV = json.load(open('model/model_v3/levers.json'))
GOV = fs.cost({**LEV, 'fund_cost': 'government', 'gov_cost_share': 1.0, 'gov_cost_years': 20, 'gov_cost_floor': 0.0, 'gov_cooperates': True})
RESERVE_PCT = 0.5
NET = ARGS.net
BACKSTOP = wf.regime(dict(promise_regime='backstop', promise_ceiling='unlimited'))
MID = [dict(a='A2', s=6.0, sb=None, lb=lb, cap='off', fc=c, use=u) for c in (1, 2, 3, 5) for u in ('replace', 'rebate') for lb in (1.0, 2.0, 3.0)]
COMPARE = [dict(a='A2', s=3.0, sb=None, lb='off', cap='off', fc=None, use=None), dict(a='A2', s=6.0, sb=None, lb='off', cap='off', fc=None, use=None),
           dict(a='A2', s=6.0, sb=None, lb='off', cap='on', fc=None, use=None), dict(a='A2', s=6.0, sb=None, lb=2.0, cap='on', fc=None, use=None)]
CELLS = COMPARE + MID
if ARGS.cells == 'rank':
    CELLS = COMPARE[:3]
if ARGS.smoke:
    CELLS = [COMPARE[0], COMPARE[2], MID[0], MID[4]] if ARGS.cells == 'all' else COMPARE[:3]
ARR = ('gdp_bn', 'payers_pct', 'wbase_gdp', 'wealth_gdp', 'wealth_growth10', 'gdp_growth10', 'gross_gdp', 'rate_on_base', 'A_gdp', 'S_t_gdp', 'L_t_gdp', 'l_part_gdp', 'n_part_gdp', 'delta_in_L_gdp', 'S_gdp', 'L_gdp', 'S_over_t', 'L_over_t', 'stock_gdp')


def med(v):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return float(np.median(v)) if v.size else None


class _Rows:
    """Stands in for `fund_switches` inside council_two.core only: adds EXTRA to the fund rows (I-D8d the reserve unit A, I-D8f s, I-D8g s_b, I-D8s the extra-cut case). Every other attribute is the module's."""
    EXTRA = {}

    def __init__(self, mod):
        self._m = mod

    def __getattr__(self, k):
        return getattr(self._m, k)

    def setting(self, mode='off', replacement=(), rows=None):
        return self._m.setting(mode, replacement, {**(rows or {}), **self.EXTRA})


ct.fs = _Rows(ct.fs)


def years(phi, start):
    full = phi >= 1.0 - 1e-9
    return np.where(full.any(axis=0) & (start > 0), full.argmax(axis=0) + 1 - start + 1, 0)       # 0: never


def run_cell(cell, seed):
    ctx0, t_, gr, gd = cs.context(seed, N)
    cs.set_sit(SIT, ctx0)
    object.__setattr__(ctx0, 'lines', 'cohort')
    try:
        ct.ODD[0] = 0
        rows = {'I-D8d': int(cell['a'][1]), 'I-D8f': cell['s'], 'I-D8s': 1 if cell['cap'] == 'on' else 0}
        if cell['sb'] is not None:
            rows['I-D8g'] = cell['sb']
        _Rows.EXTRA = rows
        with pd.seeded(RESERVE_PCT):
            spec = dict(levy='tranche', K=NET / pd.NET_PER_K)
            x = pd.x_solved(SIT, spec['K']) if ARGS.x is None else ARGS.x
            ctx = replace(ctx0, levy=lt.levy_cfg(spec), gov=GOV, lbound=None if cell['lb'] == 'off' else cell['lb'], regime=BACKSTOP, anchor=ANCHOR,
                       fcap=None if cell['fc'] is None else dict(multiple=float(cell['fc']), use=cell['use']))
            raw = ct.core(ctx, lt.theta_for(spec, t_), gr, gd, x, rows=H, council=dict(cs.COUNCIL, carry=True), adv=None, spec=dict(cs.sw.SPEC, ratio=pd.RATIO(pd.END_GBP)))
        return raw, ct.HOOK[0], x
    finally:
        _Rows.EXTRA = {}
        object.__setattr__(ctx0, 'lines', 'persons')


def job(item):
    cell, seed = item
    t0 = time.time()
    try:
        raw, hk, x = run_cell(cell, seed)
        r, f = raw.r, raw.r['fund']
        gdp = np.asarray(r['gdp'], float)
        T, P = gdp.shape
        pct = lambda v: 100.0 * np.asarray(v, float) / gdp
        A, St, Lt, S, L = (np.asarray(f[k], float) for k in ('A', 'S_target', 'L_target', 'S_short', 'L'))
        iy = [y - 1 for y in YEARS]
        ser = dict(S_gdp=pct(S), L_gdp=pct(L), stock_gdp=pct(S + L), S_t_gdp=pct(St), L_t_gdp=pct(Lt), S_over_t=S / np.where(St > 0, St, np.nan), L_over_t=L / np.where(Lt > 0, Lt, np.nan))
        live = A > 0
        yr1 = np.arange(1, T + 1)[:, None]
        sf = np.asarray(f['s_fill'])
        after_s = (sf > 0) & (yr1 > sf)
        ev = {}
        for k, name in (('s_below', 's_below'), ('s_zero_after_refunds', 's_zero_after_refunds'), ('l_tops_s', 'l_tops_s'), ('l_backstop', 'l_backstop')):
            fl_ = np.asarray(f[f'{k}_flag'], bool) & live & after_s
            dom = live & after_s
            ev[name] = dict(paths=int(fl_.any(axis=0).sum()), years=fl_.sum(axis=0).tolist(), share_py=float(fl_[dom].mean()) if dom.any() else None, dom_years=dom.sum(axis=0).tolist())
        start = np.asarray(hk.start_year)
        ry = np.asarray(f['refund_unpaid_year'])
        rel, ext = np.asarray(f.get('release', np.zeros((T, P))), float), np.asarray(f.get('extra_used', np.zeros((T, P))), float)
        d, debt, rep = (pct(f[k]) for k in ('gov_draw', 'gov_debt', 'gov_repaid'))
        on = np.asarray(f['gov_draw']) > 1e-12
        hit = on.any(axis=0)
        D = np.asarray(f['D'], float)
        ratio = np.where(D > 1e-12, np.asarray(f['gov_draw'], float) / np.where(D > 1e-12, D, 1.0), 0.0).max(axis=0)
        stat = lambda v: None if not np.asarray(v).size else dict(p10=float(np.percentile(v, 10)), median=float(np.median(v)), p90=float(np.percentile(v, 90)), worst=float(np.max(v)))
        out_years = (debt > 1e-9).sum(axis=0)
        borrow = dict(paths_borrowing=int(hit.sum()), share_by_year={str(y): float(on[y - 1].mean()) for y in BORROW_YEARS if y <= T}, peak_year_pct_gdp=stat(d.max(axis=0)[hit]), total_pct_gdp_years=stat(d.sum(axis=0)[hit]),
                      total_gdp_multiple=stat(d.sum(axis=0)[hit] / 100.0), peak_claim_pct_gdp=stat(debt.max(axis=0)[hit]), years_outstanding=stat(out_years[hit]), repaid_by_horizon=int(((debt[-1] <= 1e-9) & hit).sum()),
                      peak_draw_over_interest_3_5=stat(d.max(axis=0)[hit] / 3.5), paths_peak_above_3_5=int((d.max(axis=0) > 3.5).sum()), peak_draw_over_D=stat(ratio[hit]), repaid_cum_pct_gdp_years=stat(rep.sum(axis=0)[hit]))
        z = np.zeros((T, P))
        capr = dict(cap_cut_gdp_sum=pct(f.get('cap_cut', z)).sum(axis=0).tolist(), rebate_gdp_sum=pct(f.get('rebate', z)).sum(axis=0).tolist(), cap_bound_year=np.asarray(f.get('cap_bound_year', np.zeros(P, int))).tolist())
        rec = dict(borrow=borrow, caprel=capr, sit=SIT, seed=seed, cell=cell, n=P, x=x, T=T, years=YEARS, n_param=float(f['n']), cap_flag=bool(f['cap_on']), series={k: [[float(f'{v:.5g}') if np.isfinite(v) else None for v in ser[k][i]] for i in iy] for k in ser},
                   events=ev, refund_unpaid=ry.tolist(), political=np.asarray(f['political_n']).tolist(), unfilled=np.asarray(f['unfilled']).tolist(), fill=np.asarray(f['fill']).tolist(),
                   y6=years(hk.phi_group(hk.names[:6]), start).tolist(), y9=years(hk.phi_group(None), start).tolist(),
                   surplus=dict(release_gdp_sum=pct(rel).sum(axis=0).tolist(), extra_used_gdp_sum=pct(ext).sum(axis=0).tolist(), paidL_gdp_sum=pct(np.asarray(f['paidL'], float)).sum(axis=0).tolist()),
                   mins=round((time.time() - t0) / 60, 2))
        print('done', SIT, cell, seed, f'{time.time() - t0:.0f} s', flush=True)
        return rec, None
    except Exception:
        import traceback
        print('FAILED', cell, seed, traceback.format_exc()[-900:], flush=True)
        return None, f'{cell} {seed}'


def main():
    t0 = time.time()
    os.makedirs(ARGS.out, exist_ok=True)
    commit = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()[:8]
    print('350c fund-middle-path, commit', commit, 'situation', SIT, 'workers', ARGS.workers, 'horizon', H, 'paths', N, 'cells', len(CELLS), flush=True)
    for sd in SEEDS:
        cs.context(sd, N)
    items = [(c, sd) for c in CELLS for sd in SEEDS]
    failed = []
    with mp.get_context('fork').Pool(max(1, ARGS.workers)) as p, open(f'{ARGS.out}/runs.jsonl', 'w') as fh:
        for rec, err in p.imap_unordered(job, items, chunksize=1):
            if err:
                failed.append(err)
            else:
                fh.write(json.dumps(rec) + '\n')
                fh.flush()
    json.dump(dict(brief='350c', commit=commit, situation=SIT, horizon=H, paths=N, seeds=list(SEEDS), years=YEARS, reserve_pct=RESERVE_PCT, net=NET, anchor='external (341c)' if ANCHOR is not None else 'arm', x=ARGS.x, regime='backstop unlimited', gov_years=GOV['years'], cells=len(CELLS), failed=failed,
                   minutes=round((time.time() - t0) / 60, 1), smoke=ARGS.smoke), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

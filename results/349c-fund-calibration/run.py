"""349c: the fund's calibration: S sized on the refunds, L* bounded, the cap flag on (model-specs/swf-redesign.md section 4a). Settings only, defaults unchanged, nothing under model/ runs differently when they are off.
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/349c-fund-calibration/run.py --stage a --workers 4 --out out    (--smoke: 20 paths, one seed, 100 years, five cells)
Stages: the situation a or b. Basis (340c's): the 268c council, household arm, `line_growth: cohort`, the fixed threshold, `pace_carry` on, tranche levy N 3 (`x_solved`), `fund_cost: government` share 1, 20 years, cooperates, opening reserve 0.5% of year-1 GDP,
`incidence: etb`, 200 paths by seeds 20261118 to 20261120, 300 years, the wealth anchor the arm's own (341c is not merged: `arm`).
Cells: S in {A2 s 3 (the base), A2 s 6, A3 s 3, A3 s 6, s_b 1, s_b 2, s_b 3} x L* bound in {off, a3, 1, 2, 3 x GDP} x the cap flag {off (extra case E0: the surplus stays in the fund), on (E1: the register central, the surplus leaves for the extra cuts)} = 70 per seed.
Per run: the events of 340c (S below S*, S empty at the refunds, L tops S up, a refund unpaid; after the fill), the series S, L and S + L over GDP at the YEARS across the paths, the six and the nine (first year all of their taxes are replaced, from the start year), political failure, where the surplus goes."""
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
NET = 3.0
SS = [('A2', 3.0, None), ('A2', 6.0, None), ('A3', 3.0, None), ('A3', 6.0, None), ('A2', 3.0, 1.0), ('A2', 3.0, 2.0), ('A2', 3.0, 3.0)]     # (A, s, s_b): s_b replaces s A
LB = ('off', 'a3', 1.0, 2.0, 3.0)
CELLS = [dict(a=a, s=sv, sb=sb, lb=lb, cap=cp) for a, sv, sb in SS for lb in LB for cp in ('off', 'on')]
if ARGS.smoke:
    CELLS = [CELLS[0], dict(a='A3', s=3.0, sb=None, lb='a3', cap='on'), dict(a='A2', s=3.0, sb=2.0, lb=1.0, cap='off'), dict(a='A2', s=6.0, sb=None, lb='off', cap='on'), dict(a='A3', s=6.0, sb=None, lb=2.0, cap='off')]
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
            x = pd.x_solved(SIT, spec['K'])
            ctx = replace(ctx0, levy=lt.levy_cfg(spec), gov=GOV, lbound=None if cell['lb'] == 'off' else cell['lb'])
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
        rec = dict(sit=SIT, seed=seed, cell=cell, n=P, x=x, T=T, years=YEARS, n_param=float(f['n']), cap_flag=bool(f['cap_on']), series={k: [[float(f'{v:.5g}') if np.isfinite(v) else None for v in ser[k][i]] for i in iy] for k in ser},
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
    print('349c fund-calibration, commit', commit, 'situation', SIT, 'workers', ARGS.workers, 'horizon', H, 'paths', N, 'cells', len(CELLS), flush=True)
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
    json.dump(dict(brief='349c', commit=commit, situation=SIT, horizon=H, paths=N, seeds=list(SEEDS), years=YEARS, reserve_pct=RESERVE_PCT, net=NET, anchor='arm (341c not merged)', gov_years=GOV['years'], cells=len(CELLS), failed=failed,
                   minutes=round((time.time() - t0) / 60, 1), smoke=ARGS.smoke), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

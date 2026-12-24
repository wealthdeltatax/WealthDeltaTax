"""300c: the transition burden (M17) of 268c's council case. Reuses 296c's walk (results/296c-beneficiary-bloc/run.py): the same `core`, lines, WDT and incidence; the output is `support.burden` beside `support.bloc`.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/300c-transition-burden/run.py --workers 4 --paths 200 --seeds 20261118 --out out    (--smoke: 40 paths)
x is 268c's solved x for the seed 20261118 (`solve_<sit>_20261118.json`), as 296c used it; the situations are a (1.1%) and b (2.1%), the scenarios none and A1 to A4.
Early check: the share in burden equals one minus the 296c bloc share within the zero band (the share at exactly zero, `near0`), every year and path, for the six and the nine."""
import sys, json, argparse, importlib.util, subprocess, os, time, multiprocessing as mp

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--seeds', default='20261118')
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()

sys.argv = ['x', 'full', '--out', ARGS.out] + (['--smoke'] if ARGS.smoke else [])
_s = importlib.util.spec_from_file_location('cs', 'results/268c-council-scenario/run.py')
cs = importlib.util.module_from_spec(_s)
sys.modules['cs'] = cs
_s.loader.exec_module(cs)
import numpy as np
from model_v3.core import burden as bd, support as su
from model_v3.runner import runner as R

SOLVE = 'results/268c-council-scenario/solve_{}_20261118.json'
SLICE = 50                                                                   # paths per call of `bloc` and `burden`: their (T, lines, paths) arrays are large
YEARS = (5, 10, 15, 20, 30, 50, 100)
PER_PATH = ('peak', 'year', 'cum', 'before', 'never_pos', 'peaks', 'never', 'payers')


def job(j):
    sit, adv, seed, x, n = j
    t0 = time.time()
    raw, hk = cs.core(sit, 0, n, cs.COUNCIL, x, adv, seed=seed, n_draw=n)
    ctx, th = cs.context(seed, n)[:2]
    cs.set_sit(sit, ctx)
    fl, base = raw.fl, raw.base
    L = len(base.labels)
    k = len(fl['wt']) // L
    hw = np.tile(base.households_k, k)
    hw = hw / hw.sum()
    pgbp = np.tile(base.adults_k / base.households_k, k)
    wdt = 1e6 * bd._net(fl, True) * pgbp[None, :, None] / fl['idx'][:, None, :]      # in-life WDT net of refunds, base-year pounds a household
    bill, income = base.income_deciles['total_tax'], base.income_deciles['gross_income']
    inc = bd.incidence(R.patched(ctx, th), list(hk.names), ctx.mp['parts'], ctx.mp['payer_taxes'])
    pack = ctx.pack
    gdp_hh = float(np.divide(*(bd._cell(pack, 'wealth_distribution', variable=v, band='all')['value'] * u for v, u in (('gdp', 1e9), ('households', 1e3)))))   # pounds of GDP a household, the base year
    out, P, chk = {}, wdt.shape[2], {}
    for tag, sl in (('six', slice(0, 6)), ('nine', slice(0, len(hk.names)))):
        ph, ic = hk.PHI[:, sl], inc[sl]
        parts = [(su.bloc(ph[:, :, a:a + SLICE], ic, bill, income, wdt[:, :, a:a + SLICE], hw, fl['payer0']), su.burden(ph[:, :, a:a + SLICE], ic, income, wdt[:, :, a:a + SLICE], hw, fl['payer0'])) for a in range(0, P, SLICE)]
        bl = {k: np.concatenate([p[0][k] for p in parts], axis=1) for k in parts[0][0]}
        bu = {k: np.concatenate([p[1][k] for p in parts], axis=1 if k in ('share', 'agg', 'mean', 'payer') else 0) for k in parts[0][1]}
        share, agg = bu['share'].mean(-1), bu['agg'].mean(-1)                           # all households: the deciles are a tenth each
        out.update({f'share_{tag}': share, f'agg_{tag}': agg, f'meanb_{tag}': agg / np.where(share > 0, share, np.nan), f'aggpct_{tag}': 100 * agg / gdp_hh, f'bloc_{tag}': bl['share']})
        for k in PER_PATH:
            out[f'{k}_{tag}'] = bu[k]
        for y in YEARS:
            out[f'dshare_{tag}_y{y}'], out[f'dagg_{tag}_y{y}'] = bu['share'][y - 1], bu['agg'][y - 1]
        out[f'worst_{tag}'] = 100 * 0.1 * bu['agg'].max(0) / gdp_hh                     # the largest yearly aggregate burden of each decile, % of GDP (P, 10)
        out[f'rebate_{tag}'] = 100 * 0.1 * bu['peaks'] / gdp_hh                          # the mean peak burden times the payers' share of the decile, % of GDP (P, 10)
        d_ = np.abs(share - (1.0 - bl['share']))                                         # the early check: burden share equals one minus the bloc share within the zero band
        z = bl['near0']
        chk[tag] = dict(max_abs_diff=float(d_.max()), max_excess_over_zero_band=float((d_ - z).max()), mean_zero_band=float(z.mean()), years_paths_outside=int((d_ > z + 1e-9).sum()))
        out[f'phi_{tag}'] = hk.phi_group(list(hk.names)[:6] if tag == 'six' else None)
        out[f'T50_{tag}'] = hk.time(0.5, list(hk.names)[:6] if tag == 'six' else None)
    meta = dict(payer_household_share=float(hw[fl['payer0']].sum()), lines=L, n_phase=k, names=list(hk.names), check=chk, w_min=float(base.w_min), gdp_hh=gdp_hh, income=[float(v) for v in income])
    print('done', sit, adv, seed, f'{time.time() - t0:.0f} s', flush=True)
    return sit, adv, seed, {key: np.asarray(v, np.float32) for key, v in out.items()}, meta


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    n = 40 if ARGS.smoke else ARGS.paths
    x = {s: json.load(open(SOLVE.format(s)))['x_used'] for s in cs.SIT}
    jobs = [(s, adv, int(sd), x[s], n) for sd in ARGS.seeds.split(',') for s in cs.SIT for adv in cs.ADVS]
    if ARGS.workers > 1:
        with mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=2) as p:
            res = p.map(job, jobs, chunksize=1)
    else:
        res = [job(j) for j in jobs]
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    json.dump(dict(commit=commit, paths=n, seeds=ARGS.seeds, x=x, runs={f'{r[0]}_{r[1]}_{r[2]}': r[4] for r in res}, **{k: res[0][4][k] for k in ('payer_household_share', 'lines', 'names', 'w_min')}),
              open(f'{ARGS.out}/meta.json', 'w'), indent=1)
    for s, adv, sd, d, _ in res:
        np.savez_compressed(f'{ARGS.out}/burden_{s}_{adv}_{sd}.npz', **d)


if __name__ == '__main__':
    main()

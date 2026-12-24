"""303c: the beneficiary bloc (M16) and the transition burden (M17) along a descending threshold, on 268c's council case (situation a, scenario none). Reuses 296c's and 300c's walk and calls
(results/296c-beneficiary-bloc/run.py, results/300c-transition-burden/run.py) and 298c's lever setting (results/298c-threshold-path/run.py): `support.bloc` and `support.burden` now take the payer flag of each year.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/303c-path-aware-support/run.py --workers 4 --paths 200 --out out    (--smoke: 40 paths)
Cases: `fixed` and `descending` (log_linear) from 67 and from 20 times the end threshold over N = 20 and 60 years. The flag of a year is W0 >= w_min x idx x phase(t), from the walk's start-of-year wealth.
Checks (checks.json): the fixed run with the launch flag equals the pre-303c reading (the flag and the payer group written out as before), cell for cell; the flag's adult share equals the walk's own payer
count (`payers`) within the gap printed; the weighted shares sum to 1. NOT done here: a re-run of 296c's and 300c's 1,000-path stored runs (their tables stay as they are; the launch-flag path is the same arithmetic)."""
import sys, json, argparse, importlib.util, subprocess, os, time, multiprocessing as mp

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--seed', type=int, default=20261118)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()

sys.argv = ['x', 'full', '--out', ARGS.out] + (['--smoke'] if ARGS.smoke else [])
_s = importlib.util.spec_from_file_location('cs', 'results/268c-council-scenario/run.py')
cs = importlib.util.module_from_spec(_s)
sys.modules['cs'] = cs
_s.loader.exec_module(cs)
import numpy as np
from model_v3.core import burden as bd, support as su, threshold as th
from model_v3.runner import runner as R

SIT, SLICE = 'a', 50
CASES = {'fixed': None, **{f'w{w}_n{n}': dict(path='descending', w_start=float(w), years=n, shape='log_linear') for w in (67, 20) for n in (20, 60)}}
PER_PATH = ('peak', 'year', 'cum', 'before', 'never_pos', 'peaks', 'never', 'payers')


def walk(thr, n, x):
    ctx = cs.context(ARGS.seed, n)[0]
    object.__setattr__(ctx, 'thr', thr)                                        # the frozen Ctx of the cached context carries the lever for this run (298c)
    try:
        raw, hk = cs.core(SIT, 0, n, cs.COUNCIL, x, 'none', seed=ARGS.seed, n_draw=n)
        return raw, hk, ctx
    finally:
        object.__setattr__(ctx, 'thr', None)


def old_reading(wdt, hw, payer0):
    """What `bloc` and `burden` did before 303c with the launch flag: the payer group of a year and the payer group of a path."""
    pw = hw[None, :, None] * (np.asarray(payer0, bool)[None, :, None] | (wdt > 0))
    return pw.sum(1), np.asarray(payer0, bool)[:, None] | (wdt > 0).any(0)


def job(j):
    name, n, x = j
    t0 = time.time()
    thr = CASES[name]
    raw, hk, _ = walk(thr, n, x)
    ctx, th_ = cs.context(ARGS.seed, n)[:2]
    cs.set_sit(SIT, ctx)
    fl, base = raw.fl, raw.base
    L = len(base.labels)
    k = len(fl['wt']) // L
    hw = np.tile(base.households_k, k)
    hw = hw / hw.sum()
    pgbp = np.tile(base.adults_k / base.households_k, k)
    wdt = 1e6 * bd._net(fl, True) * pgbp[None, :, None] / fl['idx'][:, None, :]
    T = wdt.shape[0]
    bill, income = base.income_deciles['total_tax'], base.income_deciles['gross_income']
    inc = bd.incidence(R.patched(ctx, th_), list(hk.names), ctx.mp['parts'], ctx.mp['payer_taxes'])
    flag = fl['w0'] >= base.w_min * fl['idx'][:, None, :] * th.phase(T, thr)[:, None, None]      # the payer flag of each year, line and path
    out, chk, P = {}, {}, wdt.shape[2]
    adult = (fl['wt'][None, :, None] * flag).sum(1)
    walk_pay = np.asarray(raw.run['payers'], float) / float(raw.run['adults_k'])
    chk['flag_adult_share_vs_walk_payers'] = dict(max_abs_gap=float(np.abs(adult - walk_pay).max()), mean_abs_gap=float(np.abs(adult - walk_pay).mean()), walk_year1_pct=float(100 * np.median(walk_pay[0])), flag_year1_pct=float(100 * np.median(adult[0])))
    for tag, sl in (('six', slice(0, 6)), ('nine', slice(0, len(hk.names)))):
        ph, ic = hk.PHI[:, sl], inc[sl]
        parts = []
        for a in range(0, P, SLICE):
            w, f, p = wdt[:, :, a:a + SLICE], flag[:, :, a:a + SLICE], ph[:, :, a:a + SLICE]
            parts.append((su.bloc(p, ic, bill, income, w, hw, f), su.burden(p, ic, income, w, hw, f), su.bloc(p, ic, bill, income, w, hw, fl['payer0']), su.burden(p, ic, income, w, hw, fl['payer0']), old_reading(w, hw, fl['payer0'])))
        cat = lambda i, kk, ax: np.concatenate([q[i][kk] for q in parts], axis=ax)
        for key in ('share', 'half', 'net_gbp', 'payer'):
            out[f'bloc_{key}_{tag}'] = cat(0, key, 1)
        bshare, bagg = cat(1, 'share', 1), cat(1, 'agg', 1)
        out.update({f'burden_share_{tag}': bshare.mean(-1), f'burden_agg_{tag}': bagg.mean(-1), f'burden_payer_{tag}': cat(1, 'payer', 1)})
        for kk in PER_PATH:
            out[f'{kk}_{tag}'] = np.nanmean(np.concatenate([q[1][kk] for q in parts], axis=0), axis=-1)       # the mean over deciles, per path (nan where no payer household was ever in burden)
        out[f'phi_{tag}'] = hk.phi_group(list(hk.names)[:6] if tag == 'six' else None)
        new_l, old_l = cat(2, 'payer', 1), np.concatenate([q[4][0] for q in parts], axis=1)
        pay_new = np.concatenate([q[3]['payers'] for q in parts], axis=0)
        pay_old = np.concatenate([(hw[:, None] * q[4][1]).sum(0) for q in parts], axis=0)
        chk[f'launch_flag_{tag}'] = dict(cells_differing_group=int((new_l != old_l).sum()), cells_differing_payers_stat=int((pay_new != pay_old[:, None]).sum()))
        chk[f'weights_sum_to_1_{tag}'] = float(np.abs(hw.sum() - 1.0))
    chk['payer_household_share_launch'] = float(hw[fl['payer0']].sum())
    print('done', name, f'{time.time() - t0:.0f} s', flush=True)
    return name, {key: np.asarray(v, np.float32) for key, v in out.items()}, chk


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    n = 40 if ARGS.smoke else ARGS.paths
    x = json.load(open(f'results/268c-council-scenario/solve_{SIT}_20261118.json'))['x_used']
    jobs = [(k, n, x) for k in CASES]
    if ARGS.workers > 1:
        with mp.get_context('fork').Pool(min(ARGS.workers, len(jobs)), maxtasksperchild=1) as p:
            res = p.map(job, jobs, chunksize=1)
    else:
        res = [job(j) for j in jobs]
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    json.dump(dict(commit=commit, paths=n, seed=ARGS.seed, x=x, sit=SIT, cases=CASES, checks={name: c for name, _, c in res}), open(f'{ARGS.out}/meta.json', 'w'), indent=1)
    for name, d, _ in res:
        np.savez_compressed(f'{ARGS.out}/run_{name}.npz', **d)


if __name__ == '__main__':
    main()

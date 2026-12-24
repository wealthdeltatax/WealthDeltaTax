"""315c: decile-specific incidence of income tax, NICs and VAT, and the visible-majority benchmark (M16b). ANALYSIS ONLY: nothing under `model/` changes.
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/315c-decile-incidence/run.py --workers 4 --out out

Every cell of 305c (situations a and b; fixed and the central descending path; end thresholds GBP 75k to 600k) plus the two extreme descending paths of 299c at the end threshold of GBP 150,000, each run once on the council walk and read twice,
under `incidence: proportional` (today's, the default) and `incidence: etb` (income tax, NICs and VAT split by the ONS decile shares). 305c's household record (its own function, with `burden.incidence` set to the method) gives the five households;
the bloc, the `half`, `maj50` and gross readings of M16 and M16b and the burden of M17 (300c's) are read on the walk's lines with the payer flag of each year (303c), for the six and for the nine.
Checks (per cell and method): the sum test (a tax's pounds over the deciles are the same under both methods), `maj50` equals the stored `half`, `maj50` implies the bloc, `proportional` equals the call with no method."""
import sys, os, json, time, argparse, importlib.util, subprocess, multiprocessing as mp

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--seed', type=int, default=20261118)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true', help='two cells, 20 paths')
ARGS = ap.parse_args()

_argv = sys.argv
sys.argv = ['x', '--stage', 'today']                                             # 305c's parser runs at import; nothing of its stages runs (they sit under __main__)
_s = importlib.util.spec_from_file_location('sh', 'results/305c-stylised-households/run.py')
sh = importlib.util.module_from_spec(_s)
sys.modules['sh'] = sh
_s.loader.exec_module(sh)
sys.argv = _argv
pd, cs = sh.pd, sh.cs
import numpy as np
from model_v3.core import burden as bd, support as su, threshold as th
from model_v3.runner import runner as R

METHODS = ('proportional', 'etb')
_INC = bd.incidence                                                              # 305c's household_record calls `bd.incidence(...)`: the method is set on the module for the call
SLICE = pd.SLICE
HORIZON = sh.ARGS.horizon
SEED_ARG = sh.ARGS.seed = ARGS.seed                                               # 305c's record reads its own ARGS.seed


def use(method):
    bd.incidence = lambda *a, **k: _INC(*a, **{**k, 'method': method})


def cells():
    out = dict(sh.cells())                                                       # 305c's grid
    for sit in sh.SITS:
        for p in pd.EXTREMES:
            c = pd.cell(sit, p, end=pd.END_GBP)
            out[pd.name(c)] = c
    if ARGS.smoke:
        out = dict(list(out.items())[:2])
    return out


def reads(c, raw, hk, n, method):
    """M16, M16b and M17 on the walk's lines, six and nine taxes, under one incidence method: curves over years (means over paths), per-path first-year records, burden figures and the checks."""
    ctx, th_ = cs.context(SEED_ARG, n)[:2]
    cs.set_sit(c['sit'], ctx)
    fl, base = raw.fl, raw.base
    L = len(base.labels)
    k = len(fl['wt']) // L
    hw = np.tile(base.households_k, k)
    hw = hw / hw.sum()
    wdt = 1e6 * bd._net(fl, True) * np.tile(base.adults_k / base.households_k, k)[None, :, None] / fl['idx'][:, None, :]
    T, P = wdt.shape[0], wdt.shape[2]
    bill, income = base.income_deciles['total_tax'], base.income_deciles['gross_income']
    pack = R.patched(ctx, th_)
    names = list(hk.names)
    inc = _INC(pack, names, ctx.mp['parts'], ctx.mp['payer_taxes'], method)
    flag = fl['w0'] >= base.w_min * fl['idx'][:, None, :] * th.phase(T, c['thr'])[:, None, None]
    gdp_hh = float(np.divide(*(bd._cell(ctx.pack, 'wealth_distribution', variable=v, band='all')['value'] * u for v, u in (('gdp', 1e9), ('households', 1e3)))))
    out, chk = {}, {}
    for tag, sl in (('six', slice(0, 6)), ('nine', slice(0, len(names)))):
        ph, ic = hk.PHI[:, sl], inc[sl]
        parts = [(su.bloc(ph[:, :, a:a + SLICE], ic, bill, income, wdt[:, :, a:a + SLICE], hw, flag[:, :, a:a + SLICE]),
                  su.burden(ph[:, :, a:a + SLICE], ic, income, wdt[:, :, a:a + SLICE], hw, flag[:, :, a:a + SLICE])) for a in range(0, P, SLICE)]
        bl = {q: np.concatenate([p[0][q] for p in parts], axis=1) for q in ('share', 'half', 'maj50', 'half_gross', 'near0', 'net_gbp', 'payer')}
        bu = {q: np.concatenate([p[1][q] for p in parts], axis=1 if q in ('share', 'agg') else 0) for q in ('share', 'agg', 'peak', 'never_pos', 'peaks', 'never', 'payers')}
        for q, v in bl.items():
            out[f'{tag}|{q}|mean'] = v.mean(1)
            out[f'{tag}|{q}|p10'], out[f'{tag}|{q}|p90'] = np.percentile(v, [10, 90], axis=1)
        for q in ('share', 'maj50', 'half_gross'):
            first, held, fell = su.first_pass(bl[q], 0.5)
            out[f'{tag}|{q}|first'], out[f'{tag}|{q}|held'], out[f'{tag}|{q}|fell'] = first, held, fell
        out[f'{tag}|burden_share'], out[f'{tag}|burden_agg'] = bu['share'].mean((1, 2)), bu['agg'].mean((1, 2))      # all households: deciles are a tenth each
        out[f'{tag}|burden_peak'], out[f'{tag}|burden_never_pos'] = np.nanmean(bu['peak'], 0), np.nanmean(bu['never_pos'], 0)
        out[f'{tag}|rebate'] = (100 * 0.1 * bu['peaks'] / gdp_hh).mean(0)                    # the mean peak burden times the payers' share, % of GDP, by decile
        out[f'{tag}|worst'] = (100 * 0.1 * bu['agg'].max(0) / gdp_hh).mean(0)                # the largest yearly aggregate burden of each decile, % of GDP (mean over paths)
        out[f'{tag}|net_by_decile_y30'] = np.stack([np.einsum('kp,k->p', ph[29], ic[:, d]) for d in range(10)], 0).mean(1)   # the median-free mean saving of each decile at year 30, pounds
        out[f'{tag}|saving_by_decile_y100'] = np.stack([np.einsum('kp,k->p', ph[99], ic[:, d]) for d in range(10)], 0).mean(1)
        chk[tag] = dict(maj50_minus_half=float(np.abs(bl['maj50'] - bl['half']).max()), maj50_above_bloc=float((bl['maj50'] - bl['share']).max()),
                        gross_below_maj50=float((bl['maj50'] - bl['half_gross']).max()))
    out['inc'] = np.asarray(inc, np.float64)
    out['phi6'], out['phi9'] = (np.median(hk.phi_group(g), 1) for g in (names[:6], None))
    chk['inc_default_equals_method'] = float(np.abs(_INC(pack, names, ctx.mp['parts'], ctx.mp['payer_taxes']) - _INC(pack, names, ctx.mp['parts'], ctx.mp['payer_taxes'], 'proportional')).max())
    chk['inc_sum_vs_proportional'] = float(np.abs(inc.sum(1) - _INC(pack, names, ctx.mp['parts'], ctx.mp['payer_taxes']).sum(1)).max())
    return {k_: np.asarray(v, np.float32 if np.ndim(v) and np.asarray(v).dtype.kind == 'f' else None) for k_, v in out.items()}, chk


def job(item):
    key, c, n = item
    t0 = time.time()
    try:
        raw, hk = sh.run_cell(c, n)
        res, chk = {}, {}
        for m in METHODS:
            use(m)
            try:
                hr = sh.household_record(c, raw, hk, n)
                rd, chk[m] = reads(c, raw, hk, n, m)
            finally:
                bd.incidence = _INC
            res.update({f'{m}|{q}': v for q, v in hr.items()})
            res.update({f'{m}|r|{q}': v for q, v in rd.items()})
    except Exception as e:
        print('FAILED', key, repr(e), flush=True)
        return key, None, repr(e), None, None
    print('done', key, f'{time.time() - t0:.0f} s', flush=True)
    return key, res, None, chk, list(hk.names)


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    n = 20 if ARGS.smoke else ARGS.paths
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    meta = dict(commit=commit, seed=ARGS.seed, paths=n, horizon=HORIZON, today=sh.today(), methods=METHODS)
    cs.context(ARGS.seed, n)                                                     # built before the fork: each worker inherits it
    cl = cells()
    failed, checks, t0 = {}, {}, time.time()
    with mp.get_context('fork').Pool(max(1, min(ARGS.workers, len(cl))), maxtasksperchild=1) as pool:
        for key, res, err, chk, nm in pool.imap_unordered(job, [(k, c, n) for k, c in cl.items()], chunksize=1):
            if err:
                failed[key] = err
            else:
                checks[key] = chk
                meta.setdefault('names9', nm)
                np.savez_compressed(f'{ARGS.out}/cell_{key}.npz', **res)
    meta.update(cells=cl, failed=failed, checks=checks, x_base={s: pd.x_solved(s, pd.NET_BASE / pd.NET_PER_K) for s in sh.SITS}, wall_s=round(time.time() - t0))
    json.dump(meta, open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

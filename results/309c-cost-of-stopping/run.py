"""309c: the cost of stopping: at each year N, what the WDT still owes and what has to be put back. ANALYSIS ONLY: nothing under `model/` changes. Definitions: `model-specs/cost-of-stopping.md`.
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/309c-cost-of-stopping/run.py --workers 4 --stage smoke --paths 40 --out out

Cells: the 299c base cell (`cell()` of `results/299c-phased-design/run.py`: the 268c council, scenario none, tranche levy net 1% of GDP, x solved for the fixed end state, end threshold GBP 150,000), both situations, for `fixed` and the descending
paths w10m_n100, w1m_n20 and w2m_n100 (log-linear). One council run a cell; every quantity is read from that run's arrays at year N in NS (spec: (a) refund liability, (b) coverage, (c) D_N, (d) households that have paid, (e) carry).
Stages: smoke (the fixed and w10m_n100 cells, use --paths 40) and core (all cells, 200 paths)."""
import sys, os, json, time, argparse, importlib.util, subprocess, multiprocessing as mp

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--stage', choices=('smoke', 'core'), default='smoke')
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--out', default='out')
ARGS = ap.parse_args()

_argv = sys.argv
sys.argv = ['x', '--stage', 'smoke']                                             # 299c's parser runs at import (and 293c's and 268c's under it); none of their stages run
_s = importlib.util.spec_from_file_location('pd', 'results/299c-phased-design/run.py')
pd = importlib.util.module_from_spec(_s)
sys.modules['pd'] = pd
_s.loader.exec_module(pd)
sys.argv = _argv
import numpy as np
from model_v3.core import threshold as th

NS = (1, 2, 3, 5, 10, 20, 30, 50, 100)
PHIS = (0.2, 0.3)                                                                # A4's fall and A2's fall of every payer line's wealth (spec section (a))
PATHS = (None, 'w10m_n100_log_linear', 'w1m_n20_log_linear', 'w2m_n100_log_linear')
SITS = ('a', 'b')
TOL = 1e-9


def stage_cells():
    out = {}
    for sit in SITS:
        for p in (PATHS[:2] if ARGS.stage == 'smoke' else PATHS):
            c = pd.cell(sit, p)
            out[pd.name(c)] = c
    return out


def measures(raw, c):
    """{name: (len(NS), P) float} of the spec's quantities at the years NS, per cent of that year's GDP unless the name says otherwise."""
    r, f, fl, base = raw.r, raw.r['fund'], raw.fl, raw.base
    gdp = np.asarray(r['gdp'], float)                                            # (T, P) billions
    T, P = gdp.shape
    wt, ak, wmin = np.asarray(fl['wt'], float), float(fl['adults_k']), float(base.w_min)
    thr_t = np.asarray(fl['idx'], float) * th.phase(T, c['thr'])[:, None]        # (T, P): the factor the rate and the payer test read (index x phase)
    w0, net = np.asarray(fl['w0'], float), np.asarray(fl['net'], float)          # (T, lines, P)
    payer = w0 >= wmin * thr_t[:, None, :]
    L = len(base.labels)
    k = len(wt) // L
    hw = np.tile(np.asarray(base.households_k, float), k)
    hw = hw / hw.sum()
    hh_total = float(np.asarray(base.households_k, float).sum())
    ever = np.maximum.accumulate(payer, axis=0)                                  # a payer line in some year up to t
    cum = np.maximum(np.cumsum(net, axis=0), 0.0)                                # the cap: cumulative net WDT paid by the line (tax less refunds, death flows included)
    pct = lambda x, i: 100.0 * np.asarray(x, float)[i] / gdp[i]
    gross = 100.0 * (np.asarray(r['wdt_bn'], float) - np.asarray(raw.run['refund'], float)) / gdp
    out = {k_: np.zeros((len(NS), P)) for k_ in ('unpaid', 'fund', 'D', 'gross', 'carry', 'ever_share', 'ever_k', 'payers_now', 'claim20', 'claim30', 'claim20_unc', 'claim30_unc', 'liab20', 'liab30')}
    for j, N in enumerate(NS):
        i = N - 1
        out['unpaid'][j] = pct(f['unpaid'], i)
        out['fund'][j] = np.asarray(r['S_gdp'], float)[i]
        out['D'][j] = pct(f['D'], i)
        out['gross'][j] = gross[i]
        out['carry'][j] = np.where(out['D'][j] > TOL, gross[i] / np.where(out['D'][j] > TOL, out['D'][j], 1.0), np.nan)
        out['ever_share'][j] = 100.0 * np.einsum('np,n->p', ever[i].astype(float), hw)
        out['ever_k'][j] = out['ever_share'][j] / 100.0 * hh_total
        out['payers_now'][j] = np.asarray(r['B1a'], float)[i]
        for phi in PHIS:
            tag = f'{round(100 * phi):d}'
            tau = np.asarray(raw.rate(w0[i] * (1.0 - phi) / thr_t[i][None, :]), float)
            unc = payer[i] * tau * phi * w0[i]
            cap = np.minimum(unc, cum[i])
            out[f'claim{tag}_unc'][j] = 100.0 * np.einsum('np,n->p', unc, wt) * ak / gdp[i]
            out[f'claim{tag}'][j] = 100.0 * np.einsum('np,n->p', cap, wt) * ak / gdp[i]
            out[f'liab{tag}'][j] = out['unpaid'][j] + out[f'claim{tag}'][j]
    share_lines = np.einsum('tnp,n->tp', payer.astype(float), wt)                # the check: the lines' payer share against B1a
    chk = float(np.abs(100.0 * share_lines - np.asarray(r['B1a'], float)).max())
    return out, dict(payers_check_max_abs_pp=chk)


def job(item):
    key, c, n = item
    t0 = time.time()
    try:
        raw, hk = pd.run_cell(c, n)
        res, chk = measures(raw, c)
    except Exception as e:
        import traceback
        print('FAILED', key, repr(e), traceback.format_exc()[-800:], flush=True)
        return key, None, repr(e), None
    print('done', key, f'{time.time() - t0:.0f} s', chk, flush=True)
    return key, {k: np.asarray(v, np.float32) for k, v in res.items()}, None, chk


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    pd.cs.context(pd.ARGS.seed, ARGS.paths)                                      # built before the fork
    cells = stage_cells()
    items = [(k, c, ARGS.paths) for k, c in cells.items()]
    failed, checks = {}, {}
    t0 = time.time()
    with mp.get_context('fork').Pool(max(1, min(ARGS.workers, len(items))), maxtasksperchild=1) as p:
        for key, res, err, chk in p.imap_unordered(job, items, chunksize=1):
            if err:
                failed[key] = err
            else:
                checks[key] = chk
                np.savez_compressed(f'{ARGS.out}/cell_{key}.npz', **res)
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    json.dump(dict(brief='309c', commit=commit, stage=ARGS.stage, paths=ARGS.paths, seed=pd.ARGS.seed, NS=NS, PHIS=PHIS, cells={k: dict(sit=c['sit'], path=c['path'] or 'fixed', x=c['x'], net=c['net'], end=c['end']) for k, c in cells.items()},
                   failed=failed, checks=checks, wall_s=round(time.time() - t0)), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

"""354c: the non-payer saving for the nine taxes. Reads the model's lever `incidence_scope: nine` (runner.core_run: income tax, NICs and VAT join the six in M4a to M4c) on 268c's council case in the two situations
(a and b; x from `results/268c-council-scenario/solve_<sit>_20261118.json`, scenario none), under `incidence: proportional` (the three spread by gross income: a fallback, not data) and `incidence: etb` (the ONS decile shares,
I-H9a to I-H11j). 2,000 paths of the seed 20261118 in two chunks of 1,000. The nine's pounds carry the one factor N1 (the model's `incidence` run label). Checks: the six's columns of the nine run, divided by the factor, equal a run with `incidence_scope: six` (the default); the sum test (a tax's pounds over the deciles are the same
under both methods); the three are in the saving only from their retirement year. ANALYSIS ONLY: the model change is the lever, nothing here edits `model/`.
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/354c-incidence-nine/run.py --workers 4 --out out    (--smoke: 40 paths)"""
import sys, json, time, argparse, importlib.util, subprocess, os, multiprocessing as mp
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()

sys.argv = ['x', 'full', '--out', ARGS.out] + (['--smoke'] if ARGS.smoke else [])
_s = importlib.util.spec_from_file_location('cs', 'results/268c-council-scenario/run.py')
cs = importlib.util.module_from_spec(_s)
sys.modules['cs'] = cs
_s.loader.exec_module(cs)
import numpy as np
from model_v3.core import burden as bd

SEED, YEARS, METHODS = 20261118, (30, 50, 100), ('proportional', 'etb')
SOLVE = 'results/268c-council-scenario/solve_{}_20261118.json'
CHUNKS = 2 if not ARGS.smoke else 1
PROBE = 'D5'                                                                       # the median worker's decile (burden.REF_DECILE p50)


def core(sit, k, x, method, scope):
    """One chunk of the council case with the context's incidence method and scope set (council_two.core does `replace(ctx, fund=...)`, which keeps both)."""
    a, b = k * cs.CHUNK, (k + 1) * cs.CHUNK
    ctx, th, gr, gd = cs.context(SEED, cs.N_ALL)
    cs.set_sit(sit, ctx)
    return cs.ct.core(replace(ctx, inc=method, scope=scope), {**th, 'I-D7a': cs.LEVY}, gr[:, a:b], gd[:, a:b], x, rows=cs.ARGS.horizon, council=dict(cs.COUNCIL), adv=None)


def job(j):
    sit, method, k, x = j
    t0 = time.time()
    raw = core(sit, k, x, method, 'nine')
    P = cs.CHUNK
    bill, income = raw.base.income_deciles['total_tax'], raw.base.income_deciles['gross_income']
    yrs = np.asarray(raw.r['P5'])
    per = {'years': yrs.astype(np.float32)}
    for y in YEARS:
        m4 = bd.m4(yrs, np.full(P, y), raw.inc, bill, income)
        for key in ('M4a', 'M4b'):
            for d, v in m4[key].items():
                per[f'{key}_y{y}_{d}'] = v
        for i, d in enumerate(bd.DECILES):
            per[f'saving_gbp_month_y{y}_{d}'] = m4['saving_gbp'][:, i] / 12.0
        for key, v in bd.m4c(m4['M4b'], income).items():
            per[f'M4c_y{y}_{key}'] = v
        six = bd.m4(yrs[:, :6], np.full(P, y), raw.inc[:6] / raw.scale, bill, income)       # the six alone (the model's `six` figures: undo the nine's factor), read from the same run
        per[f'M4a_six_y{y}_overall'], per[f'M4a_six_y{y}_{PROBE}'] = six['M4a']['overall'], six['M4a'][PROBE]
    chk = {}
    if k == 0 and method == 'proportional':                                                # the default scope on the same paths: the six's incidence and years are the nine run's first six
        r6 = core(sit, k, x, method, 'six')
        chk['six_equals_prefix'] = bool(np.allclose(r6.inc, raw.inc[:6] / raw.scale, rtol=1e-12, atol=0) and r6.scale == 1.0 and np.array_equal(np.asarray(r6.r['P5']), yrs[:, :6]) and r6.order == raw.order[:6])
    meta = dict(order=list(raw.order), scale=raw.scale, label=raw.arm['incidence'], inc_gbp_by_tax_decile={n: [float(v) for v in raw.inc[i]] for i, n in enumerate(raw.order)}, income_gbp=[float(v) for v in income], tax_bill_gbp=[float(v) for v in bill],
                status=bd.incidence_status(cs.context(SEED, cs.N_ALL)[0].pack, list(raw.order), cs.context(SEED, cs.N_ALL)[0].mp['parts'], cs.context(SEED, cs.N_ALL)[0].mp['payer_taxes'], method))
    print('done', sit, method, k, f'{time.time() - t0:.0f} s', flush=True)
    return sit, method, k, {key: np.asarray(v, np.float32) for key, v in per.items()}, meta, chk


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    cs.context(SEED, cs.N_ALL)
    x = {s: json.load(open(SOLVE.format(s)))['x_used'] for s in cs.SIT}
    jobs = [(s, m, k, x[s]) for s in cs.SIT for m in METHODS for k in range(CHUNKS)]
    if ARGS.workers > 1:
        with mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=2) as p:
            res = p.map(job, jobs, chunksize=1)
    else:
        res = [job(j) for j in jobs]
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    sums = {s: {m: {n: sum(v) for n, v in next(r[4] for r in res if r[:2] == (s, m))['inc_gbp_by_tax_decile'].items()} for m in METHODS} for s in cs.SIT}
    meta = dict(commit=commit, seed=SEED, paths=CHUNKS * cs.CHUNK, x=x, order=res[0][4]['order'], income_gbp=res[0][4]['income_gbp'], tax_bill_gbp=res[0][4]['tax_bill_gbp'],
                by_method={m: dict(scale=next(r[4] for r in res if r[1] == m)['scale'], label=next(r[4] for r in res if r[1] == m)['label'], status=next(r[4] for r in res if r[1] == m)['status'], inc_gbp_by_tax_decile={s: next(r[4] for r in res if r[:2] == (s, m))['inc_gbp_by_tax_decile'] for s in cs.SIT}) for m in METHODS},
                checks=dict(six_equals_prefix={r[0]: r[5]['six_equals_prefix'] for r in res if r[5]}, sum_test={s: all(abs(sums[s]['proportional'][n] - sums[s]['etb'][n]) <= 1e-6 * max(1.0, abs(sums[s]['etb'][n])) for n in sums[s]['etb']) for s in cs.SIT}))
    json.dump(meta, open(f'{ARGS.out}/meta.json', 'w'), indent=1)
    for s in cs.SIT:
        for m in METHODS:
            got = sorted((r for r in res if r[:2] == (s, m)), key=lambda r: r[2])
            np.savez_compressed(f'{ARGS.out}/per_{s}_{m}.npz', **{k: np.concatenate([r[3][k] for r in got], axis=0) for k in got[0][3]})


if __name__ == '__main__':
    main()

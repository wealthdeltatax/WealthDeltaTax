"""287c: what the replaced revenue is made of. ANALYSIS ONLY: nothing under `model/` changes.
Reruns 268c's council case (its driver `results/268c-council-scenario/run.py` is imported and its `core` and `collect` used as they are; x from its `solve_<sit>_20261118.json`) in the scenarios none and A1 to A4,
all 10,000 paths of the seed 20261118 in 268c's ten chunks of 1,000 (so each chunk is the batch 268c ran), and keeps the lines per path and year. The brief names 1,000 paths; 10,000 are run so that the rows reconcile with 268c's printed ones.
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/287c-replaced-revenue/run.py --workers 4 --out out    (--smoke: 40 paths)"""
import sys, json, time, argparse, importlib.util, subprocess, os, multiprocessing as mp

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

SEED = 20261118
YEARS = (30, 50, 100)
SOLVE = 'results/268c-council-scenario/solve_{}_20261118.json'


def payer_window(fl, lo, hi):
    """Per path over years lo..hi, in-life net WDT: the median and mean over line-years with positive net WDT (260c's median payer), as % of start-of-year wealth and as pounds a year at the base-year GDP
    (deflated by the GDP index), and the share of adult-years that pay."""
    net = bd._net(fl, True)
    Tn, n, P = net.shape
    m = bd._window(Tn, lo, hi, P)[:, None, :] & (net > 0) & (fl['w0'] > 0)
    w = np.broadcast_to(fl['wt'][None, :, None], net.shape)
    out = {}
    for unit, v in (('pctw', 100.0 * net / np.where(fl['w0'] > 0, fl['w0'], 1.0)), ('gbp', 1e6 * net / fl['idx'][:, None, :])):
        out[f'median_{unit}'] = cs.wmedian(v.reshape(Tn * n, P), w.reshape(Tn * n, P), m.reshape(Tn * n, P))
        sw = np.where(m, w, 0.0).sum(axis=(0, 1))
        out[f'mean_{unit}'] = np.where(sw > 0, np.where(m, w * v, 0.0).sum(axis=(0, 1)) / np.where(sw > 0, sw, 1.0), np.nan)
    out['paying_share_pct'] = 100.0 * np.where(m, w, 0.0).sum(axis=(0, 1)) / (hi - lo + 1)
    return out


def lines(raw, hk):
    """Per-year lines of one run, percent of that year's GDP, (T, P). The identity: M1a + M1b + M1c = repl_paid + planned_paid + cost + release + refund_timing, and M1d = replaced_before + planned + extra."""
    r, f = raw.r, raw.r['fund']
    gdp = np.asarray(r['gdp'])
    pc = lambda v: 100.0 * np.asarray(v) / gdp
    S, rr = np.asarray(f['S']), np.asarray(f['rr'])
    Sp = np.vstack([np.zeros((1, S.shape[1])), S[:-1]])
    ref = np.maximum(-np.asarray(raw.run['refund']), 0.0)
    out = {k: np.asarray(r[k]) for k in ('M1a', 'M1b', 'M1c', 'relief', 'M1d', 'S_gdp')}
    out.update(fund_gross_return=pc(Sp * rr), fund_retained=pc(S - Sp), fund_return_pct=100.0 * rr,
               repl_paid=pc(f['repl_paid']), unmet=pc(f['unmet']), cost=pc(f['cost_paid']), release=pc(f['release']),
               refund_timing=pc(np.asarray(f['paidS']) + np.asarray(f['paidL']) + np.asarray(f['carried_paid']) - ref),
               replaced_before=pc(f['D']), planned=pc(hk.PLANNED), extra=pc(hk.EXTRA))
    out['planned_paid'] = out['relief'] - out['repl_paid'] - out['cost'] - out['release'] - out['refund_timing']
    out['planned_unpaid'] = out['planned'] - out['planned_paid']
    out['phi_six'], out['phi_nine'] = hk.phi_group(hk.names[:6]), hk.phi_group(None)
    return out


def job(j):
    sit, adv, k, x = j
    t0 = time.time()
    a, b = k * cs.CHUNK, (k + 1) * cs.CHUNK
    raw, hk = cs.core(sit, a, b, cs.COUNCIL, x, adv)
    ctx = cs.context(SEED, cs.N_ALL)[0]
    ln = lines(raw, hk)
    old = cs.collect(raw, hk, ctx)                                          # 268c's own measures, for the reconciliation
    per = {}
    P = b - a
    bill, income = raw.base.income_deciles['total_tax'], raw.base.income_deciles['gross_income']
    for y in YEARS:
        m4 = bd.m4(raw.r['P5'], np.full(P, y), raw.inc, bill, income)
        for key in ('M4a', 'M4b'):
            for d, v in m4[key].items():
                per[f'{key}_y{y}_{d}'] = v
        for i, d in enumerate(bd.DECILES):
            per[f'saving_gbp_month_y{y}_{d}'] = m4['saving_gbp'][:, i] / 12.0
        for key, v in bd.m4c(m4['M4b'], income).items():
            per[f'M4c_y{y}_{key}'] = v
        for key, v in payer_window(raw.fl, np.full(P, y - 9), np.full(P, y)).items():
            per[f'payer_y{y}_{key}'] = v
    for key, v in payer_window(raw.fl, np.maximum(raw.lo['short'], 1), np.maximum(raw.hi['short'], 1)).items():
        per[f'payer_short_{key}'] = np.where(raw.ok, v, np.nan)
    gdp = np.asarray(raw.r['gdp'])
    meta = dict(gdp0_bn=float(ctx.gdp0), gdp_growth=float(ctx.gdp_g), gdp_year1_bn=float(gdp[0, 0]), gdp_path_spread=float(np.ptp(gdp, axis=1).max()),
                adults=float(raw.base.adults_k.sum() * 1e3), receipts_pct_gdp={n: float(v) for n, v in zip(hk.names, hk.pct)},
                income_gbp=[float(v) for v in income], tax_bill_gbp=[float(v) for v in bill],
                retired_gbp_by_tax_decile={n: [float(v) for v in raw.inc[i]] for i, n in enumerate(raw.r['rec'])})
    print('done', sit, adv, k, f'{time.time() - t0:.0f} s', flush=True)
    f32 = lambda d: {key: np.asarray(v, np.float32) for key, v in d.items()}
    return sit, adv, k, f32(ln), f32(per), f32(old), meta


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    cs.context(SEED, cs.N_ALL)
    chunks = range(cs.N_ALL // cs.CHUNK)
    x = {s: json.load(open(SOLVE.format(s)))['x_used'] for s in cs.SIT}
    jobs = [(s, adv, k, x[s]) for s in cs.SIT for adv in cs.ADVS for k in chunks]
    if ARGS.workers > 1:
        with mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=4) as p:
            res = p.map(job, jobs, chunksize=1)
    else:
        res = [job(j) for j in jobs]
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    meta = dict(res[0][6], commit=commit, seed=SEED, paths=cs.N_ALL, x=x)
    json.dump(meta, open(f'{ARGS.out}/meta.json', 'w'), indent=1)
    for s in cs.SIT:
        for adv in cs.ADVS:
            got = sorted((r for r in res if r[:2] == (s, adv)), key=lambda r: r[2])
            for i, name in ((3, 'lines'), (4, 'per'), (5, 'old')):
                np.savez_compressed(f'{ARGS.out}/{name}_{s}_{adv}.npz', **{k: np.concatenate([r[i][k] for r in got], axis=-1) for k in got[0][i]})


if __name__ == '__main__':
    main()

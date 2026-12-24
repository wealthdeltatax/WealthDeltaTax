"""305c: the end state for stylised households: do they pay more or less total tax than today? ANALYSIS ONLY: nothing under `model/` changes.
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/305c-stylised-households/run.py --stage today --out out        (stages: today, core)

Stages:
  today  (S1) the five households, the joint wealth reading, today's tax by income decile (ETB FYE 2024: direct and indirect), the retired taxes' pounds by decile (the model's incidence) and the line each household maps to. No run.
  core   (S2) the end-state net positions of the five households over the paths of 299c's base cell, fixed and one descending path, both situations, end thresholds GBP 75k to 600k.

THE FIVE HOUSEHOLDS (a point is an income decile and a household wealth; wealth is read from ONS Wealth in Great Britain Table 2.6, Round 8, April 2020 to March 2022, total wealth by net equivalised income decile, `table26.csv`):
  i    minimum wage, no wealth             income decile 2, wealth GBP 0
  ii   minimum wage, owns a home           income decile 2, wealth GBP 300,000: the median house price of the pack (YE Sep 2025), the home the only asset, no mortgage
  iii  asset-rich, income-poor pensioner   income decile 1, wealth GBP 376,600: the 75th percentile of decile 1 (a floor for the asset-rich quarter: the table gives no mean)
  iv   median earner                       income decile 5, the median wealth of decile 5
  v    high earner                         income decile 10, the median wealth of decile 10
A full-time minimum-wage worker's gross pay (about GBP 22,000 in FYE 2024) sits between the means of decile 1 (GBP 17,938) and decile 2 (GBP 29,053); decile 2 is used and decile 1 is shown as a variant (the same wealth, today's tax and saving of decile 1).
THE JOINT is Table 2.6 as published: the percentiles of household wealth inside each income decile. It is the inversion of the table the pack holds (wealth quartile by income decile): an approximation (no joint file, three percentiles per decile,
Round 8 only), and the report says so. THE INDEPENDENT READING sets a household's wealth aside: its WDT is the mean WDT of all households (the 296c and 300c reading: every income decile holds the same mix of payers), its saving its decile's.
A household takes the WDT of the model's wealth line nearest its wealth (ln distance, wealth a household at launch): the 14 lines are representative adults with the mean wealth of their band, so WDT is a step function of wealth; the table names the line.
Units: pounds a household a year in base-year pounds; the threshold is per adult (GBP 150,000 an adult = ratio 0.5 of the GBP 300,000 median house price); adults per household 1.93 (I-D4h)."""
import sys, os, re, csv, json, time, argparse, importlib.util, subprocess, multiprocessing as mp
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--stage', choices=('today', 'core'), default='today')
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--seed', type=int, default=20261118)
ap.add_argument('--horizon', type=int, default=200)
ap.add_argument('--out', default='out')
ARGS = ap.parse_args()

_argv = sys.argv
sys.argv = ['x', '--stage', 'support']                                           # 299c's parser runs at import and so does its load of 293c's and 268c's drivers; nothing of them runs (their stages sit under __main__)
_s = importlib.util.spec_from_file_location('pd', 'results/299c-phased-design/run.py')
pd = importlib.util.module_from_spec(_s)
sys.modules['pd'] = pd
_s.loader.exec_module(pd)
sys.argv = _argv
cs, lt = pd.cs, pd.lt                                                            # 268c's driver (one copy: it patches the council hook) and 293c's
cs.ARGS.horizon = ARGS.horizon                                                   # 295c: the years of every run; the first 100 rows are the 100-year paths (set before the first `context`)
import numpy as np
from model_v3.core import base as bs, burden as bd, support as su, threshold as th
from model_v3.runner import runner as R

HERE = 'results/305c-stylised-households'
SITS = ('a', 'b')
ENDS = (75_000.0, 150_000.0, 300_000.0, 600_000.0)                              # the end threshold swept (pounds an adult)
PATHS = (None, pd.MIDDLE)                                                        # fixed, and the central descending path: GBP 5m start, 40 years, linear in ln W (the middle of 299c's grid)
TOL = 1e-3                                                                       # "same" is within 0.1% of the decile's gross income of zero (296c's zero band)
HH = {'i': dict(label='minimum wage, no wealth', dec=2, wealth=0.0),
      'ii': dict(label='minimum wage, owns a home', dec=2, wealth=300_000.0),
      'iii': dict(label='asset-rich income-poor pensioner', dec=1, wealth='P75:1'),
      'iv': dict(label='median earner', dec=5, wealth='P50:5'),
      'v': dict(label='high earner', dec=10, wealth='P50:10')}
VARIANT = dict(i1=dict(label='minimum wage, no wealth (decile 1)', dec=1, wealth=0.0), ii1=dict(label='minimum wage, owns a home (decile 1)', dec=1, wealth=300_000.0))


def table26():
    """`table26.csv`: {(income decile or 'all', percentile): pounds}, Round 8."""
    return {(r['income_decile'] if r['income_decile'] == 'all' else int(r['income_decile']), int(r['percentile'])): float(r['total_wealth_gbp_round8']) for r in csv.DictReader(open(f'{HERE}/table26.csv'))}


def wealth_of(h, t26):
    w = h['wealth']
    if isinstance(w, str):
        p, d = w.split(':')
        return t26[int(d), int(p[1:])]
    return float(w)


def etb_direct_indirect():
    """Direct and indirect tax a household pays by income decile (ETB FYE 2024 Table 2b), read from the I-H1k to I-H1t rows of model-specs/inputs.md (the notes column states both)."""
    out = {}
    for i, ch in enumerate('klmnopqrst'):
        row = next(l for l in open('model-specs/inputs.md') if l.startswith(f'| I-H1{ch} '))
        m = re.search(r'total direct taxes £([\d,]+) plus total indirect taxes £([\d,]+)', row)
        out[i + 1] = (float(m.group(1).replace(',', '')), float(m.group(2).replace(',', '')))
    return out


def lines_of(base, k=1):
    """The model's lines: label, wealth a household at launch (pounds), adults a household, the share of households."""
    ph = base.adults_k / base.households_k
    return dict(labels=list(base.labels), wealth_hh=[float(w) for w in base.wealth * 1e6 * ph], adults_per_hh=[float(p) for p in ph], hh_share=[float(s) for s in base.households_k / base.households_k.sum()])


def nearest_line(wealth, wealth_hh):
    """The index of the line nearest the household's wealth in ln distance; wealth 0 takes the lowest line."""
    if wealth <= 0:
        return int(np.argmin(wealth_hh))
    return int(np.argmin(np.abs(np.log(np.asarray(wealth_hh)) - np.log(wealth))))


def today(n=20):
    """S1: no model run. The context is built for n paths only to reach the pack, the register and the retired taxes' incidence."""
    ctx, th_ = cs.context(ARGS.seed, n)[:2]
    cs.set_sit('a', ctx)
    base = bs.build_base(ctx.pack, ctx.reg, 0.5)
    names = list(ctx.rec)
    inc = bd.incidence(R.patched(ctx, th_), names, ctx.mp['parts'], ctx.mp['payer_taxes'])
    bill, income = base.income_deciles['total_tax'], base.income_deciles['gross_income']
    di = etb_direct_indirect()
    t26 = table26()
    ln = lines_of(base)
    hh = {}
    for key, h in {**HH, **VARIANT}.items():
        w = wealth_of(h, t26)
        j = nearest_line(w, ln['wealth_hh'])
        hh[key] = dict(label=h['label'], dec=h['dec'], wealth=w, wealth_per_adult=w / float(ln['adults_per_hh'][j]), line=j, line_label=ln['labels'][j], line_wealth_hh=ln['wealth_hh'][j],
                       independent_wealth_p50_all=t26['all', 50])
    tab = dict(names=names, inc=inc.tolist(), bill=[float(v) for v in bill], income=[float(v) for v in income], direct=[di[d][0] for d in range(1, 11)], indirect=[di[d][1] for d in range(1, 11)],
               direct_plus_indirect_minus_bill=[di[d][0] + di[d][1] - float(bill[d - 1]) for d in range(1, 11)], lines=ln, households=hh, table26={f'{a}|{p}': v for (a, p), v in t26.items()},
               saving_full_six=inc[:6].sum(0).tolist(), saving_full_nine=inc.sum(0).tolist(), per_hh=float(base.adults_k.sum() / base.households_k.sum()), w_min_gbp=float(base.w_min * 1e6))
    return tab


def cells():
    out = {}
    for sit in SITS:
        for path in PATHS:
            for e in ENDS:
                c = pd.cell(sit, path, end=e)
                out[pd.name(c)] = c
    return out


def run_cell(c, n):
    """One council run of a cell on the first n paths of the draw, ARGS.horizon years (299c's `run_cell` with `rows`). Returns (raw, hook)."""
    ctx0, th_, gr, gd = cs.context(ARGS.seed, n)
    cs.set_sit(c['sit'], ctx0)
    spec = dict(levy='tranche', K=c['K'])
    object.__setattr__(ctx0, 'thr', c['thr'])                                    # the frozen Ctx of the cached context carries the lever for this run (298c)
    try:
        ctx = replace(ctx0, levy=lt.levy_cfg(spec))
        raw = cs.ct.core(ctx, lt.theta_for(spec, th_), gr, gd, c['x'], rows=ARGS.horizon, council=dict(cs.COUNCIL), spec=dict(cs.sw.SPEC, ratio=c['ratio']))
        return raw, cs.ct.HOOK[0]
    finally:
        object.__setattr__(ctx0, 'thr', None)


def summarise(pos, tol):
    """pos (T, P): the median, P10, P90 over paths, the share of paths worse off (below -tol) and better off (above tol), by year."""
    q = np.percentile(pos, [10, 90], axis=1)
    return dict(med=np.median(pos, 1), p10=q[0], p90=q[1], worse=(pos < -tol).mean(1), better=(pos > tol).mean(1))


def household_record(c, raw, hk, n):
    """The net position of each household by year over the paths: saving (the retired taxes of its income decile x the share replaced, or all of them at the limit) less its WDT paid in life net of loss refunds.
    joint: the WDT of the line nearest its wealth; indep: the mean WDT of all households. Sets: the six first retired taxes and the nine."""
    ctx, th_ = cs.context(ARGS.seed, n)[:2]
    cs.set_sit(c['sit'], ctx)
    fl, base = raw.fl, raw.base
    L = len(base.labels)
    k = len(fl['wt']) // L
    hw = np.tile(base.households_k, k)
    hw = hw / hw.sum()
    wdt = 1e6 * bd._net(fl, True) * np.tile(base.adults_k / base.households_k, k)[None, :, None] / fl['idx'][:, None, :]   # (T, lines x phases, P): in-life WDT net of refunds, base-year pounds a household
    flag = su._flag(fl['payer0'], wdt)                                           # M16's payer flag (303c): a line below the threshold that pays nothing is refunded nothing, so only flagged lines carry WDT
    mean_wdt_all = (hw[None, :, None] * wdt).sum(1)                              # every line, refunds on unflagged lines included (the first run's reading, which missed M16 by 5e3 to 6e4 pounds)
    wdt = np.where(flag, wdt, 0.0)
    mean_wdt = (hw[None, :, None] * wdt).sum(1)
    bill, income = base.income_deciles['total_tax'], base.income_deciles['gross_income']
    inc = bd.incidence(R.patched(ctx, th_), list(hk.names), ctx.mp['parts'], ctx.mp['payer_taxes'])
    K9 = len(hk.names)
    ln, t26, out = lines_of(base), table26(), {}
    for key, h in {**HH, **VARIANT}.items():
        d, j = h['dec'] - 1, nearest_line(wealth_of(h, t26), lines_of(base)['wealth_hh'])
        q = [j + L * i for i in range(k)]
        w_line = (wdt[:, q, :] * hw[q][None, :, None]).sum(1) / hw[q].sum()      # the line over its phases
        out[f'{key}|payer'] = (w_line > 0).mean(1)
        out[f'{key}|wdt_med'] = np.median(w_line, 1)
        for sname, K in (('six', 6), ('nine', K9)):
            s_run = np.einsum('tkp,k->tp', hk.PHI[:, :K], inc[:K, d])
            s_full = np.full_like(s_run, inc[:K, d].sum())
            for reading, wd in (('joint', w_line), ('indep', mean_wdt)):
                for mode, sv in (('run', s_run), ('limit', s_full)):
                    for stat, v in summarise(sv - wd, TOL * income[d]).items():
                        out[f'{key}|{reading}|{sname}|{mode}|{stat}'] = v
    out['unflagged_refund_max'] = np.float64(np.abs(mean_wdt_all - mean_wdt).max())    # what the refunds on unflagged lines add to the mean WDT, pounds a household
    out['inc9'] = np.asarray(inc, np.float64)
    out['names_match'] = np.float64(list(hk.names) == list(ctx.rec))                # today's tables label the taxes by `ctx.rec`; the run's order is `hk.names`
    out['mean_wdt_med'] = np.median(mean_wdt, 1)
    out['phi6_med'], out['phi9_med'] = (np.median(hk.phi_group(g), 1) for g in (list(hk.names)[:6], None))
    bl = su.bloc(hk.PHI[:, :6, :50], inc[:6], bill, income, wdt[:, :, :50], hw, fl['payer0'])['net_gbp']     # the early check: the mean position of the independent reading is the model's own (M16)
    mine = np.mean([np.einsum('tkp,k->tp', hk.PHI[:, :6, :50], inc[:6, d]) - mean_wdt[:, :50] for d in range(10)], 0)
    out['check_bloc_net_max_abs_diff'] = np.float64(np.abs(bl - mine).max())
    return {k_: np.asarray(v, np.float32 if np.ndim(v) else np.float64) for k_, v in out.items()}


def job(item):
    key, c, n = item
    t0 = time.time()
    try:
        raw, hk = run_cell(c, n)
        res = household_record(c, raw, hk, n)
    except Exception as e:                                                       # a cell the base cannot build is reported, not hidden
        print('FAILED', key, repr(e), flush=True)
        return key, None, repr(e), None
    print('done', key, f'{time.time() - t0:.0f} s', flush=True)
    return key, res, None, list(hk.names)


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    meta = dict(commit=commit, stage=ARGS.stage, seed=ARGS.seed, paths=ARGS.paths, horizon=ARGS.horizon, today=today())
    if ARGS.stage == 'today':
        json.dump(meta, open(f'{ARGS.out}/meta.json', 'w'), indent=1)
        return
    cs.context(ARGS.seed, ARGS.paths)                                            # built before the fork: each worker inherits it
    cl = cells()
    failed, t0, chk, unf = {}, time.time(), {}, {}
    with mp.get_context('fork').Pool(max(1, min(ARGS.workers, len(cl))), maxtasksperchild=1) as pool:
        for key, res, err, nm in pool.imap_unordered(job, [(k, c, ARGS.paths) for k, c in cl.items()], chunksize=1):
            if err:
                failed[key] = err
            else:
                chk[key] = float(res['check_bloc_net_max_abs_diff'])
                unf[key] = float(res['unflagged_refund_max'])
                meta['today'].setdefault('inc9', res['inc9'].tolist())
                meta['today'].setdefault('names9', nm)
                np.savez_compressed(f'{ARGS.out}/cell_{key}.npz', **res)
    meta.update(cells=cl, failed=failed, check_bloc_net_max_abs_diff=chk, unflagged_refund_max=unf, x_base={s: pd.x_solved(s, pd.NET_BASE / pd.NET_PER_K) for s in SITS}, wall_s=round(time.time() - t0))
    json.dump(meta, open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

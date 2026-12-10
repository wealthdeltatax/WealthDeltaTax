"""288c S0: the headline baseline run, driver. ANALYSIS ONLY: nothing under `model/` changes; `model/model_v3/out/final_run.py` writes the five files, this driver runs the model.
The whole run is one command (Actions only, never by hand):
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/headline/run.py --mode full --workers N --out DIR [--chunk 1000|5000]     (--mode dry: 50 paths, 30 years, one seed, two values a lever: the S0 proof)
`--mode` has no default and `full` refuses to start unless `--confirm-full 288c` is given: a mistyped command cannot start the 10,000-path run.
The point (the grounded case, model-specs/hand-picked-point-draft.md): the 268c council, tranche levy net 1% of GDP (N1), x solved for it (293c), end threshold GBP 150,000 fixed, fund cost rule `government`
(grant 1 of the running cost for 20 years, cooperation on), opening short reserve 0.5% of year-1 GDP, no promise floor, no fund cap, `pace_carry` off, every effect 0, incidence `proportional`, scenario none.
Point: 10,000 paths of seed 20261118 in chunks (`--chunk`, 1,000 by default; 5,000 is the byte-identity comparison), 300 years, both situations. Ribbons and cube: 1,000 paths a cell pooled over seeds 20261118, 20261125, 20261201.
Each lever is swept one at a time on both sides where it has two; a lever whose wiring is not merged or not built in a study driver is written as a skipped cell with its reason (a labelled gap, never a silent default).
Levers read from the merged model by name: `line_growth` (338c) and `promise_regime` (339c) are looked up in levers.json; when absent the point records the gap.
Outputs: point.json fan.csv ribbons.csv cube.csv levers.csv (the contract), headline.json (the per-path aggregates the table reads), run-info.json (chunking, wall time, digests; not compared across chunkings)."""
import sys, os, re, json, time, hashlib, argparse, importlib.util, subprocess, multiprocessing as mp
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--mode', choices=('dry', 'full'), required=True)
ap.add_argument('--confirm-full', default='')
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--chunk', type=int, default=1000)
ap.add_argument('--run', default='')
ap.add_argument('--out', default='out')
ARGS = ap.parse_args()
if ARGS.mode == 'full' and ARGS.confirm_full != '288c':
    sys.exit('refused: --mode full starts the 10,000-path headline run; pass --confirm-full 288c (the guru releases it when 319c, 338c and 339c are merged)')
DRY = ARGS.mode == 'dry'
_argv = sys.argv
sys.argv = ['x', '--workers', '1']                       # 310c's driver parses its own arguments at import; its stages sit under __main__ and do not run
_s = importlib.util.spec_from_file_location('pc310', 'results/promise-constraint/run.py')
PC = importlib.util.module_from_spec(_s)
sys.modules['pc310'] = PC
_s.loader.exec_module(PC)
sys.argv = _argv
import numpy as np
from model_v3.core import burden as bd, effects as ef, support as su
from model_v3.out import final_run as fr
from model_v3.runner import runner as R

PD, lt, cs = PC.PD, PC.lt, PC.cs
SITS, TOL = ('a', 'b'), 1e-9
H = 30 if DRY else 300
SEEDS = (20261118,) if DRY else (20261118, 20261125, 20261201)
POINT_N = 50 if DRY else 10_000
CHUNK = 50 if DRY else ARGS.chunk
CELL_N = 50 if DRY else 1_000
SLICE = 50
DONE_YEARS = (25, 50, 75, 100, 150, 200, 300)
cs.ARGS.horizon = H                                      # 316c's lesson: the council's context draws its paths at ARGS.horizon (set before any context is built)
LEVERS_JSON = json.load(open('model/model_v3/levers.json'))
GAPS = {k: (k in LEVERS_JSON) for k in ('line_growth', 'promise_regime')}
GOV_POINT = dict(share=1.0, years=20, floor=0.0, cooperates=True)            # author 2026-12-08: the whole running cost for 20 years, cooperation on
W_HI = 10e6 / PD.END_GBP


def descent(years):
    return dict(path='descending', w_start=W_HI, years=years, shape='log_linear')


COUPLED = dict(path='triggered', w_start=W_HI, steps=14, shape='log_linear', milestone=1.0, floor=0.0, dwell=5, max_passes=6)
BASE = dict(levy='N1', xm=1.0, end=PD.END_GBP, thr=None, gov=GOV_POINT, seed_pct=0.5, promise=None, fcap=None, eff={}, carry=False, adv='none', incidence='proportional')


def eff_cell(key, v):
    return lambda c: dict(c, eff={key: v})


def lv(lever, kind, default, vals, brief, evidence, fn, rng=None):
    return dict(lever=lever, kind=kind, default=default, vals=vals, brief=brief, evidence=evidence, fn=fn, range=rng)


# (lever, kind, default, values, brief, evidence, how the cell changes, range label). Values are the labels of the ribbon; `fn(v)` returns the cell function.
SWEEPS = [
    lv('pace x (multiple of the council x)', 'policy', 1.0, (0.5, 0.75, 1.25, 1.5), '268c', 'choice: the council solve', lambda v: lambda c: dict(c, xm=v), '0.5 to 1.5 times'),
    lv('corporate levy (tranche net % of GDP, or constant 2.82)', 'policy', 'N1', ('N2', 'N3', 'constant'), '293c', 'choice; evidence rows I-D7e to I-D7j', lambda v: lambda c: dict(c, levy=v), 'N1 to N3, constant'),
    lv('end threshold, GBP an adult', 'policy', PD.END_GBP, (75_000.0, 300_000.0, 600_000.0), '299c', 'choice; I-D4b share of adults above it', lambda v: lambda c: dict(c, end=v), '75k to 600k'),
    lv('threshold path', 'policy', 'fixed', ('descent 10m over 40 years', 'descent 10m over 100 years', 'descent 10m over 200 years', 'coupled (milestone 1, floor 0, dwell 5)'), '298c, 317c',
       'choice; 319c holds the full map', lambda v: lambda c: dict(c, thr={'descent 10m over 40 years': descent(40), 'descent 10m over 100 years': descent(100), 'descent 10m over 200 years': descent(200)}.get(v, COUPLED)), 'fixed, three descents, one coupled'),
    lv('fund cost rule (government grant, years)', 'policy', 'g100 20 years, cooperation on', ('own', 'g50 20 years, cooperation on', 'g100 10 years, cooperation on'), '304c', 'choice (author 2026-12-08)',
       lambda v: lambda c: dict(c, gov={'own': None, 'g50 20 years, cooperation on': dict(GOV_POINT, share=0.5), 'g100 10 years, cooperation on': dict(GOV_POINT, years=10)}[v]), 'own, g50, g100 10 years'),
    lv('opening short reserve, % of year-1 GDP', 'policy', 0.5, (0.0, 0.25, 1.0, 2.0), '299c, 310c', 'choice; precedents 0.2 to 1.8% (OA-20261208-10)', lambda v: lambda c: dict(c, seed_pct=v), '0 to 2%'),
    lv('pace_carry', 'policy', 'off', ('on',), '312c', 'choice', lambda v: lambda c: dict(c, carry=True), 'off, on'),
    lv('fund_cap (multiple of L*, release to faster cuts)', 'policy', 'off', (2.0, 3.0, 5.0, 10.0), '336c', 'choice; no precedent for a hard cap', lambda v: lambda c: dict(c, fcap=dict(multiple=float(v), use='replace')), 'off, 2 to 10'),
    lv('crash scenario', 'environment', 'none', ('A1', 'A2', 'A3', 'A4'), '268c, 308c', 'named scenarios; judgement on size (I-D1f)', lambda v: lambda c: dict(c, adv=v), 'none, A1 to A4 (x 10, as 313c)'),
    lv('incidence of the retired taxes', 'environment', 'proportional', ('etb',), '315c', 'proportional is a fallback for income tax, NICs and VAT', lambda v: lambda c: dict(c, incidence=v), 'proportional, etb (bloc and burden only)'),
]
EFFECTS = [('E1 output level, %', 'effect_level_pct', (-10.0, -1.0, 1.0, 10.0), '-10 to 10'), ('E2 extra growth, points a year', 'effect_growth_pts', (-1.0, -0.1, 0.1, 1.0), '-1 to 1'),
           ('E3 productivity, %', 'effect_productivity_pct', (-10.0, -1.0, 1.0, 10.0), '-10 to 10'), ('E4 efficiency, %', 'effect_efficiency_pct', (-10.0, -1.0, 1.0, 10.0), '-10 to 10'),
           ('B1 base growth, points a year', 'effect_base_pts', (-2.0, -0.5, 0.5, 2.0), '-2 to 2'), ('M1 inbound investment, % a year', 'effect_inflow_pct', (-2.0, -0.5, 0.5, 2.0), '-2 to 2'),
           ('T1 shock dampening, share', 'effect_shock_absorb', (-1.0, -0.25, 0.25, 1.0), '-1 to 1'), ('S1 spending share', 'effect_spend_share', (-0.5, -0.1, 0.1, 0.5), '-0.5 to 0.5'),
           ('S1d debt-service inflow, % of GDP', 'effect_debt_pct', (-1.0, -0.25, 0.25, 1.0), '-1 to 1'), ('spending-growth scalar e', 'effect_spend_elast', (0.5, 0.75, 1.25, 1.5), '0.5 to 1.5')]
for name, key, vals, rng in EFFECTS:
    SWEEPS.append(lv(name, 'effect', 1.0 if key == 'effect_spend_elast' else 0.0, vals, '311c, 321c', 'none: zero is the evidence-backed value', (lambda k: lambda v: lambda c: dict(c, eff={k: v}))(key), rng))
EFFECT_NAMES = tuple(e[0] for e in EFFECTS if e[1] != 'effect_spend_elast')
# levers the study driver does not wire in S0: written as skipped cells with the reason
NOT_WIRED = [
    ('rate ceiling tau_m', (0.5, 0.7, 1.0, 1.25, 1.5), 'schedule levers rebuild the tranche rows and the solved x (294c); the 294c solved schedules are read from its stored solve.csv in S1, not rebuilt here'),
    ('steepness k_ln', (0.5, 2.0), 'schedule lever, as the rate ceiling (294c)'), ('anchor tau_0', (0.08, 0.12), 'schedule lever, as the rate ceiling (294c)'),
    ('fund running cost o, basis points', (5.0, 55.0), 'the council core fixes the fund rows (I-D8m 20); no study driver sets it since 219c'),
    ('route shares and lien rate r_def', ('I-D13 scenario range',), 'the kernel reads them from the pack; no study driver sets them'),
    ('GDP draw', ('history',), '314c sets it in its own driver (the 146r draw); not imported here'),
    ('refund promise floor promise_cover / promise_regime', (0.5, 1.0, 2.0), '313c, 339c: the lever `promise_regime` is merged (339c S1: rule, backstop, capped) but its study is underway and the model reads it from the levers dict, not the ctx the study drivers set; wired in S1 from 339c\'s result'),
    ('line_growth (cohort or persons)', ('persons',), 'the lever is not merged (338c in review)' if not GAPS['line_growth'] else 'wired in S1'),
    ('fund reserves n, p, s', ('unranked',), 'n and p are unranked (320c, parked)')]


RIBMAP = {}


def cell(sit, **kw):
    return dict(BASE, sit=sit, **kw)


def run_cell(c, seed, a, b):
    """The council run of a cell on paths a to b - 1 of the seed's draw (313c's `run_one` with the lever fields)."""
    ctx0, th, gr, gd = cs.context(seed, cs.N_ALL)
    cs.sw.SEED = seed
    cs.set_sit(c['sit'], ctx0)
    const = c['levy'] == 'constant'
    spec = lt.CASES['constant'] if const else dict(levy='tranche', K=PC.LEVIES[c['levy']]['net'] / PD.NET_PER_K)
    x = (10.0 if c['adv'] != 'none' else (PC.X_CONST[c['sit']] if const else PD.x_solved(c['sit'], spec['K']))) * (1.0 if c['adv'] != 'none' else c['xm'])
    ctx = replace(ctx0, gov=c['gov'], promise=c['promise'], fcap=c['fcap'], eff=ef.setting(c['eff']), **({} if const else dict(levy=lt.levy_cfg(spec))))
    object.__setattr__(ctx, 'thr', c['thr'])
    th2 = lt.theta_for(spec, th)
    council = dict(cs.COUNCIL, **({'carry': True} if c['carry'] else {}))
    with PD.seeded(c['seed_pct']):
        raw = cs.ct.core(ctx, th2, gr[:H, a:b], gd[:H, a:b], x, rows=H, council=council, adv=None if c['adv'] == 'none' else c['adv'], spec=dict(cs.sw.SPEC, ratio=PD.RATIO(c['end'])))
    return raw, cs.ct.HOOK[0], ctx0, th2, x


def extract(c, raw, hk, ctx0, th2):
    """The (T, P) series of the fan and the (P,) completion times of the six and the nine (NaN: never within the run), as 334c's dry run."""
    r, f, fl, base = raw.r, raw.r['fund'], raw.fl, raw.base
    gdp, names = np.asarray(r['gdp']), list(hk.names)
    k = len(fl['wt']) // len(base.labels)
    hw = np.tile(base.households_k, k)
    hw = hw / hw.sum()
    wdt = 1e6 * bd._net(fl, True) * np.tile(base.adults_k / base.households_k, k)[None, :, None] / fl['idx'][:, None, :]
    inc = bd.incidence(R.patched(ctx0, th2), names, ctx0.mp['parts'], ctx0.mp['payer_taxes'], **({} if c['incidence'] == 'proportional' else dict(method=c['incidence'])))
    T, P = wdt.shape[0], wdt.shape[2]
    ph = np.broadcast_to(np.asarray(PD.th.ladder(c['thr'])[raw.thr['k']] if raw.thr else PD.th.phase(T, c['thr']), float).reshape(T, -1), (T, P))      # 317c's phase of each year and path
    flag = fl['w0'] >= base.w_min * fl['idx'][:, None, :] * ph[:, None, :]                                                                           # 303c's payer flag of each year
    parts = [su.bloc(hk.PHI[:, :6, a:a + SLICE], inc[:6], base.income_deciles['total_tax'], base.income_deciles['gross_income'], wdt[:, :, a:a + SLICE], hw, flag[:, :, a:a + SLICE]) for a in range(0, P, SLICE)]
    b = {key: np.concatenate([q[key] for q in parts], axis=1) for key in ('share', 'half', 'maj50', 'payer')}
    unpaid, unmet = 100.0 * np.asarray(f['unpaid']) / gdp, 100.0 * np.asarray(f['unmet']) / gdp
    series = dict(six_share=hk.phi_group(names[:6]), nine_share=hk.phi_group(None), fund_pct_gdp=100.0 * np.asarray(f['stock']) / gdp, payer_share=b['payer'], net_wdt_pct_gdp=np.asarray(r['M1a']),
                  bloc=b['share'], half=b['half'], maj50=b['maj50'], refund_peak=np.maximum.accumulate(unpaid, axis=0), refund_total=np.cumsum(unpaid, axis=0), political_failure=np.cumsum(unmet, axis=0))
    done = lambda g: np.where((t := hk.time(1.0, g)) > 0, t, np.nan).astype(float)
    return dict(series={key: np.asarray(v, np.float32 if not DRY else float) for key, v in series.items()}, times=dict(six=done(names[:6]), nine=done(None)))


def pooled(c, seeds, n, a=0):
    """One cell pooled over seeds: arrays stacked on the path axis. Returns (cell, x) or the reason a cell cannot be built."""
    parts, x = [], None
    for sd in seeds:
        raw, hk, ctx0, th2, x = run_cell(c, sd, a, a + n)
        parts.append(extract(c, raw, hk, ctx0, th2))
    return dict(series={k: np.concatenate([p['series'][k] for p in parts], axis=1) for k in parts[0]['series']}, times={k: np.concatenate([p['times'][k] for p in parts]) for k in ('six', 'nine')}), x


def aggregates(s, t):
    """The per-path aggregates the headline table reads (shares of paths, not quantiles)."""
    T, out = s['six_share'].shape[0], {}
    for g in ('six', 'nine'):
        tt = t[g]
        done = tt[np.isfinite(tt)]
        out[g] = dict(by_year={str(y): float((s[f'{g}_share'][y - 1] >= 1.0 - TOL).mean()) for y in DONE_YEARS if y <= T}, median=float(np.median(done)) if done.size else None,
                      p10=float(np.percentile(done, 10)) if done.size else None, p90=float(np.percentile(done, 90)) if done.size else None, never=float(1 - done.size / tt.size))
    out['refund'] = dict(paths_with_unpaid=float((s['refund_peak'][-1] > TOL).mean()), total_median=float(np.median(s['refund_total'][-1])), peak_median=float(np.median(s['refund_peak'][-1])),
                         peak_max=float(s['refund_peak'][-1].max()))
    out['political_failure_share'] = float((s['political_failure'][-1] > TOL).mean())
    out['by_decade'] = {str(10 * d): dict(payer_share=float(np.nanmean(s['payer_share'][10 * d - 10:10 * d])), net_wdt_pct_gdp=float(np.nanmean(s['net_wdt_pct_gdp'][10 * d - 10:10 * d])),
                                          bloc=float(np.nanmean(s['bloc'][10 * d - 10:10 * d])), half=float(np.nanmean(s['half'][10 * d - 10:10 * d])), maj50=float(np.nanmean(s['maj50'][10 * d - 10:10 * d])))
                        for d in range(1, T // 10 + 1)}
    return out


def cube_row(c, label, end_label):
    cl, x = pooled(c, SEEDS, CELL_N)
    s = cl['series']
    t6 = cl['times']['six']
    return dict(situation=c['sit'], x=round(x, 6), end_threshold=end_label, gap=label, six_median_time=float(np.nanmedian(t6)) if np.isfinite(t6).any() else float('nan'),
                nine_never_share=float(np.isnan(cl['times']['nine']).mean()), promise_severity=float(s['refund_total'][-1].mean()), fund_failure=float((s['refund_peak'][-1] > TOL).mean()))


def job(item):
    kind, idx, payload = item
    t0 = time.time()
    try:
        if kind == 'point':
            sit, a, n = payload
            raw, hk, ctx0, th2, x = run_cell(cell(sit), SEEDS[0], a, a + n)
            res = dict(extract(cell(sit), raw, hk, ctx0, th2), x=x)
        elif kind == 'ribbon':
            c, lever, value = payload
            cl, x = pooled(c, SEEDS, CELL_N)
            d = Path(ARGS.out) / 'frag' / f'{idx:05d}'
            fr.write_ribbons(d, META, [dict(situation=c['sit'], lever=lever, value=value, **cl)])
            res = x
        else:
            c, label, end_label = payload
            res = cube_row(c, label, end_label)
    except Exception as e:                                       # a cell the model cannot build is reported with its reason, not hidden
        print('FAILED', kind, idx, repr(e)[:300], flush=True)
        return kind, idx, None, repr(e)[:300]
    print('done', kind, idx, f'{time.time() - t0:.0f} s', flush=True)
    return kind, idx, res, None


def commit():
    return subprocess.run(['git', 'rev-parse', '--short=8', 'HEAD'], capture_output=True, text=True).stdout.strip()


META = dict(run=ARGS.run or ('dry-run' if DRY else 'headline'), brief='288c', commit=commit(), seeds=len(SEEDS))


def ribbon_jobs():
    jobs = []
    for sit in SITS:
        for sw_ in SWEEPS:
            vals = ((sw_['vals'][0], sw_['vals'][-1]) if len(sw_['vals']) > 1 else sw_['vals']) if DRY else sw_['vals']
            for v in vals:
                jobs.append((sit, sw_, v))
    return jobs


def main():
    t0 = time.time()
    out = Path(ARGS.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / 'frag').mkdir(exist_ok=True)
    skipped, jobs = [], []
    for a in range(0, POINT_N, CHUNK):
        for sit in SITS:
            jobs.append(('point', len(jobs), (sit, a, min(CHUNK, POINT_N - a))))
    n_point = len(jobs)
    rib = []
    for sit, sw_, v in ribbon_jobs():
        c = sw_['fn'](v)(cell(sit))
        try:
            ef.setting(c['eff'])                                   # a size outside its range (333c not merged: the negative side of T1, S1, S1d) is a skipped cell
        except ValueError as e:
            rib.append(dict(situation=sit, lever=sw_['lever'], value=v, skipped=str(e)[:160]))
            continue
        RIBMAP[len(jobs)] = (sit, sw_['lever'], v)
        jobs.append(('ribbon', len(jobs), (c, sw_['lever'], v)))
        rib.append(None)
    for sit in SITS:
        for name, vals, why in NOT_WIRED:
            rib.append(dict(situation=sit, lever=name, value=vals[0], skipped=why))
    ends = (150_000.0, 300_000.0) if DRY else (75_000.0, 150_000.0, 300_000.0)
    xms = (0.5, 1.5) if DRY else (0.5, 1.0, 1.5)
    gaps = [('a', 'a', {}), ('b', 'b', {}), ('a', 'a+B1 1.0', dict(eff={'effect_base_pts': 1.0})), ('a', 'a+e 0.8', dict(eff={'effect_spend_elast': 0.8}))]
    for end in ends:
        for xm in xms:
            for sit, label, kw in gaps[:2 if DRY else 4]:
                jobs.append(('cube', len(jobs), (cell(sit, end=end, xm=xm, **kw), label, 'fixed' if end == 150_000.0 else f'{end:.0f}')))
    print(f'288c {ARGS.mode}: {len(jobs)} jobs, horizon {H}, point {POINT_N} paths in chunks of {CHUNK}, cells {CELL_N} paths x {len(SEEDS)} seeds, commit {META["commit"]}', flush=True)
    if ARGS.workers > 1:
        with mp.get_context('fork').Pool(ARGS.workers) as pool:
            res = list(pool.imap_unordered(job, jobs, chunksize=1))
    else:
        res = [job(j) for j in jobs]
    res.sort(key=lambda r: (r[0], r[1]))
    failed = {f'{k} {i}': e for k, i, v, e in res if e}
    rib += [dict(situation=RIBMAP[i][0], lever=RIBMAP[i][1], value=RIBMAP[i][2], skipped='the model could not build the cell: ' + e[:120]) for k, i, v, e in res if e and k == 'ribbon']
    pts = {sit: [r[2] for r in res if r[0] == 'point' and r[2] is not None and r[1] < n_point and ((r[1] % len(SITS)) == SITS.index(sit))] for sit in SITS}
    if failed and any(k.startswith('point') for k in failed):
        print('point failed', failed, flush=True)
        sys.exit(1)
    fan, head, X = {}, {}, {}
    for sit in SITS:
        fan[sit] = {k: np.concatenate([p['series'][k] for p in pts[sit]], axis=1) for k in pts[sit][0]['series']}
        times = {k: np.concatenate([p['times'][k] for p in pts[sit]]) for k in ('six', 'nine')}
        head[sit] = aggregates(fan[sit], times)
        X[sit] = pts[sit][0]['x']
    fin = not DRY
    point = [dict(lever=f'situation {s}', value=s, kind='environment', source='255c, 268c: (a) 1.1% growth, net financial and pension; (b) 2.1%, all four classes; the band, (b) central by the author') for s in SITS]
    point += [dict(lever=f'pace x ({s})', value=X[s], kind='policy', source='choice: 293c solve for the tranche levy N1, 75% political success') for s in SITS]
    point += [dict(lever='corporate levy', value='tranche, net 1% of GDP (N1)', kind='policy', source='choice (author); constant 2.82% is a labelled comparator'),
              dict(lever='end threshold, GBP an adult', value=PD.END_GBP, kind='policy', source='choice: 0.5 of median house price per adult, I-D4b'), dict(lever='threshold path', value='fixed', kind='policy', source='choice; descents are ribbon values'),
              dict(lever='fund cost rule', value='government, grant 1 for 20 years, cooperation on', kind='policy', source='choice (author 2026-12-08, 304c)'),
              dict(lever='opening short reserve, % of year-1 GDP', value=0.5, kind='policy', source='choice; precedents 0.2 to 1.8% (OA-20261208-10); confirmed 2026-12-08'),
              dict(lever='pace_carry', value='off', kind='policy', source='choice (author); one labelled ribbon row'), dict(lever='fund_cap', value='off', kind='policy', source='choice; swept in ribbons (336c)'),
              dict(lever='effects E1 to S1d, e', value=0, kind='effect', source='assumed: zero is the evidence-backed value (e = 1)'), dict(lever='incidence', value='proportional', kind='environment', source='choice; etb moves little (315c)'),
              dict(lever='asset returns', value='JST bootstrap', kind='environment', source='I-D1a to I-D1g'), dict(lever='crash scenario', value='none', kind='environment', source='choice'),
              dict(lever='line_growth', value='cohort' if GAPS['line_growth'] else 'GAP: persons (338c not merged)', kind='judgement', source='evidence missing until 338c merges; the old arm is the labelled row lines as persons'),
              dict(lever='promise_regime', value='rule (the default; backstop and capped not run here)', kind='policy', source='GAP: 339c study underway; the regimes are labelled rows after it merges'),
              dict(lever='horizon, paths', value=f'{H} years, {POINT_N} paths in chunks of {CHUNK}', kind='judgement', source='the brief' if fin else 'dry run: not the 300 years and 10,000 paths of 288c')]
    fr.write_point(out, META, point, final=fin)
    fr.write_fan(out, META, fan, final=fin)
    fr.write_levers(out, META, fr.register_rows(Path('model-specs/lever-register.md').read_text(encoding='utf-8')), final=fin)
    cube = sorted([r[2] for r in res if r[0] == 'cube' and r[2] is not None], key=lambda c: (c['situation'], str(c['end_threshold']), c['gap'], c['x']))
    fr.write_cube(out, META, cube, final=fin)
    frag = sorted((out / 'frag').glob('*/ribbons.csv'))
    (out / 'skip').mkdir(exist_ok=True)
    if any(r for r in rib if r):
        fr.write_ribbons(out / 'skip', META, [r for r in rib if r], effects=(), final=fin)
        frag.append(out / 'skip' / 'ribbons.csv')
    lines = [ln for f in frag for ln in f.read_text(encoding='utf-8').splitlines(True)[1:]]
    header = frag[0].read_text(encoding='utf-8').splitlines(True)[0]
    (out / 'ribbons.csv').write_text(header + ''.join(lines), encoding='utf-8', newline='')
    seen = {}
    for ln in lines:
        cols = next(__import__('csv').reader([ln]))
        seen.setdefault(cols[4], set()).add(cols[6])
    lost = [e for e in EFFECT_NAMES if not ({'-', '+'} <= seen.get(e, set()))]
    json.dump(dict(META, mode=ARGS.mode, horizon=H, x=X, paths=POINT_N, chunk=CHUNK, seeds=list(SEEDS), done_years=list(DONE_YEARS), point=head, failed=failed, effect_levers_without_both_signs=lost), open(out / 'headline.json', 'w'), indent=1, sort_keys=True)
    got = fr.read(out, ('point.json', 'fan.csv', 'ribbons.csv', 'cube.csv', 'levers.csv'))
    files = ('point.json', 'fan.csv', 'ribbons.csv', 'cube.csv', 'levers.csv', 'headline.json')
    info = dict(META, mode=ARGS.mode, chunk=CHUNK, workers=ARGS.workers, wall_s=round(time.time() - t0), jobs=len(jobs), rows={n: len(v) for n, v in got.items() if n != 'point.json'},
                gaps={k: not v for k, v in GAPS.items()}, skipped=sorted({r['lever'] for r in rib if r}), sha256={f: hashlib.sha256((out / f).read_bytes()).hexdigest() for f in files})
    json.dump(info, open(out / 'run-info.json', 'w'), indent=1)
    import shutil
    shutil.rmtree(out / 'frag'), shutil.rmtree(out / 'skip')
    print(json.dumps({k: info[k] for k in ('mode', 'jobs', 'rows', 'skipped', 'wall_s')}), flush=True)
    if failed:
        print('FAILED cells (reported, not hidden):', failed, flush=True)
    print('lost effect signs:', lost, flush=True)
    sys.exit(0 if not lost else 1)


if __name__ == '__main__':
    main()

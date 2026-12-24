"""319c: the threshold map, `fixed` against descents (start, speed, shape, end) and the triggered rule, read against `maj50` and the fund's fill. ANALYSIS ONLY: nothing under `model/` changes.
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/319c-threshold-map/run.py --stage a_core --workers 4 --out out    (--smoke: 20 paths, one seed, 100 years, three cells)
Stages `<situation>_<group>`, situation a or b, group:
  core    `fixed`, the centre descent, one-at-a-time moves from it (start, speed, shape, end), the eight corners (start x speed x end, log_linear) and the triggered cells (317c: milestone 0.5 and 1, dwell 1 and 5); tranche levy N 3.
  levy    `fixed` and the centre descent under the tranche levy N 2 and N 1 and under the constant levy (the comparator).
  var     the centre descent with `pace_carry` off, and with `incidence: proportional`.
The brief's full grid (3 starts x 4 speeds x 3 shapes x 5 ends) is 180 descents: this is the stated sub-grid (the centre, its one-at-a-time moves and the corners), and the report says so.
Settings of every cell unless the group says otherwise (author, 2026-12-08): the 268c council, household arm, 200 paths by three seeds, 300 years, GDP as the council's constant draw; `pace_carry: on` (312c) at 293c's stored pace for the levy (`x_solved`, the carry-off
boundary: the same x runs faster under `on`); `incidence: etb` (315c); `fund_cost: government`, share 1, cooperates, **20 years** (the author's confirmed point of 2026-12-08, not the brief's 10); opening reserve **0.5% of year-1 GDP** (the confirmed point, not 310c's per-situation values).
End threshold: the model's `ratio` is the end over the median house price per adult (GBP 300,000), `w_start` is the start over the end. The "all adults" end is GBP 1,500 an adult (ratio 0.005): below the mean wealth of the poorest line D1 (about GBP 2,670 an adult),
so every one of the 14 lines is a payer line from year 1 (a line is a decile mean: a household with no wealth sits below it and pays nothing). It needs income and liquid assets for D1 to D3: the register rows I-D9i to I-D9n (337r) and `base.py` (319c S0); D1's liquid assets are floored at zero.
Per run: by year in YEARS the threshold (multiple of the end), payers, the six's and the nine's replaced share, net WDT, the fund (S + L, % of GDP) and the bloc (M16), `half` and `maj50` (M16b) as means over paths, for the six and for the nine taxes retired (the first run, 48258333713, read the six only; the nine is the reading of 315c's headline); per path the failures, the refund promise (310c severity), the year both reserves
fill, and `maj50`'s durability (first year at 50% of households, whether it stays above for 10, 25 and 50 years, the year it falls back, the share of the horizon above 50%)."""
import sys, os, json, time, argparse, importlib.util, subprocess, multiprocessing as mp
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--stage', required=True)
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--horizon', type=int, default=300)
ap.add_argument('--max-passes', type=int, default=20)
ARGS = ap.parse_args()
SIT, GROUP = ARGS.stage.split('_')
assert SIT in ('a', 'b') and GROUP in ('core', 'levy', 'var'), ARGS.stage
_argv = sys.argv
sys.argv = ['x', '--workers', '1', '--stage', 'smoke', '--paths', '40']
_s = importlib.util.spec_from_file_location('pd', 'results/299c-phased-design/run.py')
pd = importlib.util.module_from_spec(_s)
sys.modules['pd'] = pd
_s.loader.exec_module(pd)
sys.argv = _argv
import numpy as np
from model_v3.core import burden as bd, support as su, threshold as th
from model_v3.runner import runner as R, fund_switches as fs, out_revenue as ov

cs, lt, ct = pd.cs, pd.lt, pd.cs.ct
H = 100 if ARGS.smoke else ARGS.horizon
cs.ARGS.horizon = H                                                              # 295c: the council context draws H years
SEEDS = (20261118,) if ARGS.smoke else (20261118, 20261119, 20261120)
N = 20 if ARGS.smoke else 200
YEARS = [y for y in (1, 5, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 120, 150, 200, 250, 300) if y <= H]
HOLD = (10, 25, 50)
STEPS, W_HI = 14, 10e6 / pd.END_GBP
LEV = json.load(open('model/model_v3/levers.json'))
GOV = fs.cost({**LEV, 'fund_cost': 'government', 'gov_cost_share': 1.0, 'gov_cost_years': 20, 'gov_cost_floor': 0.0, 'gov_cooperates': True})
RESERVE_PCT = 0.5
XC = {'a': 23.7, 'b': 49.4}                                                      # 268c's x for the constant levy (312c, 321c)
LEVY_N = {'N3': 3.0, 'N2': 2.0, 'N1': 1.0}
ALL_END_GBP = 1500.0                                                             # the "all adults" end, GBP an adult: below the poorest line's mean wealth (see the header)
STARTS = {'1m': 1e6, '2m': 2e6, '10m': 10e6}
SPEEDS = (20, 50, 100, 200)
SHAPES = ('log_linear', 'slow_early', 'slow_late')
ENDS = {'600k': 600e3, '300k': 300e3, '150k': 150e3, '75k': 75e3, 'all': ALL_END_GBP}
CENTRE = ('2m', 50, 'log_linear', '150k')
_H = {}


def cell(name, start=None, n=None, shape=None, end='150k', levy='N3', carry=True, inc='etb', trig=None):
    """One cell. A descent has start, n, shape; `trig` is (milestone, dwell) of the triggered rule from GBP 10m to 150,000; none of them is `fixed`."""
    egbp = ENDS[end]
    if egbp is None:
        return None
    if trig:
        thr = dict(path='triggered', w_start=W_HI, steps=STEPS, shape='log_linear', milestone=trig[0], floor=0.0, dwell=trig[1], max_passes=ARGS.max_passes)
    elif start:
        thr = dict(path='descending', w_start=STARTS[start] / egbp, years=n, shape=shape)
    else:
        thr = None
    return dict(name=name, thr=thr, end=end, end_gbp=egbp, levy=levy, carry=carry, inc=inc, start=start, n=n, shape=shape, trig=trig)


def desc(start, n, shape, end, **kw):
    return cell(f'd_{start}_n{n}_{shape}_e{end}', start, n, shape, end, **kw)


def build():
    s0, n0, sh0, e0 = CENTRE
    if GROUP == 'core':
        cl = [cell('fixed'), desc(*CENTRE)]
        cl += [desc(s, n0, sh0, e0) for s in ('1m', '10m')] + [desc(s0, n, sh0, e0) for n in (20, 100, 200)] + [desc(s0, n0, sh, e0) for sh in ('slow_early', 'slow_late')]
        cl += [desc(s0, n0, sh0, e) for e in ('600k', '300k', '75k', 'all')]
        cl += [desc(s, n, 'log_linear', e) for s in ('1m', '10m') for n in (20, 200) for e in ('600k', '75k')]
        cl += [cell(f'trig_m{m:g}_d{d}'.replace('0.5', '05'), trig=(m, d)) for m in (0.5, 1.0) for d in (1, 5)]
    elif GROUP == 'levy':
        cl = []
        for lv in ('N2', 'N1', 'const'):
            cl += [cell(f'fixed_{lv}', levy=lv), cell(f'd_centre_{lv}', s0, n0, sh0, e0, levy=lv)]
    else:
        cl = [cell('d_centre_carry_off', s0, n0, sh0, e0, carry=False), cell('d_centre_proportional', s0, n0, sh0, e0, inc='proportional')]
    cl = [c for c in cl if c]
    if ARGS.smoke:
        keep = ('fixed', 'd_2m_n50_log_linear_e150k', 'trig_m1_d5')
        cl = [c for c in cl if c['name'] in keep] if GROUP == 'core' else cl[:2]
    return {c['name']: c for c in cl}


CELLS = build()


def run_cell(c, seed):
    ctx0, t_, gr, gd = cs.context(seed, N)
    cs.set_sit(SIT, ctx0)
    object.__setattr__(ctx0, 'thr', c['thr'])
    try:
        council = dict(cs.COUNCIL, **({'carry': True} if c['carry'] else {}))
        ct.ODD[0] = 0
        with pd.seeded(RESERVE_PCT):
            if c['levy'] == 'const':
                x = XC[SIT]
                ctx = replace(ctx0, gov=GOV)
                raw = ct.core(ctx, {**t_, 'I-D7a': cs.LEVY}, gr, gd, x, rows=H, council=council, adv=None)
            else:
                spec = dict(levy='tranche', K=LEVY_N[c['levy']] / pd.NET_PER_K)
                x = pd.x_solved(SIT, spec['K'])
                ctx = replace(ctx0, levy=lt.levy_cfg(spec), gov=GOV)
                raw = ct.core(ctx, lt.theta_for(spec, t_), gr, gd, x, rows=H, council=council, adv=None, spec=dict(cs.sw.SPEC, ratio=pd.RATIO(c['end_gbp'])))
        return raw, ct.HOOK[0], ctx0, t_, x
    finally:
        object.__setattr__(ctx0, 'thr', None)


def phase_of(raw, thr, T, P):
    """(T, P) the threshold as a multiple of the end threshold in each year and path."""
    ph = th.ladder(thr)[raw.thr['k']] if raw.thr else th.phase(T, thr)
    return np.broadcast_to(np.asarray(ph, float).reshape(T, -1), (T, P))


def durability(m):
    """m (T, P) the share of households with maj50 in each year. Per path: the first year at 50% or more (0 never), whether it then stays at or above 50% for HOLD more years (the window is cut at the horizon),
    the first year after that it is below (0 none), and the share of the horizon at or above 50%."""
    ok = m >= 0.5
    T, P = ok.shape
    first = np.where(ok.any(axis=0), ok.argmax(axis=0) + 1, 0)
    out = dict(first=first.tolist(), above=ok.mean(axis=0).tolist())
    for k in HOLD:
        out[f'hold{k}'] = [bool(f > 0 and ok[f - 1:f + k, p].all()) for p, f in enumerate(first)]
    fall = np.zeros(P, int)
    for p, f in enumerate(first):
        if f > 0 and not ok[f - 1:, p].all():
            fall[p] = f + int(np.argmin(ok[f - 1:, p]))
    out['fall'] = fall.tolist()
    return out


def support_record(c, raw, hk, ctx, t_):
    """303c's bloc (M16) and `maj50` (M16b) on the walk's lines with the payer flag of each year, in slices of paths, under the cell's incidence method, for the six and for the nine taxes retired; the means over paths sampled at YEARS and the per-path durability."""
    cs.set_sit(SIT, ctx)
    fl, base = raw.fl, raw.base
    L = len(base.labels)
    k = len(fl['wt']) // L
    hw = np.tile(base.households_k, k)
    hw = hw / hw.sum()
    wdt = 1e6 * bd._net(fl, True) * np.tile(base.adults_k / base.households_k, k)[None, :, None] / fl['idx'][:, None, :]
    T, P = wdt.shape[0], wdt.shape[2]
    bill, income = base.income_deciles['total_tax'], base.income_deciles['gross_income']
    inc = bd.incidence(R.patched(ctx, t_), list(hk.names), ctx.mp['parts'], ctx.mp['payer_taxes'], c['inc'])
    ph = phase_of(raw, c['thr'], T, P)
    flag = fl['w0'] >= base.w_min * fl['idx'][:, None, :] * ph[:, None, :]
    iy = [y - 1 for y in YEARS]
    out = {}
    for tag, sl in (('six', slice(0, 6)), ('nine', slice(0, len(hk.names)))):                           # 315c's two readings: the six taxes retired first, and all nine
        parts = [su.bloc(hk.PHI[:, sl, a:a + pd.SLICE], inc[sl], bill, income, wdt[:, :, a:a + pd.SLICE], hw, flag[:, :, a:a + pd.SLICE]) for a in range(0, P, pd.SLICE)]
        bl = {q: np.concatenate([p[q] for p in parts], axis=1) for q in ('share', 'half', 'maj50')}
        out[tag] = {q: bl[q].mean(axis=1)[iy].tolist() for q in bl}
        out[tag]['dur'] = durability(bl['maj50'])
    return out


def job(item):
    name, seed = item
    t0 = time.time()
    try:
        c = CELLS[name]
        raw, hk, ctx, t_, x = run_cell(c, seed)
        r, f, run = raw.r, raw.r['fund'], raw.run
        gdp = np.asarray(r['gdp'], float)
        T, P = gdp.shape
        iy = [y - 1 for y in YEARS]
        ph = phase_of(raw, c['thr'], T, P)
        six, nine = hk.phi_group(hk.names[:6]), hk.phi_group(None)
        ry, cy, pn, ins = (np.asarray(f[k]) for k in ('refund_unpaid_year', 'cost_unpaid_year', 'political_n', 'insolvent_year'))
        close = np.vstack([np.zeros((1, P)), (f['unpaid'] - f['carried_paid'])[:-1]])
        cprev = np.vstack([np.zeros((1, P)), f['cost_unpaid'][:-1]])
        new = np.maximum(f['unpaid'] - close, 0.0) + np.maximum(f['cost_unpaid'] - cprev, 0.0)
        sev = ov._severity(f, gdp, new)
        end = ph <= 1.0 + 1e-9
        rec = dict(cell=name, seed=seed, n=P, x=x, mins=round((time.time() - t0) / 60, 2), thr=ph[iy].tolist(), payers_pct=np.asarray(r['B1a'])[iy].tolist(), six=np.asarray(six)[iy].tolist(), nine=np.asarray(nine)[iy].tolist(),
                   net_pct=np.asarray(r['M1a'])[iy].tolist(), stock_pct=np.asarray(r['S_gdp'])[iy].tolist(), adults_k=float(run['adults_k']), end_gbp=c['end_gbp'], end_year=np.where(end.any(axis=0), end.argmax(axis=0) + 1, 0).tolist(),
                   fill=np.asarray(f['fill']).tolist(), success=(pn == 0).tolist(), fund_fail=(ins > 0).tolist(), refund_unpaid=ry.tolist(), cost_unpaid=cy.tolist(), sev={k: np.asarray(v, float).tolist() for k, v in sev.items()})
        for key, grp in (('six_years', hk.names[:6]), ('nine_years', None)):
            full = hk.phi_group(grp) >= 1.0 - 1e-9
            rec[key] = np.where(full.any(axis=0) & (hk.start_year > 0), full.argmax(axis=0) + 1 - hk.start_year + 1, 0).tolist()
        if raw.thr:
            rec |= dict(passes=int(raw.thr['passes']), unsettled=raw.thr['unsettled'].tolist(), level_end=raw.thr['k'][-1].tolist())
        rec['support'] = support_record(c, raw, hk, ctx, t_)
        print('done', ARGS.stage, name, seed, f'{time.time() - t0:.0f} s', flush=True)
        return rec, None
    except Exception as e:
        import traceback
        print('FAILED', name, seed, traceback.format_exc().splitlines()[-1], flush=True)
        return None, f'{name} {seed}: {e!r}'


def main():
    t0 = time.time()
    os.makedirs(ARGS.out, exist_ok=True)
    commit = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()[:8]
    print('319c threshold-map, commit', commit, 'stage', ARGS.stage, 'workers', ARGS.workers, 'horizon', H, 'smoke', ARGS.smoke, 'cells', len(CELLS), flush=True)
    for sd in SEEDS:
        cs.context(sd, N)
    items = [(k, sd) for k in CELLS for sd in SEEDS]
    failed = []
    with mp.get_context('fork').Pool(max(1, ARGS.workers)) as p, open(f'{ARGS.out}/runs.jsonl', 'w') as fh:
        for rec, err in p.imap_unordered(job, items, chunksize=1):
            if err:
                failed.append(err)
            else:
                fh.write(json.dumps(rec) + '\n')
                fh.flush()
    json.dump(dict(brief='319c', commit=commit, stage=ARGS.stage, situation=SIT, group=GROUP, horizon=H, paths=N, seeds=list(SEEDS), years=YEARS, hold=list(HOLD), steps=STEPS, reserve_pct=RESERVE_PCT, gov_years=GOV['years'],
                   cells={k: {q: c[q] for q in ('end', 'end_gbp', 'levy', 'carry', 'inc', 'start', 'n', 'shape', 'trig')} for k, c in CELLS.items()}, all_adults=f'GBP {ALL_END_GBP:,.0f} an adult (ratio {ALL_END_GBP / pd.HOUSE:g}), below D1 mean wealth about GBP 2,670',
                   failed=failed, minutes=round((time.time() - t0) / 60, 1), smoke=ARGS.smoke), open(f'{ARGS.out}/meta.json', 'w'), indent=1)
    print('done', round((time.time() - t0) / 60, 1), 'min', len(failed), 'failed', flush=True)


if __name__ == '__main__':
    main()

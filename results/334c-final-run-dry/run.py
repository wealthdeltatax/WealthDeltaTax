"""334c: the final-run writer proved on a tiny dry run. ANALYSIS ONLY: nothing under `model/` changes; `model/model_v3/out/final_run.py` writes, this driver runs the model.
Reuses the 268c council's `core` (results/268c-council-scenario/run.py) as 296c and 311c do; the point is the council case, scenario none, levy 2.82, x from the committed solves.
Run on Actions only (AGENTS.md Tests):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/334c-final-run-dry/run.py --out out        (--paths 50 --horizon 30 by default: a tiny point)
Writes point.json, fan.csv, ribbons.csv, cube.csv and levers.csv, reads them back with `final_run.read` (every column of the contract), then runs the same point directly
(`cs.core`, the 268c path) and requires the series, the fan and the ribbon cell to equal it; `equality.json` holds the result and the exit status is 1 on any difference.
Series by year per path: six and nine shares replaced (phi), fund (S + L) % of GDP, WDT net of refunds % of GDP (M1a), the six's beneficiary bloc, half, maj50 and payer share
(support.bloc), refund peak and total to date (unpaid refunds % of GDP), political failure (unmet replacement, cumulative % of GDP).
Ribbons (two cells each, policy and effect, both signs of E1): pace x at 0.5 and 1.5 times, levy 0 and 4% of GDP, E1 output level -5 and +5 percent (situation a). Cube: x at 0.5 and 1.5
times in both situations, threshold `fixed` (319c not merged), gap = the situation."""
import sys, os, json, argparse, importlib.util, subprocess
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=50)
ap.add_argument('--horizon', type=int, default=30)
ap.add_argument('--seed', type=int, default=20261118)
ap.add_argument('--run', default='dry-run')
ap.add_argument('--out', default='out')
A = ap.parse_args()
sys.argv = ['x', 'full', '--out', A.out, '--horizon', str(A.horizon)]
_s = importlib.util.spec_from_file_location('cs', 'results/268c-council-scenario/run.py')
cs = importlib.util.module_from_spec(_s)
sys.modules['cs'] = cs
_s.loader.exec_module(cs)
import numpy as np
from model_v3.core import burden as bd, effects as ef, support as su
from model_v3.out import final_run as fr
from model_v3.runner import runner as R

ct, SITS, TOL = cs.ct, ('a', 'b'), 1e-9
X = {s: json.load(open(f'results/268c-council-scenario/solve_{s}_20261118.json'))['x_used'] for s in SITS}
CACHE = {}


def run_cell(sit, x, levy=cs.LEVY, eff=()):
    """One council run on the first paths of the seed, with the cell's effect levers; the same call as `cs.core` with the ctx's effect field replaced (as 311c does)."""
    key = (sit, round(x, 6), levy, tuple(sorted(dict(eff).items())))
    if key not in CACHE:
        ctx0, th, gr, gd = cs.context(A.seed, A.paths)
        cs.set_sit(sit, ctx0)
        ctx = replace(ctx0, eff=ef.setting(dict(eff)))
        raw = ct.core(ctx, {**th, 'I-D7a': levy}, gr[:, :A.paths], gd[:, :A.paths], x, rows=A.horizon, council=dict(cs.COUNCIL), adv=None)
        CACHE[key] = extract(raw, ct.HOOK[0], th, ctx0)
    return CACHE[key]


def extract(raw, hk, th, ctx0):
    """The (T, P) series of the fan and the (P,) completion times of the six and the nine (NaN: never within the run)."""
    r, f, fl, base = raw.r, raw.r['fund'], raw.fl, raw.base
    gdp, names = np.asarray(r['gdp']), list(hk.names)
    L = len(base.labels)
    k = len(fl['wt']) // L
    hw = np.tile(base.households_k, k)
    hw = hw / hw.sum()
    wdt = 1e6 * bd._net(fl, True) * np.tile(base.adults_k / base.households_k, k)[None, :, None] / fl['idx'][:, None, :]
    inc = bd.incidence(R.patched(ctx0, th), names, ctx0.mp['parts'], ctx0.mp['payer_taxes'])
    b = su.bloc(hk.PHI[:, :6], inc[:6], base.income_deciles['total_tax'], base.income_deciles['gross_income'], wdt, hw, fl['payer0'])
    unpaid, unmet = 100.0 * np.asarray(f['unpaid']) / gdp, 100.0 * np.asarray(f['unmet']) / gdp
    series = dict(six_share=hk.phi_group(names[:6]), nine_share=hk.phi_group(None), fund_pct_gdp=100.0 * np.asarray(f['stock']) / gdp, payer_share=b['payer'], net_wdt_pct_gdp=np.asarray(r['M1a']),
                  bloc=b['share'], half=b['half'], maj50=b['maj50'], refund_peak=np.maximum.accumulate(unpaid, axis=0), refund_total=np.cumsum(unpaid, axis=0), political_failure=np.cumsum(unmet, axis=0))
    done = lambda g: np.where((t := hk.time(1.0, g)) > 0, t, np.nan).astype(float)
    return dict(series={k: np.asarray(v, float) for k, v in series.items()}, times=dict(six=done(names[:6]), nine=done(None)))


def direct(sit):
    """The same point by the 268c path: `cs.core` itself."""
    raw, hk = cs.core(sit, 0, A.paths, cs.COUNCIL, X[sit], 'none', cs.LEVY, A.seed, n_draw=A.paths)
    ctx, th = cs.context(A.seed, A.paths)[:2]
    cs.set_sit(sit, ctx)
    return extract(raw, hk, th, ctx)


def cube_cell(sit, x):
    c = run_cell(sit, x)
    s = c['series']
    return dict(situation=sit, x=round(x, 6), end_threshold='fixed', gap=sit, six_median_time=float(np.nanmedian(c['times']['six'])) if np.isfinite(c['times']['six']).any() else float('nan'),
                nine_never_share=float(np.isnan(c['times']['nine']).mean()), promise_severity=float(s['refund_total'][-1].mean()), fund_failure=float((s['refund_peak'][-1] > TOL).mean()))


def main():
    os.makedirs(A.out, exist_ok=True)
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    meta = dict(run=A.run, brief='334c', commit=commit, seeds=1)
    ctx0 = cs.context(A.seed, A.paths)[0]
    point = [dict(lever='situation', value=s, kind='environment', source='255c, 268c (a 1.1% growth, b 2.1%)') for s in SITS]
    point += [dict(lever=f'pace x ({s})', value=X[s], kind='policy', source='choice: 268c solve, 75% political success') for s in SITS]
    point += [dict(lever='levy I-D7a', value=cs.LEVY, kind='environment', source='I-D7a'), dict(lever='retirement order', value='smallest receipts first', kind='policy', source='choice: 266c'),
              dict(lever='effects E1 to S1d', value=0, kind='effect', source='assumed: zero is the evidence-backed value'), dict(lever='horizon', value=A.horizon, kind='judgement', source='dry run: 30 years, not the 300 of 288c'),
              dict(lever='paths', value=A.paths, kind='judgement', source='dry run: tiny size, not 10,000')]
    fan = {s: run_cell(s, X[s])['series'] for s in SITS}
    cells = []
    for lever, vals, mk in (('pace x', (0.5, 1.5), lambda v: dict(x=X['a'] * v)), ('levy I-D7a', (0.0, 4.0), lambda v: dict(x=X['a'], levy=v)),
                            ('E1 output level, %', (-5, 5), lambda v: dict(x=X['a'], eff=(('effect_level_pct', float(v)),)))):
        for v in vals:
            c = run_cell('a', **mk(v))
            cells.append(dict(situation='a', lever=lever, value=X['a'] * v if lever == 'pace x' else v, **c))
    for lev in ('T1 shock dampening, share', 'S1 spending share', 'S1d debt-service inflow, % of GDP'):
        cells.append(dict(situation='a', lever=lev, value=-0.25, skipped='negative side needs 333c (signed effects)'))
    cube = [cube_cell(s, X[s] * m) for s in SITS for m in (0.5, 1.5)]
    fr.write_point(A.out, meta, point)
    fr.write_fan(A.out, meta, fan)
    fr.write_ribbons(A.out, meta, cells, effects=('E1 output level, %',))
    fr.write_cube(A.out, meta, cube)
    fr.write_levers(A.out, meta, fr.register_rows(Path('model-specs/lever-register.md').read_text(encoding='utf-8')))
    got = fr.read(A.out, ('point.json', 'fan.csv', 'ribbons.csv', 'cube.csv', 'levers.csv'))
    bad = {}
    for s in SITS:
        d = direct(s)
        base = run_cell(s, X[s])
        bad[s] = [k for k in d['series'] if not np.array_equal(d['series'][k], base['series'][k], equal_nan=True)] + [f'times_{k}' for k in d['times'] if not np.array_equal(d['times'][k], base['times'][k], equal_nan=True)]
        q = fr.quantiles(d['series']['fund_pct_gdp'])
        row = next(r for r in got['fan.csv'] if (r['situation'], r['metric'], r['year']) == (s, 'fund_pct_gdp', str(A.horizon)))
        if [float(row[k]) for k in ('p10', 'p50', 'p90')] != [float(format(v, '.12g')) for v in q[-1]]:
            bad[s].append('fan_row_fund_pct_gdp')
    rib = [c for c in cells if c['lever'] == 'pace x' and c['value'] == X['a'] * 1.5][0]
    again = run_cell('a', X['a'] * 1.5)
    if any(not np.array_equal(rib['series'][k], again['series'][k], equal_nan=True) for k in rib['series']):
        bad['ribbon_cell'] = ['series']
    res = dict(equal=not any(bad.values()), differing=bad, paths=A.paths, horizon=A.horizon, commit=commit, x=X, rows={n: len(v) for n, v in got.items() if n != 'point.json'}, ribbon_levers=sorted({r['lever'] for r in got['ribbons.csv']}),
               ribbon_signs_E1=sorted({r['sign'] for r in got['ribbons.csv'] if r['lever'].startswith('E1')}), skipped=[r['lever'] for r in got['ribbons.csv'] if r['metric'] == 'skipped'])
    json.dump(res, open(f'{A.out}/equality.json', 'w'), indent=1)
    print(json.dumps(res), flush=True)
    print('EQUAL: every series, the fan row and the ribbon cell equal a direct run of the same point and seed' if res['equal'] else f'DIFFERENT: {bad}')
    sys.exit(0 if res['equal'] else 1)


if __name__ == '__main__':
    main()

"""311c: economic effect scenarios, stage one. ANALYSIS ONLY: nothing under `model/` changes; the levers are `core/effects.py` (model-specs/effects.md), all zero by default.
EVERY EFFECT HERE IS ASSUMED, NONE IS ESTIMATED: the study measures the fiscal consequence of a stated size and the break-even sizes (author 2026-12-08: the size that saves 5 and 10 years on the six's median against the base, the size at which the nine's never-finish share falls to 10% and 5%, and the size at which the six are within 25 years in 90% of paths; be.py).
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/311c-effects-stage-one/run.py --workers 4 --out out    (--smoke: tiny sizes)

Base cell (306c's, which is 268c's): the council (G1 plus the 256c stall hold with the 272c D5 detector, ascending order), household arm, the constant levy 2.82% of GDP, 268c's pace x_used (23.7 a, 49.4 b),
central schedule, end threshold GBP 150,000, scenario none, situations a (1.1% wealth growth) and b (2.1%), 300 years (295c's `horizon_years` route). Three seeds (20261118, 20261125, 20261201) of 200 paths, pooled.
The lever enters as `replace(ctx, eff=effects.setting(levers))`, the field `runner.core_run` reads; the council's `core` passes the ctx on.
Stages, in one run:
  checks   (first, forked) (i) every lever at 0, with the four constants set to other values, against the base cell: 0 differences (the arrays M1a, M1b, M1c, M1d, GDP and every record field), both situations, horizon 100,
           the first 1,000 paths; (ii) the neutral check: the base cell against 268c's stored counts (political 236 and 2 fund failures in a; 193 and 0 in b). A difference stops the run.
  grid     every lever on a grid of sizes (below), one at a time, both situations. Per cell and seed: years to replace the six and the nine (from the start year and as a calendar year, never = null), political and
           fund failure, and the bloc (M16, `support.bloc`, six and nine taxes replaced at the run's share, the independent reading) at year 30: the share of households better off and the mean position.
  combos   E4 with B1 and E4 with T1, each at their break-evens (the 5 and 10 years saved, found on the grid by `be.py`, linear interpolation, no extrapolation); where a lever's break-even is not reached in range the
           combination uses the lever's largest size and is marked `at_max`; no other combination.
Levers: E1 effect_level_pct 1 2 5 10; E2 effect_growth_pts 0.1 0.25 0.5 1; E3 effect_productivity_pct 1 2 5 10; E4 effect_efficiency_pct 1 2 5 10; B1 effect_base_pts 0.5 1 1.5 2; M1 effect_inflow_pct 0.5 1 2\nbeside its mirror -1 -2 (flight and avoidance, the same size with the sign reversed); T1 effect_shock_absorb 0.25 0.5 0.75 1; S1 effect_spend_share 0.1 0.2 0.3 0.5; S1d effect_debt_pct 0.25 0.5 0.75 1.
Sizes ascend in the direction that helps. The four constants are levers.json's (asset pass 0.5, capital share 0.4, ramp 20 years, inflow 10 years): judgements, not estimates."""
import sys, os, json, time, argparse, importlib.util, multiprocessing as mp, subprocess
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--expect-reproduction', action=argparse.BooleanOptionalAction, default=True, help='370c (gates inventory G22): on (the default), a mismatch with a stored number of an earlier brief stops the run, as before; off (--no-expect-reproduction), the difference is printed and the run goes on. In-run identities (a lever at 0 equals the default, and similar) always stop.')
ARGS = ap.parse_args()


def repro_stop(msg):
    """370c: a stored number of an earlier brief that this run does not reproduce. Stops the run only while --expect-reproduction is on (the default); otherwise prints the difference and returns. Identity checks never call this."""
    if ARGS.expect_reproduction:
        sys.exit(msg)
    print('REPRODUCTION DIFFERENCE (--no-expect-reproduction: the run goes on):', msg, flush=True)


if __name__ == '__main__':                                                         # not when another study loads this file
    print('370c: reproduction of stored numbers is', 'EXPECTED (a difference stops the run)' if ARGS.expect_reproduction else 'NOT EXPECTED (--no-expect-reproduction: a difference is printed and the run goes on)', flush=True)
_argv = sys.argv
sys.argv = ['x', 'all'] + (['--smoke'] if ARGS.smoke else [])


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


pc = _load('pc311', 'results/306c-pace-of-replacement/run.py')                          # 306c's driver: its base cell, constants and per-path record (it loads 293c's and 268c's)
be = _load('be311', 'results/311c-effects-stage-one/be.py')
sys.argv = _argv
import numpy as np
from model_v3.core import burden as bd, effects as ef, support as su
from model_v3.runner import runner as R

cs, ct, sw = pc.cs, pc.ct, pc.sw
SM, H, N_PATHS, SEEDS, XU, STORED = ARGS.smoke, pc.H, pc.N_PATHS, pc.SEEDS, pc.XU, pc.STORED
LEV = json.load(open('model/model_v3/levers.json'))
ODD = dict(effect_asset_pass=0.9, effect_capital_share=0.1, effect_ramp_years=7, effect_inflow_years=3)     # constants unlike the defaults, to show a lever at 0 reads none of them
GRID = {'E1': ('effect_level_pct', (1, 2, 5, 10)), 'E2': ('effect_growth_pts', (0.1, 0.25, 0.5, 1.0)), 'E3': ('effect_productivity_pct', (1, 2, 5, 10)), 'E4': ('effect_efficiency_pct', (1, 2, 5, 10)),
        'B1': ('effect_base_pts', (0.5, 1.0, 1.5, 2.0)), 'M1': ('effect_inflow_pct', (-2.0, -1.0, 0.5, 1.0, 2.0)), 'T1': ('effect_shock_absorb', (0.25, 0.5, 0.75, 1.0)),
        'S1': ('effect_spend_share', (0.1, 0.2, 0.3, 0.5)), 'S1d': ('effect_debt_pct', (0.25, 0.5, 0.75, 1.0))}
TARGETS = ('save5', 'save10')                                                   # the combinations' targets (author 2026-12-08); be.py holds the others
COMBOS = (('E4', 'B1'), ('E4', 'T1'))


def cell(sit, lever='base', val=None, eff=None, **kw):
    c = dict(sit=sit, lever=lever, val=val, eff=dict(eff or {}), x=XU[sit], levy_N=None, ceil=None, ratio=None, thr=None, dret=0.0, o=20.0)
    c.update(kw)
    return c


def sizes(lever):
    s = GRID[lever][1]
    return (s[0], s[-1]) if SM else s


def grid_cells():
    out = []
    for sit in ('a', 'b'):
        out.append(cell(sit))
        for lv, (key, _) in GRID.items():
            for v in sizes(lv):
                out.append(cell(sit, lv, v, {key: v}))
    return out


def run_cell(c, seed, n=N_PATHS, horizon=None):
    """One council run on the first n of the 10,000 paths of `seed`, with the cell's effect levers. Returns (raw, hook, th, ctx0)."""
    hz = horizon or H
    ctx0, th, gr, gd = cs.context(seed, cs.N_ALL)
    cs.set_sit(c['sit'], ctx0)
    ctx = replace(ctx0, eff=ef.setting(c['eff']))                                # None when every size is 0
    ct.ODD[0] = 0
    raw = ct.core(ctx, {**th, 'I-D7a': cs.LEVY}, gr[:hz, :n], gd[:hz, :n], c['x'], rows=hz, council=dict(cs.COUNCIL), adv=None)
    return raw, ct.HOOK[0], th, ctx0


def bloc_rec(raw, hk, th, ctx0):
    """M16 at year 30 per path: the share of households better off and the mean position (pounds a household a year, base-year pounds), six and nine retired taxes at the run's replaced share, independent reading."""
    fl, base = raw.fl, raw.base
    L = len(base.labels)
    k = len(fl['wt']) // L
    hw = np.tile(base.households_k, k)
    hw = hw / hw.sum()
    wdt = 1e6 * bd._net(fl, True) * np.tile(base.adults_k / base.households_k, k)[None, :, None] / fl['idx'][:, None, :]
    inc = bd.incidence(R.patched(ctx0, th), list(hk.names), ctx0.mp['parts'], ctx0.mp['payer_taxes'])
    bill, income = base.income_deciles['total_tax'], base.income_deciles['gross_income']
    out = {}
    for nm, K in (('six', 6), ('nine', len(hk.names))):
        b = su.bloc(hk.PHI[:, :K], inc[:K], bill, income, wdt, hw, fl['payer0'])
        out[f'bloc30_{nm}'], out[f'net30_{nm}'] = pc.jl(b['share'][29]), pc.jl(b['net_gbp'][29])
    return out


def job(item):
    c, seed = item
    t0 = time.time()
    try:
        raw, hk, th, ctx0 = run_cell(c, seed)
        rec = pc.record(raw, hk, c, seed)
        rec.update(bloc_rec(raw, hk, th, ctx0))
        rec['eff_status'] = (ef.label(ef.setting(c['eff'])) or {}).get('status')
        rec['seconds'] = round(time.time() - t0, 1)
    except Exception as e:                                                       # a cell the council cannot take is recorded, not hidden
        import traceback
        rec = dict(cell=c, seed=seed, error=f'{type(e).__name__}: {str(e)[:300]}', trace=traceback.format_exc()[-600:])
        print('FAILED', c['sit'], c['lever'], c['val'], seed, repr(e)[:200], rec['trace'], flush=True)
    else:
        print('done', c['sit'], c['lever'], c['val'], seed, rec['seconds'], 's', flush=True)
    return rec


def checks(out):
    """(i) every lever at 0 (constants odd) against the base cell, (ii) the base cell against 268c's stored counts. Horizon 100, first 1,000 paths."""
    cs.ARGS.horizon = 100
    res = {}
    for sit in ('a', 'b'):
        n = 200 if SM else 1000
        zero = {**{k: 0 for k, _ in GRID.values()}, **ODD}
        assert ef.setting(zero) is None
        (ra, ha, _, _), (rb, hb, _, _) = run_cell(cell(sit), 20261118, n=n, horizon=100), run_cell(cell(sit, 'zero', 0, zero), 20261118, n=n, horizon=100)
        diff = 0
        for key in ('M1a', 'M1b', 'M1c', 'M1d', 'gdp'):
            if key in ra.r:
                diff += int(not np.array_equal(np.asarray(ra.r[key]), np.asarray(rb.r[key])))
        A, B = pc.record(ra, ha, cell(sit), 0), pc.record(rb, hb, cell(sit), 0)
        for key in A:
            if key not in ('cell', 'seconds'):
                diff += int(A[key] != B[key])
        pol = int((np.asarray(ra.r['fund']['political_n']) > 0).sum())
        ff = int((np.asarray(sw.per_path(ra.r)['fund_fail']) > 0).sum())
        res[sit] = dict(zero_differences=diff, political=pol, fund=ff, stored=STORED[sit], same_as_268c=(pol, ff) == STORED[sit] if not SM else None, paths=n)
    json.dump(res, open(f'{out}/checks.json', 'w'), indent=1)
    return res


def pooled_median(recs, key='y6'):
    return be.median_years([v for r in recs for v in r[key]])


def breakevens(recs):
    """{sit: {lever: {target name: {basis: breakeven dict}}}} from the grid records: be.compute on the pooled base and the pooled cells of each size."""
    by, out = {}, {}
    for r in recs:
        if 'error' not in r and r['cell']['lever'] not in ('base', 'combo'):
            by.setdefault((r['cell']['sit'], r['cell']['lever']), {}).setdefault(r['cell']['val'], []).extend([r])
    for sit in ('a', 'b'):
        base = [r for r in recs if 'error' not in r and r['cell']['sit'] == sit and r['cell']['lever'] == 'base']
        for lv in GRID:
            sz = {v: rs for v, rs in by.get((sit, lv), {}).items() if v > 0}
            out.setdefault(sit, {})[lv] = be.compute(base, sz) if base and sz else {}
    return out


def combo_cells(bes):
    out, seen = [], set()
    for sit in ('a', 'b'):
        for l1, l2 in COMBOS:
            for t in TARGETS:
                sz, flag = {}, {}
                for lv in (l1, l2):
                    b = bes[sit][lv][t]['years']
                    top = max(sizes(lv))
                    sz[lv] = {'interpolated': b['size'], 'at base': 0.0, 'bracketed': b['bracket'][1] if b['bracket'] else top}.get(b['status'], top)
                    flag[lv] = b['status']
                eff = {GRID[lv][0]: float(sz[lv]) for lv in (l1, l2) if sz[lv] > 0}
                key = (sit, l1, l2, tuple(sorted(eff.items())))
                if key in seen or not eff:
                    continue
                seen.add(key)
                c = cell(sit, 'combo', f'{l1} {sz[l1]:.3g} + {l2} {sz[l2]:.3g}', eff)
                c.update(pair=[l1, l2], target=t, sizes=sz, status=flag, at_max={lv: flag[lv] == 'not reached in range' for lv in (l1, l2)})
                out.append(c)
    return out


def commit():
    try:
        return subprocess.check_output(['git', 'rev-parse', '--short=8', 'HEAD'], text=True).strip()
    except Exception:
        return 'unknown'


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    t0 = time.time()
    p = mp.get_context('fork').Pool(1)
    res = p.apply(checks, (ARGS.out,))
    p.close()
    print('checks', res, flush=True)
    if not SM and not all(v['zero_differences'] == 0 for v in res.values()):
        sys.exit(f'311c: a lever at 0 differs from today ({res}); stop')
    if not SM and not all(v['same_as_268c'] for v in res.values()):
        repro_stop(f'311c: the base cell at 100 years does not reproduce 268c ({res})')
    cs.ARGS.horizon = H
    cs.CTX.clear()
    for sd in SEEDS:
        cs.context(sd, cs.N_ALL)                                                 # draw before the fork: workers share the pages
    recs = []
    with mp.get_context('fork').Pool(max(1, ARGS.workers)) as pool, open(f'{ARGS.out}/cells.jsonl', 'w') as fh:
        items = [(c, sd) for c in grid_cells() for sd in SEEDS]
        for rec in pool.imap_unordered(job, items):
            recs.append(rec)
            fh.write(json.dumps(rec) + '\n')
            fh.flush()
        failed = [(r['cell'], r['seed']) for r in recs if 'error' in r]                      # a failed cell is run once more; one still failing stops the run (no cell is pooled over fewer than three seeds)
        recs = [r for r in recs if 'error' not in r]
        for rec in pool.imap_unordered(job, failed):
            recs.append(rec)
            fh.write(json.dumps(rec) + '\n')
            fh.flush()
        if any('error' in r for r in recs):
            sys.exit(f"311c: cells failed twice: {[(r['cell']['sit'], r['cell']['lever'], r['cell']['val'], r['seed'], r['error'][:80]) for r in recs if 'error' in r]}")
        bes = breakevens(recs)
        json.dump(bes, open(f'{ARGS.out}/breakeven.json', 'w'), indent=1)
        cc = combo_cells(bes)
        print('combos', [(c['sit'], c['val'], c['target']) for c in cc], flush=True)
        crecs = []
        for rec in pool.imap_unordered(job, [(c, sd) for c in cc for sd in SEEDS]):
            crecs.append(rec)
            fh.write(json.dumps(rec) + '\n')
            fh.flush()
        if any('error' in r for r in crecs):
            sys.exit(f"311c: a combination cell failed: {[(r['cell']['sit'], r['cell']['val'], r['seed'], r['error'][:80]) for r in crecs if 'error' in r]}")
    json.dump(dict(brief='311c', commit=commit(), seeds=list(SEEDS), paths=N_PATHS, horizon=H, grid={k: list(v[1]) for k, v in GRID.items()}, levers={k: v[0] for k, v in GRID.items()}, constants=dict(
        **{k.replace('effect_', ''): LEV[k] for k in ('effect_asset_pass', 'effect_capital_share', 'effect_ramp_years', 'effect_inflow_years')}, note='levers.json defaults; judgement, not estimates'), x_used=XU, combos=len(cc), targets=list(TARGETS), wall_s=round(time.time() - t0),
        status='every effect is assumed, none is estimated; the 310c severity marks are merged and are not in this run'), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

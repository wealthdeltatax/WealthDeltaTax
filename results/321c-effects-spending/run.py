"""321c: government spending that does not grow with GDP. ANALYSIS ONLY: the lever is `effect_spend_elast` e (core/effects.py, core/replacement.py, model-specs/effects.md): the replaced revenue b_k(t) grows at e times GDP's rate, default 1 (today).
E IS ASSUMED, NONE IS ESTIMATED: the study measures how large e would have to be (author's hypothesis: e below 1); it does not say what e is.
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/321c-effects-spending/run.py --workers 4 --out out    (--smoke: tiny sizes)

Cells: the 268c council (G1 plus the 256c stall hold with the 272c D5 detector, ascending order), household arm, central schedule, end threshold GBP 150,000, scenario none, situations a (1.1% wealth growth) and b (2.1%), 300 years (295c's `horizon_years`),
three seeds (20261118, 20261125, 20261201) of 200 paths, pooled; `fund_cost: government` (304c, the levers.json defaults of gov_cost_share, gov_cost_years, gov_cost_floor, gov_cooperates, in meta.json). Two levies: the constant levy 2.82% of GDP at 268c's x (23.7 a, 49.4 b; the base cell of 311c
and 306c) and the 301c tranche levy at net N 3 (K = 3 / 6.09) at the stored 293c pace for that K (`phased-design`'s `x_solved`). Grid e in 0.5 0.6 0.7 0.8 0.9 1.0 1.1 1.25 1.5, e = 1 the base.
Stages, in one run: checks (first, forked: e = 1 and every other lever at 0 give 0 differences against the base, horizon 100, 1,000 paths; the neutral check against 268c's stored counts, own-cost constant levy; and e = 0.5 differs, so the lever is live), grid, packages.
Per cell and seed (311c's record, `pace-of-replacement`'s `record`): years to replace the six and the nine (never = null), political and fund failure, the bloc (M16) at year 30; and the GAP at years 25, 50 and 100: payers' wealth growth against the growth of the replaced revenue, both annualised from year 1 to year t
(`gap_t = 100 [(W_t / W_1)^(1/(t-1)) - (B_t / B_1)^(1/(t-1))]`, W the payers' wealth `run['wbase']`, B the replaced revenue, `GDP_t F_t`, in points a year; positive: payers' wealth outgrows the revenue to replace).
Packages (after the grid): per situation and levy, e at the break-even that saves 5 years on the six's median (311c's target; where it is not reached in range, e = 0.5 marked at_max) together with S1 0.2 and the debt inflow 0.5% of GDP, and with T1 0.75; S1 and e both lower the replaced revenue, so they overlap (not a forecast)."""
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
sys.argv = ['x'] + (['--smoke'] if ARGS.smoke else [])                          # 311c's driver parses its own arguments at import


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


ES = _load('es311', 'results/311c-effects-stage-one/run.py')                           # 311c's driver: its checks, bloc record, be.py (it loads 306c's)
sys.argv = ['x', '--workers', '1', '--stage', 'smoke']
PD = _load('pd299', 'results/299c-phased-design/run.py')                              # 299c's: the tranche levy's pace, spec and the council's context
sys.argv = _argv
import numpy as np
from model_v3.core import effects as ef
from model_v3.runner import fund_switches as fs

be, pc, cs, lt, ct = ES.be, ES.pc, PD.cs, PD.lt, PD.cs.ct
SM, H, N_PATHS, SEEDS, XU = ARGS.smoke, ES.H, ES.N_PATHS, ES.SEEDS, ES.XU
LEV = json.load(open('model/model_v3/levers.json'))
GOV = fs.cost({**LEV, 'fund_cost': 'government'})
EGRID = (0.5, 1.0, 1.5) if SM else (0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5)
LEVIES = {'constant': None, 'N3': 3.0}
PKG = {'S1 0.2 + debt 0.5': {'effect_spend_share': 0.2, 'effect_debt_pct': 0.5}, 'T1 0.75': {'effect_shock_absorb': 0.75}}
YEARS = (25, 50, 100)


def cell(sit, levy, e, lab='e', eff=None, **kw):
    c = dict(sit=sit, levy=levy, e=e, lab=lab, eff={'effect_spend_elast': e, **(eff or {})}, lever=lab, val=e, x=None)
    c.update(kw)
    return c


def grid_cells():
    return [cell(sit, lv, e) for sit in ('a', 'b') for lv in LEVIES for e in EGRID]


def run_cell(c, seed, n=N_PATHS, horizon=None, own=False):
    """One council run on the first n of the seed's paths. `own`: the fund pays its own cost and the effect levers are those of c['eff'] (the checks)."""
    hz = horizon or H
    ctx0, th, gr, gd = cs.context(seed, cs.N_ALL)
    cs.set_sit(c['sit'], ctx0)
    ctx = replace(ctx0, eff=ef.setting(c['eff']), gov=None if own else GOV)
    ct.ODD[0] = 0
    if c['levy'] == 'constant':
        c['x'] = XU[c['sit']]
        raw = ct.core(ctx, {**th, 'I-D7a': cs.LEVY}, gr[:hz, :n], gd[:hz, :n], c['x'], rows=hz, council=dict(cs.COUNCIL), adv=None)
    else:
        spec = dict(levy='tranche', K=LEVIES[c['levy']] / PD.NET_PER_K)
        c['x'] = PD.x_solved(c['sit'], spec['K'])
        cs.sw.SEED = seed
        raw = ct.core(replace(ctx, levy=lt.levy_cfg(spec)), lt.theta_for(spec, th), gr[:hz, :n], gd[:hz, :n], c['x'], rows=hz, council=dict(cs.COUNCIL), adv=None, spec=dict(cs.sw.SPEC, ratio=PD.RATIO(PD.END_GBP)))
    return raw, ct.HOOK[0], th, ctx0


def gap_rec(raw, hk):
    """Years 25, 50, 100: payers' wealth growth minus the replaced revenue's growth, points a year, per path (None where the payers' wealth is not positive)."""
    gdp, w = np.asarray(raw.r['gdp'], float), np.asarray(raw.run['wbase'], float)
    F = np.ones_like(gdp) if hk.F is None else hk.F
    B = gdp * F
    out = {}
    for t in YEARS:
        if t > gdp.shape[0]:
            continue
        ok = (w[t - 1] > 0) & (w[0] > 0)
        g = 100 * ((np.where(ok, w[t - 1], 1) / np.where(ok, w[0], 1)) ** (1.0 / (t - 1)) - (B[t - 1] / B[0]) ** (1.0 / (t - 1)))
        out[f'gap{t}'] = pc.jl(np.where(ok, g, np.nan))
    return out


def job(item):
    c, seed = item
    t0 = time.time()
    try:
        raw, hk, th, ctx0 = run_cell(c, seed)
        rec = pc.record(raw, hk, c, seed)
        rec.update(ES.bloc_rec(raw, hk, th, ctx0))
        rec.update(gap_rec(raw, hk))
        rec['seconds'] = round(time.time() - t0, 1)
    except Exception as e:
        import traceback
        rec = dict(cell=c, seed=seed, error=f'{type(e).__name__}: {str(e)[:300]}', trace=traceback.format_exc()[-600:])
        print('FAILED', c['sit'], c['levy'], c['lab'], c['e'], seed, repr(e)[:200], rec['trace'], flush=True)
    else:
        print('done', c['sit'], c['levy'], c['lab'], c['e'], seed, rec['seconds'], 's', flush=True)
    return rec


def checks(out):
    """(i) the 311c checks (every 311c lever at 0 against the base, the base against 268c's stored counts, own cost) via its function, which writes checks.json; (ii) e = 1 with the four constants unlike the defaults reads no lever and gives 0 differences against the base;
    (iii) e = 0.5 differs from the base (the lever is live); (iv) e = 1 on the explicit spec changes no replaced-revenue array. Horizon 100, the first 1,000 paths, own cost, constant levy."""
    res = ES.checks(out)
    cs.ARGS.horizon = 100
    for sit in ('a', 'b'):
        n = 200 if SM else 1000
        zero = {'effect_spend_elast': 1, **ES.ODD}
        assert ef.setting(zero) is None
        cb, cz, ch = cell(sit, 'constant', 1.0, 'base'), dict(cell(sit, 'constant', 1.0, 'zero'), eff=zero), cell(sit, 'constant', 0.5, 'half')
        (ra, ha, _, _), (rb, hb, _, _), (rc, hc, _, _) = (run_cell(c_, 20261118, n=n, horizon=100, own=True) for c_ in (cb, cz, ch))
        diff = sum(int(not np.array_equal(np.asarray(ra.r[k]), np.asarray(rb.r[k]))) for k in ('M1a', 'M1b', 'M1c', 'M1d', 'gdp') if k in ra.r)
        A, B = pc.record(ra, ha, cb, 0), pc.record(rb, hb, cb, 0)
        diff += sum(int(A[k] != B[k]) for k in A if k not in ('cell', 'seconds'))
        res[sit].update(e1_differences=diff, e_half_differs=bool(not np.array_equal(np.asarray(ra.r['M1d']), np.asarray(rc.r['M1d']))), e_half_F_is_set=hc.F is not None, e1_F_is_none=ha.F is None and hb.F is None)
    json.dump(res, open(f'{out}/checks.json', 'w'), indent=1)
    return res


def commit():
    try:
        return subprocess.check_output(['git', 'rev-parse', '--short=8', 'HEAD'], text=True).strip()
    except Exception:
        return 'unknown'


def breakevens(recs):
    """{sit: {levy: dict}}: below 1 the size is 1 - e (be.compute: save5, save10, never10, never5, p90_25); above 1 the size is e - 1 and the target is the nine's never share reaching 40% (a), found as be.breakeven on the negated share."""
    out = {}
    for sit in ('a', 'b'):
        for lv in LEVIES:
            rs = [r for r in recs if 'error' not in r and r['cell']['sit'] == sit and r['cell']['levy'] == lv and r['cell']['lab'] == 'e']
            by = {}
            for r in rs:
                by.setdefault(r['cell']['e'], []).append(r)
            base = by.get(1.0)
            if not base:
                continue
            down = be.compute(base, {round(1 - e, 6): v for e, v in by.items() if e < 1})
            sn = lambda v: be.share_never([x for r in v for x in r['y9']])
            up = be.breakeven([(0.0, -sn(base))] + [(round(e - 1, 6), -sn(v)) for e, v in sorted(by.items()) if e > 1], -0.40)
            out.setdefault(sit, {})[lv] = dict(down=down, up40=up)
    return out


def e_of(b, up=False):
    return None if b['size'] is None else (1 + b['size'] if up else 1 - b['size'])


def package_cells(bes):
    out = []
    for sit in ('a', 'b'):
        for lv in LEVIES:
            b = bes.get(sit, {}).get(lv, {}).get('down', {}).get('save5', {}).get('years')
            e, flag = (e_of(b), b['status']) if b and b['status'] in ('interpolated', 'bracketed') and e_of(b) else (min(EGRID), 'not reached in range') if b else (min(EGRID), 'no break-even')
            e = round(e, 3)
            c0 = cell(sit, lv, e, 'pkg')
            c0.update(pkg='e alone', part='e', e_status=flag, at_max=flag != 'interpolated')
            out.append(c0)
            for nm, eff in PKG.items():
                for part, ee in (('package alone', 1.0), ('e and package', e)):
                    c = cell(sit, lv, ee, 'pkg', eff)
                    c.update(pkg=nm, part=part, e_status=flag, at_max=flag != 'interpolated', e_star=e)
                    out.append(c)
    return out


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    t0 = time.time()
    p = mp.get_context('fork').Pool(1)
    res = p.apply(checks, (ARGS.out,))
    p.close()
    print('checks', res, flush=True)
    if not SM and not all(v['zero_differences'] == 0 and v['e1_differences'] == 0 and v['e_half_differs'] and v['e1_F_is_none'] for v in res.values()):
        sys.exit(f'321c: a lever at 0 or e = 1 differs from today, or e = 0.5 is dead ({res}); stop')
    if not SM and not all(v['same_as_268c'] for v in res.values()):
        repro_stop(f'321c: the base cell at 100 years does not reproduce 268c ({res})')
    cs.ARGS.horizon = H
    cs.CTX.clear()
    for sd in SEEDS:
        cs.context(sd, cs.N_ALL)
    recs = []
    with mp.get_context('fork').Pool(max(1, ARGS.workers)) as pool, open(f'{ARGS.out}/cells.jsonl', 'w') as fh:
        def run(items):
            got = []
            for rec in pool.imap_unordered(job, items):
                got.append(rec)
                fh.write(json.dumps(rec) + '\n')
                fh.flush()
            failed = [(r['cell'], r['seed']) for r in got if 'error' in r]                                  # run once more; one still failing stops the run: no cell is pooled over fewer than three seeds
            got = [r for r in got if 'error' not in r]
            for rec in pool.imap_unordered(job, failed):
                got.append(rec)
                fh.write(json.dumps(rec) + '\n')
                fh.flush()
            if any('error' in r for r in got):
                sys.exit(f"321c: cells failed twice: {[(r['cell']['sit'], r['cell']['levy'], r['cell']['e'], r['seed'], r['error'][:80]) for r in got if 'error' in r]}")
            return got
        recs = run([(c, sd) for c in grid_cells() for sd in SEEDS])
        bes = breakevens(recs)
        json.dump(bes, open(f'{ARGS.out}/breakeven.json', 'w'), indent=1)
        pk = package_cells(bes)
        print('packages', [(c['sit'], c['levy'], c['e'], c['pkg'], c['part']) for c in pk], flush=True)
        run([(c, sd) for c in pk for sd in SEEDS])
    json.dump(dict(brief='321c', commit=commit(), seeds=list(SEEDS), paths=N_PATHS, horizon=H, egrid=list(EGRID), levies=LEVIES, gov=GOV, packages=PKG, x_used=XU, wall_s=round(time.time() - t0),
                   status='e is assumed, none is estimated; the model measures how large e would have to be; the 310c severity marks are merged and are not in this run'), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

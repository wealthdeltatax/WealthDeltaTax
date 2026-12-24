"""312c: a smooth pace rule, the remainder carried to the next tax. ANALYSIS ONLY: the lever is `pace_carry` (levers.json, core/replacement.py `_carried`), default off; the council reads it through the hook (`council=dict(..., carry=True)`).
At pace x a tax takes ceil(100 / x) years and today the unused part of its last year is lost, so every result is step-shaped in x (jumps at x = 100/5, 100/6, 100/7). `on` hands the unused pounds of the year's step to the next tax of the
six in the same year (the total step never exceeds the funded step; the carry does not open phase two). This study: off against on over the pace grid x 14 to 24 in steps of 0.5 and 14.2, 14.3, 16.66, 16.67, 19.9, both situations (a 1.1%
growth, b 2.1%), the tranche levy at net N 3 and the constant levy (2.82% of GDP), and the headline paces of earlier studies (299c: 18.6 a and 39.8 b at N 1; 301c: 22.7 a at N 3; 268c: 23.7 a and 49.4 b, constant levy), the 268c council
(G1, the 256c hold with the 272c D5 detector, ascending order), central schedule, end threshold GBP 150,000, scenario none, 100 years, three seeds (20261118, 20261125, 20261201) of 200 paths pooled.
Per cell: years to replace the six and the nine from the start year, fund failure (any; refunds unpaid; running cost unpaid), political failure. Checks first (forked, horizon 100, 1,000 paths): off equals the council as it was (0
differences), off against 268c's stored counts, on equals off where 1/x is an integer (x 10, 20, 25).
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/312c-pace-carry/run.py --workers 4 --out out    (--smoke: tiny)"""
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


pc = _load('pc312', 'results/306c-pace-of-replacement/run.py')                          # 306c's driver: base cell, per-path record, 268c's constants (it loads 293c's and 268c's)
sys.argv = _argv
import numpy as np

cs, ct, sw, lt = pc.cs, pc.ct, pc.sw, pc.lt
SM, N_PATHS, SEEDS, XU, STORED = ARGS.smoke, pc.N_PATHS, pc.SEEDS, pc.XU, pc.STORED
H = 60 if SM else 100
GRID = (14.0, 16.0, 20.0, 24.0) if SM else tuple(sorted({*(14.0 + 0.5 * i for i in range(21)), 14.2, 14.3, 16.66, 16.67, 19.9}))
EXTRA = ((('a', 'N1', 18.6), ('b', 'N1', 39.8), ('a', 'N3', 22.7), ('a', 'const', 23.7), ('b', 'const', 49.4)) if not SM else (('a', 'N1', 18.6),))
LEVY = {'const': None, 'N3': 3.0, 'N1': 1.0}


def cell(sit, levy, x, carry, kind='grid'):
    return dict(sit=sit, lever=kind, levy=levy, levy_N=LEVY[levy], carry=bool(carry), x=float(x), val=f'{levy} x {x:g} carry {"on" if carry else "off"}', ceil=None, ratio=None, thr=None, dret=0.0, o=20.0)


def cells():
    out = []
    for carry in (False, True):
        for sit in ('a', 'b'):
            for levy in ('const', 'N3'):
                out += [cell(sit, levy, x, carry) for x in GRID]
        out += [cell(sit, levy, x, carry, 'extra') for sit, levy, x in EXTRA]
    return out


def run_cell(c, seed, n=N_PATHS, horizon=H, carry=None):
    """One council run on the first n of the 10,000 paths of `seed`. `carry` None: the cell's; False: the key absent (the council as it was). Returns (raw, hook)."""
    ctx0, th, gr, gd = cs.context(seed, cs.N_ALL)
    cs.set_sit(c['sit'], ctx0)
    if c['levy_N'] is None:
        th2, ctx = {**th, 'I-D7a': cs.LEVY}, ctx0
    else:
        ls = dict(levy='tranche', K=c['levy_N'] / pc.NET_PER_K)
        th2, ctx = lt.theta_for(ls, th), replace(ctx0, levy=lt.levy_cfg(ls))
    on = c['carry'] if carry is None else carry
    council = dict(cs.COUNCIL, **({'carry': True} if on else {}))
    ct.ODD[0] = 0
    raw = ct.core(ctx, th2, gr[:horizon, :n], gd[:horizon, :n], c['x'], rows=horizon, council=council, adv=None, o=c['o'])
    return raw, ct.HOOK[0]


def record(raw, hk, c, seed):
    rec = pc.record(raw, hk, c, seed)
    f = raw.r['fund']
    rec['refund_unpaid'] = pc.jl(np.asarray(f['refund_unpaid_year']))
    rec['cost_unpaid'] = pc.jl(np.asarray(f['cost_unpaid_year']))
    return rec


def job(item):
    c, seed = item
    t0 = time.time()
    try:
        raw, hk = run_cell(c, seed)
        rec = record(raw, hk, c, seed)
        rec['seconds'] = round(time.time() - t0, 1)
    except Exception as e:                                                       # a cell the council cannot take is recorded, not hidden
        import traceback
        rec = dict(cell=c, seed=seed, error=f'{type(e).__name__}: {str(e)[:300]}', trace=traceback.format_exc()[-600:])
        print('FAILED', c['val'], c['sit'], repr(e)[:200], flush=True)
    else:
        print('done', c['sit'], c['val'], seed, rec['seconds'], 's', flush=True)
    return rec


def checks(out):
    """(i) carry key absent equals carry False explicitly and equals the cell with the lever off: 0 differences; (ii) off against 268c's stored counts; (iii) on against off where 1/x is an integer (informational: the first tax starts part replaced, so a remainder exists even there; the zero-start equality is the unit test)."""
    res = {}
    n = 200 if SM else 1000
    for sit in ('a', 'b'):
        c0 = cell(sit, 'const', XU[sit], False)
        ra, ha = run_cell(c0, 20261118, n=n, carry=None)
        rb, hb = run_cell(c0, 20261118, n=n, carry=False)
        A, B = record(ra, ha, c0, 0), record(rb, hb, c0, 0)
        diff = sum(int(A[k] != B[k]) for k in A if k not in ('cell', 'seconds'))
        pol = int((np.asarray(ra.r['fund']['political_n']) > 0).sum())
        ff = int((np.asarray(sw.per_path(ra.r)['fund_fail']) > 0).sum())
        res[sit] = dict(off_differences=diff, political=pol, fund=ff, stored=STORED[sit], same_as_268c=(pol, ff) == STORED[sit] if not SM else None, paths=n, integer_reciprocal={})
        for x in ((20.0,) if SM else (10.0, 20.0, 25.0)):
            ck = cell(sit, 'N3', x, False)
            (r1, h1), (r2, h2) = run_cell(ck, 20261118, n=n, carry=False), run_cell(ck, 20261118, n=n, carry=True)
            P, Q = record(r1, h1, ck, 0), record(r2, h2, ck, 0)
            res[sit]['integer_reciprocal'][f'{x:g}'] = sum(int(P[k] != Q[k]) for k in P if k not in ('cell', 'seconds'))      # informational: the first tax starts part replaced (phi0 > 0), so its first step has a remainder even at integer 1/x
            res[sit].setdefault('int_paths_y6', {})[f'{x:g}'] = int(sum(a != b for a, b in zip(P['y6'], Q['y6'])))
    json.dump(res, open(f'{out}/checks.json', 'w'), indent=1)
    return res


def commit():
    try:
        return subprocess.check_output(['git', 'rev-parse', '--short=8', 'HEAD'], text=True).strip()
    except Exception:
        return 'unknown'


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    t0 = time.time()
    cs.ARGS.horizon = 100
    p = mp.get_context('fork').Pool(1)
    res = p.apply(checks, (ARGS.out,))
    p.close()
    print('checks', res, flush=True)
    if not SM and not all(v['off_differences'] == 0 for v in res.values()):
        sys.exit(f'312c: off differs from the council as it was ({res}); stop')
    if not SM and not all(v['same_as_268c'] for v in res.values()):
        repro_stop(f'312c: off does not reproduce 268c ({res})')
    cs.ARGS.horizon = H
    cs.CTX.clear()
    for sd in SEEDS:
        cs.context(sd, cs.N_ALL)                                                 # draw before the fork: workers share the pages
    cl = cells()
    n_err = 0
    with mp.get_context('fork').Pool(max(1, ARGS.workers)) as pool, open(f'{ARGS.out}/cells.jsonl', 'w') as fh:
        for rec in pool.imap_unordered(job, [(c, sd) for c in cl for sd in SEEDS]):
            n_err += 'error' in rec
            fh.write(json.dumps(rec) + '\n')
            fh.flush()
    json.dump(dict(brief='312c', commit=commit(), seeds=list(SEEDS), paths=N_PATHS, horizon=H, grid=list(GRID), extra=[list(e) for e in EXTRA], cells=len(cl), runs=len(cl) * len(SEEDS), errors=n_err, x_used=XU,
                   wall_s=round(time.time() - t0), note='pace_carry off against on; no default changed'), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

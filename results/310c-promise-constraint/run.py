"""310c S2: the refund promise as a constraint (author, 2026-12-07): the smallest opening reserve at which no path has an unpaid refund in years 1 to 30.
Reuses 299c's machinery (results/299c-phased-design/run.py: `cell`, `seeded` (the opening short reserve S0 as a percent of year-1 GDP), the threshold paths, `x_solved`) and 293c's (levy specs, the draw), on the 268c council in situations a and b.
Cases: levy = net levy N 1, 2, 3 (tranche K = N / 6.09, x = 293c's stored boundary pace at that K, floored to a tenth) and the constant levy 2.82% of GDP (x 23.4 a / 48.5 b, as 304c); path = fixed, and the slowest and fastest of 299c's descending
paths (EXTREMES, the middle shape); scenario = calm, and A1 to A4 (the stated crashes, at x 10 as 299c's crash stage) on the fixed path; rule = `own` (the fund pays its running cost, today) and, on the calm fixed path, `government` with
a grant of 1 and 0.5 of the cost for 20 years and cooperation off (304c's lever: the fund claims what the grant does not meet and the government does not cooperate on the claim). Seeds 20261118, 20261125, 20261201 x the first 1,000 paths of each.
Grid of the opening reserve GRID (% of year-1 GDP), tried upward per (case, seed) and stopped at the first point where no path has a refund unpaid in years 1 to 30 (more reserve is never worse); a case with no such point is reported as that, with the
severity of what is left (the choice of a backstop line or an early refund cap is not made here). Per grid point: paths with an unpaid refund in years 1 to 30, in any year, with an unpaid running cost, with a political failure; the seed as a share
of year-1 GDP and of the year-1 net take; the severity lines of OP10 (310c: total, peak, peak share of the refund due, longest run) over the failing paths only, median and maximum.
Writes runs.jsonl and meta.json. Run: NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/310c-promise-constraint/run.py --workers N --out DIR   (on Actions only)."""
import sys, os, json, time, argparse, importlib.util, multiprocessing as mp, subprocess
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--paths', type=int, default=1000)
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()
_argv = sys.argv
sys.argv = ['x', '--workers', '1', '--stage', 'smoke']           # the drivers parse their own arguments at import; their stages sit under __main__ and do not run
_s = importlib.util.spec_from_file_location('pd299', 'results/299c-phased-design/run.py')
PD = importlib.util.module_from_spec(_s)
sys.modules['pd299'] = PD
_s.loader.exec_module(PD)
sys.argv = _argv
import numpy as np
from model_v3.core import waterfall as wf          # noqa: F401  (PD.seeded patches it)
from model_v3.runner import out_revenue as ov

lt, cs = PD.lt, PD.cs
SEEDS = (20261118, 20261125, 20261201)
N_PATHS = 20 if ARGS.smoke else ARGS.paths
GRID = (0.0, 0.25, 0.5, 1.0, 2.0)                                    # opening short reserve S0, % of year-1 GDP
YEARS = 30
NETS = (1.0, 2.0, 3.0)
X_CONST = {'a': 23.4, 'b': 48.5}
GOV = {'own': None, 'g100': dict(share=1.0, years=20, floor=0.0, cooperates=False), 'g50': dict(share=0.5, years=20, floor=0.0, cooperates=False)}
LEVIES = {**{f'N{int(n)}': dict(net=n) for n in NETS}, 'constant': dict(net=None)}


def commit():
    try:
        return subprocess.check_output(['git', 'rev-parse', '--short=8', 'HEAD'], text=True).strip()
    except Exception:
        return 'unknown'


def cases():
    out = []
    for sit in ('a', 'b'):
        for lv in LEVIES:
            for p in (None, *PD.EXTREMES):
                out.append(dict(sit=sit, levy=lv, path=p, adv='none', rule='own'))
            for a in PD.ADVS:
                out.append(dict(sit=sit, levy=lv, path=None, adv=a, rule='own'))
            for r in ('g100', 'g50'):
                out.append(dict(sit=sit, levy=lv, path=None, adv='none', rule=r))
    return [out[0], out[1]] if ARGS.smoke else out


def run_one(c, seed, pct):
    """One council run of case `c` at the opening reserve `pct` and the seed's first N_PATHS paths."""
    ctx, th, gr, gd = cs.context(seed, cs.N_ALL)
    cs.sw.SEED = seed
    cs.set_sit(c['sit'], ctx)
    const = c['levy'] == 'constant'
    spec = lt.CASES['constant'] if const else dict(levy='tranche', K=LEVIES[c['levy']]['net'] / PD.NET_PER_K)
    x = 10.0 if c['adv'] != 'none' else (X_CONST[c['sit']] if const else PD.x_solved(c['sit'], spec['K']))
    thr = PD.THR[c['path']] if c['path'] else None
    if not const:
        ctx = replace(ctx, levy=lt.levy_cfg(spec))
    ctx = replace(ctx, gov=GOV[c['rule']])
    object.__setattr__(ctx, 'thr', thr)
    with PD.seeded(pct):
        raw = cs.ct.core(ctx, lt.theta_for(spec, th), gr[:, :N_PATHS], gd[:, :N_PATHS], x, council=dict(cs.COUNCIL), adv=None if c['adv'] == 'none' else c['adv'], spec=dict(cs.sw.SPEC, ratio=PD.RATIO(PD.END_GBP)))
    return raw, x


def stat(v):
    v = np.asarray(v, float)
    return None if v.size == 0 else dict(median=float(np.median(v)), max=float(v.max()))


def point(c, seed, pct):
    raw, x = run_one(c, seed, pct)
    f, gdp = raw.r['fund'], np.asarray(raw.r['gdp'], float)
    ry, cy, pn = np.asarray(f['refund_unpaid_year']), np.asarray(f['cost_unpaid_year']), np.asarray(f['political_n'])
    close = np.vstack([np.zeros((1, gdp.shape[1])), (f['unpaid'] - f['carried_paid'])[:-1]])
    cprev = np.vstack([np.zeros((1, gdp.shape[1])), f['cost_unpaid'][:-1]])
    new = np.maximum(f['unpaid'] - close, 0.0) + np.maximum(f['cost_unpaid'] - cprev, 0.0)
    sev = ov._severity(f, gdp, new)
    fail = (ry > 0) | (cy > 0)
    take = np.asarray(raw.r['wdt_bn'], float)[0]
    seed_gdp = pct / 100.0 * gdp[0]
    return dict(pct=pct, n=int(ry.size), refund_fail_30=int(((ry > 0) & (ry <= YEARS)).sum()), refund_fail_any=int((ry > 0).sum()), cost_fail=int((cy > 0).sum()), political=int((pn > 0).sum()),
                holds=bool(((ry > 0) & (ry <= YEARS)).sum() == 0), x=x, seed_pct_gdp=pct, seed_pct_take=stat(np.where(take > 0, 100 * seed_gdp / np.where(take > 0, take, 1), np.nan)[take > 0]),
                severity={k: stat(v[fail]) for k, v in sev.items()}, max_cost_unpaid=float(np.asarray(f['cost_unpaid']).max()))


def one(job):
    c, seed = job
    t0, pts = time.time(), []
    for pct in GRID:
        p = point(c, seed, pct)
        pts.append(p)
        if p['holds']:
            break
    row = dict(**c, seed=seed, brief='310c', commit=commit(), points=pts, holds_at=next((p['pct'] for p in pts if p['holds']), None), seconds=round(time.time() - t0, 1))
    print('done', c['sit'], c['levy'], c['path'], c['adv'], c['rule'], seed, row['holds_at'], f"{row['seconds']} s", flush=True)
    return row


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    for s in SEEDS[:1 if ARGS.smoke else 3]:
        cs.context(s, cs.N_ALL)                                      # built before the fork: each worker inherits it
    jobs = [(c, s) for c in cases() for s in SEEDS[:1 if ARGS.smoke else 3]]
    with mp.get_context('fork').Pool(max(1, min(ARGS.workers, len(jobs))), maxtasksperchild=20) as p:
        rows = p.map(one, jobs, chunksize=1)
    with open(f'{ARGS.out}/runs.jsonl', 'w') as fh:
        for r in rows:
            fh.write(json.dumps(r) + '\n')
    json.dump(dict(commit=commit(), paths=N_PATHS, seeds=SEEDS, grid=GRID, years=YEARS, gov=GOV, levies=LEVIES, jobs=len(jobs)), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

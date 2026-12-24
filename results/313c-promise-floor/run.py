"""313c S3: the refund promise for the whole life of the system: the smallest coverage floor c (lever `promise_cover`, model-specs/promise-floor.md) at which no path in any year of 300 has an unpaid refund.
Cases are 310c's (results/310c-promise-constraint/run.py: `cases()`, the 268c council in situations a and b; levy N 1, 2, 3 and the constant 2.82%; path = fixed and 299c's two extreme descending paths; scenario = calm and A1 to A4 on the fixed
path; cost rule `own`, and on the calm fixed path `government` with a grant of 1 and 0.5 of the cost for 20 years, cooperation off), each at the opening reserve 310c found for it (`pooled` of results/310c-promise-constraint/tables.md, read here, not retyped),
1,000 paths x seeds 20261118, 20261125, 20261201, 300 years (rows = 300; the draw is 295c's long horizon). Per (case, seed): c = 0 first (today's rule, the baseline of every delay); if it fails, c = 2; if 2 fails too no c in the grid holds (more cover is never worse, 310c's assumption) and the cell is reported as
that with the residual at c = 2; if 2 holds, c = 0.5, 1, 1.5 upward to the first with no unpaid refund in any year of 300. Jobs run seed-major; none starts after 320 minutes (recorded as skipped). Per point: paths with a refund unpaid in any year (count), the total, peak, share and longest run over the failing paths
(310c's `_severity`, median and maximum), the pace cost (years to replace the six and the nine from the start year, median over finished paths, share never finished in 300 years; paths that never finish are not in the median), the reserve S + L as a
percent of GDP (median over paths of the mean over years, and the median of the path maximum), paused years, and political failures. Writes runs.jsonl and meta.json. Run (Actions only):
NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/313c-promise-floor/run.py --workers N --out DIR   (--smoke: 20 paths, 120 years, two cases, one seed)."""
import sys, os, re, json, time, argparse, importlib.util, multiprocessing as mp, subprocess
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()
_argv = sys.argv
sys.argv = ['x', '--workers', '1']                       # 310c's driver parses its own arguments at import; its stages sit under __main__ and do not run
_s = importlib.util.spec_from_file_location('pc310', 'results/310c-promise-constraint/run.py')
PC = importlib.util.module_from_spec(_s)
sys.modules['pc310'] = PC
_s.loader.exec_module(PC)
sys.argv = _argv
import numpy as np
from model_v3.runner import out_revenue as ov

PD, lt, cs = PC.PD, PC.lt, PC.cs
SM = ARGS.smoke
SEEDS = PC.SEEDS[:1] if SM else PC.SEEDS
N_PATHS = 20 if SM else 1000
H = 120 if SM else 300
COVERS = (0.0, 0.5, 1.0, 1.5, 2.0)
FALL = 0.3


def opening():
    """310c's pooled opening reserve per (sit, scenario, rule, levy, path), from its stored table."""
    out = {}
    for ln in open('results/310c-promise-constraint/tables.md', encoding='utf-8'):
        c = [z.strip() for z in ln.strip().strip('|').split('|')]
        if len(c) >= 7 and c[0] in ('a', 'b') and re.fullmatch(r'[0-9.]+', c[6]):
            out[c[0], c[1], c[2], c[3], c[4]] = float(c[6])
    return out


OPEN = opening()


def seed_pct(c):
    return OPEN[c['sit'], c['adv'], c['rule'], c['levy'], c['path'] or 'fixed']


def run_one(c, seed, cover):
    """310c's `run_one` at the case's opening reserve, 300 rows, and the coverage floor `cover`."""
    ctx, th, gr, gd = cs.context(seed, cs.N_ALL)
    cs.sw.SEED = seed
    cs.set_sit(c['sit'], ctx)
    const = c['levy'] == 'constant'
    spec = lt.CASES['constant'] if const else dict(levy='tranche', K=PC.LEVIES[c['levy']]['net'] / PD.NET_PER_K)
    x = 10.0 if c['adv'] != 'none' else (PC.X_CONST[c['sit']] if const else PD.x_solved(c['sit'], spec['K']))
    if not const:
        ctx = replace(ctx, levy=lt.levy_cfg(spec))
    ctx = replace(ctx, gov=PC.GOV[c['rule']], promise=dict(cover=float(cover), fall=FALL) if cover > 0 else None)
    object.__setattr__(ctx, 'thr', PD.THR[c['path']] if c['path'] else None)
    with PD.seeded(seed_pct(c)):
        raw = cs.ct.core(ctx, lt.theta_for(spec, th), gr[:H, :N_PATHS], gd[:H, :N_PATHS], x, rows=H, council=dict(cs.COUNCIL), adv=None if c['adv'] == 'none' else c['adv'],
                         spec=dict(cs.sw.SPEC, ratio=PD.RATIO(PD.END_GBP)))
    return raw, cs.ct.HOOK[0], x


def years(phi, start):
    full = phi >= 1.0 - 1e-9
    has = full.any(axis=0) & (start > 0)
    return np.where(has, full.argmax(axis=0) + 1 - start + 1, np.nan)


def med(v):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return float(np.median(v)) if v.size else None


def point(c, seed, cover):
    raw, hk, x = run_one(c, seed, cover)
    f, gdp = raw.r['fund'], np.asarray(raw.r['gdp'], float)
    ry, cy, pn = np.asarray(f['refund_unpaid_year']), np.asarray(f['cost_unpaid_year']), np.asarray(f['political_n'])
    close = np.vstack([np.zeros((1, gdp.shape[1])), (f['unpaid'] - f['carried_paid'])[:-1]])
    cprev = np.vstack([np.zeros((1, gdp.shape[1])), f['cost_unpaid'][:-1]])
    new = np.maximum(f['unpaid'] - close, 0.0) + np.maximum(f['cost_unpaid'] - cprev, 0.0)
    sev = ov._severity(f, gdp, new)
    bad = ry > 0
    start = np.asarray(hk.start_year)
    y6, y9 = years(hk.phi_group(hk.names[:6]), start), years(hk.phi_group(None), start)
    res = 100 * np.asarray(f['S'], float) / gdp
    why = None
    if bad.any() and hk.liab is not None:                                     # the first failing year of each failing path: the reserve held going in and the refund due, as multiples of that year's liability
        idx = np.flatnonzero(bad & (ry >= 2))
        yy = ry[idx].astype(int)
        lia = np.asarray(hk.liab)[yy - 1, idx]
        ok = lia > 0
        why = dict(paths=int(idx.size), reserve_in_over_liab=med((np.asarray(f['S'])[yy - 2, idx] / np.where(ok, lia, np.nan))), due_over_liab=med(np.asarray(f['due'])[yy - 1, idx] / np.where(ok, lia, np.nan)),
                   due_pct_gdp=med(100 * np.asarray(f['due'])[yy - 1, idx] / gdp[yy - 1, idx]), reserve_in_pct_gdp=med(100 * np.asarray(f['S'])[yy - 2, idx] / gdp[yy - 2, idx]))
    return dict(cover=cover, n=int(ry.size), refund_fail=int(bad.sum()), refund_fail_years=[int(v) for v in np.sort(ry[bad])[:5]], holds=bool(not bad.any()), cost_fail=int((cy > 0).sum()), political=int((pn > 0).sum()),
                severity={k: ({'median': float(np.median(v[bad])), 'max': float(v[bad].max())} if bad.any() else None) for k, v in sev.items() if k.startswith('refund')},
                y6_median=med(y6), y9_median=med(y9), never6=float(np.isnan(y6).mean()), never9=float(np.isnan(y9).mean()), started=float((start > 0).mean()),
                reserve_mean_pct_gdp=med(res.mean(axis=0)), reserve_max_pct_gdp=med(res.max(axis=0)), paused_years=med((np.asarray(hk.PAUSED) & np.asarray(hk.STARTED)).sum(axis=0)),
                seed_pct=seed_pct(c), x=x, why=why)


DEADLINE = [None]


def one(job):
    """c = 0, then c = 2 (if even 2 does not hold, no c in the grid holds and the lower ones are not run), then 0.5, 1, 1.5 upward to the first that holds."""
    c, seed = job
    t0, pts = time.time(), []
    if DEADLINE[0] and t0 > DEADLINE[0]:
        return dict(**c, seed=seed, brief='313c', skipped='time guard: the job was not started before the deadline', points=[], holds_at=None)
    pts.append(point(c, seed, 0.0))
    if not pts[0]['holds']:
        pts.append(point(c, seed, COVERS[-1]))
        if pts[-1]['holds']:
            for cover in COVERS[1:-1]:
                pts.append(point(c, seed, cover))
                if pts[-1]['holds']:
                    break
    pts.sort(key=lambda p: p['cover'])
    row = dict(**c, seed=seed, brief='313c', commit=PC.commit(), points=pts, holds_at=next((p['cover'] for p in pts if p['holds']), None), seconds=round(time.time() - t0, 1))
    print('done', c['sit'], c['levy'], c['path'], c['adv'], c['rule'], seed, row['holds_at'], f"{row['seconds']} s", flush=True)
    return row


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    cs.ARGS.horizon = H
    cs.CTX.clear()
    for s in SEEDS:
        cs.context(s, cs.N_ALL)                                       # drawn before the fork: each worker inherits it
    cases = PC.cases()
    cases = cases[:2] if SM else cases
    jobs = [(c, s) for s in SEEDS for c in cases]                    # seed-major: a cut run still holds whole seeds
    t0 = time.time()
    DEADLINE[0] = None if SM else t0 + 320 * 60                      # no job starts after 320 minutes (the workflow timeout is 355)
    with mp.get_context('fork').Pool(max(1, min(ARGS.workers, len(jobs))), maxtasksperchild=4) as p:
        rows = p.map(one, jobs, chunksize=1)
    skipped = sum('skipped' in r for r in rows)
    with open(f'{ARGS.out}/runs.jsonl', 'w') as fh:
        for r in rows:
            fh.write(json.dumps(r) + '\n')
    json.dump(dict(brief='313c', commit=PC.commit(), paths=N_PATHS, horizon=H, seeds=SEEDS, covers=COVERS, fall=FALL, jobs=len(jobs), skipped=skipped, wall_s=round(time.time() - t0)), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

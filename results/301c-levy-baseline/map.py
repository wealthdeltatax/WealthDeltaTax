"""301c S3: the baseline map. Net levy target N (% of GDP at full phase) x ramp P, both situations, the 268c council, scenario none, 293c's machinery (results/293c-corporate-levy-tranche/run.py).
Run from the repo root:  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/301c-levy-baseline/map.py --workers 4 --out out    (--smoke: tiny sizes, two combos)
Stages (all in one run; each writes its file before the next starts):
  R  the ruling's cells: K 0 in (a) at x 16, 16.6, 16.94, 17.5, 1,000 paths by three seeds, both fund-failure definitions -> ruling.jsonl
  A  pace search for the 75% line, 200 paths by three seeds per cell (293c's rule and grid)      -> grid.json
  B  1,000 paths by three seeds at each cell's solved pace (kind pace) and at fixed pace x = 10 and 20 (kind fixed): failures by two definitions,
     years to replace the six and the nine, decade means of inflow M1, levy net M1b and levy gross                -> runs.jsonl (hist_six, hist_nine: counts by year 1..100)
  C  the beneficiary bloc (M16) at the solved pace, 200 paths of the first seed                                    -> bloc.jsonl
  D  300 years at the solved pace, 200 paths of the first seed (295c's horizon route; the pace is not re-solved)  -> h300.jsonl (histograms by year 1..300)
K for a target N: K = N / mean(U), U the calm unit levy (293c's `unit_levy`) averaged over the 100 years of 3,000 paths, so N is the 100-year mean net receipt at full phase (P 0).
The ramp enters as `phase_years` in the levy cfg that 293c's `run_spec` builds (core/levy.py, 301c S2). Fund failure is reported two ways: `insolvent_year > 0` (S1, the definition used) and `fund_fail > 0` (293c)."""
import sys, os, json, time, argparse, importlib.util, multiprocessing as mp, subprocess, traceback

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--budget-min', type=float, default=240.0)
ARGS = ap.parse_args()
T0 = time.time()
_argv = sys.argv
sys.argv = ['x', '--workers', '1']
_spec = importlib.util.spec_from_file_location('run293', 'results/293c-corporate-levy-tranche/run.py')
T = importlib.util.module_from_spec(_spec)
sys.modules['run293'] = T
_spec.loader.exec_module(T)
sys.argv = _argv
import numpy as np
from dataclasses import replace

m, SITS = T.m, T.SITS
SEEDS = T.SEEDS[:1] if ARGS.smoke else T.SEEDS[:3]
T.SEEDS = SEEDS                                                      # 293c's `pooled` and `crossing` count against its SEEDS
N_SMALL = 20 if ARGS.smoke else 200
N_BIG = 40 if ARGS.smoke else 1000
N_BLOC = 20 if ARGS.smoke else 200
NETS = (0.5, 1.0) if ARGS.smoke else (0.5, 1.0, 2.0, 3.0)
PS = (0, 10) if ARGS.smoke else (0, 10, 20, 30)
FIXED_X = (10, 20)
DEC = tuple(range(10, 101, 10))
TODAY_DRAIN = 2.89                                                   # corporation tax and business rates today, % of GDP (the brief)
YEARS_BLOC = (30, 50, 100)

# ---- the cases -------------------------------------------------------------------------------------------------------------------------------------------------------------------------
_orig_cfg = T.levy_cfg


def levy_cfg(spec):
    c = _orig_cfg(spec)
    return c if c is None or not spec.get('P') else {**c, 'phase_years': int(spec['P'])}


T.levy_cfg = levy_cfg                                                # `run_spec` looks it up at call time


def mean_unit():
    gs, ds = [], []
    for s in SEEDS:
        ctx, th, gr, gd = m.context(s, m.N_ALL)
        gs.append(np.asarray(gr[:, :1000], float))
        ds.append(np.asarray(gd[:, :1000], float))
    U = np.asarray(T.unit_levy(np.concatenate(gs, 1), np.concatenate(ds, 1)))
    return float(U.mean()), int(U.shape[1])


def build_cases():
    mu, n = mean_unit()
    cases = {'constant': T.CASES['constant'], 'N0': dict(levy='tranche', K=0.0, P=0, N=0.0, label='tranche, net levy 0')}
    for N in NETS:
        for P in PS:
            cases[f'N{N:g}_P{P}'] = dict(levy='tranche', K=N / mu, P=P, N=N, label=f'tranche, net {N:g}% of GDP, ramp {P}')
    T.CASES.clear()
    T.CASES.update(cases)
    return cases, mu, n


def sh(path, obj):
    json.dump(obj, open(path, 'w'), indent=1)


def commit():
    try:
        return subprocess.check_output(['git', 'rev-parse', '--short=8', 'HEAD'], text=True).strip()
    except Exception:
        return 'unknown'


def pool_imap(fn, jobs, maxtasks=None):
    if ARGS.workers > 1 and len(jobs) > 1:
        with mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=maxtasks) as p:
            yield from p.imap_unordered(fn, jobs, chunksize=1)
    else:
        for j in jobs:
            yield fn(j)


# ---- stage R: the guru's ruling on the S1 early check (brief 301c, Ruling) ---------------------------------------------------------------------------------------------------------
RULING_X = (16.0, 16.6, 16.94, 17.5)


def _jobR(job):
    x, seed = job
    t0 = time.time()
    raw, _ = T.run_spec(T.CASES['N0'], 'a', float(x), seed, 0, N_BIG)
    rec = m.sw.per_path(raw.r)
    row = dict(case='N0', sit='a', x=float(x), seed=seed, n=N_BIG, political_failures=int((np.asarray(raw.r['fund']['political_n']) > 0).sum()),
               fund_fail_293c=int((np.asarray(rec['fund_fail']) > 0).sum()), insolvent=int((np.asarray(rec['insolvent_year']) > 0).sum()), wall_s=round(time.time() - t0, 1))
    print('R', x, seed, 'insolvent', row['insolvent'], 'fund_fail', row['fund_fail_293c'], flush=True)
    return row


def stage_r():
    jobs = [(x, seed) for x in RULING_X for seed in SEEDS]
    with open(f'{ARGS.out}/ruling.jsonl', 'w') as fh:
        for row in pool_imap(_jobR, jobs):
            fh.write(json.dumps(row) + '\n')


# ---- stage A ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def _cellA(job):
    case, sit, x, seed = job
    t0 = time.time()
    raw, _ = T.run_spec(T.CASES[case], sit, float(x), seed, 0, N_SMALL)
    rec = m.sw.per_path(raw.r)
    ok = int((np.asarray(raw.r['fund']['political_n']) == 0).sum())
    ff = int((np.asarray(rec['fund_fail']) > 0).sum())
    ins = int((np.asarray(rec['insolvent_year']) > 0).sum())
    print('A', case, sit, 'x', x, seed, 'success', ok, 'of', N_SMALL, f'{time.time() - t0:.0f} s', flush=True)
    return case, sit, x, seed, dict(ok=ok, ff=ff, ins=ins, n=N_SMALL)


def stage_a(cases):
    for s in SEEDS:
        m.context(s, m.N_ALL)
    combos = [(c, s) for c in cases for s in SITS]
    ev = {k: {} for k in combos}
    status = {}
    rounds = 0
    while True:
        todo = {}
        for k in combos:
            if k in status:
                continue
            x, done = T.next_x(*k, ev[k])
            if done:
                status[k] = done
            else:
                todo[k] = x
        if not todo:
            break
        if (time.time() - T0) / 60.0 > ARGS.budget_min * 0.4:
            for k in todo:
                status[k] = 'time_budget'
            print('stage A time budget reached', flush=True)
            break
        rounds += 1
        print(f'A round {rounds}: {len(todo)} searches, {(time.time() - T0) / 60:.0f} min', flush=True)
        jobs = [(c, s, x, seed) for (c, s), x in todo.items() for seed in SEEDS]
        for case, sit, x, seed, d in pool_imap(_cellA, jobs):
            ev[(case, sit)].setdefault(x, {})[seed] = d
    out = dict(seeds=list(SEEDS), paths_per_seed=N_SMALL, line=T.LINE, rounds=rounds, cases={})
    for (case, sit) in combos:
        p = T.pooled(ev[(case, sit)])
        xs = sorted(p)
        sp = cases[case]
        base = dict(case=case, sit=sit, N=sp.get('N'), P=sp.get('P'), K=sp.get('K'), status=status[(case, sit)])
        if not xs:
            out['cases'][f'{case}|{sit}'] = dict(base, x_star=None, x_used=None, curve=[])
            continue
        succ = [p[x][0] / p[x][2] for x in xs]
        c = T.crossing(xs, succ)
        fin = c is not None and np.isfinite(c)
        curve = [dict(x=float(x), success=p[x][0] / p[x][2], fund_fail_293c=p[x][1] / p[x][2],
                      insolvent=sum(v['ins'] for v in ev[(case, sit)][x].values()) / p[x][2], paths=p[x][2]) for x in xs]
        out['cases'][f'{case}|{sit}'] = dict(base, x_star=float(c) if fin else None, x_used=float(np.floor(c * 10) / 10) if fin else None,
                                             crossing='below_lowest_x' if c is None else 'above_highest_x' if not fin else 'found', curve=curve)
    sh(f'{ARGS.out}/grid.json', out)
    print('A done', round((time.time() - T0) / 60, 1), 'min', flush=True)
    return out


# ---- stage B ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def years_arrays(hk):
    start = hk.start_year
    phi6, phi9 = hk.phi_group(hk.names[:6]), hk.phi_group(None)

    def years(phi):
        full = phi >= 1.0 - 1e-9
        has = full.any(axis=0) & (start > 0)
        return np.where(has, full.argmax(axis=0) + 1 - start + 1, np.nan)

    return np.asarray(years(phi6), np.float32), np.asarray(years(phi9), np.float32), np.asarray(start > 0)


def hist(y, H):
    """Counts of paths by year of completion 1..H (index year - 1); the paths that never finish are n minus the sum."""
    v = np.asarray(y, float)
    v = v[np.isfinite(v)].astype(int)
    return np.bincount(v[(v >= 1) & (v <= H)] - 1, minlength=H).tolist()


def dec_means(a, years=DEC):
    a = np.asarray(a, float)
    return [float(a[d - 10:d].mean()) for d in years if d <= a.shape[0]]


def _jobB(job):
    case, sit, x, seed, kind = job
    t0 = time.time()
    raw, hk = T.run_spec(T.CASES[case], sit, float(x), seed, 0, N_BIG)
    r, rec = raw.r, m.sw.per_path(raw.r)
    f = r['fund']
    pf = np.asarray(f['political_n']) > 0
    y6, y9, started = years_arrays(hk)
    row = dict(case=case, sit=sit, x=float(x), seed=seed, kind=kind, n=int(pf.size), political_failures=int(pf.sum()),
               fund_fail_293c=int((np.asarray(rec['fund_fail']) > 0).sum()), insolvent=int((np.asarray(rec['insolvent_year']) > 0).sum()), started=int(started.sum()),
               six_done=int(np.isfinite(y6).sum()), nine_done=int(np.isfinite(y9).sum()), hist_six=hist(y6, 100), hist_nine=hist(y9, 100), M1_dec=dec_means(r['M1']), M1b_dec=dec_means(r['M1b']), levy_gross_dec=dec_means(r.get('levy_gross', r['M1b'])),
               M1b_mean=float(np.asarray(r['M1b']).mean()), levy_gross_mean=float(np.asarray(r.get('levy_gross', r['M1b'])).mean()), brief='301c', commit=commit(), wall_s=round(time.time() - t0, 1))
    print('B', case, sit, kind, f'x {x:g}', seed, 'political', row['political_failures'], 'insolvent', row['insolvent'], f"{row['wall_s']} s", flush=True)
    return row


def stage_b(cases, grid):
    jobs = []
    for key, v in grid['cases'].items():
        case, sit = key.split('|')
        xs = [(v['x_used'], 'pace')] if v['x_used'] else []
        xs += [(float(x), 'fixed') for x in FIXED_X]
        for x, kind in xs:
            jobs += [(case, sit, x, seed, kind) for seed in SEEDS]
    print(f'B: {len(jobs)} runs of {N_BIG} paths', flush=True)
    n, skipped = 0, 0
    with open(f'{ARGS.out}/runs.jsonl', 'w') as fh:
        step = 8 * max(ARGS.workers, 1)
        for i in range(0, len(jobs), step):
            if (time.time() - T0) / 60.0 > ARGS.budget_min * 0.8:
                skipped = len(jobs) - i
                print(f'stage B time budget reached: {skipped} runs not made', flush=True)
                break
            for row in pool_imap(_jobB, jobs[i:i + step], None):
                fh.write(json.dumps(row) + '\n')
                fh.flush()
                n += 1
    print('B done', n, 'runs', round((time.time() - T0) / 60, 1), 'min', flush=True)


# ---- stage C: the bloc -----------------------------------------------------------------------------------------------------------------------------------------------------------------
def _jobC(job):
    case, sit, x, seed = job
    t0 = time.time()
    from model_v3.core import burden as bd, support as su
    from model_v3.runner import runner as R
    raw, hk = T.run_spec(T.CASES[case], sit, float(x), seed, 0, N_BLOC)
    ctx, th = m.context(seed, m.N_ALL)[:2]
    m.set_sit(sit, ctx)
    fl, base = raw.fl, raw.base
    L = len(base.labels)
    k = len(fl['wt']) // L
    hw = np.tile(base.households_k, k)
    hw = hw / hw.sum()
    pgbp = np.tile(base.adults_k / base.households_k, k)
    wdt = 1e6 * bd._net(fl, True) * pgbp[None, :, None] / fl['idx'][:, None, :]
    bill, income = base.income_deciles['total_tax'], base.income_deciles['gross_income']
    inc = bd.incidence(R.patched(ctx, th), list(hk.names), ctx.mp['parts'], ctx.mp['payer_taxes'])
    out = dict(case=case, sit=sit, x=float(x), seed=seed, paths=int(wdt.shape[2]))
    for tag, sl in (('six', slice(0, 6)), ('nine', slice(0, len(hk.names)))):
        b = su.bloc(hk.PHI[:, sl], inc[sl], bill, income, wdt, hw, fl['payer0'])
        first, held, fell = su.first_pass(b['share'], 0.5)
        out[tag] = dict(share_y={str(y): float(b['share'][y - 1].mean()) for y in YEARS_BLOC}, first_year_mean=float(first[first > 0].mean()) if (first > 0).any() else None,
                        ever_share=float((first > 0).mean()), held_share=float(held.mean()), fell_back_share=float(fell.mean()), half_y={str(y): float(b['half'][y - 1].mean()) for y in YEARS_BLOC})
    out['wall_s'] = round(time.time() - t0, 1)
    print('C', case, sit, f'x {x:g}', seed, f"{out['wall_s']} s", flush=True)
    return out


def stage_c(cases, grid):
    jobs = [(k.split('|')[0], k.split('|')[1], v['x_used'], SEEDS[0]) for k, v in grid['cases'].items() if v['x_used']]
    print(f'C: {len(jobs)} bloc runs of {N_BLOC} paths', flush=True)
    with open(f'{ARGS.out}/bloc.jsonl', 'w') as fh:
        for i in range(0, len(jobs), 4 * max(ARGS.workers, 1)):
            if (time.time() - T0) / 60.0 > ARGS.budget_min * 0.9:
                print('stage C time budget reached', flush=True)
                break
            for jobres in pool_imap(jobC, jobs[i:i + 4 * max(ARGS.workers, 1)], 2):
                fh.write(json.dumps(jobres) + '\n')
                fh.flush()


# ---- stage D: 300 years ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def _jobD(job):
    case, sit, x, seed = job
    t0 = time.time()
    H = 300
    m.ARGS.horizon = H
    m.CTX.clear()
    ctx, th, gr, gd = m.context(seed, m.N_ALL)
    m.sw.SEED = seed
    m.set_sit(sit, ctx)
    spec = T.CASES[case]
    if spec['levy'] != 'constant':
        ctx = replace(ctx, levy=T.levy_cfg(spec))
    raw = m.ct.core(ctx, T.theta_for(spec, th), gr[:, :N_BLOC], gd[:, :N_BLOC], float(x), rows=H, council=dict(m.COUNCIL), adv=None)
    hk = m.ct.HOOK[0]
    y6, y9, started = years_arrays(hk)
    f = raw.r['fund']
    pf = np.asarray(f['political_n']) > 0
    row = dict(case=case, sit=sit, x=float(x), seed=seed, n=int(pf.size), rows=int(np.asarray(f['L']).shape[0]), political_failures=int(pf.sum()),
               insolvent=int((np.asarray(m.sw.per_path(raw.r)['insolvent_year']) > 0).sum()), six_done=int(np.isfinite(y6).sum()), nine_done=int(np.isfinite(y9).sum()), hist_six=hist(y6, H), hist_nine=hist(y9, H), wall_s=round(time.time() - t0, 1))
    print('D', case, sit, f'x {x:g}', seed, f"{row['wall_s']} s", flush=True)
    return row


def stage_d(cases, grid):
    jobs = [(k.split('|')[0], k.split('|')[1], v['x_used'], SEEDS[0]) for k, v in grid['cases'].items() if v['x_used']]
    print(f'D: {len(jobs)} runs of {N_BLOC} paths over 300 years', flush=True)
    with open(f'{ARGS.out}/h300.jsonl', 'w') as fh:
        for i in range(0, len(jobs), 4 * max(ARGS.workers, 1)):
            if (time.time() - T0) / 60.0 > ARGS.budget_min:
                print('stage D time budget reached', flush=True)
                break
            for res in pool_imap(jobD, jobs[i:i + 4 * max(ARGS.workers, 1)], 1):
                fh.write(json.dumps(res) + '\n')
                fh.flush()


def _safe(fn):
    def w(job):
        try:
            return fn(job)
        except Exception:
            tb = traceback.format_exc()
            print('ERROR', fn.__name__, job, tb.splitlines()[-1], flush=True)
            return dict(job=list(map(str, job)), error=tb)
    w.__name__ = fn.__name__
    return w


jobC, jobD = _safe(_jobC), _safe(_jobD)
jobC.__name__ = jobC.__qualname__ = 'jobC'                             # a pool pickles a function by its module-level name
jobD.__name__ = jobD.__qualname__ = 'jobD'


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    print('301c map, commit', commit(), 'workers', ARGS.workers, 'smoke', ARGS.smoke, flush=True)
    for s in SEEDS:
        m.context(s, m.N_ALL)
    cases, mu, n = build_cases()
    sh(f'{ARGS.out}/cases.json', dict(mean_unit=mu, unit_paths=n, seeds=list(SEEDS), commit=commit(), cases={k: {x: y for x, y in v.items() if x != 'label'} for k, v in cases.items()}))
    stage_r()
    grid = stage_a(cases)
    stage_b(cases, grid)
    stage_c(cases, grid)
    stage_d(cases, grid)
    sh(f'{ARGS.out}/meta.json', dict(commit=commit(), minutes=round((time.time() - T0) / 60, 1), seeds=list(SEEDS), n_small=N_SMALL, n_big=N_BIG, n_bloc=N_BLOC))


if __name__ == '__main__':
    main()

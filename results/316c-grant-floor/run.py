"""316c: the late claim and a floor on the government grant. ANALYSIS ONLY: nothing under `model/` changes; the lever is 304c's `gov_cost_floor` (core/waterfall.py step 3).
Reuses 313c's driver (results/313c-promise-floor/run.py: `run_one` of 310c at the case's opening reserve, 300 years) with the cost rule replaced. The promise floor is OFF (`promise_cover` 0):
313c found no c in {0.5, 1, 1.5, 2} that holds in any cell where today's rule fails, so there is no holding c to switch on. The opening reserve is 310c's pooled one for the case at the
rule `g100` (government pays the cost), read from results/310c-promise-constraint/tables.md by 313c's `opening()`.
Cells: situations a and b x levy N1, N2, N3 and the constant 2.82% (310c's, calm fixed path, council x of 301c) x rules: `ref` (gov_cooperates false: grant 0, the fund claims all it cannot meet) and
g 1 with Y in {10, 20} years and floor in {0, 0.1, 0.25, 0.5, 1} of the cost; 200 paths of each seed 20261118, 20261125, 20261201; 300 years.
Per cell and seed: paths with a claim, paths with a claim after year 30, the first claim year, the years of claim, the peak claim as a share of that year's net WDT take, and by decade the support
(grant + claim) as a share of the running cost and of the take, the cost as a share of the take (the growth of the cost with the fund), the paths with a claim. Writes runs.jsonl, meta.json.
Run: NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/316c-grant-floor/run.py --workers N --out DIR   (Actions only; --smoke: 20 paths, 120 years, one seed, two cells)."""
import sys, os, json, time, argparse, importlib.util, multiprocessing as mp

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()
_argv = sys.argv
sys.argv = ['x', '--workers', '1']                      # 313c's driver parses its own arguments at import; its stages sit under __main__ and do not run
_s = importlib.util.spec_from_file_location('pf313', 'results/313c-promise-floor/run.py')
PF = importlib.util.module_from_spec(_s)
sys.modules['pf313'] = PF
_s.loader.exec_module(PF)
sys.argv = _argv
import numpy as np

PC = PF.PC
SM = ARGS.smoke
SEEDS = PC.SEEDS[:1] if SM else PC.SEEDS[:3]
PF.N_PATHS, PF.H = (20, 120) if SM else (200, 300)
FLOORS, YEARS = (0.0, 0.1, 0.25, 0.5, 1.0), (10, 20)
RULES = {'ref': dict(share=0.0, years=0, floor=0.0, cooperates=False),
         **{f'f{int(100 * f)}_Y{y}': dict(share=1.0, years=y, floor=f, cooperates=True) for y in YEARS for f in FLOORS}}
PC.GOV.update(RULES)
PF.seed_pct = lambda c: PF.OPEN[c['sit'], 'none', 'g100', c['levy'], 'fixed']        # 310c's opening reserve at the government-funded cost, for every rule here
DEC, LATE = 10, 30


def cases():
    out = [dict(sit=s, levy=lv, path=None, adv='none', rule=r) for s in ('a', 'b') for lv in PC.LEVIES for r in RULES]
    return out[:2] if SM else out


def med(v):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return float(np.median(v)) if v.size else None


def one(job):
    c, seed = job
    t0 = time.time()
    raw, hk, x = PF.run_one(c, seed, 0.0)
    f = raw.r['fund']
    G, Cl, due = (np.asarray(f[k], float) for k in ('gov_grant', 'gov_claim', 'cost_due'))
    wdt = np.asarray(raw.r['wdt_bn'], float)
    Tn, P = due.shape
    cly, cln = np.asarray(f['gov_claim_year']), np.asarray(f['gov_claim_n'])
    late = (Cl[LATE:] > 1e-12).any(axis=0)
    peak = np.nanmax(np.where(wdt > 0, Cl / np.where(wdt > 0, wdt, 1.0), 0.0), axis=0)
    dec = []
    for d in range(0, Tn, DEC):
        sl = slice(d, min(d + DEC, Tn))
        cost, sup, take = due[sl].sum(0), (G + Cl)[sl].sum(0), wdt[sl].sum(0)
        dec.append(dict(years=f'{d + 1} to {min(d + DEC, Tn)}', support_share_of_cost=med(np.where(cost > 0, sup / np.where(cost > 0, cost, 1), np.nan)),
                        support_share_of_take=med(np.where(take > 0, sup / np.where(take > 0, take, 1), np.nan)), cost_share_of_take=med(np.where(take > 0, cost / np.where(take > 0, take, 1), np.nan)),
                        paths_with_claim=int((Cl[sl].sum(0) > 1e-12).sum())))
    row = dict(**c, seed=seed, brief='316c', commit=PC.commit(), x=x, n=int(P), years=int(Tn), claim_paths=int((cly > 0).sum()), late_claim_paths=int(late.sum()),
               first_claim_year_median=med(np.where(cly > 0, cly, np.nan)), claim_years_median=med(np.where(cly > 0, cln, np.nan)), claim_years_max=int(cln.max()),
               peak_claim_share_of_take_median=med(np.where(cly > 0, peak, np.nan)), decades=dec, seconds=round(time.time() - t0, 1),
               max_identity_gap=float(np.abs(G + Cl + np.asarray(f['cost_paid'], float) - due).max()))
    print('done', c['sit'], c['levy'], c['rule'], seed, row['claim_paths'], row['late_claim_paths'], f"{row['seconds']} s", flush=True)
    return row


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    PF.cs.ARGS.horizon = PF.H                           # 295c's long draw, as 313c's main sets it: without it the paths hold 100 years
    jobs = [(c, s) for c in cases() for s in SEEDS]
    if ARGS.workers > 1:
        with mp.get_context('fork').Pool(min(ARGS.workers, len(jobs)), maxtasksperchild=1) as p:
            rows = p.map(one, jobs, chunksize=1)
    else:
        rows = [one(j) for j in jobs]
    with open(f'{ARGS.out}/runs.jsonl', 'w') as fh:
        for r in rows:
            fh.write(json.dumps(r) + '\n')
    json.dump(dict(commit=PC.commit(), paths=PF.N_PATHS, rows=PF.H, seeds=list(SEEDS), rules=RULES, levies=list(PC.LEVIES), promise_cover=0, jobs=len(jobs), late_from_year=LATE + 1), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

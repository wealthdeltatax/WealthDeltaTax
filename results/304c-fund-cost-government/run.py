"""304c S2: government funds the fund's running cost (lever `fund_cost: government`, `core/waterfall.py` step 3), on the 268c council in both situations.
Reuses 293c's machinery (results/293c-corporate-levy-tranche/run.py: `run_spec` with the levy of a case, the 268c council, situations a and b, scenario none) and sets the rule on the context (`ctx.gov`, as the lever file does).
Cases: two levies at their 301c early-check pace (constant 2.82% at x 23.4 a / 48.5 b, tranche K = 0 at 16.9 a / 35.6 b) x six rules: `own` (the running cost paid from the fund, today), `none` (a grant of 0: the fund claims all it cannot meet; also
the same as gov_cooperates false), g 0.5 and 1 for Y 10 and 20 years (floor 0). 200 paths, seed 20261118, paths 0 to 199 of 268c's draw. A grid of g {0, 0.5, 1} x Y {0, 10, 20}: g 0 and Y 0 are the same rule (the grant is 0), so five government rules.
Per case and situation: fund failure under the old definition (a refund or the running cost unpaid) and the new (a refund unpaid); the claim (paths with one, first year, years of claim); and the reliance line by decade: the grant and the claim as a share of the
running cost and of the year's net WDT take (median over paths; the share of the claim in the support). Checks: under `government` no cost is ever unpaid; grant + claim + fund-paid cost = cost due (largest gap).
Writes runs.jsonl and meta.json. Run: NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/304c-fund-cost-government/run.py --workers N --out DIR   (on Actions only)."""
import sys, os, json, time, argparse, importlib.util, multiprocessing as mp, subprocess
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()
_argv = sys.argv
sys.argv = ['x', '--workers', '1']                                  # 293c's driver parses its own arguments at import; its stages sit under __main__ and do not run
_spec = importlib.util.spec_from_file_location('run293', 'results/293c-corporate-levy-tranche/run.py')
T = importlib.util.module_from_spec(_spec)
sys.modules['run293'] = T
_spec.loader.exec_module(T)
sys.argv = _argv
import numpy as np

m = T.m
SEED = 20261118
N_PATHS = 20 if ARGS.smoke else ARGS.paths
LEVIES = {'constant': (T.CASES['constant'], {'a': 23.4, 'b': 48.5}), 'K0.00': (T.CASES['K0.00'], {'a': 16.9, 'b': 35.6})}
RULES = {'own': None, 'none': dict(share=0.0, years=0, floor=0.0, cooperates=True),
         **{f'g{int(100 * g)}_Y{y}': dict(share=g, years=y, floor=0.0, cooperates=True) for g in (0.5, 1.0) for y in (10, 20)}}
DEC = 10


def commit():
    try:
        return subprocess.check_output(['git', 'rev-parse', '--short=8', 'HEAD'], text=True).strip()
    except Exception:
        return 'unknown'


def run_rule(spec, sit, x, gov):
    """T.run_spec with the rule on the context."""
    ctx, th, gr, gd = m.context(SEED, m.N_ALL)
    m.sw.SEED = SEED
    m.set_sit(sit, ctx)
    if spec['levy'] != 'constant':
        ctx = replace(ctx, levy=T.levy_cfg(spec))
    ctx = replace(ctx, gov=gov)
    return m.ct.core(ctx, T.theta_for(spec, th), gr[:, :N_PATHS], gd[:, :N_PATHS], x, council=dict(m.COUNCIL), adv=None)


def med(v):
    v = np.asarray(v, float)
    return float(np.nanmedian(v)) if np.isfinite(v).any() else None


def one(job):
    levy, sit, rule = job
    t0 = time.time()
    spec, xs = LEVIES[levy]
    gov = RULES[rule]
    raw = run_rule(spec, sit, xs[sit], gov)
    f, rec = raw.r['fund'], m.sw.per_path(raw.r)
    G, Cl, due, paid = (np.asarray(f[k], float) for k in ('gov_grant', 'gov_claim', 'cost_due', 'cost_paid'))
    unpaid, wdt = np.asarray(f['cost_unpaid'], float), np.asarray(raw.r['wdt_bn'], float)
    Tn, P = due.shape
    row = dict(levy=levy, sit=sit, rule=rule, x=xs[sit], n=int(P), seed=SEED, brief='304c', commit=commit(), gov=gov)
    ry, cy, iy = (np.asarray(rec[k]) for k in ('refund_unpaid_year', 'cost_unpaid_year', 'insolvent_year'))
    row.update(fail_old=int((iy > 0).sum()), fail_refund=int((ry > 0).sum()), fail_cost=int((cy > 0).sum()), political=int((np.asarray(rec['political_n']) > 0).sum()))
    cly, cln = np.asarray(f['gov_claim_year']), np.asarray(f['gov_claim_n'])
    row.update(claim_paths=int((cly > 0).sum()), claim_first_year_median=med(np.where(cly > 0, cly, np.nan)), claim_years_median=med(np.where(cly > 0, cln, np.nan)), claim_years_max=int(cln.max()))
    dec = []
    for d in range(0, Tn, DEC):
        sl = slice(d, min(d + DEC, Tn))
        cost, sup, claim, take = due[sl].sum(0), (G + Cl)[sl].sum(0), Cl[sl].sum(0), wdt[sl].sum(0)
        dec.append(dict(years=f'{d + 1} to {min(d + DEC, Tn)}', cost_bn=med(cost), grant_bn=med(G[sl].sum(0)), claim_bn=med(claim), take_bn=med(take),
                        support_share_of_cost=med(np.where(cost > 0, sup / np.where(cost > 0, cost, 1), np.nan)), support_share_of_take=med(np.where(take > 0, sup / np.where(take > 0, take, 1), np.nan)),
                        claim_share_of_support=med(np.where(sup > 0, claim / np.where(sup > 0, sup, 1), np.nan)), paths_with_claim=int((claim > 1e-12).sum())))
    row['decades'] = dec
    row['checks'] = dict(max_cost_unpaid=float(unpaid.max()), max_identity_gap=float(np.abs(G + Cl + paid - due).max()), max_unpaid_under_rule=float(unpaid.max()) if gov else None)
    row['seconds'] = round(time.time() - t0, 1)
    print('done', levy, sit, rule, f"{row['seconds']} s", flush=True)
    return row


def main():
    os.makedirs(ARGS.out, exist_ok=True)
    jobs = [(lv, s, r) for lv in LEVIES for s in ('a', 'b') for r in RULES]
    if ARGS.workers > 1:
        with mp.get_context('fork').Pool(min(ARGS.workers, len(jobs)), maxtasksperchild=1) as p:
            rows = p.map(one, jobs, chunksize=1)
    else:
        rows = [one(j) for j in jobs]
    with open(f'{ARGS.out}/runs.jsonl', 'w') as fh:
        for r in rows:
            fh.write(json.dumps(r) + '\n')
    json.dump(dict(commit=commit(), paths=N_PATHS, seed=SEED, levies={k: v[1] for k, v in LEVIES.items()}, rules=RULES, jobs=len(jobs)), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

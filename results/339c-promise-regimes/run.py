"""339c S2: three promise regimes on 313c's cells (model-specs/promise-regimes.md). Cases, opening reserves, seeds, 1,000 paths, 300 years: 313c's (results/313c-promise-floor/run.py and 310c's `cases()`, 72 cells; each at the opening reserve 310c found).
Tier 1 points per (case, seed), in priority order: `rule` (today's rule: lever off), `backstop_unl` (the government pays any refund S and L cannot), `capped_levy_q1_defer`, `capped_levy_q1_lost`, `rule_k5` (the reserve floor c = 1 against the next 5 years' falls),
`backstop_b2`, `rule_k3`; tier 2, the representative cells (fixed path, calm, own cost rule, levy N 1, 2, 3 and the constant) in the first seed only: `backstop_b1`, `backstop_b5`, `capped_levy_q05_defer`, `capped_levy_q2_defer`, `capped_share_q05_defer`. A rule that holds in a cell and seed gets only the capped q = 1 points. Where today's rule holds in a (case, seed) the multi-year rule and the backstop points are not run (nothing unpaid to cover: recorded as skipped).
Every point goes through the lever parsers (`runner.promise`, `waterfall.regime`). Per point: paths with a refund unpaid (count, 310c severity), the pace cost (years to replace the six and the nine, never shares), the reserve, paused years, political failures, and the regime's own record:
backstop: paths drawing, peak and cumulative draw (% of GDP, % of GDP-years), years drawing, draw by year, the claim outstanding (peak, at the horizon), repaid; capped: share of claims paid, worst-year share paid, years deferred, peak deferred (% of GDP), lost share.
Jobs run seed-major; none starts after 325 minutes (recorded as skipped). Writes runs.jsonl and meta.json. Run (Actions only): NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/339c-promise-regimes/run.py --workers N --out DIR   (--smoke: 20 paths, 120 years, two cases, one seed)."""
import sys, os, json, time, argparse, importlib.util, multiprocessing as mp
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ARGS = ap.parse_args()
_argv = sys.argv
sys.argv = ['x', '--workers', '1']                       # 313c's driver parses its own arguments at import; its stages sit under __main__ and do not run
_s = importlib.util.spec_from_file_location('pf313', 'results/313c-promise-floor/run.py')
PF = importlib.util.module_from_spec(_s)
sys.modules['pf313'] = PF
_s.loader.exec_module(PF)
sys.argv = _argv
import numpy as np
from model_v3.core import waterfall as wf
from model_v3.runner import out_revenue as ov
from model_v3.runner import runner as R

PC, PD, lt, cs = PF.PC, PF.PD, PF.lt, PF.cs
SM = ARGS.smoke
SEEDS = PC.SEEDS[:1] if SM else PC.SEEDS
N_PATHS = 20 if SM else 1000
H = 120 if SM else 300
YEARS = (1, 2, 3, 5, 10, 20, 30, 50, 100, 200, 300)
CAP = dict(promise_regime='capped')
T1, T2 = 1, 2                                                     # tier 1: every cell and seed; tier 2: the representative cells (fixed path, calm, own cost rule, levy N 1, 2, 3 and the constant) in the first seed only
POINTS = [
    dict(id='rule', fam='rule', tier=T1, lv={}),
    dict(id='backstop_unl', fam='backstop', tier=T1, lv=dict(promise_regime='backstop', promise_ceiling='unlimited')),
    dict(id='capped_levy_q1_defer', fam='capped', tier=T1, lv=dict(CAP, promise_q=1, promise_cap_form='levy', promise_defer=True)),
    dict(id='capped_levy_q1_lost', fam='capped', tier=T1, lv=dict(CAP, promise_q=1, promise_cap_form='levy', promise_defer=False)),
    dict(id='rule_k5', fam='rule_k', tier=T1, lv=dict(promise_cover=1, promise_k=5)),
    dict(id='backstop_b2', fam='backstop', tier=T1, lv=dict(promise_regime='backstop', promise_ceiling=2)),
    dict(id='rule_k3', fam='rule_k', tier=T1, lv=dict(promise_cover=1, promise_k=3)),
    dict(id='backstop_b1', fam='backstop', tier=T2, lv=dict(promise_regime='backstop', promise_ceiling=1)),
    dict(id='backstop_b5', fam='backstop', tier=T2, lv=dict(promise_regime='backstop', promise_ceiling=5)),
    dict(id='capped_levy_q05_defer', fam='capped', tier=T2, lv=dict(CAP, promise_q=0.5, promise_cap_form='levy', promise_defer=True)),
    dict(id='capped_levy_q2_defer', fam='capped', tier=T2, lv=dict(CAP, promise_q=2, promise_cap_form='levy', promise_defer=True)),
    dict(id='capped_share_q05_defer', fam='capped', tier=T2, lv=dict(CAP, promise_q=0.5, promise_cap_form='share', promise_defer=True)),
]


def run_one(c, seed, lv):
    """313c's `run_one` at the case's opening reserve with the regime lever values `lv`."""
    ctx, th, gr, gd = cs.context(seed, cs.N_ALL)
    cs.sw.SEED = seed
    cs.set_sit(c['sit'], ctx)
    const = c['levy'] == 'constant'
    spec = lt.CASES['constant'] if const else dict(levy='tranche', K=PC.LEVIES[c['levy']]['net'] / PD.NET_PER_K)
    x = 10.0 if c['adv'] != 'none' else (PC.X_CONST[c['sit']] if const else PD.x_solved(c['sit'], spec['K']))
    if not const:
        ctx = replace(ctx, levy=lt.levy_cfg(spec))
    ctx = replace(ctx, gov=PC.GOV[c['rule']], promise=R.promise(lv), regime=wf.regime(lv))
    object.__setattr__(ctx, 'thr', PD.THR[c['path']] if c['path'] else None)
    with PD.seeded(PF.seed_pct(c)):
        raw = cs.ct.core(ctx, lt.theta_for(spec, th), gr[:H, :N_PATHS], gd[:H, :N_PATHS], x, rows=H, council=dict(cs.COUNCIL), adv=None if c['adv'] == 'none' else c['adv'],
                         spec=dict(cs.sw.SPEC, ratio=PD.RATIO(PD.END_GBP)))
    return raw, cs.ct.HOOK[0], x


def stat(v):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return None if v.size == 0 else dict(median=float(np.median(v)), p90=float(np.percentile(v, 90)), max=float(v.max()), n=int(v.size))


def longest(m):
    """(P,) the longest run of true years in the (T, P) mask."""
    run, best = np.zeros(m.shape[1], int), np.zeros(m.shape[1], int)
    for t in range(m.shape[0]):
        run = np.where(m[t], run + 1, 0)
        best = np.maximum(best, run)
    return best


def backstop(f, gdp):
    d, debt, rep = (100 * np.asarray(f[k], float) / gdp for k in ('gov_draw', 'gov_debt', 'gov_repaid'))
    on = np.asarray(f['gov_draw']) > 1e-12
    hit = on.any(axis=0)
    return dict(paths_drawing=int(hit.sum()), peak_pct_gdp=stat(d.max(axis=0)[hit]), cum_pct_gdp_years=stat(d.sum(axis=0)[hit]), years_drawing=stat(on.sum(axis=0)[hit]), longest_run=stat(longest(on)[hit]),
                peak_claim_pct_gdp=stat(debt.max(axis=0)[hit]), claim_at_horizon_pct_gdp=stat(debt[-1][hit]), unrepaid_at_horizon=int((debt[-1] > 1e-9).sum()), repaid_cum_pct_gdp_years=stat(rep.sum(axis=0)[hit]),
                by_year={str(y): dict(mean=float(d[y - 1].mean()), share_paths=float(on[y - 1].mean()), max=float(d[y - 1].max())) for y in YEARS if y <= d.shape[0]})


def capped(f, gdp):
    paid, dq, lost = (np.asarray(f[k], float) for k in ('claim_admitted', 'deferred', 'claim_lost'))
    avail = paid + dq + lost                                        # the year's claim plus what was deferred into it, as the cap met it
    tot = paid.sum(axis=0) + dq[-1] + lost.sum(axis=0)              # claims to the horizon (paid + still deferred + lost)
    has = tot > 1e-12
    worst = np.where(avail > 1e-12, paid / np.where(avail > 1e-12, avail, 1.0), np.inf).min(axis=0)
    net = np.maximum(paid - np.asarray(f['unpaid'], float), 0.0)    # 351c: the claim admitted net of the fund failure on it (refc - U1); `paid` is what the cap admits, not what the fund paid
    worst_net = np.where(avail > 1e-12, net / np.where(avail > 1e-12, avail, 1.0), np.inf).min(axis=0)
    dy = dq > 1e-12
    return dict(share_admitted_net_of_failure=stat((net.sum(axis=0) / np.where(has, tot, 1.0))[has]), worst_year_share_net_of_failure=stat(worst_net[has & np.isfinite(worst_net)]), paths_with_claims=int(has.sum()), share_paid=stat((paid.sum(axis=0) / np.where(has, tot, 1.0))[has]), worst_year_share_paid=stat(worst[has & np.isfinite(worst)]), lost_share=stat((lost.sum(axis=0) / np.where(has, tot, 1.0))[has]),
                paths_deferring=int(dy.any(axis=0).sum()), years_deferred=stat(dy.sum(axis=0)[dy.any(axis=0)]), longest_deferral=stat(longest(dy)[dy.any(axis=0)]), peak_deferred_pct_gdp=stat((100 * dq / gdp).max(axis=0)[dy.any(axis=0)]),
                paths_partly_unpaid=int(((paid < avail - 1e-9).any(axis=0)).sum()))


def point(c, seed, p):
    raw, hk, x = run_one(c, seed, p['lv'])
    f, gdp = raw.r['fund'], np.asarray(raw.r['gdp'], float)
    ry, cy, pn = np.asarray(f['refund_unpaid_year']), np.asarray(f['cost_unpaid_year']), np.asarray(f['political_n'])
    close = np.vstack([np.zeros((1, gdp.shape[1])), (f['unpaid'] - f['carried_paid'])[:-1]])
    cprev = np.vstack([np.zeros((1, gdp.shape[1])), f['cost_unpaid'][:-1]])
    new = np.maximum(f['unpaid'] - close, 0.0) + np.maximum(f['cost_unpaid'] - cprev, 0.0)
    sev = ov._severity(f, gdp, new)
    bad = ry > 0
    start = np.asarray(hk.start_year)
    y6, y9 = PF.years(hk.phi_group(hk.names[:6]), start), PF.years(hk.phi_group(None), start)
    res = 100 * np.asarray(f['S'], float) / gdp
    out = dict(id=p['id'], fam=p['fam'], lv=p['lv'], n=int(ry.size), refund_fail=int(bad.sum()), holds=bool(not bad.any()), cost_fail=int((cy > 0).sum()), political=int((pn > 0).sum()),
               severity={k: ({'median': float(np.median(v[bad])), 'max': float(v[bad].max())} if bad.any() else None) for k, v in sev.items() if k.startswith('refund')},
               y6_median=PF.med(y6), y9_median=PF.med(y9), never6=float(np.isnan(y6).mean()), never9=float(np.isnan(y9).mean()), started=float((start > 0).mean()),
               reserve_mean_pct_gdp=PF.med(res.mean(axis=0)), paused_years=PF.med((np.asarray(hk.PAUSED) & np.asarray(hk.STARTED)).sum(axis=0)), seed_pct=PF.seed_pct(c), x=x)
    if 'gov_draw' in f:
        out['backstop'] = backstop(f, gdp)
    if 'claim_admitted' in f:
        out['capped'] = capped(f, gdp)
    return out


DEADLINE = [None]


def one(job):
    c, seed = job
    t0, pts = time.time(), []
    if DEADLINE[0] and t0 > DEADLINE[0]:
        return dict(**c, seed=seed, brief='339c', skipped='time guard: the job was not started before the deadline', points=[])
    rep = seed == SEEDS[0] and c['path'] is None and c['adv'] == 'none' and c['rule'] == 'own' and c['levy'] in ('N1', 'N2', 'N3', 'constant')
    for p in POINTS:
        holds = bool(pts) and pts[0].get('holds')
        if p['tier'] == T2 and not rep:
            continue
        if holds and p['fam'] in ('rule_k', 'backstop'):
            pts.append(dict(id=p['id'], fam=p['fam'], lv=p['lv'], skipped='today\'s rule holds in this cell and seed: nothing unpaid to cover'))
            continue
        if holds and p['tier'] == T1 and p['id'] not in ('capped_levy_q1_defer', 'capped_levy_q1_lost'):
            continue
        try:
            pts.append(point(c, seed, p))
        except Exception as e:                                        # one failing point must not lose the others: recorded, reported in the log
            print('ERROR', c['sit'], c['levy'], c['path'], c['adv'], c['rule'], seed, p['id'], repr(e)[:300], flush=True)
            pts.append(dict(id=p['id'], fam=p['fam'], lv=p['lv'], error=repr(e)[:300]))
    row = dict(**c, seed=seed, brief='339c', commit=PC.commit(), points=pts, seconds=round(time.time() - t0, 1))
    print('done', c['sit'], c['levy'], c['path'], c['adv'], c['rule'], seed, f"{row['seconds']} s", flush=True)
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
    DEADLINE[0] = None if SM else t0 + 325 * 60                      # no job starts after 325 minutes (a job takes up to 8; the workflow timeout is 355)
    rows = []
    with mp.get_context('fork').Pool(max(1, min(ARGS.workers, len(jobs))), maxtasksperchild=4) as p, open(f'{ARGS.out}/runs.jsonl', 'w') as fh:
        for r in p.imap_unordered(one, jobs, chunksize=1):                # each row is written as it finishes: a crash or the workflow timeout keeps what is done
            rows.append(r)
            fh.write(json.dumps(r) + '\n')
            fh.flush()
    json.dump(dict(brief='339c', commit=PC.commit(), paths=N_PATHS, horizon=H, seeds=SEEDS, points=[dict(id=p['id'], lv=p['lv']) for p in POINTS], jobs=len(jobs), skipped=sum('skipped' in r for r in rows), errors=sum('error' in p for r in rows for p in r['points']), wall_s=round(time.time() - t0)),
              open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

"""410c: required taxes that fall as a share of GDP. ANALYSIS ONLY. EVERY SIZE IS AN ASSUMED EFFECT, NONE IS ESTIMATED. Rules: model-specs/effects.md "Required-tax sweep"; predictions written first: results/410c-required-tax-sweep/predictions.md.
Run from the repo root (Actions only):  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/410c-required-tax-sweep/run.py --workers 4 --out out    (--smoke: tiny sizes)
The required tax is the replaced revenue b_k(t). The reduction R (percent of D, assumed) ramps linearly over N years then holds: b_k(t) is multiplied by G(t) = (1 - adm) (1 - c R min(i / N, 1)), i the 0-based year row. It enters by wrapping
`replacement.factor` (the factor the rule already carries for 321c's e; no model change): G times that factor, None when G is 1 everywhere. c by channel: interest and health 1 (one run), pensions and NI 1 - w_NI, all three 2.785.
Other arms: endogenous interest (the lever `debt_paydown_share`, model change S2), administration (adm), line_growth cohort, capital share under E3, the size-dependent return (401c). S1 and e stay 0 and 1 in every cell (321c: no stacking).
Cells: the 321c base (constant levy 2.82% of GDP, x 23.7 a and 49.4 b, fund_cost government, 200 paths x 3 seeds, 300 years); unreactive council and the proactive council (364c control, 5 levels, lag 1)."""
import sys, os, json, csv, time, argparse, importlib.util, multiprocessing as mp, subprocess
from dataclasses import replace

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--out', default='out')
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--expect-reproduction', action=argparse.BooleanOptionalAction, default=True)
ARGS = ap.parse_args()
_argv = sys.argv
sys.argv = ['x'] + (['--smoke'] if ARGS.smoke else [])


def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


ES = _load('es311', 'results/311c-effects-stage-one/run.py')
sys.argv = ['x', '--workers', '1', '--stage', 'smoke']
PD = _load('pd299', 'results/299c-phased-design/run.py')
sys.argv = _argv
import numpy as np
from model_v3.core import effects as ef, replacement as rpm, waterfall as wf
from model_v3.runner import fund_switches as fs, line_growth as lg

pc, cs, ct = ES.pc, PD.cs, PD.cs.ct
SM, H, N_PATHS, SEEDS, XU = ARGS.smoke, ES.H, ES.N_PATHS, ES.SEEDS, ES.XU
LEV = json.load(open('model/model_v3/levers.json'))
GOV = fs.cost({**LEV, 'fund_cost': 'government'})
RS = (0, 1, 2, 5, 10)
NS = (10, 20, 30)
CTL_ON = dict(levels=5, r_low=10.0, r_high=30.0, k=3, lag=1, ewma=1, dead=0.0, step=None, dwell=0)
CTL = [None]
REQ = [None]                                                           # (c, R percent, N, adm) of the cell being run
_rec = {r['line']: r['pct_gdp'] for r in csv.DictReader(open('data/country-packs/GBR/receipts.csv'))}
NINE = ('corporation_tax', 'council_tax', 'business_rates', 'cgt', 'iht', 'stamp_property', 'stamp_shares', 'income_tax', 'nics', 'vat')
W_NI = float(_rec['nics']) / sum(float(_rec[k]) for k in NINE)       # NI's share of the nine's base: counted once, as revenue replaced
C_ALL = 2.0 + (1.0 - W_NI)
CH = {'single': 1.0, 'pension': 1.0 - W_NI, 'all': C_ALL}
_orig_factor, _orig_repl = rpm.factor, fs.repl
fs.repl = lambda ctx: {**_orig_repl(ctx), **({'council': dict(CTL[0])} if CTL[0] is not None else {})}


def _factor(gdp, e, ramp):
    F = _orig_factor(gdp, e, ramp)
    if REQ[0] is None:
        return F
    c, R, N, adm = REQ[0]
    G = (1.0 - adm) * (1.0 - c * R / 100.0 * np.minimum(np.arange(gdp.shape[0]) / float(N), 1.0))
    if (G == 1.0).all():
        return F
    G = np.ones_like(np.asarray(gdp, float)) * G[:, None]
    return G if F is None else G * F


rpm.factor = _factor


def with_control(base):
    class ProCouncil(base):                                              # 364c's hook (results/364c-proactive-council/run.py): the level scales the cap and reinstates
        def demand(self, t):
            if self.ctl is None:
                return super().demand(t)
            self._reinstate(t, self._base(t))
            x0 = self.spec['x']
            self.spec['x'] = x0 * np.maximum(self.ctl.f, 0.0)
            try:
                return super().demand(t)
            finally:
                self.spec['x'] = x0
    return ProCouncil


ct.Council = with_control(ct.Council)
cs.st.Stall = with_control(cs.st.Stall)
RSIZE = dict(return_size_effect='on', return_size_base=2, return_size_floor=0.01, return_size_q=1)


def cell(sit, grp, ch='single', R=0, N=20, council='un', **kw):
    c = dict(sit=sit, grp=grp, ch=ch, R=R, N=N, council=council, adm=0.0, q=0, how='moved', eff={}, lines='persons', rsize=False, x=XU[sit], levy='constant', lab=grp, e=1.0)
    c.update(kw)
    return c


def grid_cells():
    ns = (20,) if SM else NS
    out = []
    for s in ('a', 'b'):
        out.append(cell(s, 'base'))
        out += [cell(s, 'main', ch, R, N) for ch in ('single', 'all') for R in RS[1:] for N in ns]
        out += [cell(s, 'pension', 'pension', R) for R in RS[1:]]
        out += [cell(s, 'endog', q=q, how=h) for h in ('moved', 'held') for q in (0.1, 0.25, 0.5)]
        out += [cell(s, 'admin', adm=a / 100.0) for a in (0.5, 1.0)]
        out += [cell(s, 'lines', R=R, lines='cohort') for R in (0, 5)]
        out += [cell(s, 'capshare', eff={'effect_productivity_pct': 5, 'effect_capital_share': v}, v=v) for v in (0.34, 0.4, 0.45)]
        out += [cell(s, 'retsize', R=R, rsize=True) for R in (0, 2, 5, 10)]
        out += [cell(s, 'proactive', ch, R, council='pro') for ch in ('single', 'all') for R in RS if not (R == 0 and ch == 'all')]
    return [c for c in out if not (SM and c['grp'] not in ('base', 'main', 'endog', 'proactive'))]


def run_cell(c, seed, n=N_PATHS, horizon=None, own=False):
    hz = horizon or H
    ctx0, th, gr, gd = cs.context(seed, cs.N_ALL)
    cs.set_sit(c['sit'], ctx0)
    pay = wf.paydown_setting({**LEV, 'debt_paydown_share': c['q'], 'debt_paydown_fund': c['how']})
    ctx = replace(ctx0, eff=ef.setting({**c['eff']}), gov=None if own else GOV, paydown=pay, lines=lg.setting({'line_growth': c['lines']}),
                  rsize=wf.return_size_setting(RSIZE) if c['rsize'] else None)
    REQ[0] = None if not (c['R'] or c['adm']) else (CH[c['ch']], c['R'], c['N'], c['adm'])
    CTL[0] = dict(CTL_ON) if c['council'] == 'pro' else None
    ct.ODD[0] = 0
    try:
        raw = ct.core(ctx, {**th, 'I-D7a': cs.LEVY}, gr[:hz, :n], gd[:hz, :n], c['x'], rows=hz, council=dict(cs.COUNCIL), adv=None)
    finally:
        REQ[0], CTL[0] = None, None
    hk = ct.HOOK[0]
    if c['council'] == 'pro' and (hk.ctl is None or type(hk).__name__ != 'ProCouncil'):
        raise RuntimeError(f'the run built {type(hk).__mro__[:3]}, not the control hook')
    return raw, hk, th, ctx0


def extra_rec(raw):
    p = np.asarray(raw.run['payers'], float)
    sh = p[min(99, p.shape[0] - 1)] / np.where(p[0] > 0, p[0], np.nan)
    f = raw.r['fund']
    out = dict(payers100=pc.jl(sh), pay_n100=pc.jl(p[min(99, p.shape[0] - 1)]))
    for k in ('debt_retired', 'interest_saved'):
        if k in f:
            out[k + '_mean_gdp_pct'] = float(np.mean(100 * np.asarray(f[k]) / np.asarray(raw.r['gdp'])))
    return out


def job(item):
    c, seed = item
    t0 = time.time()
    try:
        raw, hk, th, ctx0 = run_cell(c, seed)
        rec = pc.record(raw, hk, dict(c, lever=c['grp'], val=c['R']), seed)
        rec.update(extra_rec(raw))
        rec['seconds'] = round(time.time() - t0, 1)
    except Exception as e:
        import traceback
        rec = dict(cell=c, seed=seed, error=f'{type(e).__name__}: {str(e)[:300]}', trace=traceback.format_exc()[-600:])
        print('FAILED', c['sit'], c['grp'], c['ch'], c['R'], seed, repr(e)[:200], rec['trace'], flush=True)
    else:
        print('done', c['sit'], c['grp'], c['ch'], c['R'], c['N'], c['council'], seed, rec['seconds'], 's', flush=True)
    return rec


def checks(out):
    """(i) 321c's checks (every 311c lever at 0, the base against 268c's stored counts) via ES.checks; (ii) R 0, adm 0 and the paydown lever at 0 equal the base, all record fields; (iii) R 10 and q 0.25 differ (live); horizon 100, 1,000 paths."""
    res = ES.checks(out)
    cs.ARGS.horizon = 100
    for sit in ('a', 'b'):
        n = 200 if SM else 1000
        cb, cz, cr, cq = cell(sit, 'base'), cell(sit, 'base', R=0, N=10, how='held'), cell(sit, 'main', 'all', 10, 10), cell(sit, 'endog', q=0.25)
        recs = []
        for c_ in (cb, cz, cr, cq):
            raw, hk, _, _ = run_cell(c_, 20261118, n=n, horizon=100, own=True)
            recs.append((raw, pc.record(raw, hk, dict(c_, lever='x', val=0), 0)))
        (ra, A), (rb, B) = recs[0], recs[1]
        diff = sum(int(not np.array_equal(np.asarray(ra.r[k]), np.asarray(rb.r[k]))) for k in ('M1a', 'M1b', 'M1c', 'M1d', 'gdp') if k in ra.r) + sum(int(A[k] != B[k]) for k in A if k not in ('cell', 'seconds'))
        res[sit].update(neutral_differences=diff, r10_differs=bool(not np.array_equal(np.asarray(ra.r['M1d']), np.asarray(recs[2][0].r['M1d']))), paydown_differs=bool(not np.array_equal(np.asarray(ra.r['fund']['stock']), np.asarray(recs[3][0].r['fund']['stock']))))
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
    p = mp.get_context('fork').Pool(1)
    res = p.apply(checks, (ARGS.out,))
    p.close()
    print('checks', res, flush=True)
    if not SM and not all(v['zero_differences'] == 0 and v['neutral_differences'] == 0 and v['r10_differs'] and v['paydown_differs'] for v in res.values()):
        sys.exit(f'410c: a neutral cell differs from the base or a lever is dead ({res}); stop')
    if not SM and not all(v['same_as_268c'] for v in res.values()) and ARGS.expect_reproduction:
        sys.exit(f'410c: the base cell does not reproduce 268c ({res})')
    cs.ARGS.horizon = H
    cs.CTX.clear()
    for sd in SEEDS:
        cs.context(sd, cs.N_ALL)
    cells = grid_cells()
    items = [(c, sd) for c in cells for sd in SEEDS]
    print(f'410c: {len(cells)} cells, {len(items)} jobs', flush=True)
    with mp.get_context('fork').Pool(max(1, ARGS.workers), maxtasksperchild=1) as pool, open(f'{ARGS.out}/cells.jsonl', 'w') as fh:
        got = []
        for rec in pool.imap_unordered(job, items):
            got.append(rec)
            fh.write(json.dumps(rec) + '\n')
            fh.flush()
        failed = [(r['cell'], r['seed']) for r in got if 'error' in r]
        for rec in pool.imap_unordered(job, failed):
            fh.write(json.dumps(rec) + '\n')
            fh.flush()
            if 'error' in rec:
                sys.exit(f"410c: a cell failed twice: {rec['cell']['grp']} {rec['error'][:120]}")
    json.dump(dict(brief='410c', commit=commit(), seeds=list(SEEDS), paths=N_PATHS, horizon=H, R=list(RS), N=list(NS), channels=CH, w_ni=W_NI, gov=GOV, cells=len(cells), x_used=XU, ctl=CTL_ON, wall_s=round(time.time() - t0),
                   status='every size is assumed, none is estimated; failures marked failed twice stop the run'), open(f'{ARGS.out}/meta.json', 'w'), indent=1)


if __name__ == '__main__':
    main()

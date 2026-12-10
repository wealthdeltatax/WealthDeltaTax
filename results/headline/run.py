"""288c S1 (S0 below): the headline run, driver. S1 settings (author 2026-12-10/11): household arm with `line_growth: cohort` and `line_anchor: external` (the GDP index plus 1.1% a, 2.1% b), promise regime `backstop` unlimited (the borrowing is a series), the nine taxes in the non-payer saving (`incidence_scope: nine`), the fund on A2 at s 6 with the cap flag off (a labelled choice, 349c and 350c), the tranche levy N 1, 2, 3 with the constant 2.82% a comparator. The pace x (5, 10, 20, 30) and the levy are council parameters, a grid: every grid case is a full point run (fan, headline aggregates, M17, M2 in life and with death, the flows and their identities); the lever ribbons run one at a time around the labelled reference (x 10, N 1), with x and the levy their own ribbons. x and levy are columns of fan.csv, ribbons.csv and cube.csv (appended: the contract columns keep their place). S0 text follows. ANALYSIS ONLY: nothing under `model/` changes; `model/model_v3/out/final_run.py` writes the five files, this driver runs the model.
The whole run is one command (Actions only, never by hand):
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/headline/run.py --mode full --workers N --out DIR [--chunk 1000|5000]     (--mode dry: 50 paths, 30 years, one seed, two values a lever: the S0 proof)
`--mode` has no default and `full` refuses to start unless `--confirm-full 288c` is given: a mistyped command cannot start the 10,000-path run.
The point (the grounded case, model-specs/hand-picked-point-draft.md): the 268c council, tranche levy net 1% of GDP (N1), x solved for it (293c), end threshold GBP 150,000 fixed, fund cost rule `government`
(grant 1 of the running cost for 20 years, cooperation on), opening short reserve 0.5% of year-1 GDP, no promise floor, no fund cap, `pace_carry` off, every effect 0, incidence `proportional`, scenario none.
Point: 10,000 paths of seed 20261118 in chunks (`--chunk`, 1,000 by default; 5,000 is the byte-identity comparison), 300 years, both situations. Ribbons and cube: 1,000 paths a cell pooled over seeds 20261118, 20261125, 20261201.
Each lever is swept one at a time on both sides where it has two; a lever whose wiring is not merged or not built in a study driver is written as a skipped cell with its reason (a labelled gap, never a silent default).
Levers read from the merged model by name: `line_growth` (338c) and `promise_regime` (339c) are looked up in levers.json; when absent the point records the gap.
Outputs: point.json fan.csv ribbons.csv cube.csv levers.csv (the contract), headline.json (the per-path aggregates the table reads), run-info.json (chunking, wall time, digests; not compared across chunkings)."""
import sys, os, re, csv, json, time, hashlib, argparse, importlib.util, subprocess, multiprocessing as mp
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--mode', choices=('dry', 'full'), required=True)
ap.add_argument('--confirm-full', default='')
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--chunk', type=int, default=1000)
ap.add_argument('--run', default='')
ap.add_argument('--grid-paths', type=int, default=0, help='paths of each grid case other than the reference (x 10, N1); 0: the same as the reference')
ap.add_argument('--out', default='out')
ARGS = ap.parse_args()
if ARGS.mode == 'full' and ARGS.confirm_full != '288c':
    sys.exit('refused: --mode full starts the 10,000-path headline run; pass --confirm-full 288c (the guru releases it when 319c, 338c and 339c are merged)')
DRY = ARGS.mode == 'dry'
_argv = sys.argv
sys.argv = ['x', '--workers', '1']                       # 310c's driver parses its own arguments at import; its stages sit under __main__ and do not run
_s = importlib.util.spec_from_file_location('pc310', 'results/promise-constraint/run.py')
PC = importlib.util.module_from_spec(_s)
sys.modules['pc310'] = PC
_s.loader.exec_module(PC)
sys.argv = _argv
import numpy as np
from model_v3.core import burden as bd, effects as ef, support as su, waterfall as wf
from model_v3.out import final_run as fr
from model_v3.runner import runner as R

PD, lt, cs = PC.PD, PC.lt, PC.cs
ct = cs.ct


class _Rows:
    """350c's stand-in for `fund_switches` inside council_two.core only: adds EXTRA to the fund rows (I-D8d the reserve unit A, I-D8f s, I-D8g s_b, I-D8s the cap flag, I-D8m the running cost o). Every other attribute is the module's."""
    EXTRA = {}

    def __init__(self, mod):
        self._m = mod

    def __getattr__(self, k):
        return getattr(self._m, k)

    def setting(self, mode='off', replacement=(), rows=None):
        return self._m.setting(mode, replacement, {**(rows or {}), **self.EXTRA})


ct.fs = _Rows(ct.fs)
SITS, TOL = ('a', 'b'), 1e-9
XS = (10.0, 30.0) if DRY else (5.0, 10.0, 20.0, 30.0)              # the pace x grid (author 2026-12-10/11; 359c maps x by N); the reference x 10 is a label, not a choice
LEVIES = ('N1', 'constant') if DRY else ('N1', 'N2', 'N3', 'constant')
REF_X, REF_LEVY = 10.0, 'N1'
ANCHOR = {'a': 0.011, 'b': 0.021}                                    # 341c line_anchor external: the GDP index plus the situation's growth
BACKSTOP = wf.regime(dict(promise_regime='backstop', promise_ceiling='unlimited'))
FUND = dict(a=2, s=6.0, cap=0, o=None)                               # A2, s 6, the cap flag off: a labelled choice (349c found the cap on fails the promise and empties the fund; 350c)
WINDOWS = ((1, 30), (31, 100), (101, 300))                           # M2 windows, in years
H = 30 if DRY else 300
SEEDS = (20261118,) if DRY else (20261118, 20261125, 20261201)
POINT_N = 50 if DRY else 10_000
CHUNK = 25 if DRY else ARGS.chunk
CELL_N = 50 if DRY else 1_000
SLICE = 50
DONE_YEARS = (25, 50, 75, 100, 150, 200, 300)
cs.ARGS.horizon = H                                      # 316c's lesson: the council's context draws its paths at ARGS.horizon (set before any context is built)
LEVERS_JSON = json.load(open('model/model_v3/levers.json'))
GAPS = {k: (k in LEVERS_JSON) for k in ('line_growth', 'promise_regime')}
GOV_POINT = dict(share=1.0, years=20, floor=0.0, cooperates=True)            # author 2026-12-08: the whole running cost for 20 years, cooperation on
W_HI = 10e6 / PD.END_GBP


def descent(years):
    return dict(path='descending', w_start=W_HI, years=years, shape='log_linear')


COUPLED = dict(path='triggered', w_start=W_HI, steps=14, shape='log_linear', milestone=1.0, floor=0.0, dwell=5, max_passes=6)
BASE = dict(levy=REF_LEVY, x=REF_X, end=PD.END_GBP, thr=None, gov=GOV_POINT, seed_pct=0.5, promise=None, regime=BACKSTOP, fcap=None, lb=None, fund=FUND, lines='cohort', anchor='external', scope='nine', eff={}, carry=False, adv='none', incidence='proportional')


def eff_cell(key, v):
    return lambda c: dict(c, eff={key: v})


def lv(lever, kind, default, vals, brief, evidence, fn, rng=None):
    return dict(lever=lever, kind=kind, default=default, vals=vals, brief=brief, evidence=evidence, fn=fn, range=rng)


# (lever, kind, default, values, brief, evidence, how the cell changes, range label). Values are the labels of the ribbon; `fn(v)` returns the cell function.
SWEEPS = [
    lv('pace x (council parameter)', 'policy', REF_X, tuple(v for v in XS if v != REF_X) + ('old x 268c (23.7 a, 49.4 b)',), '268c, 359c', 'council parameter, swept (author 2026-12-10); the old x is a labelled row', lambda v: lambda c: dict(c, x={'a': 23.7, 'b': 49.4}[c['sit']] if isinstance(v, str) else v), '5 to 30, and the old x'),
    lv('corporate levy (tranche net % of GDP, or constant 2.82)', 'policy', REF_LEVY, tuple(v for v in LEVIES if v != REF_LEVY), '293c', 'council parameter, swept (author 2026-12-11); evidence rows I-D7e to I-D7j', lambda v: lambda c: dict(c, levy=v), 'N1 to N3, constant'),
    lv('end threshold, GBP an adult', 'policy', PD.END_GBP, (75_000.0, 300_000.0, 600_000.0), '299c', 'choice; I-D4b share of adults above it', lambda v: lambda c: dict(c, end=v), '75k to 600k'),
    lv('threshold path', 'policy', 'fixed', ('descent 10m over 40 years', 'descent 10m over 100 years', 'descent 10m over 200 years', 'coupled (milestone 1, floor 0, dwell 5)'), '298c, 317c',
       'choice; 319c holds the full map', lambda v: lambda c: dict(c, thr={'descent 10m over 40 years': descent(40), 'descent 10m over 100 years': descent(100), 'descent 10m over 200 years': descent(200)}.get(v, COUPLED)), 'fixed, three descents, one coupled'),
    lv('fund cost rule (government grant, years)', 'policy', 'g100 20 years, cooperation on', ('own', 'g50 20 years, cooperation on', 'g100 10 years, cooperation on'), '304c', 'choice (author 2026-12-08)',
       lambda v: lambda c: dict(c, gov={'own': None, 'g50 20 years, cooperation on': dict(GOV_POINT, share=0.5), 'g100 10 years, cooperation on': dict(GOV_POINT, years=10)}[v]), 'own, g50, g100 10 years'),
    lv('opening short reserve, % of year-1 GDP', 'policy', 0.5, (0.0, 0.25, 1.0, 2.0), '299c, 310c', 'choice; precedents 0.2 to 1.8% (OA-20261208-10)', lambda v: lambda c: dict(c, seed_pct=v), '0 to 2%'),
    lv('pace_carry', 'policy', 'off', ('on',), '312c', 'choice', lambda v: lambda c: dict(c, carry=True), 'off, on'),
    lv('fund_cap (multiple of L*, release to faster cuts) [replace: label waits for 360c]', 'policy', 'off', (1.0, 2.0, 3.0, 5.0), '336c, 350c', 'choice; no precedent for a hard cap; the replace rows are unlabelled until 360c reads', lambda v: lambda c: dict(c, fcap=dict(multiple=float(v), use='replace')), 'off, 1 to 5'),
    lv('fund_cap (multiple of L*, release rebated to payers)', 'policy', 'off', (1.0, 2.0, 3.0, 5.0), '336c, 350c', 'choice (cap_release rebate)', lambda v: lambda c: dict(c, fcap=dict(multiple=float(v), use='rebate')), 'off, 1 to 5'),
    lv('l_bound (L* bound, multiple of GDP)', 'policy', 'off', (1.0, 2.0, 3.0), '349c, 350c', 'choice (349c)', lambda v: lambda c: dict(c, lb=v), 'off, 1 to 3'),
    lv('fund size s (S target, A2)', 'policy', FUND['s'], (3.0,), '349c, 350c', 'choice: s 3 is 349c\'s base; no upper range read', lambda v: lambda c: dict(c, fund=dict(c['fund'], s=v)), '3 and 6'),
    lv('fund cap flag', 'policy', 'off', ('on',), '213c, 349c', 'choice (the flag on fails the promise and empties the fund, 349c)', lambda v: lambda c: dict(c, fund=dict(c['fund'], cap=1)), 'off, on'),
    lv('fund running cost o, basis points', 'policy', 20.0, (5.0, 55.0), '219c', 'register I-D8m low and high', lambda v: lambda c: dict(c, fund=dict(c['fund'], o=v)), '5 to 55'),
    lv('promise regime', 'policy', 'backstop unlimited', ('rule', 'capped q 1, levy form, deferred'), '339c', 'labelled rows (author 2026-12-10)', lambda v: lambda c: dict(c, regime=wf.regime(dict(promise_regime='rule')) if v == 'rule' else wf.regime(dict(promise_regime='capped', promise_q=1.0, promise_cap_form='levy', promise_defer=True))), 'backstop, rule, capped'),
    lv('line_growth', 'environment', 'cohort', ('persons',), '338c', 'scenario; the old arm is a labelled row', lambda v: lambda c: dict(c, lines='persons'), 'cohort, persons'),
    lv('line_anchor', 'environment', 'external', ('arm',), '341c', 'scenario; the arm\'s own growth is a labelled row', lambda v: lambda c: dict(c, anchor='arm'), 'external, arm'),
    lv('incidence_scope', 'environment', 'nine', ('six',), '354c', 'the six alone is the labelled row', lambda v: lambda c: dict(c, scope='six'), 'nine, six'),
    lv('crash scenario', 'environment', 'none', ('A1', 'A2', 'A3', 'A4'), '268c, 308c', 'named scenarios; judgement on size (I-D1f)', lambda v: lambda c: dict(c, adv=v), 'none, A1 to A4 (x 10, as 313c)'),
    lv('incidence of the retired taxes', 'environment', 'proportional', ('etb',), '315c', 'proportional is a fallback for income tax, NICs and VAT', lambda v: lambda c: dict(c, incidence=v), 'proportional, etb (bloc and burden only)'),
]
EFFECTS = [('E1 output level, %', 'effect_level_pct', (-10.0, -1.0, 1.0, 10.0), '-10 to 10'), ('E2 extra growth, points a year', 'effect_growth_pts', (-1.0, -0.1, 0.1, 1.0), '-1 to 1'),
           ('E3 productivity, %', 'effect_productivity_pct', (-10.0, -1.0, 1.0, 10.0), '-10 to 10'), ('E4 efficiency, %', 'effect_efficiency_pct', (-10.0, -1.0, 1.0, 10.0), '-10 to 10'),
           ('B1 base growth, points a year', 'effect_base_pts', (-2.0, -0.5, 0.5, 2.0), '-2 to 2'), ('M1 inbound investment, % a year', 'effect_inflow_pct', (-2.0, -0.5, 0.5, 2.0), '-2 to 2'),
           ('T1 shock dampening, share', 'effect_shock_absorb', (-1.0, -0.25, 0.25, 1.0), '-1 to 1'), ('S1 spending share', 'effect_spend_share', (-0.5, -0.1, 0.1, 0.5), '-0.5 to 0.5'),
           ('S1d debt-service inflow, % of GDP', 'effect_debt_pct', (-1.0, -0.25, 0.25, 1.0), '-1 to 1'), ('spending-growth scalar e', 'effect_spend_elast', (0.5, 0.75, 1.25, 1.5), '0.5 to 1.5')]
for name, key, vals, rng in EFFECTS:
    SWEEPS.append(lv(name, 'effect', 1.0 if key == 'effect_spend_elast' else 0.0, vals, '311c, 321c', 'none: zero is the evidence-backed value', (lambda k: lambda v: lambda c: dict(c, eff={k: v}))(key), rng))
EFFECT_NAMES = tuple(e[0] for e in EFFECTS if e[1] != 'effect_spend_elast')
# levers the study driver does not wire in S0: written as skipped cells with the reason
NOT_WIRED = [
    ('rate ceiling tau_m', (0.5, 0.7, 1.0, 1.25, 1.5), 'schedule levers rebuild the tranche rows and the solved x (294c); the council core takes x as given, so these need the stored 294c solves wired per cell: skipped, ledger row to add'),
    ('steepness k_ln', (0.5, 2.0), 'schedule lever, as the rate ceiling (294c): skipped, ledger row to add'), ('anchor tau_0', (0.08, 0.12), 'schedule lever, as the rate ceiling (294c): skipped, ledger row to add'),
    ('route shares and lien rate r_def', ('I-D13 scenario range',), 'the kernel reads them from the pack; no study driver sets them: skipped, ledger row to add'),
    ('GDP draw', ('history',), '314c sets it in its own driver (the 146r draw); not imported here: skipped, ledger row to add'),
    ('fund reserves n, p', ('unranked',), 'n and p are unranked (320c, parked): skipped')]


RIBMAP = {}


def cell(sit, **kw):
    return dict(BASE, sit=sit, **kw)


def run_cell(c, seed, a, b):
    """The council run of a cell on paths a to b - 1 of the seed's draw (313c's `run_one` with the lever fields; 350c's settings: cohort lines, the external anchor, the regime, the fund rows)."""
    ctx0, th, gr, gd = cs.context(seed, cs.N_ALL)
    cs.sw.SEED = seed
    cs.set_sit(c['sit'], ctx0)
    const = c['levy'] == 'constant'
    spec = lt.CASES['constant'] if const else dict(levy='tranche', K=PC.LEVIES[c['levy']]['net'] / PD.NET_PER_K)
    x = c['x']
    object.__setattr__(ctx0, 'lines', c['lines'])
    try:
        ct.ODD[0] = 0
        rows = {'I-D8d': c['fund']['a'], 'I-D8f': c['fund']['s'], 'I-D8s': c['fund']['cap']}
        if c['fund'].get('o') is not None:
            rows['I-D8m'] = c['fund']['o']
        _Rows.EXTRA = rows
        ctx = replace(ctx0, gov=c['gov'], promise=c['promise'], regime=c['regime'], fcap=c['fcap'], lbound=c['lb'], anchor=ANCHOR[c['sit']] if c['anchor'] == 'external' else None, scope=c['scope'],
                      inc=c['incidence'], eff=ef.setting(c['eff']), **({} if const else dict(levy=lt.levy_cfg(spec))))
        object.__setattr__(ctx, 'thr', c['thr'])
        th2 = lt.theta_for(spec, th)
        council = dict(cs.COUNCIL, **({'carry': True} if c['carry'] else {}))
        with PD.seeded(c['seed_pct']):
            raw = cs.ct.core(ctx, th2, gr[:H, a:b], gd[:H, a:b], x, rows=H, council=council, adv=None if c['adv'] == 'none' else c['adv'], spec=dict(cs.sw.SPEC, ratio=PD.RATIO(c['end'])))
        return raw, ct.HOOK[0], ctx0, th2, x
    finally:
        _Rows.EXTRA = {}
        object.__setattr__(ctx0, 'lines', 'persons')


def flows(f, rec, gdp):
    """The fund's per-year flows in % of GDP, their means over the paths, and the identities (max absolute residual, % of GDP; 0 is exact). The waterfall records the planned draw's L part only (`dL_plan`), so the closing-stock identity
    solves for the planned draw and checks that it is not negative and not below its recorded part; the other three are exact: refunds (due = paid by S, by L, by the government, unpaid), the government's claim (debt in = debt before + draw - repaid)
    and costs (due less grant plus the unpaid before = paid, claimed from the government, unpaid after)."""
    g = lambda k: np.asarray(f[k], float)
    pct = lambda v: 100.0 * np.asarray(v, float) / gdp
    z = np.zeros_like(gdp)
    stock, rr, rec = g('stock'), g('rr'), np.asarray(rec, float)
    prev = np.vstack([np.zeros((1, stock.shape[1])), stock[:-1]])
    ret = rr * prev
    draw, rep = (g(k) if k in f else z for k in ('gov_draw', 'gov_repaid'))
    debt = g('gov_debt') if 'gov_debt' in f else z
    dprev = np.vstack([np.zeros((1, stock.shape[1])), debt[:-1]])
    unp = g('unpaid')
    refund_resid = g('due') - (g('paidS') + g('paidL') + draw + unp)              # `due` is the claim plus the carried unpaid; `unpaid` is U1 after the backstop (before the carried payment)
    debt_resid = debt - (dprev + draw - rep)
    up = np.vstack([np.zeros((1, stock.shape[1])), g('cost_unpaid')[:-1]])
    cost_resid = (g('cost_due') - g('gov_grant') + up) - (g('cost_paid') + g('gov_claim') + g('cost_unpaid'))
    cap_on = bool(f['cap_on'])
    leave = (g('release') + rep) if cap_on else (g('extra_used') + rep)
    cutrb = g('cap_cut') + g('rebate') if 'cap_cut' in f else z
    planned = (ret + rec - (g('paidS') + g('paidL')) - g('carried_paid') - g('cost_paid') - g('repl_paid') - leave - cutrb) - (stock - prev)
    ident = dict(refund=float(np.abs(pct(refund_resid)).max()), debt=float(np.abs(pct(debt_resid)).max()), cost=float(np.abs(pct(cost_resid)).max()),
                 planned_negative=float(np.maximum(-pct(planned), 0.0).max()), planned_below_recorded=float(np.maximum(pct(g('dL_plan') - planned), 0.0).max()))
    names = dict(receipts=rec, returns=ret, refunds_paid_by_fund=g('paidS') + g('paidL'), carried_refunds_paid=g('carried_paid'), refunds_paid_by_government=draw, costs_paid=g('cost_paid'), government_grant=g('gov_grant'),
                 replacement_paid=g('repl_paid'), release=g('release'), cap_cut=g('cap_cut') if 'cap_cut' in f else z, rebate=g('rebate') if 'rebate' in f else z, government_claim_repaid=rep,
                 planned_draw_implied=planned, closing_stock=stock, government_claim_outstanding=debt)
    return {k: pct(v).mean(axis=1) for k, v in names.items()}, ident


def extract(c, raw, hk, ctx0, th2, full=True):
    """The (T, P) series of the fan and the (P,) completion times of the six and the nine (NaN: never within the run), as 334c's dry run; S1 adds the borrowing series (the backstop's draw and the government's claim, % of GDP), M17 by income decile,
    M2 in life and with death by band and window, and the fund's flows with their identities."""
    r, f, fl, base = raw.r, raw.r['fund'], raw.fl, raw.base
    gdp, names = np.asarray(r['gdp']), list(hk.names)
    k = len(fl['wt']) // len(base.labels)
    hw = np.tile(base.households_k, k)
    hw = hw / hw.sum()
    wdt = 1e6 * bd._net(fl, True) * np.tile(base.adults_k / base.households_k, k)[None, :, None] / fl['idx'][:, None, :]
    inc = np.asarray(raw.inc, float)                                                                                                                  # the run's own incidence: the six, or the nine rescaled to the household bill (354c)
    K = inc.shape[0]
    T, P = wdt.shape[0], wdt.shape[2]
    ph = np.broadcast_to(np.asarray(PD.th.ladder(c['thr'])[raw.thr['k']] if raw.thr else PD.th.phase(T, c['thr']), float).reshape(T, -1), (T, P))      # 317c's phase of each year and path
    flag = fl['w0'] >= base.w_min * fl['idx'][:, None, :] * ph[:, None, :]                                                                           # 303c's payer flag of each year
    sl = list(range(0, P, SLICE))
    parts = [su.bloc(hk.PHI[:, :K, a:a + SLICE], inc, base.income_deciles['total_tax'], base.income_deciles['gross_income'], wdt[:, :, a:a + SLICE], hw, flag[:, :, a:a + SLICE]) for a in sl]
    b = {key: np.concatenate([q[key] for q in parts], axis=1) for key in ('share', 'half', 'maj50', 'payer')}
    burd = [su.burden(hk.PHI[:, :K, a:a + SLICE], inc, base.income_deciles['gross_income'], wdt[:, :, a:a + SLICE], hw, flag[:, :, a:a + SLICE]) for a in sl] if full else []
    m17 = {key: np.concatenate([q[key] for q in burd], axis=0) for key in ('peak', 'cum', 'before', 'never_pos', 'never', 'payers')} if full else None                   # (P, 10)
    unpaid, unmet = 100.0 * np.asarray(f['unpaid']) / gdp, 100.0 * np.asarray(f['unmet']) / gdp
    draw, debt = 100.0 * np.asarray(f.get('gov_draw', np.zeros_like(gdp))) / gdp, 100.0 * np.asarray(f.get('gov_debt', np.zeros_like(gdp))) / gdp
    series = dict(six_share=hk.phi_group(names[:6]), nine_share=hk.phi_group(None), fund_pct_gdp=100.0 * np.asarray(f['stock']) / gdp, payer_share=b['payer'], net_wdt_pct_gdp=np.asarray(r['M1a']),
                  bloc=b['share'], half=b['half'], maj50=b['maj50'], refund_peak=np.maximum.accumulate(unpaid, axis=0), refund_total=np.cumsum(unpaid, axis=0), political_failure=np.cumsum(unmet, axis=0),
                  borrowing_pct_gdp=draw, borrowing_claim_pct_gdp=debt, borrowing_on=(draw > 1e-10).astype(float))
    done = lambda g: np.where((t := hk.time(1.0, g)) > 0, t, np.nan).astype(float)
    m2 = {}
    for lo, hi in WINDOWS if full else ():
        if lo > T:
            continue
        for reading, inlife in (('in life', True), ('with death', False)):
            for band, v in bd.m2(fl, lo, min(hi, T), inlife=inlife).items():
                m2[(f'{lo}-{min(hi, T)}', reading, band)] = np.asarray(v, float)
    try:
        fw, ident = flows(f, r['rec'], gdp) if full else (None, None)
    except Exception as e:                                                                                                                              # reported in the run record, never hidden
        fw, ident = None, 'flows failed: ' + repr(e)[:200]
    return dict(series={key: np.asarray(v, np.float32 if not DRY else float) for key, v in series.items()}, times=dict(six=done(names[:6]), nine=done(None)), m17=m17, m2=m2, flows=fw, ident=ident, P=P)


def pooled(c, seeds, n, a=0):
    """One cell pooled over seeds: arrays stacked on the path axis. Returns (cell, x) or the reason a cell cannot be built."""
    parts, x = [], None
    for sd in seeds:
        raw, hk, ctx0, th2, x = run_cell(c, sd, a, a + n)
        parts.append(extract(c, raw, hk, ctx0, th2, full=False))
    return dict(series={k: np.concatenate([p['series'][k] for p in parts], axis=1) for k in parts[0]['series']}, times={k: np.concatenate([p['times'][k] for p in parts]) for k in ('six', 'nine')}), x


def aggregates(s, t):
    """The per-path aggregates the headline table reads (shares of paths, not quantiles)."""
    T, out = s['six_share'].shape[0], {}
    for g in ('six', 'nine'):
        tt = t[g]
        done = tt[np.isfinite(tt)]
        out[g] = dict(by_year={str(y): float((s[f'{g}_share'][y - 1] >= 1.0 - TOL).mean()) for y in DONE_YEARS if y <= T}, median=float(np.median(done)) if done.size else None,
                      p10=float(np.percentile(done, 10)) if done.size else None, p90=float(np.percentile(done, 90)) if done.size else None, never=float(1 - done.size / tt.size))
    out['refund'] = dict(paths_with_unpaid=float((s['refund_peak'][-1] > TOL).mean()), total_median=float(np.median(s['refund_total'][-1])), peak_median=float(np.median(s['refund_peak'][-1])),
                         peak_max=float(s['refund_peak'][-1].max()))
    out['political_failure_share'] = float((s['political_failure'][-1] > TOL).mean())
    d, debt, on = s['borrowing_pct_gdp'], s['borrowing_claim_pct_gdp'], s['borrowing_on']
    hit = on.max(axis=0) > 0
    stat = lambda v: None if not np.asarray(v).size else dict(p10=float(np.percentile(v, 10)), median=float(np.median(v)), p90=float(np.percentile(v, 90)), worst=float(np.max(v)))
    out['borrowing'] = dict(paths_with_draw=float(hit.mean()), share_by_year={str(y): float(on[y - 1].mean()) for y in DONE_YEARS if y <= T}, peak_year_pct_gdp=stat(d.max(axis=0)[hit]), total_pct_gdp_years=stat(d.sum(axis=0)[hit]),
                            peak_claim_pct_gdp=stat(debt.max(axis=0)[hit]), repaid_by_horizon_share_of_hit=float(((debt[-1] <= 1e-9) & hit).sum() / max(int(hit.sum()), 1)), paths_peak_above_3_5=float((d.max(axis=0) > 3.5).mean()),
                            note='borrowing the backstop would need to cover refund failures; never revenue; 3.5% of GDP is the debt interest bill')
    out['by_decade'] = {str(10 * d): dict(payer_share=float(np.nanmean(s['payer_share'][10 * d - 10:10 * d])), net_wdt_pct_gdp=float(np.nanmean(s['net_wdt_pct_gdp'][10 * d - 10:10 * d])),
                                          bloc=float(np.nanmean(s['bloc'][10 * d - 10:10 * d])), half=float(np.nanmean(s['half'][10 * d - 10:10 * d])), maj50=float(np.nanmean(s['maj50'][10 * d - 10:10 * d])))
                        for d in range(1, T // 10 + 1)}
    return out


def cube_row(c, label, end_label):
    cl, x = pooled(c, SEEDS, CELL_N)
    s = cl['series']
    t6 = cl['times']['six']
    return dict(situation=c['sit'], x=round(x, 6), levy=c['levy'], end_threshold=end_label, gap=label, six_median_time=float(np.nanmedian(t6)) if np.isfinite(t6).any() else float('nan'),
                nine_never_share=float(np.isnan(cl['times']['nine']).mean()), promise_severity=float(s['refund_total'][-1].mean()), fund_failure=float((s['refund_peak'][-1] > TOL).mean()))


def add_axes(path, x, levy, extra=()):
    """Append the columns x and levy to a contract CSV written by the writer (the writer's columns keep their place; `read` checks columns by name), and add `extra` rows (already in the file's own columns)."""
    rows = list(csv.reader(open(path, encoding='utf-8', newline='')))
    hdr, body = rows[0], rows[1:] + [list(r) for r in extra]
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(hdr + ['x', 'levy'])
        w.writerows([r + [format(x, 'g'), levy] for r in body])


def ribbon_extra(meta, sit, lever, value, series):
    """The borrowing share (paths with a draw to date) and the peak borrowing (% of GDP a year, to date) across a ribbon cell, as ribbons.csv rows, at the contract's years."""
    sg = fr.sign_of(value)
    head = [meta['run'], meta['brief'], meta['commit'], sit, lever, value, sg]
    rows = []
    d, on = series['borrowing_pct_gdp'], series['borrowing_on']
    T = d.shape[0]
    share, peak = np.maximum.accumulate(on, axis=0).mean(axis=1), np.maximum.accumulate(d, axis=0)
    q = fr.quantiles(peak)
    for y in fr.RIBBON_YEARS:
        if y <= T:
            rows.append([*head, 'borrowing_share', y, *(fr.num(share[y - 1], False),) * 3, 'share of paths with a draw to date; one value, not a range across paths'])
            rows.append([*head, 'borrowing_peak_pct_gdp', y, *(fr.num(v, False) for v in q[y - 1]), fr.RIBBON_LABEL])
    return rows


def job(item):
    kind, idx, payload = item
    t0 = time.time()
    try:
        if kind == 'point':
            sit, x, lev, a, n = payload
            c = cell(sit, x=x, levy=lev)
            raw, hk, ctx0, th2, _ = run_cell(c, SEEDS[0], a, a + n)
            res = dict(extract(c, raw, hk, ctx0, th2), x=x, sit=sit, levy=lev, a=a)
        elif kind == 'ribbon':
            c, lever, value = payload
            cl, x = pooled(c, SEEDS, CELL_N)
            d = Path(ARGS.out) / 'frag' / f'{idx:05d}'
            fr.write_ribbons(d, META, [dict(situation=c['sit'], lever=lever, value=value, **cl)])
            add_axes(d / 'ribbons.csv', x, c['levy'], ribbon_extra(META, c['sit'], lever, value, cl['series']))
            res = x
        else:
            c, label, end_label = payload
            res = cube_row(c, label, end_label)
    except Exception as e:                                       # a cell the model cannot build is reported with its reason, not hidden
        print('FAILED', kind, idx, repr(e)[:300], flush=True)
        return kind, idx, None, repr(e)[:300]
    print('done', kind, idx, f'{time.time() - t0:.0f} s', flush=True)
    return kind, idx, res, None


def commit():
    return subprocess.run(['git', 'rev-parse', '--short=8', 'HEAD'], capture_output=True, text=True).stdout.strip()


META = dict(run=ARGS.run or ('dry-run' if DRY else 'headline'), brief='288c', commit=commit(), seeds=len(SEEDS))


def ribbon_jobs():
    jobs = []
    for sit in SITS:
        for sw_ in SWEEPS:
            vals = ((sw_['vals'][0], sw_['vals'][-1]) if len(sw_['vals']) > 1 else sw_['vals']) if DRY else sw_['vals']
            for v in vals:
                jobs.append((sit, sw_, v))
    return jobs


def point_coordinates(fin, grid_n):
    """point.json: the labelled reference, each coordinate with lever, value, kind and source. The pace x and the levy are council parameters (a grid), not choices."""
    return [dict(lever=f'situation {s}', value=s, kind='environment', source='255c, 268c: (a) 1.1% growth, net financial and pension; (b) 2.1%, all four classes; the band, (b) central by the author') for s in SITS] + [
        dict(lever='pace x (reference)', value=REF_X, kind='policy', source='council parameter swept at ' + ', '.join(f'{v:g}' for v in XS) + ' (author 2026-12-10/11, 359c); the reference is a label, nothing is chosen; the old 268c x (23.7 a, 49.4 b) is a ribbon row'),
        dict(lever='corporate levy (reference)', value='tranche, net 1% of GDP (N1)', kind='policy', source='council parameter: N1 to N3 swept, constant 2.82% a comparator (author 2026-12-11); the reference is a label'),
        dict(lever='end threshold, GBP an adult', value=PD.END_GBP, kind='policy', source='choice: 0.5 of median house price per adult, I-D4b'), dict(lever='threshold path', value='fixed', kind='policy', source='choice; descents are ribbon values'),
        dict(lever='fund cost rule', value='government, grant 1 for 20 years, cooperation on', kind='policy', source='choice (author 2026-12-08, 304c)'),
        dict(lever='opening short reserve, % of year-1 GDP', value=0.5, kind='policy', source='choice; precedents 0.2 to 1.8% (OA-20261208-10); confirmed 2026-12-08'),
        dict(lever='fund design', value='A2, s 6, cap flag off', kind='policy', source='labelled choice (349c, 350c: the cap flag on fails the promise and empties the fund); register I-D8d, I-D8f, I-D8s'),
        dict(lever='fund_cap and l_bound', value='off', kind='policy', source='choice; swept in ribbons (336c, 349c); the replace rows are unlabelled until 360c'),
        dict(lever='promise_regime', value='backstop, unlimited', kind='policy', source='author 2026-12-10 (339c): the government borrowing a failure needs is reported, never counted as revenue'),
        dict(lever='pace_carry', value='off', kind='policy', source='choice (author); one labelled ribbon row'),
        dict(lever='line_growth', value='cohort', kind='judgement', source='338c: a line keeps its place in the wealth distribution; persons is a ribbon row'),
        dict(lever='line_anchor', value='external: GDP index plus 1.1 (a) or 2.1 (b) points', kind='judgement', source='341c: the evidence rate; a scenario, not a forecast; arm is a ribbon row'),
        dict(lever='incidence_scope', value='nine, rescaled to the household tax bill (one factor)', kind='judgement', source='354c; ledger N1; six is a ribbon row'),
        dict(lever='incidence', value='proportional', kind='environment', source='fallback for income tax, NICs and VAT (315c, ledger N7); etb is a ribbon row'),
        dict(lever='effects E1 to S1d, e', value=0, kind='effect', source='assumed: zero is the evidence-backed value (e = 1)'),
        dict(lever='asset returns', value='JST bootstrap', kind='environment', source='I-D1a to I-D1g'), dict(lever='crash scenario', value='none', kind='environment', source='choice'),
        dict(lever='horizon, paths', value=f'{H} years, {POINT_N} paths in chunks of {CHUNK} (grid cases {grid_n})', kind='judgement', source='the brief' if fin else 'dry run: not the 300 years and 10,000 paths of 288c')]


REGISTER_IDS = {'pace x (reference)': (), 'end threshold, GBP an adult': ('I-D4b',), 'fund design': ('I-D8d', 'I-D8f', 'I-D8s'), 'fund_cap and l_bound': ('I-D8n',), 'opening short reserve, % of year-1 GDP': (), 'incidence': ('I-H9a',)}


def wcsv(path, header, rows):
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)


def main():
    t0 = time.time()
    out = Path(ARGS.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / 'frag').mkdir(exist_ok=True)
    fin = not DRY
    grid_n = POINT_N if DRY else (ARGS.grid_paths or POINT_N)
    jobs, cases = [], [(sit, x, lev) for sit in SITS for x in XS for lev in LEVIES]
    for sit, x, lev in cases:
        n_case = POINT_N if (x == REF_X and lev == REF_LEVY) else grid_n
        for a in range(0, n_case, CHUNK):
            jobs.append(('point', len(jobs), (sit, x, lev, a, min(CHUNK, n_case - a))))
    n_point = len(jobs)
    rib = []
    for sit, sw_, v in ribbon_jobs():
        c = sw_['fn'](v)(cell(sit))
        try:
            ef.setting(c['eff'])                                   # a size outside its range (333c not merged: the negative side of T1, S1, S1d) is a skipped cell
        except ValueError as e:
            rib.append(dict(situation=sit, lever=sw_['lever'], value=v, skipped=str(e)[:160]))
            continue
        RIBMAP[len(jobs)] = (sit, sw_['lever'], v)
        jobs.append(('ribbon', len(jobs), (c, sw_['lever'], v)))
        rib.append(None)
    for sit in SITS:
        for name, vals, why in NOT_WIRED:
            rib.append(dict(situation=sit, lever=name, value=vals[0], skipped=why))
    ends = (150_000.0, 300_000.0) if DRY else (75_000.0, 150_000.0, 300_000.0)
    gaps = [('a', 'a', {}), ('b', 'b', {}), ('a', 'a+B1 1.0', dict(eff={'effect_base_pts': 1.0})), ('a', 'a+e 0.8', dict(eff={'effect_spend_elast': 0.8}))]
    for lev in LEVIES:
        for end in ends:
            for xv in XS:
                for sit, label, kw in (gaps[:2] if (DRY or lev != REF_LEVY) else gaps):
                    jobs.append(('cube', len(jobs), (cell(sit, end=end, x=xv, levy=lev, **kw), label, 'fixed' if end == 150_000.0 else f'{end:.0f}')))
    print(f'288c {ARGS.mode}: {len(jobs)} jobs ({n_point} point chunks in {len(cases)} grid cases), horizon {H}, point {POINT_N} paths in chunks of {CHUNK}, grid cases {grid_n}, cells {CELL_N} paths x {len(SEEDS)} seeds, commit {META["commit"]}', flush=True)
    if ARGS.workers > 1:
        with mp.get_context('fork').Pool(ARGS.workers) as pool:
            res = list(pool.imap_unordered(job, jobs, chunksize=1))
    else:
        res = [job(j) for j in jobs]
    res.sort(key=lambda r: (r[0], r[1]))
    failed = {f'{k} {i}': e for k, i, v, e in res if e}
    rib += [dict(situation=RIBMAP[i][0], lever=RIBMAP[i][1], value=RIBMAP[i][2], skipped='the model could not build the cell: ' + e[:120]) for k, i, v, e in res if e and k == 'ribbon']
    if failed and any(k.startswith('point') for k in failed):
        print('point failed', failed, flush=True)
        sys.exit(1)
    byc = {}
    for k, i, v, e in res:
        if k == 'point' and v is not None:
            byc.setdefault((v['sit'], v['x'], v['levy']), []).append((v['a'], v))
    fan_rows, head, m17rows, m2rows, flowrows, idents, direct = [], {}, [], [], [], {}, {}
    lab = lambda **kw: dict(kw)
    M17 = (('peak', 'peak_burden_gbp'), ('cum', 'cum_burden_years_of_income'), ('before', 'years_in_burden_before_positive'), ('never_pos', 'never_positive_share'), ('never', 'never_in_burden_share'), ('payers', 'payer_households_share'))
    for (sit, x, lev), items in sorted(byc.items()):
        pts = [v for _, v in sorted(items, key=lambda t: t[0])]
        ser = {kk: np.concatenate([p['series'][kk] for p in pts], axis=1) for kk in pts[0]['series']}
        times = {kk: np.concatenate([p['times'][kk] for p in pts]) for kk in ('six', 'nine')}
        key = f'{sit}|{x:g}|{lev}'
        head[key] = aggregates(ser, times)
        xs_ = format(x, 'g')
        tmp = out / 'tmpfan'
        fr.write_fan(tmp, META, {sit: ser}, final=fin)
        rows = list(csv.reader(open(tmp / 'fan.csv', encoding='utf-8', newline='')))
        hdr_fan = rows[0]
        fan_rows += [r + [xs_, lev] for r in rows[1:]]
        base_ = [META['run'], META['brief'], META['commit'], sit]
        for kk in ('borrowing_pct_gdp', 'borrowing_claim_pct_gdp'):
            q = fr.quantiles(ser[kk])
            fan_rows += [[*base_, str(t + 1), kk, *(fr.num(v, False) for v in q[t]), fr.FAN_LABEL, xs_, lev] for t in range(len(q))]
        share = np.maximum.accumulate(ser['borrowing_on'], axis=0).mean(axis=1)
        fan_rows += [[*base_, str(t + 1), 'borrowing_share', *(fr.num(share[t], False),) * 3, 'share of paths with a draw to date; one value, not a range across paths', xs_, lev] for t in range(len(share))]
        m17 = {kk: np.concatenate([p['m17'][kk] for p in pts], axis=0) for kk in pts[0]['m17']}
        for kk, name in M17:
            q = fr.quantiles(m17[kk].T)
            m17rows += [[*base_[:3], sit, xs_, lev, d + 1, name, *(fr.num(v, False) for v in q[d]), 'across payer lines of the paths; deciles of income'] for d in range(q.shape[0])]
        for kk in pts[0]['m2']:
            v = np.concatenate([p['m2'][kk] for p in pts])
            q = np.nanpercentile(v, (10, 50, 90)) if np.isfinite(v).any() else (np.nan,) * 3
            m2rows += [[*base_[:3], sit, xs_, lev, kk[0], kk[2], kk[1], *(fr.num(z, False) for z in q), 'M2, percent of wealth a year, across paths; in life and with death are two readings, never shown unlabelled']]
        if all(isinstance(p['flows'], dict) for p in pts):
            w = np.array([p['P'] for p in pts], float)
            for name in pts[0]['flows']:
                vv = sum(wi * p['flows'][name] for wi, p in zip(w, pts)) / w.sum()
                flowrows += [[*base_[:3], sit, xs_, lev, t + 1, name, fr.num(vv[t], False)] for t in range(len(vv))]
            idents[key] = {kk: max(p['ident'][kk] for p in pts) for kk in pts[0]['ident']}
        else:
            idents[key] = next(p['ident'] for p in pts if not isinstance(p['flows'], dict))
        if DRY and x == REF_X and lev == REF_LEVY and len(pts) > 1:       # dry equals a direct run: the chunked case against one call on the same paths
            c = cell(sit, x=x, levy=lev)
            raw, hk, ctx0, th2, _ = run_cell(c, SEEDS[0], 0, POINT_N)
            d_ = extract(c, raw, hk, ctx0, th2)
            direct[sit] = {kk: float(np.nanmax(np.abs(np.asarray(d_['series'][kk], float) - ser[kk]))) for kk in ('six_share', 'fund_pct_gdp', 'net_wdt_pct_gdp', 'borrowing_pct_gdp')}
        del ser, pts
    wcsv(out / 'fan.csv', hdr_fan + ['x', 'levy'], fan_rows)
    wcsv(out / 'm17.csv', ['run', 'brief', 'commit', 'situation', 'x', 'levy', 'decile', 'metric', 'p10', 'p50', 'p90', 'label'], m17rows)
    wcsv(out / 'm2_reading.csv', ['run', 'brief', 'commit', 'situation', 'x', 'levy', 'window', 'band', 'reading', 'p10', 'p50', 'p90', 'label'], m2rows)
    wcsv(out / 'flows.csv', ['run', 'brief', 'commit', 'situation', 'x', 'levy', 'year', 'flow', 'mean_pct_gdp'], flowrows)
    ref = {s_: head[f'{s_}|{REF_X:g}|{REF_LEVY}'] for s_ in SITS}
    coords = point_coordinates(fin, grid_n)
    fr.write_point(out, META, coords, final=fin)
    second = out / 'second'                                                  # the second point through the writer: the other end of the x grid at the reference levy
    fr.write_point(second, dict(META, run=META['run'] + '-second'), [dict(c, value=(XS[-1] if c['lever'] == 'pace x (reference)' else c['value'])) for c in coords], final=fin)
    regtext = Path('model-specs/inputs.md').read_text(encoding='utf-8') + Path('model-specs/lever-register.md').read_text(encoding='utf-8')
    json.dump(dict(META, note='value, class and source per coordinate; register: the register rows named and whether each is in model-specs/inputs.md or lever-register.md; reconciled with model-specs/hand-picked-point-draft.md by the guru at the audit',
                   coordinates=[dict(c, register=list(REGISTER_IDS.get(c['lever'], ())), register_found={i: (i in regtext) for i in REGISTER_IDS.get(c['lever'], ())}) for c in coords]), open(out / 'point_record.json', 'w'), indent=1, sort_keys=True)
    fr.write_levers(out, META, fr.register_rows(Path('model-specs/lever-register.md').read_text(encoding='utf-8')), final=fin)
    cube = sorted([r[2] for r in res if r[0] == 'cube' and r[2] is not None], key=lambda c: (c['situation'], c['levy'], str(c['end_threshold']), c['gap'], c['x']))
    fr.write_cube(out, META, cube, final=fin)
    rows = list(csv.reader(open(out / 'cube.csv', encoding='utf-8', newline='')))
    wcsv(out / 'cube.csv', rows[0] + ['levy'], [r + [c['levy']] for r, c in zip(rows[1:], cube)])
    frag = sorted((out / 'frag').glob('*/ribbons.csv'))
    (out / 'skip').mkdir(exist_ok=True)
    if any(r for r in rib if r):
        fr.write_ribbons(out / 'skip', META, [r for r in rib if r], effects=(), final=fin)
        add_axes(out / 'skip' / 'ribbons.csv', REF_X, REF_LEVY)
        frag.append(out / 'skip' / 'ribbons.csv')
    lines = [ln for f in frag for ln in f.read_text(encoding='utf-8').splitlines(True)[1:]]
    header = frag[0].read_text(encoding='utf-8').splitlines(True)[0]
    (out / 'ribbons.csv').write_text(header + ''.join(lines), encoding='utf-8', newline='')
    seen = {}
    for ln in lines:
        cols = next(csv.reader([ln]))
        seen.setdefault(cols[4], set()).add(cols[6])
    lost = [e for e in EFFECT_NAMES if not ({'-', '+'} <= seen.get(e, set()))]
    bad_ident = {k: v for k, v in idents.items() if isinstance(v, str) or any(v[n] > 1e-6 for n in v)}
    json.dump(dict(META, mode=ARGS.mode, horizon=H, x={s_: REF_X for s_ in SITS}, paths=POINT_N, grid_paths=grid_n, chunk=CHUNK, seeds=list(SEEDS), done_years=list(DONE_YEARS), point=ref, grid=head, reference=dict(x=REF_X, levy=REF_LEVY), xs=list(XS), levies=list(LEVIES),
                   failed=failed, effect_levers_without_both_signs=lost), open(out / 'headline.json', 'w'), indent=1, sort_keys=True)
    files = ('point.json', 'point_record.json', 'fan.csv', 'ribbons.csv', 'cube.csv', 'levers.csv', 'm17.csv', 'm2_reading.csv', 'flows.csv', 'headline.json')
    got = fr.read(out, ('point.json', 'fan.csv', 'ribbons.csv', 'cube.csv', 'levers.csv'))
    got2 = fr.read(second, ('point.json',))
    readback = {n: sum(1 for _ in csv.DictReader(open(out / n, encoding='utf-8'))) for n in ('m17.csv', 'm2_reading.csv', 'flows.csv')}                  # row counts: an empty file is a failure, reported below
    axes_ok = all({'x', 'levy'} <= set(csv.DictReader(open(out / n, encoding='utf-8')).fieldnames) for n in ('fan.csv', 'ribbons.csv', 'cube.csv'))
    ok_direct = all(v < 1e-6 for d in direct.values() for v in d.values()) if DRY else None
    acceptance = dict(flow_identities_failed=bad_ident, flow_identity_cases=len(idents), second_point_read_back=bool(got2['point.json']['coordinates']), contract_files_read_back=sorted(got), extra_files_rows=readback, identities=idents,
                      axes_x_and_levy_in_fan_ribbons_cube=axes_ok, dry_equals_direct_max_abs_diff=direct if DRY else 'not run in the full mode', dry_equals_direct=ok_direct)
    info = dict(META, mode=ARGS.mode, chunk=CHUNK, workers=ARGS.workers, wall_s=round(time.time() - t0), jobs=len(jobs), rows={n: len(v) for n, v in got.items() if n != 'point.json'}, acceptance=acceptance,
                gaps={k: not v for k, v in GAPS.items()}, skipped=sorted({r['lever'] for r in rib if r}), sha256={f: hashlib.sha256((out / f).read_bytes()).hexdigest() for f in files},
                ledger_rows_that_move_numbers=dict(N1='the nine rescaled to the household tax bill (incidence_scope nine)', N4='line_anchor external', N5='line_growth cohort', N7='incidence proportional fallback', N9='the point choices: opening reserve, descent start, running cost years'),
                ledger_note='N10 on are in PR 133 (assumptions-ledger.md); ids here are the seed rows')
    json.dump(info, open(out / 'run-info.json', 'w'), indent=1)
    import shutil
    shutil.rmtree(out / 'frag'), shutil.rmtree(out / 'skip'), shutil.rmtree(out / 'tmpfan', ignore_errors=True)
    print(json.dumps({k: info[k] for k in ('mode', 'jobs', 'rows', 'skipped', 'wall_s', 'acceptance')}, default=str), flush=True)
    if failed:
        print('FAILED cells (reported, not hidden):', failed, flush=True)
    print('lost effect signs:', lost, flush=True)
    bad = lost or bad_ident or not axes_ok or (DRY and not ok_direct) or not all(readback.values())
    sys.exit(0 if not bad else 1)


if __name__ == '__main__':
    main()

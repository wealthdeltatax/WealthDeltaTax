"""288c S1 (S0 below): the headline run, driver. S1 settings (author 2026-12-10/11): household arm with `line_growth: cohort` and `line_anchor: external` (the GDP index plus 1.1% a, 2.1% b), promise regime `backstop` unlimited (the borrowing is a series), the nine taxes in the non-payer saving (`incidence_scope: nine`), the fund on A2 at s 6 with the cap flag off (a labelled choice, 349c and 350c), the tranche levy N 1, 2, 3 with the constant 2.82% a comparator. The pace x (5, 10, 20, 30) and the levy are council parameters, a grid: every grid case is a full point run (fan, headline aggregates, M17, M2 in life and with death, the flows and their identities); the lever ribbons run one at a time around the labelled reference (x 10, N 1), with x and the levy their own ribbons. x and levy are columns of fan.csv, ribbons.csv and cube.csv (appended: the contract columns keep their place). S0 text follows. ANALYSIS ONLY: nothing under `model/` changes; `model/model_v3/out/final_run.py` writes the five files, this driver runs the model.
The whole run is one command (Actions only, never by hand):
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/292c-headline/run.py --mode full --workers N --out DIR [--chunk 1000|5000]     (--mode dry: 50 paths, 30 years, one seed, two values a lever: the S0 proof)
`--mode` has no default and `full` refuses to start unless `--confirm-full 288c` is given: a mistyped command cannot start the 10,000-path run.
The point (the grounded case, model-specs/hand-picked-point-draft.md): the 268c council, tranche levy net 1% of GDP (N1), x solved for it (293c), end threshold GBP 150,000 fixed, fund cost rule `government`
(grant 1 of the running cost for 20 years, cooperation on), opening short reserve 0.5% of year-1 GDP, no promise floor, no fund cap, `pace_carry` on (author 2026-12-11, as 350c and 359c; one ribbon row carry off), every effect 0, incidence `proportional`, scenario none.
Point: 10,000 paths of seed 20261118 in chunks (`--chunk`, 1,000 by default; 5,000 is the byte-identity comparison), 300 years, both situations. Ribbons and cube: 1,000 paths a cell pooled over seeds 20261118, 20261125, 20261201.
Each lever is swept one at a time on both sides where it has two; a lever whose wiring is not merged or not built in a study driver is written as a skipped cell with its reason (a labelled gap, never a silent default).
Levers read from the merged model by name: `line_growth` (338c) and `promise_regime` (339c) are looked up in levers.json; when absent the point records the gap.
Outputs: point.json fan.csv ribbons.csv cube.csv levers.csv (the contract), headline.json (the per-path aggregates the table reads), run-info.json (chunking, wall time, digests; not compared across chunkings)."""
import sys, os, re, csv, json, shutil, time, hashlib, argparse, importlib.util, subprocess, multiprocessing as mp
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, 'model')
ap = argparse.ArgumentParser()
ap.add_argument('--mode', choices=('dry', 'full'), required=True)
ap.add_argument('--confirm-full', default='')
ap.add_argument('--workers', type=int, default=1)
ap.add_argument('--chunk', type=int, default=None, help='paths a point chunk (default 1000; the dry run 25)')
ap.add_argument('--run', default='')
ap.add_argument('--grid-paths', type=int, default=0, help='paths of each grid case other than the reference (x 10, N1); 0: the same as the reference')
ap.add_argument('--out', default='out')
ap.add_argument('--part', type=int, default=0, help='this process runs the units assigned to this part (0 to parts - 1); the units are whole grid cases and whole ribbon or cube cells')
ap.add_argument('--parts', type=int, default=1, help='the number of parts the run is split into (one Actions job each; 355-minute cap)')
ap.add_argument('--merge', default='', help='a folder of part folders (each with part.json): merge them into --out and run the acceptance checks')
ap.add_argument('--repro', action='store_true', help='the reproduction check of 359c: only the first chunk (1,000 paths) of the reference case (x 10, N1), both situations; prints and writes repro.json; no contract files')
ap.add_argument('--selected', default=None, help='342c: a JSON file of selected effect values (project/tools/check_selected_effects.py writes it from the sheet): only the reference point, both situations, with those effects; writes selected/ and selected_vs_grounded.csv')
ap.add_argument('--tree', default='selected', help='342c: the output folder of the second point (selected_up, selected_adverse)')
ap.add_argument('--grounded-axes', default=None, help='342c: the folder of the 382c tables (definitions_a.csv, definitions_b.csv) holding the grounded tier shares')
ap.add_argument('--grounded', default=None, help='342c: the grounded run`s headline.json to compare the selected point with')
ap.add_argument('--suite', default='288c', choices=('288c', 'run9'), help='288c: run 8\'s grid and ribbons and cube (default; every other driver that imports this file gets it); run9 (392c): the pace axis to x 70 and the labelled arms (council, threshold, descents, 391c, 397c); the arms run through results/292c-headline/arms9.py')
ap.add_argument('--arm-cells', default='', help='392c rerun of named arm cells only (suite run9): `arm:sit:shape` (shape is the 397c shape id; leave empty after the second colon for every cell of the arm), several separated by commas; runs those arm jobs as one part, writes arm_rows.json and part.json, no merge')
ap.add_argument('--plan', action='store_true', help='print the full run plan (counts, weights, estimated minutes a part) and stop; no model is run')
ARGS = ap.parse_args()
if ARGS.workers < 0:                                                                                                                 # -1: one core fewer than the machine has, so the runner's own agent is not starved
    ARGS.workers = max(1, (os.cpu_count() or 2) + ARGS.workers)
if ARGS.mode == 'full' and ARGS.confirm_full != ('392c' if ARGS.suite == 'run9' else '288c'):
    sys.exit('refused: --mode full starts the 10,000-path headline run; pass --confirm-full 288c (the guru releases it when 319c, 338c and 339c are merged)')
DRY = ARGS.mode == 'dry'
_argv = sys.argv
sys.argv = ['x', '--workers', '1']                       # 310c's driver parses its own arguments at import; its stages sit under __main__ and do not run
_s = importlib.util.spec_from_file_location('pc310', 'results/310c-promise-constraint/run.py')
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
if ARGS.suite == 'run9':
    _a = importlib.util.spec_from_file_location('arms9', 'results/292c-headline/arms9.py')
    AR = importlib.util.module_from_spec(_a)
    sys.modules['arms9'] = AR
    _a.loader.exec_module(AR)
    AR.install(sys.modules[__name__])                        # the proactive council's control on the council classes: inert in a cell without it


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
CHUNK = ARGS.chunk or (25 if DRY else 1000)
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
SELECTED = json.load(open(ARGS.selected, encoding='utf-8')) if ARGS.selected else None
BASE = dict(levy=REF_LEVY, x=REF_X, end=PD.END_GBP, thr=None, gov=GOV_POINT, seed_pct=0.5, promise=None, regime=BACKSTOP, fcap=None, lb=None, fund=FUND, lines='cohort', anchor='external', scope='nine', eff=dict(SELECTED['effects']) if SELECTED else {}, carry=True, adv='none', incidence='proportional')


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
    lv('pace_carry', 'policy', 'on', ('off',), '312c, 350c', 'choice (author 2026-12-11: on for the grid and the point; the off row is the one comparison)', lambda v: lambda c: dict(c, carry=False), 'on, off'),
    lv('fund_cap (multiple of L*, release to faster cuts) [cap fails at every setting tested (361c)]', 'policy', 'off', (1.0, 2.0, 3.0, 5.0), '336c, 350c', 'choice; no precedent for a hard cap; the replace rows are labelled "cap fails at every setting tested (361c)" (360c; the fix is brief 361c, held until after the first run) reads', lambda v: lambda c: dict(c, fcap=dict(multiple=float(v), use='replace')), 'off, 1 to 5'),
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
        object.__setattr__(ctx, 'rate', c.get('rate'))                                                  # 399c's rate control: None is the default, off (the run 8 cells are unchanged)
        th2 = lt.theta_for(spec, th)
        council = dict(cs.COUNCIL, **({'carry': True} if c['carry'] else {}))
        with PD.seeded(c['seed_pct']):
            raw = cs.ct.core(ctx, th2, gr[:H, a:b], gd[:H, a:b], x, rows=H, council=council, adv=None if c['adv'] == 'none' else c['adv'], spec=dict(cs.sw.SPEC, ratio=PD.RATIO(c['end'])))
        return raw, ct.HOOK[0], ctx0, th2, x
    finally:
        _Rows.EXTRA = {}
        object.__setattr__(ctx0, 'lines', 'persons')


FLOW_SCALE = 80                                                                                 # a flow is summed as an integer count of 2^-80 (exact for any float64 above 1e-24, far below the 12 printed digits)


def exact_totals(a):
    """380c: per-year totals over the paths of a (T, P) array as exact Python integers (units of 2^-80), so the mean over any chunking of the same paths is the same number: integer addition has no order. ``None`` marks non-finite input."""
    y = np.ldexp(np.asarray(a, float), FLOW_SCALE)                                               # exact: a multiplication by a power of two
    if not np.isfinite(y).all():
        raise ValueError('a flow is not finite')
    return [sum(map(int, row)) for row in y.tolist()]


def flows(f, gdp, m1a, m1b, seed_pct):
    """The fund's per-year flows in % of GDP, their means over the paths, and the identities (max absolute residual, % of GDP; 0 is exact): refunds (due = paid by S, by L, by the government, unpaid), the government's claim (debt in = debt before + draw -
    repaid) and costs (due less grant plus the unpaid before = paid, claimed from the government, unpaid after). The year's gross receipts are not returned by the model, but are M1a and M1b (net WDT and the levy, % of GDP) plus the gross refund claim
    (`due` less last year's carried unpaid). The stock identity then closes up to one unknown, the CASH part of the planned draw (`pp` in `waterfall_fund`: only its L part, `dL_plan`, is recorded). It is solved for and bounded, not proved: the
    implied planned draw must be at least zero and at least its recorded L part, and `planned_draw_implied` is a series of the output. Proving the stock needs the model to record `pp` (one more key; out of scope here, a suggestion)."""
    g = lambda k: np.asarray(f[k], float)
    pct = lambda v: 100.0 * np.asarray(v, float) / gdp
    z = np.zeros_like(gdp)
    shift = lambda v: np.vstack([np.zeros((1, v.shape[1])), v[:-1]])
    stock, rr = g('stock'), g('rr')
    prev = shift(stock)
    prev0 = prev.copy()
    prev0[0] = seed_pct / 100.0 * gdp[0]                                                        # year 1 opens with the reserve: `seed_pct` % of year-1 GDP (recovered from the solved identity to 1e-15 in 288c S1)
    ret = rr * prev
    draw, rep = (g(k) if k in f else z for k in ('gov_draw', 'gov_repaid'))
    debt = g('gov_debt') if 'gov_debt' in f else z
    refund_resid = g('due') - (g('paidS') + g('paidL') + draw + g('unpaid'))              # `due` is the claim plus the carried unpaid; `unpaid` is U1 after the backstop (before the carried payment)
    debt_resid = debt - (shift(debt) + draw - rep)
    cost_resid = (g('cost_due') - g('gov_grant') + shift(g('cost_unpaid'))) - (g('cost_paid') + g('gov_claim') + g('cost_unpaid'))
    carried_prev = shift(g('unpaid') - g('carried_paid'))                                   # U after the carried payment, the next year's opening carried unpaid
    refc = g('due') - carried_prev
    rec = (np.asarray(m1a, float) + np.asarray(m1b, float)) / 100.0 * gdp + refc
    leave = (g('release') + rep) if bool(f['cap_on']) else (g('extra_used') + rep)
    cutrb = g('cap_cut') + g('rebate') if 'cap_cut' in f else z
    planned = ret + rec - (g('paidS') + g('paidL')) - g('carried_paid') - g('cost_paid') - g('repl_paid') - leave - cutrb - (stock - prev)
    pl = pct(planned)
    exact = 'dC_plan' in f                                                                   # 288c S1b: the model now records the cash part of the planned draw (`dC_plan`, `pp`), so the stock identity is exact
    resid = (stock - prev0) - (rr * prev0 + rec - (g('paidS') + g('paidL')) - g('carried_paid') - g('cost_paid') - g('repl_paid') - leave - cutrb - (g('dC_plan') + g('dL_plan'))) if exact else None
    opening = -pl[0] / (1.0 + rr[0])                                                         # year 1 has no closing stock before it: what the identity leaves is the opening reserve and its year-1 return, which must be the run's `seed_pct` % of year-1 GDP
    ident = dict(refund=float(np.abs(pct(refund_resid)).max()), debt=float(np.abs(pct(debt_resid)).max()), cost=float(np.abs(pct(cost_resid)).max()), opening_reserve_vs_seed=float(np.abs(opening - seed_pct).max()),
                 planned_negative=float(np.maximum(-pl[1:], 0.0).max()), **(dict(stock=float(np.abs(pct(resid)).max())) if exact else {}), planned_below_recorded=float(np.maximum(pct(g('dL_plan') - planned)[1:], 0.0).max()))
    names = dict(receipts=rec, returns=ret, refunds_paid_by_fund=g('paidS') + g('paidL'), carried_refunds_paid=g('carried_paid'), refunds_paid_by_government=draw, costs_paid=g('cost_paid'), government_grant=g('gov_grant'),
                 replacement_paid=g('repl_paid'), release=g('release'), cap_cut=g('cap_cut') if 'cap_cut' in f else z, rebate=g('rebate') if 'rebate' in f else z, government_claim_repaid=rep,
                 planned_draw_implied=planned, planned_draw_recorded_L_part=g('dL_plan'), closing_stock=stock, government_claim_outstanding=debt)
    return {k: exact_totals(pct(v)) for k, v in names.items()}, ident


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
                  borrowing_pct_gdp=draw, borrowing_claim_pct_gdp=debt, borrowing_on=(draw > 1e-10).astype(float),
                  shortfall_pct_gdp=unmet, shortfall_gbp=np.asarray(f['unmet'], float), unpaid_pct_gdp=unpaid, unpaid_gbp=np.asarray(f['unpaid'], float))      # 288c S1b: the annual shortfall (the replaced revenue not raised) and the unpaid refund stock, per path and year (the model already holds both, as (T, P) arrays; only running scalars were kept)
    done = lambda g: np.where((t := hk.time(1.0, g)) > 0, t, np.nan).astype(float)
    Lf, Df = np.asarray(f['L'], float), np.asarray(f['D'], float)                                                                                    # 382c: runway = L at the start of the year over the structural gap (D less the cash paid), lowest from year 50
    gap_ = Df - (np.asarray(f['repl_paid'], float) - np.asarray(f['dL_repl'], float))
    with np.errstate(divide='ignore', invalid='ignore'):
        rw_ = np.minimum(np.where(100.0 * gap_ / gdp > 1e-9, np.vstack([np.zeros((1, Lf.shape[1])), Lf[:-1]]) / np.maximum(gap_, 1e-300), 999.0), 999.0)
    minrw50 = rw_[49:].min(axis=0) if rw_.shape[0] > 49 else np.full(rw_.shape[1], 999.0)
    m2 = {}
    for lo, hi in WINDOWS if full else ():
        if lo > T:
            continue
        for reading, inlife in (('in life', True), ('with death', False)):
            for band, v in bd.m2(fl, lo, min(hi, T), inlife=inlife).items():
                m2[(f'{lo}-{min(hi, T)}', reading, band)] = np.asarray(v, float)
            for band, v in bd.m2b(fl, lo, min(hi, T), inlife=inlife).items():                                                                           # 288c S1b: the net effective rate in % of income by wealth band (M2b mean, cash-flow)
                m2[(f'{lo}-{min(hi, T)}', reading + ', cash-flow, % of income', band)] = 100.0 * np.asarray(v['mean'], float)
    try:
        fw, ident = flows(f, gdp, r['M1a'], r['M1b'], c['seed_pct']) if full else (None, None)
    except Exception as e:                                                                                                                              # reported in the run record, never hidden
        fw, ident = None, 'flows failed: ' + repr(e)[:200]
    return dict(series={key: np.asarray(v, np.float32 if not DRY else float) for key, v in series.items()}, times=dict(six=done(names[:6]), nine=done(None), start=np.asarray(hk.start_year, float), minrw50=minrw50), m17=m17, m2=m2, flows=fw, ident=ident, P=P)


def pooled(c, seeds, n, a=0):
    """One cell pooled over seeds: arrays stacked on the path axis. Returns (cell, x) or the reason a cell cannot be built."""
    parts, x = [], None
    for sd in seeds:
        raw, hk, ctx0, th2, x = run_cell(c, sd, a, a + n)
        parts.append(extract(c, raw, hk, ctx0, th2, full=False))
    return dict(series={k: np.concatenate([p['series'][k] for p in parts], axis=1) for k in parts[0]['series']}, times={k: np.concatenate([p['times'][k] for p in parts]) for k in ('six', 'nine', 'start', 'minrw50')}), x


ACCEPTED_LIMITS = [
    'one seed for the point (10,000 paths), against three seeds for the ribbons and cube cells (author, first run)',
    'M5 and M8 are read in life, with the with-death reading beside (m2_reading.csv); never shown unlabelled',
    'the L/GDP explosion is reported plainly as a stress of the rule, not smoothed',
    '(b) year-300 wealth/GDP is a mechanical extrapolation of the model, not a forecast',
    'the replace and replace_safe fund_cap ribbon rows read "cap fails at every setting tested (361c)"',
    'the council is unreactive in this baseline (364c is the reactive council)',
    'severity covers the 32 grid and point cases; the ribbon and cube cells keep their contract columns',
    'completion times are calendar years from launch; years from the start of replacement (359c, 366c count) are beside them in headline.json from_start',
    'the government draw share is for the headline fund (A2 s 6, cap off, a labelled choice); 359c rows are the base fund A2 s 3 (361c: 5.5% base against 0.7% at A2 s 6, x 10, N1, a)']
GAP_TIERS = ((1e-9, 'above 1e-9, numerical, not material'), (0.01, 'above 0.01% of GDP'), (0.1, 'above 0.1% of GDP'))
FLAG_YEARS = (30, 50, 100, 300)


def _spell(pos):
    """Longest run of consecutive True years, per path (T, P) -> (P,)."""
    cur, best = np.zeros(pos.shape[1]), np.zeros(pos.shape[1])
    for row in pos:
        cur = (cur + 1.0) * row
        best = np.maximum(best, cur)
    return best


def severity(s):
    """288c S1b: how bad, not only how often. For the annual shortfall (replaced revenue not raised, % of GDP) and for the unpaid refund stock (% of GDP): the first-breach year (censored at the horizon), the maximum gap (% of GDP and pounds),
    expected shortfall (mean of the maximum over the worst 5% of paths), gap-years and the longest spell among affected paths, the cumulative gap, the materiality tiers; then the cumulative event shares at years 30, 50, 100 and 300, and the
    completion curves of the six and the nine (the horizon marks censoring, never `never`)."""
    T = s['six_share'].shape[0]
    q = lambda v, ps=(10, 50, 90): None if not np.asarray(v).size else {f'p{p}': float(np.percentile(v, p)) for p in ps}
    out = {}
    for name, pct_key, gbp_key in (('shortfall', 'shortfall_pct_gdp', 'shortfall_gbp'), ('unpaid_refund', 'unpaid_pct_gdp', 'unpaid_gbp')):
        g = np.asarray(s[pct_key], float)
        pos = g > TOL
        hit = pos.any(axis=0)
        first = np.where(hit, pos.argmax(axis=0) + 1, T).astype(float)
        mx, mxg = g.max(axis=0), np.asarray(s[gbp_key], float).max(axis=0)
        worst = np.sort(mx)[-max(1, int(np.ceil(0.05 * mx.size))):]
        yrs, spell = pos.sum(axis=0).astype(float), _spell(pos)
        out[name] = dict(paths_with_breach=float(hit.mean()), first_breach_year=dict(q(first), censored_at_horizon=float((~hit).mean()), horizon=T), max_pct_gdp=q(mx, (50, 90, 95)), max_gbp=q(mxg, (50, 90, 95)), expected_shortfall_5pct=float(worst.mean()),
                         gap_years_affected=q(yrs[hit], (50, 90)), longest_spell_affected=q(spell[hit], (50, 90)), cumulative_pct_gdp_years=q(g.sum(axis=0), (50, 90, 95)),
                         tiers={label: float((mx > lim).mean()) for lim, label in GAP_TIERS})
    on = np.maximum.accumulate(np.asarray(s['borrowing_on'], float), axis=0)
    out['event_shares'] = {str(y): dict(unpaid_refund=float((s['refund_peak'][y - 1] > TOL).mean()), political_failure=float((s['political_failure'][y - 1] > TOL).mean()), government_draw=float(on[y - 1].mean()),
                                        six_not_done=float((s['six_share'][y - 1] < 1.0 - TOL).mean()), nine_not_done=float((s['nine_share'][y - 1] < 1.0 - TOL).mean())) for y in FLAG_YEARS if y <= T}
    out['completion_curve'] = dict(six=[float((s['six_share'][y] >= 1.0 - TOL).mean()) for y in range(T)], nine=[float((s['nine_share'][y] >= 1.0 - TOL).mean()) for y in range(T)], censored_after_year=T)
    return out


AX_SEV = ((0, 5, 'under 5'), (5, 10, '5 to 10'), (10, 20, '10 to 20'), (20, 1e9, '20 or more'))
AX_PER = ((1, 10, '1 to 9'), (10, 50, '10 to 49'), (50, 100, '50 to 99'), (100, 1e9, '100 or more'))
AX_RUN = ((30, 1e9, '30 or more'), (20, 30, '20 to 30'), (10, 20, '10 to 20'), (5, 10, '5 to 10'), (0, 5, 'under 5'))


def axes(s, t):
    """382c's three axes of failure (author ruling 2026-12-12), each as a share of all paths, a breach being unmet replaced revenue above 0.01% of GDP in a year: severity (the maximum gap, % of GDP, among breaching paths), persistence (years in breach, among breaching paths),
    lowest runway from year 50 (years, all paths; 999: no structural gap). Censored at the horizon, stated."""
    g = np.asarray(s['shortfall_pct_gdp'], float)
    br = g > 0.01
    nb, mx = br.sum(axis=0), g.max(axis=0)
    hit = nb > 0
    rw = np.asarray(t['minrw50'], float)
    share = lambda m: float(m.mean())
    return dict(horizon=int(g.shape[0]), breach_threshold_pct_gdp=0.01, paths_with_breach=share(hit), never_breach=share(~hit),
                severity={n: share(hit & (mx >= lo) & (mx < hi)) for lo, hi, n in AX_SEV}, persistence={n: share(hit & (nb >= lo) & (nb < hi)) for lo, hi, n in AX_PER},
                runway={n: share((rw >= lo) & (rw < hi)) for lo, hi, n in AX_RUN},
                note='shares of all paths; severity and persistence are among breaching paths (the rest never breach); runway is the lowest from year 50; the horizon censors spells that start late')


PATH_HDR = ['run', 'brief', 'commit', 'situation', 'x', 'levy', 'path', 'first_breach_year', 'years_in_breach', 'longest_spell_years', 'max_gap_pct_gdp', 'lowest_runway_from_year_50',
            'diag_political_failure_1e9', 'diag_unpaid_refund_1e9', 'diag_six_not_by_horizon', 'diag_nine_not_by_horizon', 'label']
PATH_LABEL = ('370c, the three axes of 382c, one row a path of the reference point (seed 20261118, paths in the order of the draw): a breach year has the replaced revenue not raised above 0.01% of GDP; first_breach_year 0, years_in_breach 0 and max_gap_pct_gdp at or under 0.01 mean no breach, '
              'censored at the horizon (300 years); lowest_runway_from_year_50 is in years, 999 no structural gap; the diag_ columns are the retired flags (any year above 1e-9 of GDP, or a completion not reached by the horizon): numerical diagnostics, not material, kept for comparison with earlier runs')
DIAG_LABEL = ('political_failure_share, fund_failure and nine_never_share are retired flags at 1e-9 of GDP, or completion not reached by the horizon: numerical diagnostics, not material; read severity, persistence and runway (paths.csv, headline.json axes)')


def path_axes(s, t):
    """370c: the per-path values behind `axes` (the same breach rule: unmet replaced revenue above 0.01% of GDP in a year, censored at the horizon): the first breach year (0: none), years in breach, the longest spell, the maximum gap (% of GDP) and the lowest runway from year 50, one value a path."""
    g = np.asarray(s['shortfall_pct_gdp'], float)
    br = g > 0.01
    nb = br.sum(axis=0)
    return dict(first_breach_year=np.where(nb > 0, br.argmax(axis=0) + 1, 0), years_in_breach=nb, longest_spell_years=_spell(br), max_gap_pct_gdp=g.max(axis=0), lowest_runway_from_year_50=np.asarray(t['minrw50'], float))


def path_rows(meta, sit, x, lev, s, t):
    """370c: the rows of paths.csv for one case: the per-path axes values, then the retired flags as labelled diagnostics."""
    a = path_axes(s, t)
    pf, up = np.asarray(s['political_failure'])[-1] > TOL, np.asarray(s['refund_peak'])[-1] > TOL
    six, nine = ~np.isfinite(np.asarray(t['six'], float)), ~np.isfinite(np.asarray(t['nine'], float))
    return [[meta['run'], meta['brief'], meta['commit'], sit, format(x, 'g'), lev, i, int(a['first_breach_year'][i]), int(a['years_in_breach'][i]), format(float(a['longest_spell_years'][i]), '.0f'), fr.num(a['max_gap_pct_gdp'][i], False),
             fr.num(a['lowest_runway_from_year_50'][i], False), int(pf[i]), int(up[i]), int(six[i]), int(nine[i]), PATH_LABEL] for i in range(len(pf))]


def axes_from_rows(rows):
    """370c: the three axes' shares recomputed from the rows of paths.csv (a read-back of the file against `axes` in headline.json)."""
    i = {n: PATH_HDR.index(n) for n in ('first_breach_year', 'years_in_breach', 'max_gap_pct_gdp', 'lowest_runway_from_year_50')}
    nb = np.array([float(r[i['years_in_breach']]) for r in rows])
    mx = np.array([float(r[i['max_gap_pct_gdp']]) for r in rows])
    rw = np.array([float(r[i['lowest_runway_from_year_50']]) for r in rows])
    hit = nb > 0
    share = lambda m: float(m.mean())
    return dict(paths_with_breach=share(hit), severity={n: share(hit & (mx >= lo) & (mx < hi)) for lo, hi, n in AX_SEV}, persistence={n: share(hit & (nb >= lo) & (nb < hi)) for lo, hi, n in AX_PER}, runway={n: share((rw >= lo) & (rw < hi)) for lo, hi, n in AX_RUN})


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
    out['severity'] = severity(s)
    out['axes'] = axes(s, t)
    st = np.asarray(t['start'], float)                                                                                      # the first replacement year of each path (0: never started); 359c and 366c count years from it
    fs = lambda tt: (lambda y: dict(median=float(np.median(y)) if y.size else None, p10=float(np.percentile(y, 10)) if y.size else None, p90=float(np.percentile(y, 90)) if y.size else None, never=float(1 - y.size / tt.size)))((tt - st + 1)[np.isfinite(tt) & (st > 0)])
    out['from_start'] = dict(six=fs(t['six']), nine=fs(t['nine']), first_replacement_year_median=float(np.median(st[st > 0])) if (st > 0).any() else None, started_share=float((st > 0).mean()),
                             note='the headline counts calendar years from launch; 359c and 366c count years from the start of replacement: from_start is that second count')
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


SHARE_COLUMNS = ['political_failure_share', 'six_not_done_share', 'nine_not_done_share', 'government_draw_share', 'paths']


def cell_shares(series, year):
    """381c: the shares of a ribbon cell's paths, cumulative to `year`: political failure (the replaced revenue not raised in some year to date), the six not yet replaced, the nine not yet replaced, a government draw in some year to date; and the path count.
    From the path records themselves (`political_failure` is a running total, `borrowing_on` a yearly flag), so a ranking of levers by failure is read from the file, not from a study."""
    i = min(int(year), series['six_share'].shape[0]) - 1
    return [float((series['political_failure'][i] > TOL).mean()), float((series['six_share'][i] < 1.0 - TOL).mean()), float((series['nine_share'][i] < 1.0 - TOL).mean()),
            float(np.asarray(series['borrowing_on'], float)[:i + 1].max(axis=0).mean()), int(series['six_share'].shape[1])]


def add_shares(path, series=None):
    """Append the SHARE_COLUMNS to a ribbons.csv fragment, after x and levy (381c). A row with a year gets the shares to that year, a row without one (the time rows) the shares at the horizon; a skipped cell, or no series, gets blanks."""
    rows = list(csv.reader(open(path, encoding='utf-8', newline='')))
    hdr, body = rows[0], rows[1:]
    iy, im = hdr.index('year'), hdr.index('metric')
    out = []
    for r in body:
        if series is None or r[im] == 'skipped':
            out.append(r + [''] * len(SHARE_COLUMNS))
        else:
            v = cell_shares(series, r[iy] if r[iy] else series['six_share'].shape[0])
            out.append(r + [fr.num(z, False) if k < 4 else str(z) for k, z in enumerate(v)])
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(hdr + SHARE_COLUMNS)
        w.writerows(out)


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


def peak_mem():
    """387c: the peak resident memory of this process, MB (Linux ru_maxrss is KB). A job runs in a fresh worker process (maxtasksperchild=1), so this is that job's peak; a forked worker starts from what the parent held, which is counted too.
    The runner has about 16 GB; the 288c losses were never measured against it."""
    import resource
    return f"peak {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024:.0f} MB"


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
            add_shares(d / 'ribbons.csv', cl['series'])
            res = x
        elif kind == 'arm':
            arm, sit, x, setting = payload
            res = AR.cell_rows(sys.modules[__name__], arm, sit, x, setting, SEEDS, CELL_N)
        else:
            c, label, end_label = payload
            res = cube_row(c, label, end_label)
    except Exception as e:                                       # a cell the model cannot build is reported with its reason, not hidden
        print('FAILED', kind, idx, repr(e)[:300], flush=True)
        return kind, idx, None, repr(e)[:300]
    print('done', kind, idx, f'{time.time() - t0:.0f} s', peak_mem(), flush=True)
    return kind, idx, res, None


def commit():
    return subprocess.run(['git', 'rev-parse', '--short=8', 'HEAD'], capture_output=True, text=True).stdout.strip()


META = dict(run=ARGS.run or ('dry-run' if DRY else 'headline'), brief='288c', commit=commit(), seeds=len(SEEDS))


def ribbon_jobs(dry=None):
    dry = DRY if dry is None else dry
    jobs = []
    for sit in SITS:
        for sw_ in SWEEPS:
            vals = ((sw_['vals'][0], sw_['vals'][-1]) if len(sw_['vals']) > 1 else sw_['vals']) if dry else sw_['vals']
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
        dict(lever='fund_cap and l_bound', value='off', kind='policy', source='choice; swept in ribbons (336c, 349c); the replace rows are labelled "cap fails at every setting tested (361c)" (360c; the fix is brief 361c, held until after the first run)'),
        dict(lever='promise_regime', value='backstop, unlimited', kind='policy', source='author 2026-12-10 (339c): the government borrowing a failure needs is reported, never counted as revenue'),
        dict(lever='pace_carry', value='on', kind='policy', source='author 2026-12-11, as 350c and 359c; one labelled ribbon row with carry off'),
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


SEC_PER_WEIGHT = 90.0        # seconds of one core for weight 1 = a 1,000-path, 300-year council cell, as MEASURED on the whole run: run 8's parts took 6,400 to 7,550 s for weight about 308 on four workers and the 389c part 0 took 7,113 s for 315.6, which is 22.5 s a weight of wall and 90 s of one core (392c S1); the first estimate, 55 s from 359c's cells (46 to 68 s a job, about 25 s of set-up), was 1.64 times too fast
POINT_WEIGHT = 1.17          # a 1,000-path point chunk took about 65 s on Actions (run 48734429836, 80 chunks), which is 43 s a point weight of 1.5 and 1.17 cell weights at 55 s; ribbon cells took 162 to 172 s a 3-seed cell (about 55 s a weight)


XS_RUN9 = (5.0, 10.0, 20.0, 30.0, 40.0, 50.0, 70.0)    # 392c: the pace axis of run 9 (the guru, 2026-12-13: x 40, 50 and 70 at all four levies)
ARMS_WIRED = True                                        # the arm jobs run through results/292c-headline/arms9.py (392c S2)
RATE_REF = dict(m_lo=0.75, m_hi='cap', steps=6, r_low=20.0, r_high=40.0, lag=0, ewma=1, dwell=0, up=True)      # 399c's lever at its defaults, the middle of its range (399c's S2 note names no reference setting)
SHAPES_397 = ('default', 'k_0.5', 'k_2', 'k_4', 'end_75k', 'end_300k', 'flat_0.1', 'flat_0.1_end_75k', 'flat_0.1_end_300k')                      # 397c's control-authority table: k_ln and the threshold moved the breach share most; tau_m is not kept; the curves are the as-built logistic and the flat 0.1 (the guru's ruling 2026-12-13, no steps)


ARM_KEYS = dict(unreactive_pair=(), council=('lag',), council_threshold=('lag',), descent=('years', 'end'), fund_cap_gdp=('g', 'lag'), schedule_397=('shape',), rate_control=('m_lo',))     # the setting keys of an arm, as they come back in its rows


def arms9(S):
    """The labelled arms of run 9 (392c, guru's ruling 2026-12-13), N1 only, 3 seeds x 1,000 paths a cell (weight 3). One tuple (arm, sit, x, setting) a cell, in a fixed order. Council: lags 0, 1, 3 of the proactive control (364c) over every x of the grid, beside the unreactive cell on the same paths; the threshold as a second control with the pace control (386c's base design, pace control at lag 1) and the two descents kept from 385c (200 years to 600,000 and 50 years to 300,000, unreactive); the 391c release (fund_cap_gdp g of 2 and 5 under the base control at lag 1; the uncapped cell is the council lag 1 cell); the 397c kept cells (run 8's unreactive council with the schedule of 397c's shape id)."""
    xs, out = S['xs'], []
    for sit in SITS:
        for x in xs:
            out.append(('unreactive_pair', sit, x, {}))
            out += [('council', sit, x, dict(lag=lag)) for lag in (0, 1, 3)]
            out.append(('council_threshold', sit, x, dict(lag=1)))
            out += [('descent', sit, x, dict(years=y, end=e)) for y, e in ((200, 600_000.0), (50, 300_000.0))]
        out += [('fund_cap_gdp', sit, x, dict(g=g, lag=1)) for x in (10.0, 20.0, 30.0) for g in (2.0, 5.0)]
        out += [('schedule_397', sit, x, dict(shape=sid)) for x in (10.0, 20.0) for sid in SHAPES_397]
        out += [('rate_control', sit, x, dict(m_lo=RATE_REF['m_lo'])) for x in (10.0, 20.0, 30.0)]
    return out


def settings(dry):
    """The size of a run, in one place: the dry run and the full run, and the full run's plan printed by the dry run."""
    return dict(dry=dry, suite=ARGS.suite, xs=(10.0, 30.0) if dry else XS_RUN9 if ARGS.suite == 'run9' else (5.0, 10.0, 20.0, 30.0), levies=('N1', 'constant') if dry else ('N1', 'N2', 'N3', 'constant'), seeds=(20261118,) if dry else (20261118, 20261125, 20261201),
                point_n=50 if dry else 10_000, chunk=CHUNK, cell_n=50 if dry else 1_000, grid_n=50 if dry else (ARGS.grid_paths or 10_000), ends=(150_000.0, 300_000.0) if dry else (75_000.0, 150_000.0, 300_000.0))


def make_jobs(S):
    """Every job of a run, in a fixed order (the global index never changes with the part), the skipped ribbon cells, and the job index of each ribbon cell."""
    jobs, ribmap, rib = [], {}, []
    cases = [(sit, x, lev) for sit in SITS for x in S['xs'] for lev in S['levies']]
    for sit, x, lev in cases:
        n_case = S['point_n'] if (x == REF_X and lev == REF_LEVY) else S['grid_n']
        for a in range(0, n_case, S['chunk']):
            jobs.append(('point', len(jobs), (sit, x, lev, a, min(S['chunk'], n_case - a))))
    for sit, sw_, v in ribbon_jobs(S['dry']):
        c = sw_['fn'](v)(cell(sit))
        try:
            ef.setting(c['eff'])                                   # a size outside its range is a skipped cell
        except ValueError as e:
            rib.append(dict(situation=sit, lever=sw_['lever'], value=v, skipped=str(e)[:160]))
            continue
        ribmap[len(jobs)] = (sit, sw_['lever'], v)
        jobs.append(('ribbon', len(jobs), (c, sw_['lever'], v)))
    gaps = [('a', 'a', {}), ('b', 'b', {}), ('a', 'a+B1 1.0', dict(eff={'effect_base_pts': 1.0})), ('a', 'a+e 0.8', dict(eff={'effect_spend_elast': 0.8}))]
    for lev in S['levies']:
        for end in S['ends']:
            for xv in S['xs']:
                for sit, label, kw in (gaps[:2] if (S['dry'] or lev != REF_LEVY) else gaps):
                    jobs.append(('cube', len(jobs), (cell(sit, end=end, x=xv, levy=lev, **kw), label, 'fixed' if end == 150_000.0 else f'{end:.0f}')))
    if S.get('suite') == 'run9':
        jobs += [('arm', len(jobs) + i, a) for i, a in enumerate(arms9(S))]
    return jobs, ribmap, rib, cases


def unit_key(job):
    """A grid case is one unit (its chunks are pooled for the quantiles); a ribbon or cube cell is its own."""
    kind, idx, p = job
    return ('case', p[0], p[1], p[2]) if kind == 'point' else (kind, idx)


def unit_weights(jobs, S):
    w = {}
    for job in jobs:
        kind, idx, p = job
        w[unit_key(job)] = w.get(unit_key(job), 0.0) + (POINT_WEIGHT * p[4] / 1000.0 if kind == 'point' else len(S['seeds']) * S['cell_n'] / 1000.0)
    return w


def assign_parts(weights, parts):
    """Longest unit first onto the lightest part (ties by key): the same answer in every process."""
    load, who = [0.0] * parts, {}
    for k in sorted(weights, key=lambda k: (-weights[k], str(k))):
        i = min(range(parts), key=lambda j: (load[j], j))
        who[k], load[i] = i, load[i] + weights[k]
    return who, load


def plan(parts, workers=4, suite='288c'):
    """The full run's plan: counts, weight, the estimated seconds a part takes on `workers` cores, and the headroom under the 355-minute cap. Estimates; the constants are the two above."""
    S = settings(False)
    jobs, ribmap, rib, cases = make_jobs(S)
    w = unit_weights(jobs, S)
    who, load = assign_parts(w, parts)
    kinds = {k: sum(1 for j in jobs if j[0] == k) for k in ('point', 'ribbon', 'cube', 'arm')}
    arms = {}
    for j in jobs:
        if j[0] == 'arm':
            arms[j[2][0]] = arms.get(j[2][0], 0) + 1
    est = [round(l * SEC_PER_WEIGHT / workers / 60, 1) for l in load]
    return dict(suite=S['suite'], arms_wired=ARMS_WIRED, arm_cells=kinds['arm'], arm_cells_by_arm=arms, cases=len(cases), point_chunks=kinds['point'], ribbon_cells=kinds['ribbon'], cube_cells=kinds['cube'], skipped_ribbon_cells=len(rib), total_weight=round(sum(w.values()), 1), core_hours=round(sum(w.values()) * SEC_PER_WEIGHT / 3600, 1),
                parts=parts, workers=workers, part_weights=[round(l, 1) for l in load], part_minutes_estimate=est, cap_minutes=355, headroom_x=round(355 / max(est), 1), sec_per_weight=SEC_PER_WEIGHT, point_weight=POINT_WEIGHT,
                note='rates measured on the first 110 jobs of one real part (run 48734429836, a runner lost at 45.6 minutes): about 55 s a weight for a 1,000-path, 300-year cell (ribbon cells, three seeds each, 162 to 172 s four at a time) and about 65 s for a 1,000-path point chunk (weight 1.17); the whole part was never timed; the cores are assumed to scale as they did there (4 jobs at once); set-up about 3 minutes a job')


M17 = (('peak', 'peak_burden_gbp'), ('cum', 'cum_burden_years_of_income'), ('before', 'years_in_burden_before_positive'), ('never_pos', 'never_positive_share'), ('never', 'never_in_burden_share'), ('payers', 'payer_households_share'))
FANHDR_EXTRA = ['x', 'levy']


def run_part():
    t0 = time.time()
    out = Path(ARGS.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / 'frag').mkdir(exist_ok=True)
    S = settings(DRY)
    fin = not DRY
    jobs, ribmap, rib, cases = make_jobs(S)
    RIBMAP.update(ribmap)
    who, load = assign_parts(unit_weights(jobs, S), ARGS.parts)
    mine = [j for j in jobs if who[unit_key(j)] == ARGS.part]
    if ARGS.arm_cells:
        want = [tuple(w.split(':')) for w in ARGS.arm_cells.split(',')]
        mine = [j for j in jobs if j[0] == 'arm' and any(j[2][0] == a and j[2][1] == sit and (not sh or j[2][3].get('shape') == sh) for a, sit, sh in want)]
        if not mine:
            raise SystemExit(f'--arm-cells {ARGS.arm_cells}: no arm job matches')
        load = {ARGS.part: 3.0 * len(mine)}
        print(f'392c arm rerun: {len(mine)} arm cells {[j[2][:3] + (j[2][3],) for j in mine]}', flush=True)
    elif SELECTED:
        mine = [j for j in jobs if j[0] == 'point' and j[2][1] == REF_X and j[2][2] == REF_LEVY]
        print(f'342c selected point: {len(mine)} point jobs, effects {SELECTED["effects"]}', flush=True)
    if ARGS.repro:
        mine = [j for j in jobs if j[0] == 'point' and j[2][1] == REF_X and j[2][2] == REF_LEVY and j[2][3] == 0]
        print(f'288c reproduction check: {len(mine)} jobs, horizon {H}, {CHUNK} paths each', flush=True)
        res = list(mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1).imap_unordered(job, mine, chunksize=1)) if ARGS.workers > 1 else [job(j) for j in mine]
        rep = {}
        for k, i, v, e in res:
            if e:
                print('failed', e, flush=True)
                sys.exit(1)
            ag = aggregates(v['series'], v['times'])
            rep[v['sit']] = dict(paths=int(v['series']['six_share'].shape[1]), horizon=int(v['series']['six_share'].shape[0]), six=dict(median=ag['six']['median'], p10=ag['six']['p10'], p90=ag['six']['p90'], never=ag['six']['never']),
                                 nine=dict(median=ag['nine']['median'], p10=ag['nine']['p10'], p90=ag['nine']['p90'], never=ag['nine']['never']), political_failure_share=ag['political_failure_share'],
                                 paths_with_unpaid_refund=ag['refund']['paths_with_unpaid'], gov_draw_paths=ag['borrowing']['paths_with_draw'])
        rep['359c_row_pace_map_tranche_csv'] = {'a': 'six 87.5 (70-110), never 0.9%; nine 213 (188-244), never 17.1%; political fail 18.1%; gov draw 6.7%', 'b': 'six 70 (64-80), never 0.0%; nine 186 (172-206), never 0.1%; political fail 0.8%; gov draw 2.8%'}
        Path(ARGS.out).mkdir(parents=True, exist_ok=True)
        (Path(ARGS.out) / 'repro.json').write_text(json.dumps(rep, indent=1, sort_keys=True), encoding='utf-8')
        print(json.dumps(rep, indent=1, sort_keys=True), flush=True)
        return
    if ARGS.part == 0:
        for sit in SITS:
            for name, vals, why in NOT_WIRED:
                rib.append(dict(situation=sit, lever=name, value=vals[0], skipped=why))
    else:
        rib = []
    print(f'288c {ARGS.mode} part {ARGS.part} of {ARGS.parts}: {len(mine)} of {len(jobs)} jobs (weight {load[ARGS.part]:.1f}), horizon {H}, point {POINT_N} paths in chunks of {CHUNK}, grid cases {S["grid_n"]}, cells {CELL_N} paths x {len(SEEDS)} seeds, commit {META["commit"]}', flush=True)
    if ARGS.workers > 1:
        with mp.get_context('fork').Pool(ARGS.workers, maxtasksperchild=1) as pool:
            res = list(pool.imap_unordered(job, mine, chunksize=1))
    else:
        res = [job(j) for j in mine]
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
    comprows, sfrows, pathrows = [], [], []
    for (sit, x, lev), items in sorted(byc.items()):
        pts = [v for _, v in sorted(items, key=lambda t: t[0])]
        ser = {kk: np.concatenate([p['series'][kk] for p in pts], axis=1) for kk in pts[0]['series']}
        times = {kk: np.concatenate([p['times'][kk] for p in pts]) for kk in ('six', 'nine', 'start', 'minrw50')}
        key = f'{sit}|{x:g}|{lev}'
        head[key] = aggregates(ser, times)
        if x == REF_X and lev == REF_LEVY:                                                                                    # 370c: the per-path axes values of the reference point, both situations
            pathrows += path_rows(META, sit, x, lev, ser, times)
        cc = head[key]['severity'].pop('completion_curve')                                                                   # the curves go to completion.csv, not into the json
        comprows += [[META['run'], META['brief'], META['commit'], sit, format(x, 'g'), lev, t + 1, fr.num(cc['six'][t], False), fr.num(cc['nine'][t], False), 'censored' if t + 1 == cc['censored_after_year'] else ''] for t in range(len(cc['six']))]
        for nm_, sk_ in (('shortfall, % of GDP a year', 'shortfall_pct_gdp'), ('unpaid refund stock, % of GDP', 'unpaid_pct_gdp')):
            qq = np.percentile(ser[sk_], (10, 25, 50, 75, 90, 95), axis=1)
            sfrows += [[META['run'], META['brief'], META['commit'], sit, format(x, 'g'), lev, t + 1, nm_, *(fr.num(qq[i][t], False) for i in range(6))] for t in range(qq.shape[1])]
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
            m2rows += [[*base_[:3], sit, xs_, lev, kk[0], kk[2], kk[1], *(fr.num(z, False) for z in q), 'net effective rate by wealth band, percent a year, across paths: M2 in % of wealth; the readings marked cash-flow are M2b in % of income; in life and with death are two readings, never shown unlabelled']]
        if all(isinstance(p['flows'], dict) for p in pts):
            n_paths = sum(int(p['P']) for p in pts)
            for name in pts[0]['flows']:
                tot = [sum(p['flows'][name][t] for p in pts) for t in range(len(pts[0]['flows'][name]))]                 # 380c: integer totals, so the chunking cannot move a digit
                vv = [z / (2 ** FLOW_SCALE * n_paths) for z in tot]                                                     # int over int: correctly rounded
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
    wcsv(out / 'fan.csv', (hdr_fan if byc else []) + FANHDR_EXTRA, fan_rows)
    wcsv(out / 'm17.csv', ['run', 'brief', 'commit', 'situation', 'x', 'levy', 'decile', 'metric', 'p10', 'p50', 'p90', 'label'], m17rows)
    wcsv(out / 'm2_reading.csv', ['run', 'brief', 'commit', 'situation', 'x', 'levy', 'window', 'band', 'reading', 'p10', 'p50', 'p90', 'label'], m2rows)
    wcsv(out / 'flows.csv', ['run', 'brief', 'commit', 'situation', 'x', 'levy', 'year', 'flow', 'mean_pct_gdp'], flowrows)
    wcsv(out / 'completion.csv', ['run', 'brief', 'commit', 'situation', 'x', 'levy', 'year', 'six_done_share', 'nine_done_share', 'mark'], comprows)
    wcsv(out / 'shortfall_fan.csv', ['run', 'brief', 'commit', 'situation', 'x', 'levy', 'year', 'series', 'p10', 'p25', 'p50', 'p75', 'p90', 'p95'], sfrows)
    wcsv(out / 'paths.csv', PATH_HDR, pathrows)
    json.dump([r[2] for r in res if r[0] == 'cube' and r[2] is not None], open(out / 'cube_cells.json', 'w'))
    json.dump([row for r in res if r[0] == 'arm' and r[2] is not None for row in r[2]], open(out / 'arm_rows.json', 'w'), default=str)
    json.dump(dict(part=ARGS.part, parts=ARGS.parts, jobs=len(mine), weight=load[ARGS.part], wall_s=round(time.time() - t0), grid=head, identities=idents, direct=direct, failed=failed, skipped=rib, point_n=POINT_N, grid_n=S['grid_n'], chunk=CHUNK,
                   xs=list(S['xs']), levies=list(S['levies'])), open(out / 'part.json', 'w'), indent=1, sort_keys=True, default=str)
    print(f'part {ARGS.part} written: {len(byc)} cases, {len([r for r in res if r[0] == "ribbon"])} ribbon cells, {len([r for r in res if r[0] == "cube"])} cube cells, {time.time() - t0:.0f} s', flush=True)
    if failed:
        print('FAILED cells (reported, not hidden):', failed, flush=True)
    if SELECTED:
        finalize_selected(out, head, fin, S['grid_n'])
        return
    if ARGS.arm_cells:
        return
    if ARGS.parts == 1:
        finalize([out], out)


COMPARE = [('six median, calendar years from launch', lambda h: h['six']['median']), ('six median, years from the start of replacement', lambda h: h['from_start']['six']['median']), ('six never finish, share (retired flag, numerical diagnostic)', lambda h: h['six']['never']),
           ('nine median, calendar years from launch', lambda h: h['nine']['median']), ('nine never finish, share (retired flag, numerical diagnostic)', lambda h: h['nine']['never']), ('political failure share, to the horizon (retired flag, numerical diagnostic)', lambda h: h['political_failure_share']),
           ('paths with a government draw, share', lambda h: h['borrowing']['paths_with_draw']), ('paths with an unpaid refund, share', lambda h: h['refund']['paths_with_unpaid']),
           ('shortfall: maximum gap P90, % of GDP', lambda h: h['severity']['shortfall']['max_pct_gdp']['p90']), ('shortfall: expected shortfall of the worst 5%, % of GDP', lambda h: h['severity']['shortfall']['expected_shortfall_5pct']),
           ('payer share at year 30', lambda h: h['by_decade']['30']['payer_share']), ('bloc at year 30', lambda h: h['by_decade']['30']['bloc'])]


def finalize_selected(out, head, fin, grid_n):
    """342c: the selected-effects point beside the grounded one. Writes selected/point.json (the point's coordinates with the selected effects, each labelled the author's judgement, not a forecast), selected_head.json (the point's aggregates) and
    selected_vs_grounded.csv (the same measures for the grounded point, the selected one and their difference, per situation). The grounded reference is never replaced: it is read from --grounded."""
    sel = SELECTED
    coords = [c for c in point_coordinates(fin, grid_n) if c['lever'] != 'effects E1 to S1d, e']
    coords += [dict(lever=name, value=sel['effects'].get(key, 1.0 if key == 'effect_spend_elast' else 0.0), kind='effect', source="the author's judgement, not a forecast (selected-effects sheet, 342c): " + sel.get('notes', {}).get(key, 'selected value'))
               for name, key, _, _ in EFFECTS if key in sel['effects']]
    tree = out / ARGS.tree
    tree.mkdir(parents=True, exist_ok=True)
    for nm in ('fan.csv', 'shortfall_fan.csv', 'completion.csv', 'm17.csv', 'm2_reading.csv', 'flows.csv', 'paths.csv', 'part.json'):                                 # the point's P10 to P90 fans and the rest of its files go with the selected point, beside (never over) the grounded run's
        if (out / nm).exists():
            shutil.move(str(out / nm), str(tree / nm))
    shutil.rmtree(out / 'tmpfan', ignore_errors=True)
    (out / 'cube_cells.json').unlink(missing_ok=True)
    fr.write_point(tree, dict(META, run=META['run'] + '-' + ARGS.tree), coords, final=fin)
    json.dump(dict(META, label=sel.get('label', "the author's judgement, not a forecast"), effects=sel['effects'], rulings=sel.get('rulings', []), grid=head), open(tree / 'selected_head.json', 'w'), indent=1, sort_keys=True, default=str)
    rows = []
    if ARGS.grounded:
        G = json.load(open(ARGS.grounded, encoding='utf-8'))['point']
        for sit in SITS:
            h = head.get(f'{sit}|{REF_X:g}|{REF_LEVY}')
            if h is None:
                continue
            for name, fn in COMPARE:
                try:
                    g_, s_ = fn(G[sit]), fn(h)
                except (KeyError, TypeError):
                    g_, s_ = None, None
                rows.append([META['run'], META['brief'], META['commit'], sit, name, fr.num(g_, False) if g_ is not None else '', fr.num(s_, False) if s_ is not None else '', fr.num(s_ - g_, False) if g_ is not None and s_ is not None else '', "grounded: effects zero; selected: the author's judgement, not a forecast; one seed, 10,000 paths each"])
    if ARGS.grounded_axes:
        for sit in SITS:
            h = head.get(f'{sit}|{REF_X:g}|{REF_LEVY}')
            ax = (h or {}).get('axes')
            gt = list(csv.reader(open(Path(ARGS.grounded_axes) / f'definitions_{sit}.csv', encoding='utf-8', newline='')))[1:]
            if ax is None:
                continue
            seq = [('severity, maximum gap, % of GDP', 'severity', AX_SEV), ('persistence, years in breach', 'persistence', AX_PER), ('runway, lowest from year 50, years', 'runway', AX_RUN)]
            i = 0
            for title, k, bands in seq:
                for lo, hi, n in bands:
                    g_, s_ = float(gt[i][3]) / 100.0, ax[k][n]
                    i += 1
                    rows.append([META['run'], META['brief'], META['commit'], sit, f'{title}: {n}, share of all paths', fr.num(g_, False), fr.num(s_, False), fr.num(s_ - g_, False),
                                 "grounded: effects zero (run 8, 382c tables); selected: the author's judgement, not a forecast; breach above 0.01% of GDP, censored at the horizon"])
    wcsv(tree / 'selected_vs_grounded.csv', ['run', 'brief', 'commit', 'situation', 'measure', 'grounded', 'selected', 'difference', 'label'], rows)
    print(f'selected point written: {len(head)} cases, {len(rows)} comparison rows', flush=True)


def rows_of(path):
    rows = list(csv.reader(open(path, encoding='utf-8', newline='')))
    return (rows[0], rows[1:]) if rows else ([], [])


def case_key(r, col_s=3, col_x=4, col_l=5):
    return (r[col_s], float(r[col_x]), r[col_l])


def finalize(dirs, out):
    """Merge the parts (or the one part) into the contract files, read everything back and run the acceptance checks. Rows are concatenated and put in the single run's order, so a run in parts is the same files as a run in one."""
    out = Path(out)
    parts = [json.load(open(Path(d) / 'part.json')) for d in dirs]
    n = parts[0]['parts']
    if sorted(p['part'] for p in parts) != list(range(n)) or any(p['parts'] != n for p in parts):
        print('parts missing or mixed: got', sorted(p['part'] for p in parts), 'of', n, flush=True)
        sys.exit(1)
    S = settings(DRY)
    fin = not DRY
    fan, m17, m2, flo, cube, frag = [], [], [], [], [], []
    comp, sfan, pth = [], [], []
    arm_rows = []
    hdr = {}
    for d in dirs:
        d = Path(d)
        for name, bucket, cols in (('fan.csv', fan, (3, -2, -1)), ('m17.csv', m17, (3, 4, 5)), ('m2_reading.csv', m2, (3, 4, 5)), ('flows.csv', flo, (3, 4, 5)), ('completion.csv', comp, (3, 4, 5)), ('shortfall_fan.csv', sfan, (3, 4, 5)), ('paths.csv', pth, (3, 4, 5))):
            h, body = rows_of(d / name)
            if h and len(h) > 2:
                hdr[name] = h
            bucket += body
        cube += json.load(open(d / 'cube_cells.json'))
        arm_rows += json.load(open(d / 'arm_rows.json')) if (d / 'arm_rows.json').exists() else []
        frag += sorted((d / 'frag').glob('*/ribbons.csv'))
    # a part with no case gives an empty file; the order is the single run's: situation, x, levy, then the writer's own order within a case (a stable sort)
    key = lambda cols: (lambda r: (r[cols[0]], float(r[cols[1]]), r[cols[2]]))
    held = [(out / 'fan.csv', 'fan.csv', fan, (3, -2, -1)), (out / 'm17.csv', 'm17.csv', m17, (3, 4, 5)), (out / 'm2_reading.csv', 'm2_reading.csv', m2, (3, 4, 5)), (out / 'flows.csv', 'flows.csv', flo, (3, 4, 5)), (out / 'completion.csv', 'completion.csv', comp, (3, 4, 5)), (out / 'shortfall_fan.csv', 'shortfall_fan.csv', sfan, (3, 4, 5)), (out / 'paths.csv', 'paths.csv', pth, (3, 4, 5))]
    for path, name, rows, cols in held:
        rows.sort(key=key(cols))
        wcsv(path, hdr[name], rows)
    if S.get('suite') == 'run9':                                                                                              # 392c: one row a seed of each arm cell, in the plan's order
        order = {(a[0], a[1], a[2], json.dumps(a[3], sort_keys=True)): i for i, a in enumerate(arms9(S))}
        arm_rows.sort(key=lambda r: (order[(r['arm'], r['sit'], r['x'], json.dumps({k: r[k] for k in ARM_KEYS[r['arm']]}, sort_keys=True))], r['seed']))
        cols = ['arm', 'sit', 'x', 'levy', 'seed'] + sorted({k for r in arm_rows for k in r} - {'arm', 'sit', 'x', 'levy', 'seed'})
        wcsv(out / 'arms.csv', cols, [[r.get(c, '') for c in cols] for r in arm_rows])
    head = {}
    idents, direct, failed, rib = {}, {}, {}, []
    for p in parts:
        head.update(p['grid'])
        idents.update(p['identities'])
        failed.update({f"part {p['part']} {k}": v for k, v in p['failed'].items()})
        rib += p['skipped']
        for sit, v in p['direct'].items():
            direct[sit] = v
    xs, levies = tuple(parts[0]['xs']), tuple(parts[0]['levies'])
    ref = {s_: head[f'{s_}|{REF_X:g}|{REF_LEVY}'] for s_ in SITS}
    grid_n = parts[0]['grid_n']
    coords = point_coordinates(fin, grid_n)
    fr.write_point(out, META, coords, final=fin)
    second = out / 'second'
    fr.write_point(second, dict(META, run=META['run'] + '-second'), [dict(c, value=(xs[-1] if c['lever'] == 'pace x (reference)' else c['value'])) for c in coords], final=fin)
    regtext = Path('model-specs/inputs.md').read_text(encoding='utf-8') + Path('model-specs/lever-register.md').read_text(encoding='utf-8')
    json.dump(dict(META, note='value, class and source per coordinate; register: the register rows named and whether each is in model-specs/inputs.md or lever-register.md; reconciled with model-specs/hand-picked-point-draft.md by the guru at the audit',
                   coordinates=[dict(c, register=list(REGISTER_IDS.get(c['lever'], ())), register_found={i: (i in regtext) for i in REGISTER_IDS.get(c['lever'], ())}) for c in coords]), open(out / 'point_record.json', 'w'), indent=1, sort_keys=True)
    fr.write_levers(out, META, fr.register_rows(Path('model-specs/lever-register.md').read_text(encoding='utf-8')), final=fin)
    cube = sorted(cube, key=lambda c: (c['situation'], c['levy'], str(c['end_threshold']), c['gap'], c['x']))
    fr.write_cube(out, META, cube, final=fin)
    h, body = rows_of(out / 'cube.csv')
    wcsv(out / 'cube.csv', h + ['levy', 'diagnostic_label'], [r + [c['levy'], DIAG_LABEL] for r, c in zip(body, cube)])
    frag.sort(key=lambda f: f.parent.name)
    (out / 'skip').mkdir(exist_ok=True)
    if rib:
        fr.write_ribbons(out / 'skip', META, rib, effects=(), final=fin)
        add_axes(out / 'skip' / 'ribbons.csv', REF_X, REF_LEVY)
        add_shares(out / 'skip' / 'ribbons.csv')
        frag.append(out / 'skip' / 'ribbons.csv')
    lines = [ln for f in frag for ln in f.read_text(encoding='utf-8').splitlines(True)[1:]]
    header = frag[0].read_text(encoding='utf-8').splitlines(True)[0]
    (out / 'ribbons.csv').write_text(header + ''.join(lines), encoding='utf-8', newline='')
    rr = list(csv.reader(open(out / 'ribbons.csv', encoding='utf-8', newline='')))
    wcsv(out / 'ribbons.csv', rr[0] + ['diagnostic_label'], [r + [DIAG_LABEL] for r in rr[1:]])                              # 370c: the retired flag column (political_failure_share) is a labelled diagnostic
    seen = {}
    for ln in lines:
        cols = next(csv.reader([ln]))
        seen.setdefault(cols[4], set()).add(cols[6])
    lost = [e for e in EFFECT_NAMES if not ({'-', '+'} <= seen.get(e, set()))]
    bad_ident = {k: v for k, v in idents.items() if isinstance(v, str) or any(v[m] > 1e-6 for m in v)}
    json.dump(dict(META, mode=ARGS.mode, horizon=H, x={s_: REF_X for s_ in SITS}, paths=parts[0]['point_n'], grid_paths=grid_n, chunk=parts[0]['chunk'], seeds=list(SEEDS), done_years=list(DONE_YEARS), point=ref, grid=dict(sorted(head.items())),
                   reference=dict(x=REF_X, levy=REF_LEVY), accepted_limits=ACCEPTED_LIMITS, xs=list(xs), levies=list(levies), failed=failed, effect_levers_without_both_signs=lost), open(out / 'headline.json', 'w'), indent=1, sort_keys=True)
    files = (('arms.csv',) if S.get('suite') == 'run9' else ()) + ('point.json', 'point_record.json', 'fan.csv', 'ribbons.csv', 'cube.csv', 'levers.csv', 'm17.csv', 'm2_reading.csv', 'flows.csv', 'completion.csv', 'shortfall_fan.csv', 'paths.csv', 'headline.json')
    got = fr.read(out, ('point.json', 'fan.csv', 'ribbons.csv', 'cube.csv', 'levers.csv'))
    got2 = fr.read(second, ('point.json',))
    readback = {nm: sum(1 for _ in csv.DictReader(open(out / nm, encoding='utf-8'))) for nm in ('m17.csv', 'm2_reading.csv', 'flows.csv', 'completion.csv', 'shortfall_fan.csv', 'paths.csv')}
    prows = rows_of(out / 'paths.csv')[1]                                                                                    # 370c: paths.csv read back against headline.json's axes, one reference point a situation
    paths_ok = {}
    for sit_ in SITS:
        rs = [r for r in prows if r[3] == sit_]
        ax_ = ref[sit_]['axes']
        got_ = axes_from_rows(rs) if rs else None
        paths_ok[sit_] = bool(rs) and len(rs) == parts[0]['point_n'] and abs(got_['paths_with_breach'] - ax_['paths_with_breach']) < 1e-12 and all(abs(got_[k][n] - ax_[k][n]) < 1e-12 for k in ('severity', 'persistence', 'runway') for n in ax_[k])
    rib_rows = list(csv.DictReader(open(out / 'ribbons.csv', encoding='utf-8')))
    shares_ok = bool(rib_rows) and all(c in rib_rows[0] for c in SHARE_COLUMNS) and all(all(r[c] != '' for c in SHARE_COLUMNS) for r in rib_rows if r['metric'] != 'skipped') and all(0.0 <= float(r[c]) <= 1.0 for r in rib_rows if r['metric'] != 'skipped' for c in SHARE_COLUMNS[:4])      # 381c
    axes_ok = all({'x', 'levy'} <= set(csv.DictReader(open(out / nm, encoding='utf-8')).fieldnames) for nm in ('fan.csv', 'ribbons.csv', 'cube.csv'))
    ok_direct = all(v < 1e-6 for dd in direct.values() for v in dd.values()) if DRY else None
    cases_expected = len(SITS) * len(xs) * len(levies)
    acceptance = dict(parts=n, cases_expected=cases_expected, cases_found=len(head), **({'arm_rows_expected': len(SEEDS) * len(arms9(S)), 'arm_rows_found': len(arm_rows)} if S.get('suite') == 'run9' else {}), flow_identities_failed=bad_ident, flow_identity_cases=len(idents), second_point_read_back=bool(got2['point.json']['coordinates']), contract_files_read_back=sorted(got),
                      extra_files_rows=readback, identities=idents, axes_x_and_levy_in_fan_ribbons_cube=axes_ok, paths_csv_matches_headline_axes=paths_ok, ribbon_share_columns_read_back=shares_ok, ribbon_rows_read_back=len(rib_rows), dry_equals_direct_max_abs_diff=direct if DRY else 'not run in the full mode', dry_equals_direct=ok_direct)
    info = dict(META, mode=ARGS.mode, parts=n, part_jobs=[p['jobs'] for p in sorted(parts, key=lambda p: p['part'])], part_wall_s=[p['wall_s'] for p in sorted(parts, key=lambda p: p['part'])], jobs=sum(p['jobs'] for p in parts),
                rows={nm: len(v) for nm, v in got.items() if nm != 'point.json'}, acceptance=acceptance, gaps={k: not v for k, v in GAPS.items()}, skipped=sorted({r['lever'] for r in rib}), sha256={f: hashlib.sha256((out / f).read_bytes()).hexdigest() for f in files},
                plan_of_the_full_run=plan(max(n, 4)),
                ledger_rows_that_move_numbers=dict(N1='the nine rescaled to the household tax bill (incidence_scope nine)', N4='line_anchor external', N5='line_growth cohort', N7='incidence proportional fallback', N9='the point choices: opening reserve, descent start, running cost years'),
                ledger_note='N10 on are in assumptions-ledger.md; ids here are the seed rows')
    json.dump(info, open(out / 'run-info.json', 'w'), indent=1)
    import shutil
    for d in dirs:
        shutil.rmtree(Path(d) / 'frag', ignore_errors=True)
    shutil.rmtree(out / 'skip'), shutil.rmtree(out / 'tmpfan', ignore_errors=True)
    print(json.dumps({k: info[k] for k in ('mode', 'parts', 'jobs', 'rows', 'skipped', 'acceptance', 'plan_of_the_full_run')}, default=str), flush=True)
    if failed:
        print('FAILED cells (reported, not hidden):', failed, flush=True)
    print('lost effect signs:', lost, flush=True)
    bad = lost or bad_ident or not axes_ok or not shares_ok or not all(paths_ok.values()) or (DRY and (not ok_direct or set(direct) != set(SITS))) or not all(readback.values()) or len(head) != cases_expected
    sys.exit(0 if not bad else 1)


def main():
    if ARGS.merge:
        dirs = sorted(str(p.parent) for p in Path(ARGS.merge).glob('*/part.json')) or sorted(str(p.parent) for p in Path(ARGS.merge).glob('part.json'))
        finalize(dirs, ARGS.out)
    elif ARGS.plan:
        print(json.dumps(plan(ARGS.parts if ARGS.parts > 1 else 4), indent=1))
        if ARGS.suite == 'run9':
            print('arm cells (arm, situation, x, setting):')
            [print(json.dumps(j[2])) for j in make_jobs(settings(False))[0] if j[0] == 'arm']
    else:
        run_part()


if __name__ == '__main__':
    main()

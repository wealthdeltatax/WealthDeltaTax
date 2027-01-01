"""
context.py -- what a run reads from the pack, the register and the lever file (531c, moved from runner.py)
Layer L3.85: numpy, the core modules and the switch readers; runner.py imports it and re-exports these names.

A new lever adds its field to `Ctx` as `name: type = lever(default, module.reader)`, one line at its place in the sorted list: `context` calls every reader in the order of the fields.
"""

from __future__ import annotations

from dataclasses import dataclass, field, fields

import numpy as np

from model_v3.core import architecture as ar_sw
from model_v3.core import burden as bd
from model_v3.core import declare as dc
from model_v3.core import effects as ef
from model_v3.core import flow_rule as fr
from model_v3.core import levy as lv
from model_v3.core import pack as pk
from model_v3.core import returns as rt
from model_v3.core import revenue as rv
from model_v3.core import scenarios as scn
from model_v3.core import stepping as stp
from model_v3.core import threshold as ths
from model_v3.core import units as un
from model_v3.core import waterfall as wf
from model_v3.core import window as wn
from model_v3.runner import fund_switches as fs
from model_v3.runner import line_anchor as la
from model_v3.runner import line_growth as lg
from model_v3.runner import switches as sw
from model_v3.runner import transfers as tx

T = 100
RET = {'mean': 'I-D1a', 'sd': 'I-D1b', 'phi': 'I-D1b2'}
SHAPE = ('I-D4a', 'I-D5a')
RUN = ('I-D14a', 'I-D14b', 'I-D14c', 'I-D14d', 'I-D14e', 'I-D14f', 'I-D7a', 'I-D7e', 'I-D7f', 'I-D7g', 'I-D7h', 'I-D7i', 'I-D7j', 'I-D8a', 'I-D11a', 'I-D11b', 'I-D11c')


class RunnerError(ValueError):
    """An input the run needs is missing or a draw left its admissible region."""


def _area(levers):
    """505c: the lever assessment_rule, endpoint (default, also when absent), area or peak (563c); True for area."""
    v = levers.get('assessment_rule', 'endpoint')
    if v not in ('endpoint', 'area', 'peak'):
        raise RunnerError(f'assessment_rule is endpoint, area or peak, got {v!r}')
    return v == 'area'


def _peak(levers):
    """563c: whether assessment_rule is peak (`_area` checks the value)."""
    return levers.get('assessment_rule') == 'peak'


def incidence_method(levers):
    """315c: the lever `incidence`: 'proportional' (default, the model as before) or 'etb' (the pack's published decile shares where it has them)."""
    m = levers.get('incidence', 'proportional')
    if m not in bd.METHODS:
        raise RunnerError(f'incidence must be one of {bd.METHODS}, not {m!r}')
    return m


def incidence_scope(levers):
    """354c: the lever `incidence_scope`: 'six' (default, the model as before: the non-payer saving M4a to M4c and DH1c cover the six retired taxes) or 'nine' (the three phase-two taxes
    the replacement rule retires join them; each takes the incidence method's decile shares). `nine` without the replacement rule is refused in `core_run`: the three never retire."""
    s = levers.get('incidence_scope', 'six')
    if s not in bd.SCOPES:
        raise RunnerError(f'incidence_scope must be one of {bd.SCOPES}, not {s!r}')
    return s


def horizon(levers):
    """295c: the lever `horizon_years`, a whole number of years from 100 (today, the default) to 300; core_run runs the years of the paths it is given."""
    h = levers.get('horizon_years', T)
    if isinstance(h, bool) or not isinstance(h, int) or not T <= h <= 300:
        raise RunnerError(f'horizon_years must be a whole number from {T} to 300, not {h!r}')
    return h


def promise(levers):
    """313c: the lever `promise_cover` (c, a number from 0; 0 off) and `promise_fall` (the reference fall, in (0, 1)); 339c: `promise_k`, the years of falls the reserve covers (whole, from 1, over 1 needs c above 0); None when off, so a run and its record are as before."""
    c, f, k = levers.get('promise_cover', 0), levers.get('promise_fall', 0.3), levers.get('promise_k', 1)
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in (c, f, k)) or c < 0 or not 0 < f < 1 or k < 1 or k != int(k) or (k > 1 and c == 0):
        raise RunnerError(f'promise_cover is a number from 0 (0 off), promise_fall lies in (0, 1), promise_k a whole number from 1 (over 1 needs promise_cover above 0): {c!r}, {f!r}, {k!r}')
    return dict(cover=float(c), fall=float(f), **({'k': int(k)} if k > 1 else {})) if c > 0 else None


def lever(default, read):
    """A `Ctx` field read from the lever file: `read(levers)`."""
    return field(default=default, metadata={'read': read})


@dataclass(frozen=True)
class Ctx:
    pack: object
    reg: dict
    mp: dict               # the lever file's pack_mappings
    tier1: tuple           # ids drawn at level 2 and swung by the tornado
    ids: frozenset         # the manifest's output ids: what `samples` accepts
    once: frozenset        # the ids the manifest marks `once_not_per_schedule`: the only ids a group's `static` may return
    centre: dict           # id -> central value, for every id the run reads or draws
    rec: dict              # retired taxes' receipts, ascending (revenue.taxes)
    bill: np.ndarray
    income: np.ndarray
    gdp0: float
    exp: float
    gdp_g: float
    cache: dict
    anchor: object = lever(None, la.setting)   # line_anchor.setting(levers) (341c): None (the arm as before) or the anchor, a fraction a year over the index
    anchor_up: bool = lever(False, la.up)   # line_anchor.up(levers) (435c): true under `raise`, the anchor also lifts a year in which the arm is below it
    arch: object = lever(None, ar_sw.setting)   # architecture.setting(levers) (431c): None (off) | the ring-fence, the gate, the backstop's recovery rule
    area: bool = lever(False, _area)   # 505c: lever assessment_rule 'area': the tax is the area under the rate between the old and the new wealth
    arm: object = 'legacy'              # 'legacy' or 'household' (arm.build: a dict names the scenario): read by core_run
    declare: object = lever(None, dc.setting)   # declare.setting(levers) (428c): None (everyone declares true values) or the declaration types
    eff: object = lever(None, ef.setting)   # effects.setting(levers) (311c): None, every effect lever 0
    eros: object = lever(None, ef.erosion)   # effects.erosion(levers) (496c): None (off) | the rate-dependent base change
    fcap: object = lever(None, wf.cap_setting)   # waterfall.cap_setting(levers) (336c): None, no fund cap | {'multiple', 'use'}
    fflow: object = lever(None, fr.setting)   # flow_rule.setting(levers) (396c): None, no flow ceiling | {'form', 'level', 'k'}
    fund: object = None                 # fund_switches.setting (216c): None, every fund switch off
    funits: object = lever(None, un.setting)   # units.setting(levers) (507c): None (off) | dict(loan_gdp, loan_years, loan_rate_pct)
    gov: object = lever(None, fs.cost)   # fund_switches.cost (304c): None, the fund pays its own running cost
    inc: str = lever('proportional', incidence_method)   # incidence(levers) (315c): the lever `incidence`, 'proportional' (default) or 'etb'
    infl: object = lever(None, sw.inflation)   # switches.inflation(levers) (549c): None (p = 0) | the rate p of the lever `inflation_tax`
    lbound: object = lever(None, wf.bound_setting)   # waterfall.bound_setting(levers) (349c): None | 'a3' | the multiple of GDP the l A part of L* is capped at
    levy: object = lever(None, lv.setting)   # levy.setting (284c): None, M1b is I-D7a every year; else {'tau'}, the credited levy
    lines: str = lever('persons', lg.setting)   # line_growth.setting(levers) (338c): 'persons' (default, as before) or 'cohort'
    lless: object = lever(None, wf.less_setting)   # waterfall.less_setting(levers) (498c): None (off) | k, the reserve units taken off L*
    lnet: object = lever(None, sw.lien_netting)   # switches.lien_netting(levers) (433c): None (net, default) | 'gross': the assessment reads the gross pension
    order: object = lever(None, fs.order)   # fund_switches.order (276c): None, the replacement rule's parallel order
    paydown: object = lever(None, wf.paydown_setting)   # waterfall.paydown_setting(levers) (410c): None | dict(q, how, rate, stock)
    peak: bool = lever(False, _peak)   # 563c: assessment_rule 'peak': a change is charged at the rate of the higher of the old and new wealth
    pglien: object = lever(None, sw.pension_gain_lien)   # switches.pension_gain_lien(levers) (425c; on by default, 433c): None (off) | True: the gain tax of a unit-free line is a lien
    promise: object = lever(None, promise)   # promise(levers) (313c): None, no coverage floor | {'cover', 'fall'}
    rate: object = lever(None, ths.rate_setting)   # threshold.rate_setting(levers) (399c): the lever `rate_control`
    regime: object = lever(None, wf.regime)   # waterfall.regime(levers) (339c): None (rule), or the backstop or the capped promise
    rsize: object = lever(None, wf.return_size_setting)   # waterfall.return_size_setting(levers) (401c): None | dict(base, floor, q)
    runit: object = lever(None, wf.unit_setting)   # waterfall.unit_setting(levers) (320c): None, A from the receipts | the percent of GDP A is tied to
    scen: object = lever(None, scn.setting)   # scenarios.setting(levers) (480c): None (off) | dict(block, stress), the resampled history and the named stress
    scope: str = lever('six', incidence_scope)   # incidence_scope(levers) (354c): the lever `incidence_scope`, 'six' (default, as before) or 'nine' (the three phase-two taxes join the non-payer saving, rescaled to the household bill: needs the replacement rule)
    settle: object = lever(None, sw.settlement)   # switches.settlement(levers) (500c): None (every lever at its default) | the book keywords
    shift: object = lever(None, scn.shift_setting)   # scenarios.shift_setting(levers) (480c): None (off) | the fraction added to the fund's return path
    sret: object = lever(None, fs.short_return)   # fund_switches.short_return(levers) (495c): None (off) | dict(rate, floor), the short reserve's own return
    step: object = lever(None, stp.setting)   # stepping.setting(levers) (491c): None (off, the walk-side levels by passes) | True: set year by year in one walk
    thr: object = lever(None, ths.setting)   # threshold.setting (298c): None, a fixed threshold
    window: object = lever(None, wn.setting)   # window.setting(levers) (446c): None (off) | dict(mix, shares, stagger, base, rd, phi1, select): each line's cash is its window's settlement
    xfer: object = lever(None, tx.setting)   # 503c: transfers.setting(levers): None (off) | the top lines' spending or gift
    years: int = lever(100, horizon)   # horizon(levers) (295c): the years level 1 and level 2 draw, 100 to 300


def context(pack, reg, levers, tier1, manifest_ids, once=()):
    levers = scn.expand(levers, float(reg[RET['mean']].central))          # 480c: X4 and X5 set the window, the fund's return and the lag
    mp = levers['pack_mappings']
    ids = dict.fromkeys([*tier1, *RET.values(), *SHAPE, *RUN])
    miss = [i for i in ids if i not in reg or reg[i].central is None]
    if miss:
        raise RunnerError(f'register rows missing or without a central value: {miss}')
    one = lambda ds, **w: pk.lookup(pack, ds, **w)[0]
    bill, income = bd.pack_deciles(pack)
    gdp_g = float(np.mean(rv.gdp_growth(pack, rt.real_series(pack)[0])))
    return Ctx(pack, reg, mp, tuple(tier1), frozenset(manifest_ids), frozenset(once), {i: float(reg[i].central) for i in ids}, rv.taxes(pack, mp['x2']['lines'], mp['parts']), bill, income,
               one('wealth_distribution', variable='gdp', band='all')['value'], one('public_expenditure', function='total')['pct_gdp'], gdp_g, {},
               **{f.name: f.metadata['read'](levers) for f in fields(Ctx) if 'read' in f.metadata})


def _history(pack):
    """480c: (years, real returns, GDP-per-head growth) of the pack's usable years, as fractions."""
    years, real = rt.real_series(pack)
    return years, real / 100.0, rv.gdp_growth(pack, years)

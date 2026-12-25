"""
runner.py -- the two-level run (model v3, stage V3-10)
=====================================================
Layer L4 (architecture.md 5.1). Imports numpy, the core modules and `groups` (the output groups, brief 084c); no file is read and nothing runs at import (R8). No country or tax is named
here (R11): the pack, the register, the lever file, the tier 1 list and the manifest's output ids arrive as arguments (the payer-side taxes are in the lever file).

TWO LEVELS (architecture.md 2.8, 3.1; stage-c-decisions items 4, 6, 7)
----------------------------------------------------------------------
Level 1: for fixed inputs (every register row at its central value), N1 paths of the AR(1) generator, in chunks of CHUNK paths folded into the kernel's
line axis, each named schedule on the same paths. Level 2: N2 Latin hypercube draws of every tier 1 input, each with N2P paths on common random numbers
(the same standard normal innovations for every draw and schedule); each result is the mean over the draw's paths, so the P10 to P90 of a Level2 array is
the range of the level 1 mean. `Samples` (level 1) and `Level2` are separate objects: the first holds one entry per path, the second one per draw.

WHAT A HEADLINE READS
---------------------
Paths are real arithmetic returns (returns.py) with a constant real GDP-per-head growth, the mean of the pack's own history (no register row holds one).
Horizons are per path: transition = years 1 to the fill year (to the last year if the reserve never fills); short = the `horizon` years after it (nan
for a path that never fills); long = years 51 to 100. M1 is a ratio of sums over the window; M2 (in life) and M4a are read over the same window; M3
is over the first generation. Everything else (taxes retired, fund) is revenue.py's. The kernel is run once through burden.line_flows; the wealth
tax receipts it gives equal revenue.run_lines' (a test), so M1 is built from them and the second run is left for `full=True`.

INPUTS THE RUN READS (everything else stays central; see READ and `reads`)
---------------------------------------------------------------------------
Return mean, SD and lag-1 (I-D1a, I-D1b, I-D1b2): the generator. Wealth over GDP (I-D4a): every line's wealth scaled by the draw over the central.
Loss of base to behaviour (I-D5a): the wealth of the lines at or above the threshold at launch is scaled by one minus it. The incidence shares that
have a pack row (the lever file's pointers into the household incidence table): the by-decile M4a at level 2. A tier 1 input with none of these is drawn
and reaches no headline of this stage; its tornado swing is exactly zero and it is not run. That includes the incidence shares, which move a tax's pounds
between deciles and leave the overall M4a unchanged.
"""

from __future__ import annotations

import hashlib
import time
from dataclasses import dataclass, replace

import numpy as np

from model_v3.core import architecture as ar_sw
from model_v3.core import base as bs
from model_v3.core import burden as bd
from model_v3.core import declare as dc
from model_v3.core import effects as ef
from model_v3.core import flow_rule as fr
from model_v3.core import kernel as K
from model_v3.core import levy as lv
from model_v3.core import pack as pk
from model_v3.core import returns as rt
from model_v3.core import revenue as rv
from model_v3.core import scenarios as scn
from model_v3.core import schedule as sc
from model_v3.core import stepping as stp
from model_v3.core import support as U
from model_v3.core import threshold as ths
from model_v3.core import units as un
from model_v3.core import waterfall as wf
from model_v3.core import window as wn
from model_v3.runner import arm as ab
from model_v3.runner import flow_switches as fsw
from model_v3.runner import fund_switches as fs
from model_v3.runner import line_anchor as la
from model_v3.runner import line_growth as lg
from model_v3.runner import switches as sw
from model_v3.runner import transfers as tx
from model_v3.runner.groups import GROUPS
from model_v3.runner.pool import pmap, reps

T = 100
N1, N2, N2P, CHUNK = 10_000, 200, 1_000, 1_000
HORIZONS = ('transition', 'short', 'long')
RET = {'mean': 'I-D1a', 'sd': 'I-D1b', 'phi': 'I-D1b2'}
SHAPE = ('I-D4a', 'I-D5a')
RUN = ('I-D14a', 'I-D14b', 'I-D14c', 'I-D14d', 'I-D14e', 'I-D14f', 'I-D7a', 'I-D7e', 'I-D7f', 'I-D7g', 'I-D7h', 'I-D7i', 'I-D7j', 'I-D8a', 'I-D11a', 'I-D11b', 'I-D11c')
Z90 = 1.2815515655446004
TAIL = 0.0013498980316301     # the normal probability beyond three standard deviations: the quantile map of draw_theta stops at plus and minus three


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
    anchor: object = None               # line_anchor.setting(levers) (341c): None (the arm as before) or the anchor, a fraction a year over the index
    anchor_up: bool = False             # line_anchor.up(levers) (435c): true under `raise`, the anchor also lifts a year in which the arm is below it
    arch: object = None                 # architecture.setting(levers) (431c): None (off) | the ring-fence, the gate, the backstop's recovery rule
    area: bool = False                  # 505c: lever assessment_rule 'area': the tax is the area under the rate between the old and the new wealth
    arm: object = 'legacy'              # 'legacy' or 'household' (arm.build: a dict names the scenario): read by core_run
    declare: object = None              # declare.setting(levers) (428c): None (everyone declares true values) or the declaration types
    eff: object = None                  # effects.setting(levers) (311c): None, every effect lever 0
    eros: object = None                 # effects.erosion(levers) (496c): None (off) | the rate-dependent base change
    fcap: object = None                 # waterfall.cap_setting(levers) (336c): None, no fund cap | {'multiple', 'use'}
    fflow: object = None                # flow_rule.setting(levers) (396c): None, no flow ceiling | {'form', 'level', 'k'}
    fund: object = None                 # fund_switches.setting (216c): None, every fund switch off
    funits: object = None               # units.setting(levers) (507c): None (off) | dict(loan_gdp, loan_years, loan_rate_pct)
    gov: object = None                  # fund_switches.cost (304c): None, the fund pays its own running cost
    inc: str = 'proportional'           # incidence(levers) (315c): the lever `incidence`, 'proportional' (default) or 'etb'
    lbound: object = None               # waterfall.bound_setting(levers) (349c): None | 'a3' | the multiple of GDP the l A part of L* is capped at
    levy: object = None                 # levy.setting (284c): None, M1b is I-D7a every year; else {'tau'}, the credited levy
    lines: str = 'persons'              # line_growth.setting(levers) (338c): 'persons' (default, as before) or 'cohort'
    lless: object = None                # waterfall.less_setting(levers) (498c): None (off) | k, the reserve units taken off L*
    lnet: object = None                 # switches.lien_netting(levers) (433c): None (net, default) | 'gross': the assessment reads the gross pension
    order: object = None                # fund_switches.order (276c): None, the replacement rule's parallel order
    paydown: object = None              # waterfall.paydown_setting(levers) (410c): None | dict(q, how, rate, stock)
    pglien: object = None               # switches.pension_gain_lien(levers) (425c; on by default, 433c): None (off) | True: the gain tax of a unit-free line is a lien
    promise: object = None              # promise(levers) (313c): None, no coverage floor | {'cover', 'fall'}
    rate: object = None                 # threshold.rate_setting(levers) (399c): the lever `rate_control`
    regime: object = None               # waterfall.regime(levers) (339c): None (rule), or the backstop or the capped promise
    rsize: object = None                # waterfall.return_size_setting(levers) (401c): None | dict(base, floor, q)
    runit: object = None                # waterfall.unit_setting(levers) (320c): None, A from the receipts | the percent of GDP A is tied to
    scen: object = None                 # scenarios.setting(levers) (480c): None (off) | dict(block, stress), the resampled history and the named stress
    scope: str = 'six'                  # incidence_scope(levers) (354c): the lever `incidence_scope`, 'six' (default, as before) or 'nine' (the three phase-two taxes join the non-payer saving, rescaled to the household bill: needs the replacement rule)
    settle: object = None               # switches.settlement(levers) (500c): None (every lever at its default) | the book keywords
    shift: object = None                # scenarios.shift_setting(levers) (480c): None (off) | the fraction added to the fund's return path
    sret: object = None                 # fund_switches.short_return(levers) (495c): None (off) | dict(rate, floor), the short reserve's own return
    step: object = None                 # stepping.setting(levers) (491c): None (off, the walk-side levels by passes) | True: set year by year in one walk
    thr: object = None                  # threshold.setting (298c): None, a fixed threshold
    window: object = None               # window.setting(levers) (446c): None (off) | dict(mix, shares, stagger, base, rd, phi1, select): each line's cash is its window's settlement
    xfer: object = None                 # 503c: transfers.setting(levers): None (off) | the top lines' spending or gift
    years: int = 100                    # horizon(levers) (295c): the years level 1 and level 2 draw, 100 to 300


@dataclass(frozen=True)
class Level2:
    inputs: dict           # id -> (N2,) the draws
    samples: dict          # output id -> {key: (N2,)}, the mean over each draw's paths
    specs: tuple           # schedule names in the order run


class RunnerError(ValueError):
    """An input the run needs is missing or a draw left its admissible region."""


def _area(levers):
    """505c: the lever assessment_rule, endpoint (default, also when absent) or area."""
    v = levers.get('assessment_rule', 'endpoint')
    if v not in ('endpoint', 'area'):
        raise RunnerError(f'assessment_rule is endpoint or area, got {v!r}')
    return v == 'area'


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
               anchor=la.setting(levers),
               anchor_up=la.up(levers),
               arch=ar_sw.setting(levers),
               area=_area(levers),
               declare=dc.setting(levers),
               eff=ef.setting(levers),
               eros=ef.erosion(levers),
               fcap=wf.cap_setting(levers),
               fflow=fr.setting(levers),
               funits=un.setting(levers),
               gov=fs.cost(levers),
               inc=incidence_method(levers),
               lbound=wf.bound_setting(levers),
               levy=lv.setting(levers),
               lines=lg.setting(levers),
               lless=wf.less_setting(levers),
               lnet=sw.lien_netting(levers),
               order=fs.order(levers),
               paydown=wf.paydown_setting(levers),
               pglien=sw.pension_gain_lien(levers),
               promise=promise(levers),
               rate=ths.rate_setting(levers),
               regime=wf.regime(levers),
               rsize=wf.return_size_setting(levers),
               runit=wf.unit_setting(levers),
               scen=scn.setting(levers),
               scope=incidence_scope(levers),
               settle=sw.settlement(levers),
               shift=scn.shift_setting(levers),
               sret=fs.short_return(levers),
               step=stp.setting(levers),
               thr=ths.setting(levers),
               window=wn.setting(levers),
               xfer=tx.setting(levers),
               years=horizon(levers),
               )


def _history(pack):
    """480c: (years, real returns, GDP-per-head growth) of the pack's usable years, as fractions."""
    years, real = rt.real_series(pack)
    return years, real / 100.0, rv.gdp_growth(pack, years)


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


def reads(ctx):
    """Ids the tornado must run: the generator's three and the two that shape the base. The incidence shares only move a retired tax's pounds between
    income deciles, so the overall M4a does not change with them (the by-decile O4a does, at level 2); they are patched into the pack, not run."""
    return (set(RET.values()) | set(SHAPE)) & set(ctx.tier1)


def draw_theta(rng, ctx, ids, n):
    """n Latin hypercube draws of each id, {id: (n,)}: the register's low, central and high are the 10th, 50th and 90th percentiles. The three return
    rows go through returns.level2_draw; the others map a normal quantile with the spread of the side the draw falls on, within three standard deviations (the Latin hypercube is
    laid over that range, so no tier 1 row leaves its physical range). A row whose low is zero has a
    floor there: its 10th percentile can only be met by a tenth of the draws at the floor, so those draws are zero. Any other negative draw of a row
    whose low is not negative raises (not clipped)."""
    ids = list(ids)
    out = rt.level2_draw(rng, {k: ctx.reg[i] for k, i in RET.items()}, n)
    out = {RET[k]: v for k, v in out.items()}
    for i in ids:
        if i in out:
            continue
        r = ctx.reg[i]
        z = rt._ppf(TAIL + (1 - 2 * TAIL) * (rng.permutation(n) + rng.random(n)) / n)
        out[i] = r.central + z * np.where(z > 0, r.high - r.central, r.central - r.low) / Z90
        if r.low == 0:
            out[i] = np.maximum(out[i], 0.0)
        if r.low >= 0 and (out[i] < 0).any():
            raise RunnerError(f'{i}: a draw below zero for a row whose low is {r.low}: not clipped')
    return {i: out[i] for i in ids}


def paths(eps, mean, sd, phi):
    """(T, P) real arithmetic returns from fixed standard normal innovations: the recursion of returns.ar1_paths, so the same eps gives common random numbers."""
    x = np.empty_like(eps)
    x[0] = eps[0]
    for t in range(1, len(eps)):
        x[t] = phi * x[t - 1] + np.sqrt(1 - phi * phi) * eps[t]
    return rt._checked((mean + sd * x) / 100)


def shaped(ctx, theta, ratio):
    """The base for one threshold ratio with the wealth scale (I-D4a over its central) and the behavioural loss (I-D5a, payer lines at launch) applied."""
    if ratio not in ctx.cache:
        ctx.cache[ratio] = bs.build_base(ctx.pack, ctx.reg, ratio)
    b = ctx.cache[ratio]
    k = theta['I-D4a'] / ctx.centre['I-D4a'] * np.where(b.wealth >= b.w_min, 1.0 - theta['I-D5a'] / 100.0, 1.0)
    return replace(b, wealth=b.wealth * k, wealth_bn=b.wealth_bn * k, V0={r: v * k for r, v in b.V0.items()})


def patched(ctx, theta):
    """The pack with the household incidence rows named by the lever file's pointers set to this draw's values (only where they differ from central)."""
    tabs = dict(ctx.pack.tables)
    for i, (ds, where, col) in ctx.mp['x1_pointers'].items():
        if ds == 'household_incidence' and i in theta and theta[i] != ctx.centre.get(i, theta[i]):
            tabs[ds] = [dict(r, **{col: theta[i]}) if all(r.get(k) == v for k, v in where.items()) else r for r in tabs[ds]]
    return replace(ctx.pack, tables=tabs)


@dataclass(frozen=True)
class Env:
    """What a group reads besides `Raw`: `ctx`, `theta` (a draw's inputs), the `pack`, the lambdas `lam`, `arm(base)` (the run's arm for a base) and `rng(name)`: a Generator from the run stream's SeedSequence plus `key` and a hash of the name; it draws nothing."""
    ctx: object
    theta: dict
    pack: object
    lam: dict
    seq: object
    key: tuple
    arm: object = None                  # base -> the run's `arm.Arm` (the layer-3.5 groups cannot import arm.py), 126c

    def rng(self, name):
        h = int.from_bytes(hashlib.sha256(name.encode()).digest()[:4], 'big')
        return np.random.default_rng(np.random.SeedSequence(entropy=self.seq.entropy, spawn_key=(*self.seq.spawn_key, *self.key, h)))


def env_of(ctx, theta, seq=None, key=()):
    return Env(ctx, theta, ctx.pack, dict(lam_C=theta['I-D14a'] / 100, lam_D=theta['I-D14b'] / 100, **sw.lien_kw(ctx), **({'threshold_path': ctx.thr} if ctx.thr else {})), np.random.SeedSequence(0) if seq is None else seq, tuple(key), lambda b: ab.build(ctx.arm, ctx, theta, b))


@dataclass(frozen=True)
class Raw:
    """The core results of one schedule on one block of paths, as the output groups read them: the shaped base and rate, the burden run's line flows, the receipts (`run`), revenue.py's result `r`, the
    per-horizon window bounds `lo` and `hi` (1-based years), `ok` (the reserve fills), the retired taxes' incidence `inc`, the paths, the consumption share, the horizon and the arm's run record `arm`."""
    spec: dict
    base: object
    rate: object
    fl: dict
    run: dict
    r: dict
    lo: dict
    hi: dict
    ok: np.ndarray
    inc: np.ndarray
    g: np.ndarray
    gdp_g: np.ndarray
    c: float
    h: int
    arm: dict = None
    order: tuple = None                 # 354c: the taxes the incidence `inc` and r['P5'] cover, in order (the six, or the nine under incidence_scope nine)
    scale: float = 1.0                  # 354c: the nine's rescale factor (1.0 under `six`)
    thr: dict = None                    # 317c: the triggered threshold's levels k (T, P), the conditions that held a step (T, P), the passes and the paths still moving


def core_run(ctx, theta, spec, g, gdp_g, full=False, tweak=None):
    """317c: ctx.thr 'triggered' is a fixed point: pass 0 walks the staircase calendar, each next pass sets every path's levels from the last pass's share of the six replaced and fund over liabilities (ths.levels) and walks again, until no
    level moves or `max_passes` (raw.thr: k, wait, passes, unsettled). Anything else is one pass, exactly as before."""
    s = ctx.thr
    if ctx.rate or (s and s.get('path') == 'controlled'):
        return _controlled(ctx, theta, spec, g, gdp_g, full, tweak, s)
    if not s or s.get('path') != 'triggered':
        return _core_pass(ctx, theta, spec, g, gdp_g, full, tweak)
    k = None
    for n in range(1, int(s.get('max_passes', 40)) + 1):
        raw = _core_pass(ctx, theta, spec, g, gdp_g, full, tweak, {**s, 'k': k})
        f, rp = raw.r.get('fund'), raw.r.get('repl')
        if f is None or rp is None:
            raise ValueError("threshold_path 'triggered' needs the waterfall fund and a replacement rule (--fund waterfall --replacement ...)")
        due = f['due'] + f['cost_due']
        k2, wait = ths.levels(s, rp['phi_six'], np.where(due > 1e-9, f['stock'] / np.maximum(due, 1e-9), np.inf))
        moved = (k2 != (ths.phase_levels(k2.shape[0], s) if k is None else k)).any(axis=0)
        object.__setattr__(raw, 'thr', dict(k=k2, wait=wait, passes=n, unsettled=moved))        # (Raw is frozen)
        if not moved.any():
            return raw
        k = k2
    return raw


def _controlled(ctx, theta, spec, g, gdp_g, full, tweak, s):
    """386c, 399c: the council's walk-side instruments, the threshold (`s`, path controlled) and the rate multiplier (ctx.rate), are a fixed point like 317c's: pass 0 holds the start levels, each next pass sets every path's levels from the last pass's observed runway
    (ths.control_levels: the level of a year reads the years before it) and walks again, until no level of either instrument moves or the largest `max_passes`. 491c: with `ctx.step` one walk sets the levels year by year (core/stepping.py; raw.thr['stepping'] says which) (raw.thr: k the threshold's levels the last pass walked, next the levels the rule gives, pending, passes, unsettled, started; rate_k, rate_next, rate_pending the rate's)."""
    ct = ths.control(s) if s and s.get('path') == 'controlled' else None
    top = spec['knots'][-1][1] if spec.get('knots') else spec['tau_m']
    pol = (ctx.order or {}).get('policy')                                        # 481c: with the priority rule on, it sets the levels and the rate's floor
    cr = ths.rate_control({**ctx.rate, **({'m_lo': pol['rate_floor']} if pol else {})}, top) if ctx.rate else None
    lad = ths.rate_ladder(cr) if cr else None
    k = kr = None
    why = stp.refusal(ctx, ct) or stp.hook_refusal(rv.rp.Replacement) if ctx.step else None
    step = stp.Stepper(ct, cr, bool(pol), *np.shape(g)) if ctx.step and not why else None
    for n in range(1, max(c['max_passes'] for c in (ct, cr) if c) + 1):
        thr = step.path() if step else {**(ct or {'path': 'fixed'}), **({'k': k} if ct else {}), **({'mu': lad[kr]} if cr and kr is not None else {})}
        raw = _core_pass(ctx, theta, spec, g, gdp_g, full, tweak, thr, step)
        if step:
            k, kr = step.k, step.kr                                                  # the levels the walk used: the rule below checks them
        rp = raw.r.get('repl')
        if rp is None or 'runway' not in rp:
            raise ValueError("threshold_path 'controlled' and rate_control need the waterfall fund and a replacement rule (--fund waterfall --replacement ...)")
        out, moved = {}, np.zeros(rp['started'].shape[1], bool)
        if ct:
            k2, pend = (rp['policy']['thr_level'], np.zeros_like(rp['policy']['thr_level'])) if pol else ths.control_levels(rp['runway'], rp['started'], ct)
            used = np.broadcast_to(ths.pass0_levels(k2.shape[0], ct), k2.shape) if k is None else k
            mv = (k2 != used).any(axis=0)
            out.update(k=used, next=k2, pending=pend, passes=n, unsettled=mv, started=rp['started'])
            moved, k = moved | mv, k2
        if cr:
            r2, rpend = (rp['policy']['rate_level'], np.zeros_like(rp['policy']['rate_level'])) if pol else ths.control_levels(rp['runway'], rp['started'], cr, ths.rate_start(cr))
            used = np.full_like(r2, ths.rate_start(cr)) if kr is None else kr
            mv = (r2 != used).any(axis=0)
            out.update(mu=lad[used], rate_k=used, rate_next=r2, rate_pending=rpend, passes=n, rate_unsettled=mv, started=rp['started'])
            moved, kr = moved | mv, r2
        out['unsettled'] = moved
        if ctx.step:
            out['stepping'] = why or stp.STEPPED
        object.__setattr__(raw, 'thr', out)
        if not moved.any():
            return raw
        if step:
            raise RunnerError(f'council_stepping: the rule gives other levels than the walk used on {int(moved.sum())} paths')
    return raw


def _tap_declare(ctx, base, lam):
    """428c: the burden's blocks when declaration types are blocks of the walk beside the death phases (nothing when the lever is off)."""
    if not ctx.declare: return {}
    n = lam.get('n_phase', 6)
    return dict(n_phase=n * len(ctx.declare['alpha']), weights=dc.weights(ctx.declare, base.weights, n))


def _core_pass(ctx, theta, spec, g, gdp_g, full=False, tweak=None, thr=None, step=None):
    """One schedule (`spec`) on the paths g (T, P): the core modules run once, kept raw, under the arm `ctx.arm`. `full` takes the receipts from revenue.run_lines (the same numbers, a test); `tweak` maps the base."""
    g, gdp_g = np.asarray(g, float), np.asarray(gdp_g, float)
    if ctx.scen and ctx.scen['block'] and not isinstance(ctx.arm, str) and fsw.gdp_paths(ctx.arm) != 'off':
        raise RunnerError('path_resampling draws the GDP growth with the return: it cannot run beside the arm\'s gdp_paths')
    g, gdp_g = scn.paths(ctx.scen, lambda: _history(ctx.pack), g, gdp_g)                       # 480c: resampled history and the named stresses (None: nothing)
    g, gdp_g, gh = ef.apply(ctx.eff, g, gdp_g)                      # 311c: effect levers (None: nothing); gh the households' own return, the fund and the state's ledger keep g
    T, P = g.shape                                                            # 295c: the run's years are the rows of g (the module's T is the default horizon)
    b, plan = tx.split(shaped(ctx, theta, spec['ratio']), ctx.xfer); b = (tweak or (lambda x: x))(b)   # 503c: recipient lines (off: as is), then the tweak
    rate = sc.knots_function(spec['knots'], b.w_min) if spec.get('knots') else sc.rate_function(spec['k_ln'], spec['tau_0'], spec['tau_m'], b.w_min, 'logistic_ln')      # 397c: a curve by knots
    if ctx.area:                                                                                                     # 505c
        rate = sc.with_area(rate, sc.knots_area(spec['knots'], b.w_min), spec['knots'][-1][1]) if spec.get('knots') else sc.with_area(rate, sc.area_function(spec['k_ln'], spec['tau_0'], spec['tau_m'], b.w_min, 'logistic_ln'), spec['tau_m'])
    lam, ar = {**env_of(ctx, theta).lam, **sw.phase_kw(ctx.arm), **({'threshold_path': thr} if thr else {})}, ab.build(ctx.arm, ctx, theta, b, g, gdp_g)
    ar = tx.hooked(ar, b, plan)
    if thr and thr.get('mu') is not None and ar.name == 'legacy':
        raise RunnerError('rate_control needs the household arm: the legacy arm walks the years without the council')
    make = scn.hook(ctx.scen, ar.make)
    c, tap = ar.c, (bd.Tap(b, gdp_g, len(b.labels), P, **{**{k: lam[k] for k in ('n_phase', 'index') if k in lam}, **_tap_declare(ctx, b, lam)}) if ar.name != 'legacy' else None)    # 152c: the household arm walks the years once: the ledger's walk (revenue.run_lines) feeds the burden's line flows
    kw = fs.kw(ctx, theta['I-D14f'])                                           # 497c
    if ctx.promise and 'repl' not in kw:
        raise RunnerError('promise_cover > 0 gates the replacement rule: it needs --fund waterfall with the replacement')
    if ctx.promise:
        kw['repl'] = {**kw['repl'], 'cover': ctx.promise['cover'], 'ahead': ctx.promise.get('k', 1)}
    if (ctx.order or {}).get('council') is not None and 'repl' not in kw:
        raise RunnerError('council_control gates the replacement rule: it needs --fund waterfall with the replacement')
    if ctx.funits and ('waterfall' not in kw or 'repl' not in kw or not step):
        raise RunnerError('fund_units needs --fund waterfall with the replacement, council_stepping on and a controlled threshold or rate control')
    if (ctx.runit or ctx.lbound or ctx.lless or ctx.rsize or ctx.paydown) and 'waterfall' not in kw:
        raise RunnerError('reserve_unit_gdp, l_bound, l_target_less, return_size_effect and debt_paydown_share need --fund waterfall')
    if ctx.fcap and ('waterfall' not in kw or ctx.fcap['use'] != 'rebate' and 'repl' not in kw):
        raise RunnerError('fund_cap needs --fund waterfall, and cap_release replace and replace_safe need the replacement too')
    if ctx.fcap and ctx.fcap.get('gap') and 'repl' not in kw:
        raise RunnerError('fund_cap_gap reads the council\'s replaced revenue D: it needs --fund waterfall with the replacement')
    if ctx.fflow and ('waterfall' not in kw or 'repl' not in kw):
        raise RunnerError('flow_cap needs --fund waterfall with the replacement')
    if ctx.arch and ('waterfall' not in kw or ('gate' in ctx.arch and 'repl' not in kw)):
        raise RunnerError('ringfence and repay_* need --fund waterfall, sustain_gate the replacement too')
    kw = wf.attach(kw, ctx.regime)
    if ctx.funits:                                                             # 507c
        kw = {**kw, 'waterfall': {**kw['waterfall'], 'units': ctx.funits}}
    h, ms = int(theta['I-D14e']), theta['I-D8a']
    eta = fsw.tax_eta(ctx)

    def money(run, fl, step=None):
        return rv.revenue(run, ctx.gdp0, ef.levy(ctx.eff, lv.net(ctx.levy, theta, g, gdp_g), T), ctx.rec, g, ctx.exp, c, int(theta['I-D14d']), ms, ms, h, ar.safe(T, P), theta['I-D14f'] / 100, eta=eta, fl=fl, step=step, **ef.fund_kw(ctx.eff, kw))
    fl = None if tap else bd.line_flows(b, rate, gh, gdp_g, c, hook=make(), **lam)
    if (ctx.settle or {}).get('refund_units') and not (ctx.area and tap):
        raise RunnerError('refund_form units needs assessment_rule area and the household arm')
    if ctx.declare and not tap:
        raise RunnerError('declaration needs the household arm')
    if ctx.window and tap is None:
        raise RunnerError('assessment_window needs the household arm: the legacy arm takes its receipts from line_flows')
    got = []                                                                          # 491c: the fund's result when the fund drives the walk
    if ctx.eros and not (tap or full or ctx.promise):
        raise RunnerError('effect_erosion_pct and effect_migration_pct need the household arm')
    if tap or full or ctx.promise:
        drive = dict(make=make, drive=lambda run, advance: (setattr(step, 'advance', advance), got.append(money(run, None, step)))) if step else {}
        run, fl = rv.run_lines(b, rate, gh, gdp_g, c, hook=make(), tap=tap, declare=ctx.declare, window=ctx.window, erosion={**ctx.eros, 'd': theta['I-D5a'] / 100.0} if ctx.eros else None, **lam, **({'claim_phi': ctx.promise['fall']} if ctx.promise else {}), **drive), (tap.flows() if tap else fl)    # (the right side reads the tap after the walk)
    else:
        net, z = np.einsum('tnp,n->tp', fl['net'], fl['wt']) * fl['adults_k'], np.zeros((T, P))
        run = dict(tax=net, refund=z, death_tax=z, heir=z, death_B=z, death_D=z, payers=z, entries=z, exits=z, fall_through=z, gdp_index=np.cumprod(1.0 + gdp_g, axis=0), adults_k=fl['adults_k'])
    r = got[0] if got else money(run, fl)
    names = list(ctx.rec)
    if ctx.scope == 'nine':                                                   # 354c: the nine: the three phase-two taxes' years are in r['P5'] after the six (the replacement rule's order, r['repl']['names'])
        if 'repl' not in r:
            raise RunnerError('incidence_scope nine needs the replacement rule: without it the three phase-two taxes never retire')
        names = list(r['repl']['names'])
    r['P5'] = r['P5'][:, :len(names)]                                         # the replacement rule also times the three phase-two taxes (r['repl']); the incidence is of the retired taxes only (216c), or of the nine (354c)
    fill, ok, one = r['fill'], ~r['unfilled'], np.ones(P, int)
    lo = {'transition': one, 'short': fill + 1, 'long': 51 * one}
    hi = {'transition': np.where(ok, fill, T), 'short': fill + h, 'long': T * one}
    inc = bd.incidence(patched(ctx, theta), names, ctx.mp['parts'], ctx.mp['payer_taxes'], ctx.inc)
    lab, scale = fsw.stated(ar.label, eta), 1.0
    if ctx.scen:
        lab = {**lab, 'history': dict(path_resampling=ctx.scen['block'] or 'off', stress_scenario=ctx.scen['stress'] or 'off', note='a scenario, not a forecast')}
    if ctx.declare:
        lab = {**lab, 'declaration': dc.label(ctx.declare)}
    if ctx.scope == 'nine':                                                   # 354c (N1): one factor so that the nine's pounds equal the household tax bill; stated in the run record
        scale = float(bd.pack_deciles(patched(ctx, theta))[0].sum() / inc.sum())
        inc, lab = inc * scale, {**lab, 'incidence': dict(scope='nine', method=ctx.inc, scale=round(scale, 4), rule='the nine taxes\' pounds per household scaled by one factor to equal the household tax bill (national receipts and the pack differ); the shares by decile are unchanged')}
    return Raw(spec, b, rate, fl, run, r, lo, hi, ok, inc, g, gdp_g, c, h, lab, order=tuple(names), scale=scale)


def headlines(raw, ctx, theta):
    """Per-path results of the headline ids: M1 to M1d, M2 (by band), M4a (by decile), neg and P3h (each by horizon), M3, P1, P7b, fill, unfilled, long_T."""
    r, lo, hi, ok, fl = raw.r, raw.lo, raw.hi, raw.ok, raw.fl
    gate = lambda k, v: np.where(ok, v, np.nan) if k == 'short' else v
    win = lambda x, k: gate(k, rv.window_mean(x, r['gdp'], lo[k], hi[k]))
    ex, t = np.maximum(0.0, r['M1d'] - r['relief']), np.arange(1, len(r['gdp']) + 1)[:, None]
    out = {x: {k: win(r[x], k) for k in HORIZONS} for x in ('M1', 'M1a', 'M1b', 'M1c', 'M1d')}
    out['M2'] = {k: {b_: gate(k, v) for b_, v in bd.m2(fl, lo[k], hi[k]).items()} for k in HORIZONS}
    out['M4a'] = {k: {d: gate(k, v) for d, v in bd.m4(r['P5'], hi[k], raw.inc, ctx.bill, ctx.income)['M4a'].items()} for k in HORIZONS}
    out['M3'] = bd.m3(fl, (theta['I-D11a'], theta['I-D11b'], theta['I-D11c']))
    out['neg'] = {k: np.where(np.isfinite(out['M1'][k]), K.neg(out['M1'][k]), False) for k in HORIZONS}
    out['P3h'] = {k: (ex * (t <= hi[k][None, :])).sum(axis=0) for k in HORIZONS}
    return {**out, 'P1': r['P1'], 'P7b': r['P7b'], 'fill': r['fill'], 'unfilled': r['unfilled'], 'long_T': r['long_year_T']}


def evaluate(ctx, theta, spec, g, gdp_g, full=False, seq=None, key=(), heads=False, only=None):
    """core_run, the headline results, then `{group.NAME: group.per_path(raw, env, again)}`; `heads` (151c) stops after the headlines; `only` (186c) names the groups to run (the rest are left out; each group draws from its own `env.rng(name)`, so a group's result does not depend on which others ran). `seq` and `key` (run stream, chunk or draw) only feed `env.rng`.
    `again(override=None, full=False, tweak=None)` is the core run with the spec changed, run once per (spec, full, tweak)."""
    env = env_of(ctx, theta, seq, key)
    raw = core_run(ctx, theta, spec, g, gdp_g := fsw.gdp(ctx.arm, theta, g, gdp_g, env.rng), full)           # 148c: the per-path GDP growth when `gdp_paths` is on; else the array as given
    if heads: return headlines(raw, ctx, theta)
    seen = {(tuple(sorted(spec.items())), full, None): raw}

    def again(over=None, full=False, tweak=None):
        sp = {**spec, **(over or {})}
        k = (tuple(sorted(sp.items())), full, tweak)
        if k not in seen: seen[k] = core_run(ctx, theta, sp, g, gdp_g, full, tweak)
        return seen[k]

    return {**headlines(raw, ctx, theta), **{m.NAME: m.per_path(raw, env, again) for m in GROUPS if only is None or m.NAME in only}}


def statics(ctx, theta, seq=None, key=()):
    """{group NAME: m.static(env)} for the groups that define it."""
    return {m.NAME: m.static(env_of(ctx, theta, seq, key)) for m in GROUPS if hasattr(m, 'static')}


def short_m1(ctx, theta, spec, g, gdp_g, seq=None, key=(), steps=(30, 60)):
    """195c: the per-path short-window M1 of `evaluate(..., heads=True)`, bit for bit, from a walk of fewer years. The window of a path is the years fill + 1 to fill + h (17 to 21 of the 100 at the final inputs) and the walk runs
    forward, so `core_run` on the first Y rows of the paths gives the same M1 in those years. Y is the first of `steps` (then T) at which every path has filled and its window ends by Y; else the next. The paths' own random
    streams (`gdp_paths`) are drawn over all T rows, so that switch, and the legacy arm (whose lines run over all T years), take the full evaluation."""
    if not (isinstance(ctx.arm, dict) and ctx.arm['arm'] == 'household' and fsw.gdp_paths(ctx.arm) == 'off'): return evaluate(ctx, theta, spec, g, gdp_g, seq=seq, key=key, heads=True)['M1']['short']
    gdp_g = fsw.gdp(ctx.arm, theta, g, gdp_g, env_of(ctx, theta, seq, key).rng)
    for Y in (*steps, T):
        raw = core_run(ctx, theta, spec, g[:Y], gdp_g[:Y])
        if Y == T or (raw.ok.all() and (raw.hi['short'] <= Y).all()): break
    return np.where(raw.ok, rv.window_mean(raw.r['M1'], raw.r['gdp'], raw.lo['short'], raw.hi['short']), np.nan)


def make_ev(ctx, eps, seq=None, heads=False, only=None, m1=False):
    """ev(spec, over=None, g=None, key=()): `evaluate` on the common innovations eps (T, P) with the central inputs updated by `over`, or on the paths g given; `heads`: the headline keys only (151c); `only`: the named groups only (186c);
    `m1` (195c, the O1e roots): {'M1': {'short': per path}} only, by `short_m1`."""
    def ev(spec, over=None, g=None, key=()):
        th = {**ctx.centre, **(over or {})}
        gg = paths(eps, th[RET['mean']], th[RET['sd']], th[RET['phi']]) if g is None else np.asarray(g, float)
        if m1: return {'M1': {'short': short_m1(ctx, th, spec, gg, np.full(gg.shape, ctx.gdp_g), seq, key)}}
        return evaluate(ctx, th, spec, gg, np.full(gg.shape, ctx.gdp_g), seq=seq, key=key, heads=heads, only=only)
    return ev


def cat(parts):
    """Concatenate nested dicts of per-path arrays along the path axis."""
    if isinstance(parts[0], dict):
        return {k: cat([p[k] for p in parts]) for k in parts[0]}
    return np.concatenate(parts)


def mean_of(ev):
    """Reduce a nested evaluation to the mean over paths (nan ignored), as the level 2 draws do; boolean leaves become shares."""
    if isinstance(ev, dict):
        return {k: mean_of(v) for k, v in ev.items()}
    with np.errstate(all='ignore'):
        return np.array([np.nanmean(np.asarray(ev, float)) if np.isfinite(np.asarray(ev, float)).any() else np.nan])


def samples(by_schedule, ids, once=frozenset(), static=None):
    """Output id -> {(schedule, horizon, by, line): array} from {schedule: evaluation}. `by` is a sorted tuple of (name, value); a missing dimension is
    () and `None` stands for no line (architecture.md 2.9). Ids: O1 (five lines), O1a to O1c, O2, O3, O4a, O1f, then each group's `cells(e[NAME])`,
    {output id: {(horizon, by, line): array}}, which gets the schedule put in front. Raises when an id is not in `ids` (the manifest), not declared in the
    group's IDS, or returned by two producers. `static` (from `statics`) is {group NAME: {id: cells}}: stored with schedule None, only for ids in `once`."""
    out = {k: {} for k in ('O1', 'O1a', 'O1b', 'O1c', 'O2', 'O3', 'O4a', 'O1f')}
    owner = dict.fromkeys(out, 'runner')
    if not set(out) <= set(ids):
        raise RunnerError(f'runner ids {sorted(set(out) - set(ids))} are not in the manifest')
    for s, e in by_schedule.items():
        for hz in HORIZONS:
            for x in ('M1', 'M1a', 'M1b', 'M1c', 'M1d'):
                out['O1'][s, hz, (), x] = e[x][hz]
            for oid, x in (('O1a', 'M1a'), ('O1b', 'M1b'), ('O1c', 'M1c')):
                out[oid][s, hz, (), None] = e[x][hz]
            for band, v in e['M2'][hz].items():
                out['O2'][s, hz, (('wealth_band', band),), None] = v
            for d, v in e['M4a'][hz].items():
                out['O4a'][s, hz, (('income_decile', d),), None] = v
            out['O1f'][s, hz, (), None] = np.asarray(e['neg'][hz], float)
        if 'M3' in e: out['O3'][s, 'single', (), None] = e['M3']
        for m in GROUPS:
            for oid, cells in m.cells(e[m.NAME]).items():
                if oid not in ids or oid not in m.IDS:
                    raise RunnerError(f'{m.NAME}: output id {oid} is not in the manifest and in the group\'s IDS')
                if owner.setdefault(oid, m.NAME) != m.NAME:
                    raise RunnerError(f'output id {oid} is returned by {owner[oid]} and by {m.NAME}')
                out.setdefault(oid, {}).update({(s, *k): v for k, v in cells.items()})
    for name, cells in (static or {}).items():
        for oid, cs in cells.items():
            m = next((g for g in GROUPS if g.NAME == name), None)
            if oid not in ids or m is None or oid not in m.IDS or oid not in once:
                raise RunnerError(f'{name}: static output id {oid} is not in the manifest, in the group\'s IDS and once_not_per_schedule')
            if owner.setdefault(oid, name) != name:
                raise RunnerError(f'output id {oid} is returned by {owner[oid]} and by {name}')
            out.setdefault(oid, {}).update({(None, *k): v for k, v in cs.items()})
    return out


def one_path_ok(a):
    """193c: true when no group but `support` reads the return paths: the household arm with market paths, fund_return market and gdp_paths all off (192c). Level 1 then runs the other groups on one path."""
    return isinstance(a, dict) and a['arm'] == 'household' and not a.get('paths') and sw.fund_return(a) == 'safe' and fsw.gdp_paths(a) == 'off'


def tile(x, P):
    """A one-path evaluation repeated over P paths: every array leaf of length 1 on the path axis is repeated, anything else stays."""
    if isinstance(x, dict): return {k: tile(v, P) for k, v in x.items()}
    return np.repeat(x, P, axis=-1) if isinstance(x, np.ndarray) and x.shape[-1:] == (1,) else x


def level1(ctx, specs, rng, n=N1, chunk=CHUNK, theta=None, workers=1, cap=None):
    """Level 1: n paths per schedule in chunks, the same paths for every schedule. Returns (Samples, {'paths', 'unfilled_paths': {schedule: count}}). The chunks' paths are drawn here in order (the
    serial stream) and the evaluations of (chunk, schedule) go through `pmap` (154c): the result does not depend on `workers`. `cap` is the caller's `support.capping` store: a shortfall met in a unit comes back with
    it and is merged in chunk order, the first record standing as in the serial run."""
    th, seq = theta or ctx.centre, rng.bit_generator.seed_seq
    gs = [rt.ar1_paths(rng, th[RET['mean']], th[RET['sd']], th[RET['phi']], getattr(ctx, 'years', T), min(chunk, n - a)) for a in range(0, n, chunk)]
    rp = reps(specs); jobs = [(i, s) for i in range(len(gs)) for s in specs if rp[s] == s]   # one unit per (chunk, distinct spec: a spec two named schedules share is read under both names, 191c), in the serial order: 3 per chunk, 30 per grid point at final size
    def unit(j):
        rec = {} if cap is not None else None
        with U.capping(rec):
            g, sp, key = gs[j[0]], specs[j[1]], (j[0],); gd = np.full(g.shape, ctx.gdp_g)
            if not (one_path_ok(getattr(ctx, 'arm', None)) and not getattr(ctx, 'fund', None) and not getattr(ctx, 'scen', None)): return evaluate(ctx, th, sp, g, gd, seq=seq, key=key), rec    # a fund switch reads the market paths (216c)ec
            rest = evaluate(ctx, th, sp, g[:, :1], gd[:, :1], seq=seq, key=key, only=tuple(m.NAME for m in GROUPS if m.NAME != 'support'))   # 193c: a scenario constant on every path, so one path
            return {**tile(rest, g.shape[1]), 'support': evaluate(ctx, th, sp, g, gd, seq=seq, key=key, only=('support',))['support']}, rec   # the return-path outputs (O7, OD1, OW2) keep the n paths
    outs = pmap(unit, jobs, workers)
    for _, rec in outs:
        for k, v in (rec or {}).items(): cap.setdefault(k, v)
    cs = {s: cat([o for j, (o, _) in zip(jobs, outs) if j[1] == s]) for s in specs if rp[s] == s}; ev = {s: cs[rp[s]] for s in specs}
    return samples(ev, ctx.ids, ctx.once, statics(ctx, th, seq)), {'paths': n, 'unfilled_paths': {s: int(e['unfilled'].sum()) for s, e in ev.items()}}


def level2(ctx, specs, rng, n=N2, n_paths=N2P):
    """Level 2: n Latin hypercube draws of every tier 1 input, each run on n_paths common random paths for every schedule."""
    draws = draw_theta(rng, ctx, ctx.tier1, n)
    eps = rng.standard_normal((getattr(ctx, 'years', T), n_paths))
    seq = rng.bit_generator.seed_seq
    acc, ev, st = {s: [] for s in specs}, make_ev(ctx, eps, seq), []
    for i in range(n):
        over = {k: float(v[i]) for k, v in draws.items()}
        for s, spec in specs.items():
            acc[s].append(mean_of(ev(spec, over, key=(i,))))
        st.append(mean_of(statics(ctx, {**ctx.centre, **over}, seq, (i,))))
    return Level2(draws, samples({s: cat(a) for s, a in acc.items()}, ctx.ids, ctx.once, cat(st)), tuple(specs))


def digest(s):
    """SHA-256 of a Samples (or Level2.samples) mapping, over sorted keys and the array bytes: equal for equal runs."""
    h = hashlib.sha256()
    for oid in sorted(s):
        for k in sorted(s[oid], key=repr):
            h.update(repr((oid, k)).encode())
            h.update(np.ascontiguousarray(s[oid][k], dtype=float).tobytes())
    return h.hexdigest()


def timed(f, *a, **kw):
    """(result, seconds) of one call; the run record's timing (N7)."""
    t0 = time.perf_counter()
    out = f(*a, **kw)
    return out, time.perf_counter() - t0

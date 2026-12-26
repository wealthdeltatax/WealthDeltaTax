"""
stepping.py -- the council's walk-side levels set year by year in one walk (brief 491c, `results/491c-year-stepping/design.md`)
==============================================================================================================================
Layer L1.25 (numpy and `threshold` only). Off by default (lever `council_stepping`): `runner._controlled` then walks in passes, as before.

On, the fund loop pulls the walk: at the top of year t it calls `feed`, which sets the threshold's factor and the rate multiplier of year t from what the council holds after year t - 1, walks year t for every death phase
(`revenue.run_lines` with `drive`: the phases are generators, one year each in turn) and fills the year's receipts and refunds. The level of year t reads only years before t, so this is the fixed point the passes reach.
The runner checks that: it applies the rule to the finished run and raises if a level differs. What reads a walk output of a later year cannot be stepped (`refusal`): the run then walks in passes and says so.
"""

from __future__ import annotations

import numpy as np

from model_v3.core import threshold as TH

STEPPED = 'stepped'


def setting(levers):
    """The lever `council_stepping`: None for 'off' (a run is as before), True for 'on'."""
    v = levers.get('council_stepping', 'off')
    if v not in ('off', 'on'):
        raise ValueError(f'council_stepping is off or on: {v!r}')
    return True if v == 'on' else None


def hook_refusal(cls):
    """A study's own replacement rule may read the walk's series before a stepped walk has filled them, and the level check cannot see it: each of its classes must say `row_by_row`."""
    for c in cls.__mro__:
        if c.__module__ == 'model_v3.core.replacement':
            return None
        if not c.__dict__.get('row_by_row'):
            return f'passes: the replacement rule class {c.__name__} is not declared row_by_row'
    return None


def refusal(ctx, control):
    """Why the run of `ctx` under the threshold control `control` (or None) walks in passes, or None when it can be stepped: a label for the record."""
    arm = ctx.arm if isinstance(ctx.arm, str) else ctx.arm.get('arm')
    fund = ctx.fund or {}
    why = {'promise_k above 1 reads the refund claims of later years': ctx.promise and ctx.promise.get('k', 1) > 1,
           'fund_size_rule reads the refunds of later years': ctx.fcap and ctx.fcap.get('size'),
           'ringfence reads the refunds of later years': ctx.arch and 'fence' in ctx.arch,
           'the legacy arm': arm == 'legacy',
           'declaration types (not tested)': ctx.declare,
           'the asset threshold index (not tested)': control and control.get('index') == 'asset',
           'no waterfall fund with the replacement rule': fund.get('mode') != 'waterfall' or not fund.get('replacement')}
    hit = [k for k, v in why.items() if v]
    return f'passes: {"; ".join(hit)}' if hit else None


class Stepper:
    """One run's levels. `ct` the threshold control's settings or None, `cr` the rate control's or None, `policy` true under the priority rule (which holds the levels itself); (T, P) the run.
    `k` and `kr` are the levels each year walked, filled as the run goes."""

    def __init__(self, ct, cr, policy, T, P):
        self.ct, self.cr, self.policy = ct, cr, policy
        self.k = np.zeros((T, P), int) if ct else None
        self.kr = np.zeros((T, P), int) if cr else None
        self.ladder = TH.rate_ladder(cr) if cr else None
        self.advance = None                                     # the walk's (t, threshold row or None, rate row or None), set by the runner's `drive`

    def path(self):
        """The `threshold_path` the walk starts from: arrays it fills a row at a time."""
        return {**(self.ct or {'path': 'fixed'}), **({'k': np.zeros_like(self.k)} if self.ct else {}), **({'mu': np.zeros(self.kr.shape)} if self.cr else {})}

    def rows(self, t, repl):
        """(threshold factor (P,) or None, rate multiplier (P,) or None) of year t (0-based) from the replacement hook `repl` as it stands after year t - 1."""
        thr = mu = None
        if self.ct:
            self.k[t] = repl.policy.thr_k if self.policy else TH.control_levels(repl.ctl.raw[:t + 1], repl.STARTED[:t + 1], self.ct)[0][t]
            thr = TH.phase(1, {**self.ct, 'k': self.k[t][None, :]})[0]
        if self.cr:
            self.kr[t] = repl.policy.rate_k if self.policy else TH.control_levels(repl.ctl.raw[:t + 1], repl.STARTED[:t + 1], self.cr, TH.rate_start(self.cr))[0][t]
            mu = self.ladder[self.kr[t]]
        return thr, mu

    def feed(self, repl, wdt, cash, levy, refund, units=None):
        """The waterfall's `feed`: walks year t and fills the year of `wdt` (`cash(t)` reads the walk's columns) and of the fund's receipts `rec` and refunds `ref`."""
        def year(t, rec, ref):
            self.advance(t, *self.rows(t, repl), *(() if units is None else (units.walk_price(t),)))
            wdt[t] = cash(t)
            rec[t] = wdt[t] + levy[t] - refund[t]
            ref[t] = np.maximum(-refund[t], 0.0)
        return year

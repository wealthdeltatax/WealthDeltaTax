"""Brief 214c: the household arm's refunds are already a series of their own. `run['refund']` is the negative part of each line's yearly assessment and `run['tax']` the positive part (one walk for
both arms). Under the run default, fixed class gains, no line is ever refunded; with per-path market returns (`paths`) refunds appear in `run['refund']`."""
from dataclasses import replace

import numpy as np

from model_v3.core import returns as rt, revenue as rv
from model_v3.runner import runner as R, switches as sw
from test_arm_switch import INP, SPEC
from test_runner import ctx, lv, out, tier1  # noqa: F401  (the fixtures)


class Assessed:
    """A `tap` that sums each year's line assessments, before the walk splits them, as the walk weights them: the positive and the negative part, billions (T, P)."""

    def __init__(self, base, T, P, n_phase):
        self.w, self.A, self.shape = base.weights / n_phase, base.adults_k.sum(), (P, len(base.labels))
        self.pos, self.neg = np.zeros((T, P)), np.zeros((T, P))

    def add(self, kind, fl, s=None):
        pass

    def year(self, i, t, W0, pt):
        pt = np.where(np.abs(pt) < 1e-12, 0.0, pt).reshape(self.shape)
        self.pos[t - 1] += (self.w * np.maximum(pt, 0.0)).sum(axis=1) * self.A
        self.neg[t - 1] += (self.w * np.minimum(pt, 0.0)).sum(axis=1) * self.A


def _run(ctx, **extra):
    c = replace(ctx, arm=dict(arm='household', inputs=INP, saving='median', **extra))
    th = c.centre
    g = rt.ar1_paths(np.random.default_rng(1), th['I-D1a'], th['I-D1b'], th['I-D1b2'], 100, 3)
    raw = R.core_run(c, th, SPEC, g, np.full(g.shape, 0.0157), full=True)
    lam = {**R.env_of(c, th).lam, **sw.phase_kw(c.arm)}
    rec = Assessed(raw.base, *g.shape, lam.get('n_phase', 6))
    ar = R.ab.build(c.arm, c, th, raw.base, g, raw.gdp_g)
    rv.run_lines(raw.base, raw.rate, g, raw.gdp_g, ar.c, hook=ar.make(), tap=rec, batch=False, **lam)
    return raw.run, rec


def test_household_refunds_are_their_own_series_and_with_tax_sum_to_the_line_assessments(ctx):
    run, rec = _run(ctx, paths=True)
    assert (run['refund'] < 0).any() and (run['refund'] <= 0).all() and (run['tax'] >= 0).all()
    assert np.abs(run['refund'] - rec.neg).max() < 1e-9 and np.abs(run['tax'] - rec.pos).max() < 1e-9
    assert np.abs(run['tax'] + run['refund'] - (rec.pos + rec.neg)).max() < 1e-9


def test_household_arm_with_fixed_class_gains_never_refunds(ctx):
    run, rec = _run(ctx)
    assert not run['refund'].any() and not rec.neg.any() and (run['tax'] > 0).all()

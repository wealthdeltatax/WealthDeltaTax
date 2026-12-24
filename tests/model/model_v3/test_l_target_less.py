"""Brief 498c: the lever l_target_less. Off changes nothing; k takes k reserve units A off the long target, floored at 0."""
import json
from dataclasses import replace

import numpy as np
import pytest

from model_v3.core import waterfall as wf
from model_v3.runner import fund_switches as fs, runner as R
from test_effects import GD, P2, SPEC
from test_runner import ctx, lv, out, tier1  # noqa: F401  (the fixtures)

col = lambda v: np.array(v, float)[:, None]


def run(**cfg):
    return wf.waterfall_fund(col([3.0, 3.0, 3.0]), col([1.0, 1.0, 1.0]), col([0.0, 0.0, 0.0]), cfg=dict(cap=False, **cfg), A=col([1.0, 1.0, 1.0]))


def test_the_lever_off_is_none_and_bad_values_are_refused():
    assert wf.less_setting({}) is None and wf.less_setting(dict(l_target_less='off')) is None
    assert wf.less_setting(dict(l_target_less=3)) == 3.0
    for bad in (0, -1, True, '3', None):
        with pytest.raises(ValueError, match='l_target_less'):
            wf.less_setting(dict(l_target_less=bad))


def test_a_hand_case_l_less_two_units_and_never_below_zero():
    base, two, all_ = run(), run(l_less=2.0), run(l_less=5.0)                      # A = 1, l = 3, n = 0: L* = 3
    assert np.allclose(base['L_target'], 3.0) and np.allclose(two['L_target'], 1.0) and np.allclose(all_['L_target'], 0.0)
    assert np.allclose(two['S_target'], base['S_target'])


def test_the_runner_wires_it_and_needs_the_waterfall(ctx):                                    # noqa: F811
    g = np.full((100, 6), 0.05)
    c = replace(ctx, fund=fs.setting('waterfall', P2, {'I-D8s': 0}))
    base, off, less = (R.core_run(replace(c, lless=x), c.centre, SPEC, g, GD, full=True).r['fund'] for x in (None, None, 1.0))
    assert base['L_target'].tobytes() == off['L_target'].tobytes()
    assert (less['L_target'] <= base['L_target'] + 1e-9).all() and (less['L_target'] < base['L_target'] - 1e-9).any()
    with pytest.raises(R.RunnerError, match='l_target_less'):
        R.core_run(replace(ctx, lless=1.0), ctx.centre, SPEC, np.zeros((100, 6)), GD)

"""Brief 197c: the feasibility map's evaluator on 2 paths, repeated (`sweeps.map_ev`): the same map as the one on every path to the last byte, and the full evaluation wherever the 2 paths differ."""
from dataclasses import replace

import numpy as np
import pytest

from model_v3.runner import runner as R, sweeps as S
from test_heads_only import INP, SPECS
from test_pool import raw
from test_runner import ctx, lv, out, tier1  # noqa: F401  (the fixtures)

KEYS = ('p3', 'M2', 'M4a')


def stub(cols, calls):
    """An evaluator whose of1 holds `cols` (a list of per-path values) for every key, counting its calls."""
    def ev(spec):
        calls.append(len(cols))
        return {'sweeps': {'of1': {(m, hz): {q: np.array(cols, float) for q in KEYS} for m in (0.0, 0.1) for hz in ('transition', 'short')}}}
    return ev


def test_equal_paths_are_repeated_and_the_full_evaluator_is_not_called():
    c2, cf = [], []
    got = S.map_ev(stub([1.5, 1.5], c2), stub([1.5] * 7, cf), 7)({})
    assert c2 == [2] and cf == [] and all(len(v) == 7 and v.dtype == float and (v == 1.5).all() for k in got['sweeps']['of1'].values() for v in k.values())


def test_nan_on_both_paths_counts_as_equal():
    c2, cf = [], []
    got = S.map_ev(stub([float('nan')] * 2, c2), stub([float('nan')] * 5, cf), 5)({})
    assert cf == [] and all(np.isnan(v).all() and len(v) == 5 for k in got['sweeps']['of1'].values() for v in k.values())


@pytest.mark.parametrize('cols', [[1.0, 1.0 + 2 ** -52], [1.0, float('nan')]])
def test_paths_that_differ_even_in_the_last_bit_send_the_point_to_the_full_evaluator(cols):
    c2, cf = [], []
    got = S.map_ev(stub(cols, c2), stub([9.0] * 6, cf), 6)({})
    assert cf == [6] and (got['sweeps']['of1'][0.0, 'short']['M2'] == 9.0).all()


@pytest.mark.parametrize('n', [1, 2])
def test_with_fewer_than_three_paths_the_two_path_evaluator_is_never_used(n):
    c2, cf = [], []
    S.map_ev(stub([1.0, 1.0], c2), stub([1.0] * n, cf), n)({})
    assert c2 == [] and cf == [n]


@pytest.mark.parametrize('arm', ['legacy', 'household'])
def test_the_map_on_two_paths_repeated_is_the_map_on_all_paths_byte_for_byte_on_both_arms(ctx, arm):
    cp = ctx if arm == 'legacy' else replace(ctx, arm=dict(arm='household', inputs=INP, saving='median', regime='mid'))
    eps, full, two = np.random.default_rng(197).standard_normal((R.T, 9)), [], []
    ev_full, ev2 = R.make_ev(cp, eps, only=('sweeps',)), R.make_ev(cp, eps[:, :2], only=('sweeps',))
    watch = lambda f, log: lambda s: (log.append(1), f(s))[1]
    a, _ = S.feasibility(ev_full, SPECS[:2])
    b, _ = S.feasibility(S.map_ev(watch(ev2, two), watch(ev_full, full), 9), SPECS[:2])
    assert raw(a) == raw(b) and (len(full), len(two)) == ((2, 2) if arm == 'legacy' else (0, 2))     # the legacy arm's paths differ: every point is evaluated in full

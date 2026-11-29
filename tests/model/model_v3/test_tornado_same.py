"""Brief 198c: under the household arm that does not read the market paths the three return rows leave a result as it was, so the tornado reuses the central evaluation for them (11 evaluations a schedule become 5); the rows are those of the full run, to the byte."""
from dataclasses import replace

import numpy as np
import pytest

from model_v3.runner import flow_switches as fsw, runner as R, sweeps as S
from test_heads_only import EPS, INP, SPECS
from test_pool import raw
from test_runner import ctx, lv, out, tier1  # noqa: F401  (the fixtures)

HH = dict(arm='household', inputs=INP, saving='median', regime='mid')


@pytest.mark.parametrize('arm, reads', [('legacy', True), (HH, False), (dict(HH, paths=True), True), (dict(HH, fund_return='market'), True), (dict(HH, gdp_paths='indep'), True)])
def test_reads_paths_is_true_for_the_arms_that_read_the_market_paths(arm, reads):
    assert fsw.reads_paths(arm) is reads


def test_the_tornado_with_the_return_rows_reused_equals_the_full_tornado_byte_for_byte(ctx):
    cp = replace(ctx, arm=HH)
    ev, rows, spec = R.make_ev(cp, EPS, heads=True), {i: cp.reg[i] for i in cp.tier1}, {'S': SPECS[0]}
    calls = []
    counted = lambda s, o=None: calls.append(o) or ev(s, o)
    full = S.tornado(ev, spec, rows, R.reads(cp))
    fast = S.tornado(counted, spec, rows, R.reads(cp), same=set(R.RET.values()))
    assert raw(full) == raw(fast) and len(calls) == 1 + 2 * 2                                   # the central and the two base rows, low and high
    assert [r for r in full if r['input'] in R.RET.values() and (r['low'] != 0.0 or r['high'] != 0.0) and np.isfinite([r['low'], r['high']]).all()] == []


def test_the_return_rows_do_move_a_household_arm_that_reads_the_paths(ctx):
    cp = replace(ctx, arm=dict(HH, paths=True))
    ev = R.make_ev(cp, EPS, heads=True)
    assert raw(ev(SPECS[0])) != raw(ev(SPECS[0], {R.RET['mean']: cp.reg[R.RET['mean']].low}))

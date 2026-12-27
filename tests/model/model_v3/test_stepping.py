"""Brief 491c: `council_stepping` on (core/stepping.py) gives, value for value, what the passes give: every level series and every array of the run. Only `passes` and the label `stepping` differ."""
import dataclasses
import json
import types

import numpy as np
import pytest

from model_v3.core import record as rc
from model_v3.core import stepping as stp
from model_v3.runner import runner as R

P, T = 40, 90
CTL = dict(levels=5, r_low=10.0, r_high=30.0, k=3, lag=1, ewma=1, dead=0.0, step=None, dwell=0)
LADDER = dict(path='controlled', w_start=67.0, shape='log_linear', max_passes=60)
CALENDAR = dict(LADDER, years=30, slow=0, fast=2, r_low=10.0, r_high=30.0)
RATE = dict(max_passes=40)
CELLS = dict(
    rate=dict(rate_control=RATE),
    ladder=dict(threshold_path=LADDER),
    calendar=dict(threshold_path=CALENDAR),
    both=dict(rate_control=RATE, threshold_path=CALENDAR),
    priority=dict(rate_control=RATE, threshold_path=CALENDAR, council_policy=dict(policy='fast'), council_target=dict(form='T1')),
    light=dict(rate_control=RATE, threshold_path=CALENDAR, council_policy=dict(policy='light'), council_target=dict(form='T1')),
    topup=dict(rate_control=RATE, council_policy=dict(policy='fast'), council_target=dict(form='T1'), corporate_levy='tranche', levy_top_up={}),
    safe=dict(rate_control=RATE, threshold_path=CALENDAR, council_policy=dict(policy='fast'), council_target=dict(form='T1'), short_reserve_return=1.46),
    less=dict(rate_control=RATE, threshold_path=CALENDAR, council_policy=dict(policy='fast'), council_target=dict(form='T1'), l_target_less=1),
    floor=dict(rate_control=RATE, threshold_path=CALENDAR, short_reserve_return=dict(floor=1.46)),
    declared=dict(rate_control=RATE, threshold_path=CALENDAR, declaration=dict(alpha=[1.0, 0.5, 2.0], share=[0.5, 0.25, 0.25])),       # 518c
)


def built(levers):
    from model_v3 import run
    lever = [f'{k}={v if isinstance(v, str) else json.dumps(v)}' for k, v in {'council_control': CTL, **levers}.items()]
    g = run.setup(types.SimpleNamespace(size='rough', lever=lever, fund='waterfall', replacement='income_tax,nics,vat', arm='household', point=None, paths=None, o1e_draws=None, fixed_gains=False))
    ctx = run.arm_ctx(g, g.pts[0])
    spec = next(s for s in run.S.grid(g.lv) if (s['tau_0'], s['tau_m'], s['k_ln'], s['ratio']) == (0.04, 0.7, 1, 0.5))
    c = ctx.centre
    gg = R.paths(np.random.default_rng(491).standard_normal((T, P)), c[R.RET['mean']], c[R.RET['sd']], c[R.RET['phi']])
    return ctx, spec, gg, np.full(gg.shape, ctx.gdp_g)


def same(a, b, at):
    if dataclasses.is_dataclass(a):
        a, b = vars(a), vars(b)
    if isinstance(a, dict):
        assert set(a) == set(b), at
        for k in a:
            same(a[k], b[k], f'{at}.{k}')
    elif isinstance(a, (list, tuple)):
        assert len(a) == len(b), at
        for i, (x, y) in enumerate(zip(a, b)):
            same(x, y, f'{at}[{i}]')
    elif isinstance(a, np.ndarray):
        assert a.dtype == b.dtype and a.shape == b.shape and np.array_equal(a, b, equal_nan=a.dtype.kind in 'fc'), at
    elif not callable(a):
        assert a == b or a != a and b != b, at


@pytest.mark.parametrize('name', CELLS)
def test_stepped_equals_passes(name):
    ctx, spec, g, gdp = built(CELLS[name])
    assert ctx.step is True
    off, on = (R.core_run(dataclasses.replace(ctx, step=s), ctx.centre, spec, g, gdp) for s in (None, True))
    assert on.thr.pop('stepping') == stp.STEPPED and on.thr.pop('passes') == 1
    assert off.thr.pop('passes') > 1, 'the cell moves no level: it tests nothing'
    assert not off.thr['unsettled'].any()
    same(off, on, 'raw')


def test_the_coverage_and_release_records_are_equal_stepped_and_in_passes():
    """493c: a council case with the release on."""
    ctx, spec, g, gdp = built(dict(CELLS['priority'], council_target=dict(form='T1', m=1), fund_release=1.0))
    (cols, _, cell), (cols_on, _, cell_on) = (rc.read(R.core_run(dataclasses.replace(ctx, step=s), ctx.centre, spec, g, gdp).r) for s in (None, True))
    same(cols, cols_on, 'cols')
    same(cell, cell_on, 'cell')
    assert np.isfinite(cell['cover_paths_pct_y30']) and np.isfinite(cell['cover_full_ratio_p50_y30'])


def test_the_lever():
    assert stp.setting({}) is None and stp.setting(dict(council_stepping='off')) is None and stp.setting(dict(council_stepping='on')) is True
    with pytest.raises(ValueError, match='council_stepping'):
        stp.setting(dict(council_stepping=True))


@pytest.mark.parametrize('change, word', [(dict(promise=dict(k=3)), 'promise_k'), (dict(fcap=dict(size=True)), 'fund_size_rule'), (dict(arch=('fence',)), 'ringfence'), (dict(fund=None), 'waterfall')])
def test_what_cannot_be_stepped_is_named(change, word):
    ctx = types.SimpleNamespace(**{**dict(arm=dict(arm='household'), fund=dict(mode='waterfall', replacement=('vat',)), promise=None, fcap=None, arch=None, declare=None), **change})
    assert word in stp.refusal(ctx, None)


def test_a_refused_run_walks_in_passes_and_says_so():
    ctx, spec, g, gdp = built(CELLS['rate'])
    ctx = dataclasses.replace(ctx, step=True, promise=dict(cover=0.1, k=3, fall=0.3))
    raw = R.core_run(ctx, ctx.centre, spec, g, gdp)
    assert raw.thr['stepping'].startswith('passes: promise_k') and raw.thr['passes'] > 1


def test_a_study_rule_must_say_it_reads_row_by_row():
    from model_v3.core import replacement as rpm
    declared = type('Declared', (rpm.Replacement,), {'row_by_row': True})
    assert stp.hook_refusal(rpm.Replacement) is None and stp.hook_refusal(declared) is None
    assert 'Silent' in stp.hook_refusal(type('Silent', (declared,), {}))

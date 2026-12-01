"""Brief 209c: retired taxes that follow household wealth (`retired_tax_wealth`, swf-redesign.md 8). Off, nothing moves, bit for bit; on, only the named taxes' receipts b(t) follow
(w_t / w_0)^eta, on both arms, and M1d, M1e, P3 and the OF1 margin sweep read the same b(t)."""
import json
from dataclasses import replace

import numpy as np
import pytest

from model_v3.core import returns as rt, revenue as rv
from model_v3.runner import flow_switches as fsw, out_sweeps as osw, runner as R
from test_runner import ROOT, SPEC, ctx, lv, out, tier1  # noqa: F401  (the fixtures)

INP = json.loads((ROOT / 'results' / 'cell-baseline' / 'inputs_used.json').read_text())
LINKED, FIXED = ('cgt', 'iht', 'stamp_duties'), ('corporation_tax', 'council_tax', 'business_rates')   # swf-redesign.md 8: the retired taxes that may follow wealth, and those that may not
ETA = dict(low=0.0, central=0.5, high=1.0)


def arm_of(ctx, name, sw=None):
    a = dict(arm='household', inputs=INP, saving='median') if name == 'household' else dict(arm='legacy')
    return replace(ctx, arm=a if sw is None else {**a, 'retired_tax_wealth': sw})


@pytest.fixture(scope='module', params=['legacy', 'household'])
def runs(request, ctx):
    eps = rt.streams(11)['tornado_crn'].standard_normal((R.T, 6))
    g = R.paths(eps, *(ctx.centre[R.RET[k]] for k in ('mean', 'sd', 'phi')))
    run = lambda sw=None: R.core_run(arm_of(ctx, request.param, sw), ctx.centre, SPEC, g, np.full(g.shape, ctx.gdp_g))
    return run, run()


def same(a, b):
    if isinstance(a, dict):
        return set(a) == set(b) and all(same(a[k], b[k]) for k in a)
    return np.array_equal(np.asarray(a), np.asarray(b), equal_nan=np.asarray(a).dtype.kind == 'f')


def wealth_ratio(ctx, raw):
    """w_t / w_0 from the walk, written out here, not read from the module under test."""
    f = raw.fl
    W = (f['w0'] * f['wt'][None, :, None]).sum(axis=1) * f['adults_k']
    gdp = np.vstack([np.full((1, W.shape[1]), ctx.gdp0), raw.r['gdp'][:-1]])
    return (W / gdp) / (W[0] / gdp[0])


def test_the_rows_are_the_grid_and_only_the_linked_taxes_have_one(ctx):
    rows = ctx.mp['wealth_eta']
    assert set(rows) == {*LINKED, 'income_tax', 'nics'} and not set(rows) & set(FIXED)
    assert all((ctx.reg[i].low, ctx.reg[i].central, ctx.reg[i].high, ctx.reg[i].judgement) == (0.0, 0.5, 1.0, True) for i in rows.values())


def test_off_is_the_same_run_bit_for_bit(runs):
    run, off = runs
    for raw in (run({}), run(None)):
        assert same(raw.r, off.r) and raw.arm == off.arm and 'retired_tax_wealth' not in raw.arm.get('scenario', {})


@pytest.mark.parametrize('tax', LINKED)
def test_eta_zero_moves_nothing_but_is_stated(runs, tax):
    run, off = runs
    raw = run({tax: 'low'})
    assert same({k: v for k, v in raw.r.items() if k != 'rec'}, {k: v for k, v in off.r.items() if k != 'rec'})
    assert np.all(raw.r['rec'][tax] == off.r['rec'][tax]) and raw.arm['scenario']['retired_tax_wealth']['eta'] == {tax: 0.0}


@pytest.mark.parametrize('point', ['central', 'high'])
@pytest.mark.parametrize('tax', LINKED)
def test_only_the_named_tax_follows_wealth(ctx, runs, tax, point):
    run, off = runs
    raw = run({tax: point})
    rel = wealth_ratio(ctx, raw)
    b = raw.r['rec'][tax]
    assert np.allclose(b, ctx.rec[tax] * rel ** ETA[point], rtol=1e-12, atol=0) and np.allclose(b[0], ctx.rec[tax], rtol=1e-14) and np.abs(b / ctx.rec[tax] - 1).max() > 1e-3
    assert all(raw.r['rec'][k] == ctx.rec[k] for k in ctx.rec if k != tax) and list(raw.r['rec']) == list(ctx.rec)   # b(t) of every other tax, and the order, are untouched
    t = np.arange(1, R.T + 1)[:, None]
    for i, k in enumerate(ctx.rec):
        done = (raw.r['P5'][:, i][None, :] > 0) & (t >= raw.r['P5'][:, i][None, :])
        assert np.array_equal(raw.r['M1e'][k], np.where(done, raw.r['rec'][k], 0.0))
    assert np.allclose(raw.r['M1d'], sum(raw.r['M1e'].values()), rtol=1e-12)
    assert all(np.array_equal(raw.r[k], off.r[k]) for k in ('M1a', 'M1b', 'M1c', 'relief'))              # the switch touches the retired taxes only: the tax and the fund do not move


def test_the_whole_linked_group_follows_and_the_fixed_group_does_not(ctx, runs):
    run, _ = runs
    raw = run({t: 'high' for t in LINKED})
    assert all(np.ndim(raw.r['rec'][k]) == 2 for k in LINKED) and all(raw.r['rec'][k] == ctx.rec[k] for k in FIXED)
    assert np.allclose(raw.r['P3'], np.maximum(0, raw.r['M1d'] - raw.r['relief']).sum(axis=0))


def test_the_margin_sweep_retires_on_the_same_receipts(ctx, runs):
    run, _ = runs
    raw = run({t: 'high' for t in LINKED})
    of1 = osw.per_path(raw, R.env_of(arm_of(ctx, raw.arm['arm'], None), ctx.centre), None)['of1']
    t = np.arange(1, R.T + 1)[:, None]
    ex = np.maximum(0.0, raw.r['M1d'] - raw.r['relief'])
    assert np.array_equal(of1[0.0, 'transition']['p3'], (ex * (t <= raw.hi['transition'][None, :])).sum(axis=0))


def test_retire_covers_the_current_receipts():
    relief, fill = np.full((4, 1), 2.0), np.array([1])
    m1d, yr = rv.retire(relief, fill, {'a': np.array([[1.0], [3.0], [1.5], [2.5]]), 'b': 1.0})
    assert yr.tolist() == [[3, 0]] and m1d[:, 0].tolist() == [0.0, 0.0, 1.5, 2.5]                      # a is not covered in year 2 (3.0), is in year 3; b never fits beside it


def test_follow_refuses_wealth_at_or_below_zero():
    fl = dict(w0=np.zeros((2, 1, 1)), wt=np.ones(1), adults_k=1.0)
    with pytest.raises(ValueError, match='not positive'):
        rv.follow({'a': 1.0}, {'a': 1.0}, fl, 1.0, np.ones((2, 1)))


@pytest.mark.parametrize('sw', [{t: 'high'} for t in (*FIXED, 'income_tax', 'nics', 'vat')] + [{'cgt': 'ons'}, {'cgt': 1.0}])
def test_fixed_not_yet_retired_and_unknown_settings_raise(ctx, sw):
    with pytest.raises(ValueError, match='retired_tax_wealth'):
        fsw.tax_eta(arm_of(ctx, 'legacy', sw))


@pytest.mark.parametrize('eta', [{'cgt': 0.0}, {'cgt': 1.0, 'iht': 0.5}])
def test_the_replacement_rule_and_the_switch_cannot_be_combined(eta):
    z = np.zeros((R.T, 1))
    run = dict(tax=z + 100.0, refund=z, death_tax=z, heir=z, death_B=z, death_D=z, gdp_index=z + 1.0)
    with pytest.raises(ValueError, match='not yet fed the wealth-following receipts'):
        rv.revenue(run, 1000.0, 0.0, {'cgt': 1.0, 'iht': 1.0}, z, 0.0, 0.0, waterfall={}, repl={'bases': {}}, eta=eta)

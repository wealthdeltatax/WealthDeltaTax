"""Tests for core/fund_design.py (brief 207c, model-specs/swf-redesign.md sections 2 to 5): the A options, the targets, the cap invariant, the release, the ratchet,
the stress year, the smoothed level, the refusals. Numpy only: no pack, no register."""
import inspect

import numpy as np
import pytest

from model_v3.core import fund_design as fd
from model_v3.core import revenue as rv

T, P = 40, 6


def paths(seed=7, mean=2.0, sd=1.5):
    rng = np.random.default_rng(seed)
    return mean + sd * rng.standard_normal((T, P)), 0.02 + 0.08 * rng.standard_normal((T, P))


def test_default_is_off_and_the_signature_says_so():
    assert inspect.signature(rv.revenue).parameters['design'].default is None


def test_a1_is_the_positive_part_a2_the_trailing_mean_and_matches_fund_today():
    net, r = paths()
    assert np.allclose(fd.reserve_unit(net, dict(a='A1')), np.maximum(net, 0.0), atol=1e-12)
    a2 = fd.reserve_unit(net, dict(a='A2', w=5))
    assert np.allclose(a2[9], np.maximum(net, 0.0)[5:10].mean(axis=0))
    assert np.allclose(a2[1], np.maximum(net, 0.0)[:2].mean(axis=0))                 # a short window at the start
    old = rv.fund(net, None, r, 3.0, 3.0, 5)['A']
    assert np.allclose(a2, old)                                                      # what fund() does today is A2 of A1


def test_a3_is_the_mean_refund_and_needs_refunds():
    net, _ = paths()
    ref = np.abs(net) * 0.3
    assert np.allclose(fd.reserve_unit(net, dict(a='A3', w=3), ref)[7], ref[5:8].mean(axis=0))
    with pytest.raises(ValueError):
        fd.reserve_unit(net, dict(a='A3'))
    with pytest.raises(ValueError):
        fd.reserve_unit(net, dict(a='A3'), np.zeros_like(net))                        # no refund anywhere: refused, not an A of 0 that releases the fund


def test_design_values_are_checked():
    for bad in (dict(a='A4'), dict(w=0), dict(delta=0.0), dict(delta=1.5), dict(s=-1.0), dict(q=0)):
        with pytest.raises(ValueError):
            fd.check(bad)
    assert fd.check(None) == fd.DEFAULT


@pytest.mark.parametrize('opt', ['A1', 'A2', 'A3'])
def test_cap_invariant_release_sign_and_budget_identity_on_every_path_and_year(opt):
    net, r = paths(seed=3)
    f = fd.capped_fund(net, r, dict(a=opt, w=3), refund=np.maximum(-net, 0.0) + 0.2)
    assert f['cap_violations'].sum() == 0
    assert (f['stock'] <= f['cap'] + 1e-9).all()
    assert (f['release'] >= 0.0).all()
    prev = np.vstack([np.zeros((1, P)), f['stock'][:-1]])
    assert np.allclose(f['stock'], prev * (1.0 + r) + net - f['release'])            # nothing leaves the fund but the release


def test_constant_receipts_fill_year_and_first_release():
    net = np.ones((12, 1))
    f = fd.capped_fund(net, np.zeros((12, 1)))
    assert f['srr_fill'][0] == 3 and f['fill'][0] == 6                               # S fills in s = 3 years, S + L = (s + l) A = 6 in year 6
    assert np.allclose(f['S'][:, 0], [1, 2] + [3] * 10) and np.allclose(f['L'][:, 0], [0, 0, 0, 1, 2] + [3] * 7)
    assert np.allclose(f['release'][:, 0], [0] * 6 + [1] * 6)                        # from then on the whole inflow is released
    assert np.allclose(f['stock'][:, 0], [1, 2, 3, 4, 5] + [6] * 7)


def test_short_reserve_is_refilled_before_the_long_reserve():
    net = np.array([[1.0], [1.0], [1.0], [1.0], [-1.0], [1.0], [1.0], [1.0]])
    f = fd.capped_fund(net, np.zeros((8, 1)))
    assert (f['L'][:3] == 0).all()                                                   # L stays empty while S is below its target
    assert f['S'][3, 0] == pytest.approx(3.0) and f['S_target'][3, 0] == pytest.approx(3.0)   # year 4: S reaches its target (3 A, A 1) ...
    assert f['L'][3, 0] == pytest.approx(1.0)                                         # ... and only the excess over it (4 - 3) goes to L
    assert f['S'][4, 0] == pytest.approx(2.0) and f['L'][4, 0] == pytest.approx(1.0)  # year 5, a loss of 1: S falls below its target (2.4) and L is not touched
    assert f['S'][5, 0] == pytest.approx(2.4) and f['L'][5, 0] == pytest.approx(1.6)  # year 6: S is refilled to its target first, L gets only the rest (0.6)
    assert (f['S'] <= f['S_target'] + 1e-9).all()


def test_central_setting_has_no_breach_on_positive_receipts():
    net, r = paths(seed=11, mean=3.0, sd=0.5)
    f = fd.capped_fund(net, r)
    assert f['breaches'].sum() == 0 and (f['breach_year'] == 0).all()


def test_stress_year_refund_does_not_breach_at_s_b_1_5_but_does_below_the_refund():
    net = np.full((30, 1), 2.0)
    net[14, 0] = -1.0                                                                # a refund year: refunds exceed receipts by 1.0
    ref = np.full((30, 1), 0.2)
    ref[[8, 14], 0] = 1.0                                                            # the stress year (1.0, year 9) is inside the last 10 years when the spike comes
    ok = fd.capped_fund(net, np.zeros((30, 1)), dict(s_b=1.5), ref)
    assert ok['breaches'][0] == 0 and ok['S'][14, 0] >= 0.0
    low = fd.capped_fund(net, np.zeros((30, 1)), dict(s_b=0.5), ref)
    assert low['breaches'][0] >= 1 and low['breach_year'][0] == 15                   # a refund S cannot pay is recorded, not repaired
    assert low['S'][14, 0] < 0.0


def test_ratchet_limits_the_fall_of_the_cap_and_delta_one_is_no_ratchet():
    net = np.concatenate([np.full(15, 4.0), np.full(15, 0.5)])[:, None]
    z = np.zeros((30, 1))
    free = fd.capped_fund(net, z, dict(w=1))
    rat = fd.capped_fund(net, z, dict(w=1, delta=0.05))
    assert np.allclose(free['cap'][:, 0], 6.0 * fd.reserve_unit(net, dict(w=1))[:, 0])
    assert (rat['cap'][1:] >= rat['cap'][:-1] * 0.95 - 1e-12).all() and (rat['cap'] >= free['cap'] - 1e-12).all()
    assert rat['cap'][-1, 0] > free['cap'][-1, 0]
    assert rat['cap_violations'].sum() == 0 and rat['release'][15:].sum() < free['release'][15:].sum()


def test_lbar_is_the_trailing_mean_of_l_over_q_years():
    net, r = paths(seed=5)
    f = fd.capped_fund(net, r, dict(q=3))
    assert np.allclose(f['Lbar'][10], f['L'][8:11].mean(axis=0)) and np.allclose(f['Lbar'][0], f['L'][0])


def test_fund_view_carries_the_old_keys_and_the_new_state():
    net, r = paths()
    v = fd.fund_view(fd.capped_fund(net, r))
    for k in ('S', 'R', 'A', 'rr', 'srr', 'fill', 'srr_fill', 'unfilled', 'ring_year', 'insolvent_year', 'unmet_year', 'S_target', 'L_target', 'cap', 'release', 'Lbar'):
        assert k in v
    assert np.array_equal(v['S'], v['stock']) and np.array_equal(v['R'], v['release'])


def test_the_household_ledger_is_refused_not_worked_around():
    net, r = paths()
    with pytest.raises(ValueError):
        fd.capped_fund(net, r, led={'rc': {}, 'rk': {}})
    with pytest.raises(ValueError):
        fd.capped_fund(net, r, safe_share=0.5)

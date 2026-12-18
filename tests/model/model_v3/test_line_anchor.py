"""Brief 341c: the lever line_anchor. `arm` is the class itself and leaves the state and label alone; `external` sets the aggregate growth of the lines, before tax, to the index plus the anchor: hand cases of `factors`,
the hook on a stand-in year in both layouts (account closed, path risk kept, a year at or below the anchor and an adverse year unchanged), and the real lines (the untaxed mean path equals the anchor each year; the
fallback to the class returns; a ceiling that leaves a lower arm alone)."""
from dataclasses import replace

import numpy as np
import pytest

from model_v3.runner import arm as ab, line_anchor as la, runner as R
from test_scenario_rows import grid  # noqa: F401  (the household point's context)

L3 = np.array([1.0, 10.0, 100.0])


def test_arm_is_the_class_and_the_state_and_label_untouched_and_a_bad_setting_raises():
    st, lab = dict(pos=1), dict(scenario={'saving': 'median'})
    assert la.hook(None, None, ab.HouseholdHook, ab.returns) is ab.HouseholdHook and la.hook(type('C', (), {'anchor': None}), None, ab.HouseholdHook, ab.returns) is ab.HouseholdHook
    assert la.scenario(None, st, lab) == (st, lab) and la.setting({}) is None and la.setting({'line_anchor': 'external'}) == pytest.approx(0.011) and la.setting({'line_anchor': 'external', 'line_anchor_pct': 2.1}) == pytest.approx(0.021)
    for bad in ({'line_anchor': 'some'}, {'line_anchor': 'external', 'line_anchor_pct': 11}, {'line_anchor': 'external', 'line_anchor_pct': 'x'}, {'line_anchor_pct': True}):
        with pytest.raises(ValueError, match='line_anchor'):
            la.setting(bad)
    on = type('C', (), {'anchor': 0.011, 'gdp_g': 0.0157})
    _, lab2 = la.scenario(on, st, lab)
    assert lab2['scenario']['saving'] == 'median' and lab2['scenario']['line_anchor']['pct'] == pytest.approx(1.1) and lab2['scenario']['line_anchor']['setting'] == 'external'


def test_factors_hand_cases_flows_then_returns_then_below():
    N0 = np.array([100.0, 100.0, 100.0, 100.0])
    A, B = np.array([2.0, 3.5, 1.0, -1.0]), np.array([2.0, 2.0, 1.0, 0.0])
    lam, mu, kind = la.factors(N0, A, B, 0.03)                       # target 3.0
    assert list(kind) == ['flows', 'returns', 'below', 'below']
    assert np.allclose(lam, [0.5, 0.0, 1.0, 1.0]) and np.allclose(mu, [1.0, 3.0 / 3.5, 1.0, 1.0])
    assert np.isclose(A[0] + lam[0] * B[0], 3.0) and np.isclose(mu[1] * A[1], 3.0)                        # the aggregate lands on the anchor in both cases


class Year:
    """A stand-in for the arm's hook: a household year with the class gain on the first class, saving and accrual flows into it, and the account of household_step's shape."""
    def __init__(self):
        self.gn = {'property': 0.02, 'net_financial': 0.02, 'physical': 0.0, 'pension': 0.0}

    def _year(self, q, inc, sav, acc, gn):
        sc = getattr(self, 'scale', None)                            # as arm.py's innermost year
        sav, acc, gn = (sav, acc, gn) if sc is None else (sav * sc[0], acc * sc[0], {k: v * sc[1] for k, v in gn.items()})
        W0 = q['net_financial']
        CG, S = np.asarray(gn['net_financial']) * W0, (np.asarray(sav) + np.asarray(acc)) * inc
        q1 = {k: (v + CG + S if k == 'net_financial' else v) for k, v in q.items()}
        return q1, dict(dNW=CG + S, CG=CG, S=S)


def mk(w0):
    W0 = np.array(w0, float)
    return {**{k: (W0 if k == 'net_financial' else 0.0 * W0) for k in la.CLASSES}, 'debt': 0.0 * W0}


def anchored(G_pts):
    ctx, base = type('C', (), {'anchor': G_pts / 100.0, 'gdp_g': 0.0}), type('B', (), {'adults_k': np.ones(3)})
    return la.hook(ctx, base, Year, ab.returns)()


def agg(q, q1):
    return sum(q1[k] for k in la.CLASSES).sum() / sum(q[k] for k in la.CLASSES).sum() - 1.0


def test_hook_flows_case_hits_the_anchor_keeps_the_account_closed_and_leaves_the_returns():
    q, h = mk(L3), anchored(2.5)                                     # gains 2.0 on 111 = 2.22; flows 0.02 x income add 1.6% of 111: arm 3.8%; anchor 2.5
    inc = np.array([10.0, 50.0, 20.0])
    q1, ac = h._year(q, inc, 0.01, 0.01, {'property': 0.02, 'net_financial': 0.02, 'physical': 0.0, 'pension': 0.0})
    assert np.isclose(agg(q, q1), 0.025) and np.allclose(ac['dNW'], q1['net_financial'] - q['net_financial']) and np.allclose(ac['CG'], 0.02 * L3) and h.anchor_kinds == {'below': 0, 'flows': 1, 'returns': 0}


def test_hook_returns_case_zeroes_the_flows_and_scales_the_returns_and_keeps_a_path_deviation():
    q, h = mk(L3), anchored(1.0)                                     # the returns alone are 2.0%: above the anchor
    inc, g = np.array([10.0, 50.0, 20.0]), {'property': 0.02, 'net_financial': 0.02, 'physical': 0.0, 'pension': 0.0}
    q1, ac = h._year(q, inc, 0.01, 0.01, g)
    assert np.isclose(agg(q, q1), 0.01) and np.allclose(ac['S'], 0.0) and h.anchor_kinds['returns'] == 1
    gd = {**g, 'net_financial': 0.05}                                # a path with a better year: the same factors, a higher aggregate
    q2, _ = h._year(q, inc, 0.01, 0.01, gd)
    assert np.isclose(agg(q, q2), 0.025) and np.allclose(h.anchor_last['mu'], 0.5)                 # the factor 0.5 on the path's 5% gain: above the anchor's 1%, the path risk is kept


def test_hook_at_or_below_the_anchor_and_an_adverse_year_are_unchanged_in_both_layouts():
    q, inc, g = mk(L3), np.array([10.0, 50.0, 20.0]), {'property': 0.02, 'net_financial': 0.02, 'physical': 0.0, 'pension': 0.0}
    q1, _ = anchored(9.0)._year(q, inc, 0.01, 0.01, g)               # the anchor far above the arm
    r1, _ = Year()._year(q, inc, 0.01, 0.01, g)
    assert all(np.array_equal(q1[k], r1[k]) for k in q1)
    ad = anchored(1.0)._year(q, inc, 0.01, 0.01, {**g, 'property': -0.3})[0]                  # an adverse year fixes the property gain: stepped aside
    assert all(np.array_equal(ad[k], Year()._year(q, inc, 0.01, 0.01, {**g, 'property': -0.3})[0][k]) for k in ad)
    h, two = anchored(1.0), lambda x: np.stack([x, x], axis=1)                                   # (L, P): both paths hit the anchor as one
    a2, _ = h._year({k: two(v) for k, v in q.items()}, two(inc), np.full((3, 1), 0.01), np.full((3, 1), 0.01), g)
    a1, _ = anchored(1.0)._year(q, inc, 0.01, 0.01, g)
    assert all(np.allclose(a2[k][:, 0], a1[k]) and np.allclose(a2[k][:, 1], a1[k]) for k in q)
    f = {k: np.concatenate([v, v]) for k, v in q.items()}                                       # flat, line index fastest: two groups
    af, _ = anchored(1.0)._year(f, np.tile(inc, 2), np.full(6, 0.01), np.full(6, 0.01), g)
    assert all(np.allclose(af[k][:3], a1[k]) and np.allclose(af[k][3:], a1[k]) for k in q)


def walk(c, **kw):
    """(wealth by year (T + 1, L), adults, ctx) of the household arm's untaxed mean-path lines under the levers."""
    cc = replace(c, **kw)
    base = R.shaped(cc, cc.centre, 0.5)
    h = ab.build(cc.arm, cc, cc.centre, base).make()
    W0 = sum(np.asarray(h.st['pos'][k], float) for k in ab.CLASSES)
    f = h.free(np.zeros((100, 1)))[:, :, 0]
    return np.vstack([W0, W0 * np.cumprod(f, axis=0)]), np.asarray(base.adults_k, float), cc


def test_on_the_real_lines_the_mean_path_equals_the_anchor_every_year_flows_then_returns_and_a_lower_arm_is_left_alone(grid):  # noqa: F811
    _, c = grid
    Wa, ad, cc = walk(c)
    agg = lambda W: (W[1:] * ad).sum(axis=1) / (W[:-1] * ad).sum(axis=1) - 1.0
    ga = agg(Wa)
    assert ga.min() > cc.gdp_g + 0.002                                                       # the central arm is above the index in every year
    for pts, lo in ((0.0, 'flows'), (-1.0, 'returns')):
        W, _, _ = walk(c, anchor=pts / 100.0)
        assert np.abs(agg(W) - (cc.gdp_g + pts / 100.0)).max() < 1e-9, lo
        assert (W[1:] <= Wa[1:] + 1e-9).all() and (W[1:] < Wa[1:]).any()
    W, _, _ = walk(c, anchor=0.20)                                                           # the anchor above the arm: unchanged, every year
    assert np.array_equal(W, Wa)


def test_a_wrapper_of_the_year_that_adds_a_yield_to_the_gains_is_scaled_with_them_and_the_anchor_still_holds(grid, monkeypatch):  # noqa: F811
    """255c's reinvestment is a wrapper of `HouseholdHook._year` that adds a yield to the net financial gain: below the anchor's class, so the anchor must scale it too (the yield here: 2 points of net financial)."""
    _, c = grid
    orig = ab.HouseholdHook._year
    monkeypatch.setattr(ab.HouseholdHook, '_year', lambda self, q, inc, sav, acc, gn: orig(self, q, inc, sav, acc, {**gn, 'net_financial': gn['net_financial'] + 0.02}))
    Wa, ad, cc = walk(c)
    agg = lambda W: (W[1:] * ad).sum(axis=1) / (W[:-1] * ad).sum(axis=1) - 1.0
    assert agg(Wa).min() > cc.gdp_g + 0.002
    for pts in (0.0, -1.0):
        W, _, _ = walk(c, anchor=pts / 100.0)
        assert np.abs(agg(W) - (cc.gdp_g + pts / 100.0)).max() < 1e-9


def test_raise_factors_lift_a_group_below_the_anchor_by_the_returns_and_leave_the_rest_as_external():
    N0 = np.array([100.0, 100.0, 100.0, 100.0, 100.0])
    A, B = np.array([1.0, 2.0, 3.5, 0.0, -1.0]), np.array([1.0, 2.0, 2.0, 1.0, 0.0])
    lam, mu, kind = la.factors(N0, A, B, 0.06, True)                  # target 6.0
    assert list(kind) == ['raise', 'raise', 'raise', 'below', 'below'] and np.allclose(lam, 1.0)
    assert np.allclose(mu[:3], [5.0 / 1.0, 4.0 / 2.0, 4.0 / 3.5]) and np.allclose(mu[3:], 1.0)
    assert np.allclose(mu[:3] * A[:3] + B[:3], 6.0)                   # the aggregate lands on the anchor
    assert list(la.factors(N0, A, B, 0.03)[2]) == ['below', 'flows', 'returns', 'below', 'below'] and list(la.factors(N0, A, B, 0.03, True)[2]) == ['raise', 'flows', 'returns', 'below', 'below'] and la.up({'line_anchor': 'raise'}) and not la.up({'line_anchor': 'external'}) and not la.up({})


def test_raise_hook_lifts_the_year_to_the_anchor_keeps_the_flows_and_the_account_closed_and_is_stated():
    ctx, base = type('C', (), {'anchor': 0.05, 'gdp_g': 0.0, 'anchor_up': True}), type('B', (), {'adults_k': np.ones(3)})
    h = la.hook(ctx, base, Year, ab.returns)()
    q, inc = mk(L3), np.array([10.0, 50.0, 20.0])
    q1, ac = h._year(q, inc, 0.01, 0.01, {'property': 0.02, 'net_financial': 0.02, 'physical': 0.0, 'pension': 0.0})   # arm 3.8%; anchor 5%
    assert np.isclose(agg(q, q1), 0.05) and np.allclose(ac['dNW'], q1['net_financial'] - q['net_financial']) and h.anchor_kinds == {'below': 0, 'flows': 0, 'returns': 0, 'raise': 1}
    assert np.allclose(ac['S'], (0.02 * inc)) and ac['CG'].sum() > 0.02 * L3.sum()                    # the flows kept, the gains raised
    ext = la.hook(type('C', (), {'anchor': 0.05, 'gdp_g': 0.0}), base, Year, ab.returns)()
    q2, _ = ext._year(q, inc, 0.01, 0.01, {'property': 0.02, 'net_financial': 0.02, 'physical': 0.0, 'pension': 0.0})
    plain, _ = Year()._year(q, inc, 0.01, 0.01, {'property': 0.02, 'net_financial': 0.02, 'physical': 0.0, 'pension': 0.0})
    assert np.isclose(agg(q, q2), agg(q, plain)) and agg(q, q2) < 0.05 and ext.anchor_kinds == {'below': 1, 'flows': 0, 'returns': 0}   # `external` leaves the lower arm alone
    _, lab = la.scenario(ctx, dict(), dict(scenario={}))
    assert lab['scenario']['line_anchor']['setting'] == 'raise'

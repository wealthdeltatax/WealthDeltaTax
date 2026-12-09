"""Brief 338c: the lever line_growth. `persons` is the class itself and leaves the state and label alone; `cohort` lowers the growth of the lines above the aggregate to it (hand cases of `cap`), and on the real lines the
aggregate stays within the stated tolerance, D1 to D5 grow at no more than it and a line far below the threshold stays below it."""
from dataclasses import replace

import numpy as np
import pytest

from model_v3.runner import arm as ab, line_growth as lg, runner as R
from test_scenario_rows import grid  # noqa: F401  (the household point's context)

TOL_YEAR, TOL_RUN = 0.004, 0.002          # the stated tolerance: the aggregate after the cap is within 0.4 points in any year and 0.2 points a year over 100 years of the one before it


def year(w0, g):
    """(q, q1, acct) of one household year: net financial only, growth g per line."""
    W0 = np.array(w0, float)
    W1 = W0 * (1.0 + np.array(g, float))
    mk = lambda W: {**{k: (W if k == 'net_financial' else 0.0 * W) for k in lg.CLASSES}, 'debt': 0.0 * W}
    return mk(W0), mk(W1), dict(dNW=W1 - W0, CG=0.5 * (W1 - W0))


def test_persons_is_the_class_and_the_state_and_label_untouched_and_a_bad_setting_raises():
    st, lab = dict(pos=1), dict(scenario={'saving': 'median'})
    assert lg.hook(None, None, ab.HouseholdHook) is ab.HouseholdHook and lg.hook(type('C', (), {'lines': 'persons'}), None, ab.HouseholdHook) is ab.HouseholdHook
    assert lg.scenario(None, st, lab) == (st, lab) and lg.setting({}) == 'persons' and lg.setting({'line_growth': 'cohort'}) == 'cohort'
    with pytest.raises(ValueError, match='line_growth'):
        lg.setting({'line_growth': 'some'})


def test_cap_hand_case_lowers_the_lines_above_the_aggregate_to_it_and_keeps_the_account_closed():
    w0, w1 = np.array([1.0, 10.0, 100.0]), np.array([1.3, 10.5, 102.0])
    q, q1, ac = year(w0, [0.30, 0.05, 0.02])
    G = w1.sum() / w0.sum() - 1.0
    c1, c2 = lg.cap(q, q1, ac, np.ones(3))
    W = sum(c1[k] for k in lg.CLASSES)
    assert np.allclose(W / w0 - 1.0, [G, G, 0.02], atol=1e-12)                                                # the two lines above grow at the aggregate; the line below keeps its 2%
    assert np.allclose(c2['dNW'], W - w0, atol=1e-12) and np.allclose(c2['CG'], ac['CG'] - (w1 - W), atol=1e-12) and (W <= w1 + 1e-12).all() and not c1['debt'].any()


def test_cap_scales_the_four_classes_together_and_keeps_a_line_with_no_wealth():
    z = np.zeros(3)
    q = {'property': np.array([2.0, 10.0, 0.0]), 'net_financial': np.array([1.0, 0.0, 0.0]), 'physical': np.array([0.5, 0.0, 0.0]), 'pension': np.array([0.5, 0.0, 0.0]), 'debt': z}
    q1 = {'property': np.array([2.2, 10.1, 0.0]), 'net_financial': np.array([2.0, 0.0, 0.0]), 'physical': np.array([0.5, 0.0, 0.0]), 'pension': np.array([0.8, 0.0, 0.0]), 'debt': z}
    c1, c2 = lg.cap(q, q1, dict(dNW=np.array([1.5, 0.1, 0.0]), CG=np.array([1.0, 0.1, 0.0])), np.ones(3))
    G = (5.5 + 10.1) / 14.0 - 1.0
    assert np.isclose(sum(c1[k][0] for k in lg.CLASSES), 4.0 * (1.0 + G)) and np.isclose(c1['property'][0] / 2.2, c1['pension'][0] / 0.8) and np.isclose(c1['property'][0] / 2.2, c1['net_financial'][0] / 2.0)
    assert c1['property'][1] == 10.1 and all(c1[k][2] == 0.0 for k in lg.CLASSES) and c2['dNW'][1] == 0.1 and c2['dNW'][2] == 0.0                   # the line below and the empty line are unchanged


def test_cap_takes_the_aggregate_per_path_and_in_both_layouts():
    q, q1, ac = year([1.0, 10.0, 100.0], [0.30, 0.05, 0.02])
    r, r1, a1 = year([1.0, 10.0, 100.0], [0.02, 0.02, 0.02])                                   # a second block with no line above the aggregate
    flat = lambda x, y: {k: np.concatenate([x[k], y[k]]) for k in x}
    f1, f2 = lg.cap(flat(q, r), flat(q1, r1), {k: np.concatenate([ac[k], a1[k]]) for k in ac}, np.ones(3))
    one = lg.cap(q, q1, ac, np.ones(3))[0]
    assert all(np.allclose(f1[k][:3], one[k]) and np.allclose(f1[k][3:], r1[k]) for k in lg.CLASSES)
    two = lg.cap({k: np.stack([q[k], r[k]], axis=1) for k in q}, {k: np.stack([q1[k], r1[k]], axis=1) for k in q1}, {k: np.stack([ac[k], a1[k]], axis=1) for k in ac}, np.ones(3))[0]
    assert all(np.allclose(two[k][:, 0], one[k]) and np.allclose(two[k][:, 1], r1[k]) for k in lg.CLASSES)


def walk(c, setting):
    """(wealth by year (T + 1, L), adults, base, ctx) of the household arm's untaxed mean-path lines under the lever."""
    cc = replace(c, lines=setting)
    base = R.shaped(cc, cc.centre, 0.5)
    h = ab.build(cc.arm, cc, cc.centre, base).make()
    W0 = sum(np.asarray(h.st['pos'][k], float) for k in ab.CLASSES)
    f = h.free(np.zeros((100, 1)))[:, :, 0]
    return np.vstack([W0, W0 * np.cumprod(f, axis=0)]), np.asarray(base.adults_k, float), base, cc


def test_cohort_on_the_real_lines_keeps_the_aggregate_caps_the_lowest_lines_and_the_far_below_stay_below(grid):  # noqa: F811
    _, c = grid
    (Wp, ad, base, _), (Wc, _, _, cc) = walk(c, 'persons'), walk(c, 'cohort')
    agg = lambda W: (W[1:] * ad).sum(axis=1) / (W[:-1] * ad).sum(axis=1) - 1.0
    gp, gc, grow = agg(Wp), agg(Wc), Wc[1:] / Wc[:-1] - 1.0
    assert np.abs(gp - gc).max() <= TOL_YEAR and abs((((Wp[-1] * ad).sum() / (Wp[0] * ad).sum()) ** 0.01) - (((Wc[-1] * ad).sum() / (Wc[0] * ad).sum()) ** 0.01)) <= TOL_RUN
    assert (grow[:, :5] <= gc[:, None] + TOL_YEAR).all() and (Wc <= Wp + 1e-9).all() and (Wp[1:, 0] / Wp[:-1, 0] - 1.0)[0] > 0.3          # persons: D1 grows by a third in year 1; cohort never above persons
    ratio = Wc[1:] / (base.w_min * (1.0 + cc.gdp_g) ** np.arange(1, 101))[:, None]
    assert (ratio[:, :3] < 1.0).all() and (Wp[1:, 4] / (base.w_min * (1.0 + cc.gdp_g) ** np.arange(1, 101)) >= 1.0).any()               # D1 to D3 stay below the threshold; persons lets D5 cross

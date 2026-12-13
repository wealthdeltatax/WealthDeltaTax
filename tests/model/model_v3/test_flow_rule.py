"""396c: the flow ceiling. Settings, the forms by hand, the carry, the limits' scope, and the identity (rule off, or a ceiling above every draw, equals the run without it)."""
import numpy as np
import pytest
from model_v3.core import flow_rule as fr, waterfall as wf


class Hook(wf.NoHook):
    """A fixed demand D a year and a planned draw `pl`, so the flow arithmetic is by hand."""
    def __init__(self, D, pl=0.0):
        self.D, self.pl, self.seen = D, pl, []
    def demand(self, t):
        return np.full(1, self.D), np.zeros(1)
    def after(self, t, residual, S, L, surplus, St, Lt):
        return np.full(1, self.pl), np.zeros(1)
    def observe(self, t, c, S, L, flow=None):
        self.seen.append(None if flow is None else float(flow[0]))


def run(T=4, D=10.0, pl=0.0, flow=None, L0=100.0, rec=0.0):
    cfg = dict(cap=False, **({'flow_cap': flow} if flow else {}))
    z = np.zeros((T, 1))
    hk = Hook(D, pl)
    f = wf.waterfall_fund(z + rec, z.copy(), z.copy(), np.full((T, 1), 1000.0), cfg, hk, L0=L0, A=z.copy())
    return f, hk


def test_setting_and_refusals():
    assert fr.setting({}) is None
    assert fr.setting(dict(flow_cap='gdp', flow_cap_level=2)) == dict(form='gdp', level=0.02, k=5)
    for bad in (dict(flow_cap='x', flow_cap_level=2), dict(flow_cap='share'), dict(flow_cap='share', flow_cap_level=0), dict(flow_cap='smooth', flow_cap_level=2, flow_cap_k=0)):
        with pytest.raises(ValueError):
            fr.setting(bad)


def test_forms_by_hand():
    L = np.array([200.0])
    hist = np.array([[100.0], [200.0], [300.0]])
    assert fr.ceiling(dict(form='share', level=0.04, k=5), 3, L, None, hist)[0] == pytest.approx(8.0)
    assert fr.ceiling(dict(form='gdp', level=0.01, k=5), 3, L, np.array([1000.0]), hist)[0] == pytest.approx(10.0)
    assert fr.ceiling(dict(form='smooth', level=0.05, k=2), 3, L, None, hist)[0] == pytest.approx(0.05 * 250.0)
    assert fr.ceiling(dict(form='smooth', level=0.05, k=5), 3, L, None, hist)[0] == pytest.approx(0.05 * 200.0)
    assert fr.ceiling(dict(form='smooth', level=0.05, k=5), 0, L, None, hist[:0])[0] == pytest.approx(10.0)


def test_off_and_a_ceiling_above_every_draw_are_identical():
    a, _ = run(D=10.0, pl=2.0)
    b, _ = run(D=10.0, pl=2.0, flow=dict(form='gdp', level=1.0, k=5))
    for k in ('L', 'repl_paid', 'unmet', 'dL_repl', 'dL_plan'):
        assert np.array_equal(a[k], b[k]), k


def test_ceiling_limits_replacement_and_planned_then_carries():
    flow = dict(form='gdp', level=0.008, k=5)                        # F = 8 a year (GDP 1000)
    f, hk = run(T=3, D=10.0, pl=3.0, flow=flow)
    assert f['dL_repl'][0, 0] == pytest.approx(8.0) and f['dL_plan'][0, 0] == pytest.approx(0.0)
    assert f['unmet'][0, 0] == pytest.approx(2.0)                    # the year's gap counts as unmet
    assert f['flow_unmet'][0, 0] == pytest.approx(5.0)              # 2 of replacement + 3 of planned, refused by the ceiling
    assert f['flow_carry'][0, 0] == pytest.approx(5.0)
    assert f['dL_repl'][1, 0] == pytest.approx(8.0)                  # next year's target D + 5 is still limited to the room
    assert f['unmet'][1, 0] == pytest.approx(7.0)
    assert hk.seen[0] == pytest.approx(8.0)                          # the council is shown the ceiling


def test_refunds_and_costs_are_never_limited():
    T = 3
    z = np.zeros((T, 1))
    ref = z.copy(); ref[0] = 50.0
    f = wf.waterfall_fund(z.copy(), ref, z.copy(), np.full((T, 1), 1000.0), dict(cap=False, flow_cap=dict(form='gdp', level=0.001, k=5)), Hook(0.0), L0=100.0, A=z.copy())
    assert f['paidL'][0, 0] == pytest.approx(50.0) and f['unpaid'][0, 0] == pytest.approx(0.0)


# --- with the replacement rule and the council (make() from test_council) --------------------------------
from test_council import make  # noqa: E402

from test_council import T as TT  # noqa: E402
GDP = np.full((TT, 1), 1000.0)


def go_c(flow=None, hook=None, aware=None, g=None, rec=60.0, ref=20.0, r=0.3):
    T = len(GDP)
    rec_, ref_ = np.full((T, 1), rec), np.full((T, 1), ref)
    cfg = dict(cap=False, **({'flow_cap': flow} if flow else {}), **(dict(fund_cap=dict(multiple=g, use='replace', gdp=True)) if g is not None else {}))
    return wf.waterfall_fund(rec_, ref_, np.full_like(rec_, r), gdp=GDP, cfg=cfg, hook=hook, A=np.full_like(rec_, 40.0), S0=120.0, L0=120.0)


def test_identity_ceiling_above_every_draw_with_council_and_with_the_stock_cap():
    for g in (None, 0.5):
        a, b = go_c(None, make(), g=g), go_c(dict(form='gdp', level=1e9, k=5), make(), g=g)
        for k in a:
            if isinstance(a[k], np.ndarray) and a[k].dtype != object:
                assert np.array_equal(a[k], b[k]), (g, k)


def test_a_binding_ceiling_keeps_the_fund_and_carries():
    flow = dict(form='share', level=0.01, k=5)
    a, b = go_c(None, make(), r=0.0), go_c(flow, make(), r=0.0)
    assert b['flow_unmet'].sum() > 0 and (b['flow_room'] > 0).all()
    assert b['L'][-1, 0] >= a['L'][-1, 0] - 1e-9                      # the ceiling never spends more than the open rule


def test_r1_scales_the_runway_by_the_share_of_the_gap_the_ceiling_funds():
    h0, h1 = make(), make(flow_aware=True)
    big = dict(form='gdp', level=1e9, k=5)
    a, b = go_c(big, h0), go_c(big, h1)
    assert np.array_equal(a['L'], b['L'])                              # a ceiling above the gap: R1 equals R0
    small = dict(form='gdp', level=0.001, k=5)
    h2, h3 = make(), make(flow_aware=True)
    go_c(small, h2), go_c(small, h3)
    assert (np.asarray(h3.ctl.raw) <= np.asarray(h2.ctl.raw) + 1e-12).all() and (np.asarray(h3.ctl.raw) < np.asarray(h2.ctl.raw) - 1e-9).any()

"""Brief 364c: the proactive council's control (core/council.py, core/replacement.py `observe`, `_reinstate`; results/364c-proactive-council/design.md): the band map, the runway, the lag, the symmetric pro rata reversal at once, the three
anti-oscillation parts, the stable definition by hand, that the control reads only what the year gives it, and that a control held at the top is the unreactive rule bit for bit. Numpy only."""
import inspect

import numpy as np
import pytest

from model_v3.core import council as cn
from model_v3.core import replacement as rp
from model_v3.core import waterfall as wf
from model_v3.runner import fund_switches as fs

T = 40
BASE = dict(a=2.0, b=1.0, c=1.0, d=1.0, e=0.5, f=0.5, g=1.0, h=1.0, i=0.5)        # GDP 1,000: the six 60 pounds, phase two 25, all 85
ONE = lambda v: np.array([float(v)])


def make(levels=3, half=0.0, **c):
    h = rp.Replacement(BASE, np.full((T, 1), 1000.0), dict(x=0.1, extra='E0', n_one=6, council=dict(levels=levels, **c)))
    h.phi[:] = half
    return h


def yr(h, t, cash, L, S=12.0, St=12.0, Lt=12.0, residual=100.0):
    h.observe(t, ONE(cash), ONE(S), ONE(L))
    h.demand(t)
    return h.after(t, ONE(residual), ONE(S), ONE(L), ONE(0.0), ONE(St), ONE(Lt))


def test_band_hand_case_five_levels_dead_band_and_three_levels():
    c5, R = cn.check({}), [5, 10, 12.5, 15, 17.5, 20, 22.5, 25, 27.5, 30, 100]
    assert cn.band(R, c5).tolist() == [-2, -2, -2, -1, -1, 0, 1, 1, 2, 2, 2]
    assert cn.band([10, 15, 25, 27.5, 30], cn.check(dict(dead=0.5))).tolist() == [-2, 0, 0, 1, 2]
    assert cn.band([5, 15, 17.5, 20, 30], cn.check(dict(levels=3))).tolist() == [-1, -1, 0, 0, 1]


def test_settings_are_checked_and_the_control_takes_the_extra_cuts_away():
    for bad in (dict(levels=4), dict(levels=1), dict(k=0), dict(lag=-1), dict(dead=1.0), dict(step=0), dict(r_low=30), dict(nope=1)):
        with pytest.raises(ValueError, match='council_control'):
            cn.check(bad)
    assert cn.check(None) is None and rp.check(dict(extra='E1', council=dict()), list(BASE))['extra'] == 'E0' and rp.check(dict(extra='E1'), list(BASE))['extra'] == 'E1'
    with pytest.raises(ValueError, match='fund_cap'):
        make().cap_cut(0, ONE(1.0))


def test_runway_is_l_over_the_gap_to_the_mean_of_the_last_k_cash_years_and_the_lag_reads_late():
    h = make(half=0.5, k=2)                                                                # D = 42.5 a year
    yr(h, 0, 40.5, 40.0), yr(h, 1, 36.5, 40.0)
    assert h.ctl.raw[:2, 0].tolist() == [20.0, 10.0] and h.ctl.LEVEL[:2, 0].tolist() == [0, -1]         # gap 2, then 4 (mean cash 38.5): R 20, then 10
    g = make(half=0.5, lag=1)
    yr(g, 0, 40.5, 40.0), yr(g, 1, 36.5, 40.0)
    assert g.ctl.LEVEL[:2, 0].tolist() == [1, 0]                                           # year 0 has nothing to read (the cap: the top level); year 1 reads year 0's R of 20


def test_a_negative_level_reinstates_pro_rata_at_the_size_of_a_forward_step_and_at_once():
    h = make(half=0.5)
    yr(h, 0, 0.0, 0.0)                                                                     # R 0: level -1, f = -1
    assert h.ctl.f[0] == -1.0 and h.REINST[0, 0] == pytest.approx(8.5)                     # x 0.1 times every tax's base, 85
    assert h.phi[:, 0] == pytest.approx(np.full(9, 0.4)) and rp.rsum(h.phi * h._base(0)) == pytest.approx(34.0)
    assert h.PLANNED[0, 0] == 0.0 and h.d[0] == pytest.approx(34.0)                           # D is the smaller one this year already; nothing is planned
    u = make()
    u.phi[:2, 0] = [0.5, 1.0]                                                              # D = 10 + 10 = 20; scope: the six only (phase two has phi 0): Q = 0.1 x 60 = 6
    yr(u, 0, 0.0, 0.0)
    assert u.REINST[0, 0] == pytest.approx(6.0) and u.phi[0, 0] == pytest.approx(0.35) and u.phi[1, 0] == pytest.approx(0.7)   # each phi falls to phi (1 - 6 / 20): pro rata


def test_a_level_above_zero_scales_the_planned_step_and_the_top_level_is_the_unreactive_step():
    h = make()
    planned, _ = yr(h, 0, 100.0, 12.0)                                                     # D 0: the gap is negative, R at the cap, the top level
    g = rp.Replacement(BASE, np.full((T, 1), 1000.0), dict(x=0.1, extra='E0', n_one=6))
    g.demand(0)
    off = g.after(0, ONE(100.0), ONE(12.0), ONE(12.0), ONE(0.0), ONE(12.0), ONE(12.0))[0]
    assert h.ctl.f[0] == 1.0 and planned[0] == pytest.approx(6.0) and np.array_equal(planned, off)
    five = make(levels=5)
    five.ctl.f[:] = 0.5                                                                    # level 1 of 2: half the cap
    assert five.demand(0)[1][0] == pytest.approx(3.0)


def test_anti_oscillation_step_limit_dwell_and_smoothing():
    run = lambda h, Ls: [yr(h, t, 0.0, L) and int(h.ctl.LEVEL[t, 0]) for t, L in enumerate(Ls)]
    assert run(make(levels=5, half=0.5, step=1), [1e6, 0, 0, 0, 0]) == [2, 1, 0, -1, -2]                    # the first level is free; then one level a year
    assert run(make(levels=5, half=0.5), [1e6, 0, 0, 0, 0]) == [2, -2, -2, -2, -2]
    assert run(make(half=0.5, dwell=2), [1e6, 0, 1e6, 1e6, 1e6]) == [1, -1, -1, -1, 1]                       # a direction change in year 1 holds years 2 and 3
    assert run(make(half=0.5, ewma=3), [1e6, 0, 0, 0, 0]) == [1, 1, 1, 1, -1]                                # R 200, 100, 50, 25, 12.5: alpha 1/2


def test_stable_and_settled_by_hand_and_censored():
    c = cn.Control(cn.check(dict(levels=3)), 9, 1)
    c.LEVEL[:, 0], c.BAND[:, 0] = [0, 0, 1, 1, 1, 1, -1, -1, -1], [0, 1, 1, 1, 1, 0, -1, -1, -1]
    st, se = c.stable_year(np.ones((9, 1), bool), w=3)
    assert (st[0], se[0]) == (3, 7)
    c.BAND[:, 0] = [0, 1, 1, 1, 1, 0, -1, -1, 0]                                           # year 9 not ok: the unchanged stretch is under w years: censored
    assert c.stable_year(np.ones((9, 1), bool), w=3)[1][0] == 0
    c.BAND[:, 0] = [0, 1, 1, 1, 1, 0, -1, -1, -1]
    c.LEVEL[:, 0] = [0, 1, 0, 1, 0, 1, 0, 1, 0]
    c.BAND[:, 0] = c.LEVEL[:, 0]
    assert c.stable_year(np.ones((9, 1), bool), w=2)[0][0] == 0 and c.stable_year(np.zeros((9, 1), bool), w=2)[1][0] == 0      # none: right-censored, not "never"


def test_the_control_reads_only_the_year_and_what_came_before():
    sig = lambda f: list(inspect.signature(f).parameters)
    assert sig(rp.Replacement.observe) == ['self', 't', 'c', 'S', 'L', 'flow'] and sig(cn.Control.observe) == ['self', 't', 'cash', 'L', 'D', 'flow']   # 396c: flow is the year's flow ceiling, known before the council observes
    a, b = make(half=0.5, k=3, lag=1), make(half=0.5, k=3, lag=1)
    for t, (c, L) in enumerate([(40.0, 80.0), (38.0, 60.0), (30.0, 50.0), (35.0, 45.0)]):
        yr(a, t, c, L), yr(b, t, c, L)
    for t, (c, L) in enumerate([(0.0, 0.0), (99.0, 1e6)], 4):                              # the futures differ: only later years may
        yr(a, t, c, L)
        yr(b, t, 40.0, 40.0)
    assert np.array_equal(a.ctl.LEVEL[:4], b.ctl.LEVEL[:4]) and np.array_equal(a.ctl.RUN[:4], b.ctl.RUN[:4])


def drive(h, rec=120.0, ref=20.0):
    rec, ref = np.full((T, 1), rec), np.full((T, 1), ref)
    return wf.waterfall_fund(rec, ref, np.zeros_like(rec), cfg=dict(cap=False), hook=h, A=np.full_like(rec, 40.0), S0=120.0, L0=120.0)


def test_held_at_the_top_the_control_is_the_unreactive_rule_bit_for_bit_and_records_its_years():
    on, off = make(), rp.Replacement(BASE, np.full((T, 1), 1000.0), dict(x=0.1, extra='E0', n_one=6))
    fo, ff = drive(on), drive(off)
    assert (on.ctl.LEVEL == 1).all() and on.REINST.sum() == 0
    assert np.array_equal(on.PHI, off.PHI) and np.array_equal(on.PLANNED, off.PLANNED) and np.array_equal(fo['L'], ff['L']) and np.array_equal(fo['repl_paid'], ff['repl_paid'])
    r = on.council_result(w=5)
    assert r['years_at'][-1, 0] == on.STARTED.sum() and r['changes'][0] == 0 and r['direction_changes'][0] == 0 and r['stable_year'][0] > 0 and r['settled_year'][0] == r['stable_year'][0]


def test_the_lever_is_off_by_default_and_on_it_reaches_the_replacement_spec():
    lv = dict(retirement_order='parallel', retirement_pace='pounds', pace_carry='off', council_control='off')
    assert fs.order(lv) is None and fs.order({k: v for k, v in lv.items() if k != 'council_control'}) is None
    assert fs.order({**lv, 'council_control': dict(levels=3, lag=1)}) == dict(council=dict(levels=3, lag=1))
    assert fs.order({**lv, 'retirement_order': 'ascending', 'council_control': dict()})['order'] == 'ascending'

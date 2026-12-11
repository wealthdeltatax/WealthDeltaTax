"""Tests for core/replacement.py (brief 208c, model-specs/swf-redesign.md sections 4, 6 steps 5 to 7, 7 and 9): the fill gate, the pause on L, the planned step, the extra-cut cases E0 to E3,
the council vector and phase rule, the outcomes, the political failure, and a constant economy (CK1). Numpy only; the fund is core/waterfall.py's, driven with a given reserve unit A."""
import inspect

import numpy as np
import pytest

from model_v3.core import replacement as rp
from model_v3.core import revenue as rv
from model_v3.core import waterfall as wf

T = 40
BASE = dict(a=2.0, b=1.0, c=1.0, d=1.0, e=0.5, f=0.5, g=1.0, h=1.0, i=0.5)        # six, 6% of GDP; phase two 2.5%; GDP 1,000 -> pounds 60 and 25
ONE = lambda v: np.array([float(v)])


def make(P=1, gdp=1000.0, **spec):
    return rp.Replacement(BASE, np.full((T, P), gdp), dict(spec, n_one=6))


def year(h, t, residual=100.0, S=12.0, L=12.0, surplus=0.0, St=12.0, Lt=12.0):
    h.demand(t)
    return h.after(t, ONE(residual), ONE(S), ONE(L), ONE(surplus), ONE(St), ONE(Lt))


def test_default_is_off_and_the_signature_says_so():
    assert inspect.signature(rv.revenue).parameters['repl'].default is None


def test_rsum_is_the_row_by_row_order_so_a_path_alone_equals_its_batch_352c():
    rng = np.random.default_rng(352)
    a = rng.normal(1.0, 1e3, size=(9, 40))
    assert np.array_equal(rp.rsum(a), a.sum(axis=0))                                # the order numpy already used for a batch: a batch result does not move
    for j in (0, 7, 39):
        assert np.array_equal(rp.rsum(a[:, j:j + 1]), rp.rsum(a)[j:j + 1])          # a path alone is the same path in the batch, to the last bit
    b = rng.normal(1.0, 1e3, size=(5, 9, 6))
    assert np.array_equal(rp.rsum(b, axis=1), b.sum(axis=1))
    assert np.array_equal(rp.rsum(b[:, :, 2:3], axis=1), rp.rsum(b, axis=1)[:, 2:3])


def test_m1d_and_phi_group_of_a_path_alone_equal_the_path_in_a_batch_352c():
    rng = np.random.default_rng(353)
    batch, alone = make(P=6), make(P=1)
    batch.PHI = rng.random((T, len(BASE), 6))
    alone.PHI = batch.PHI[:, :, 2:3].copy()
    assert np.array_equal(alone.m1d(), batch.m1d()[:, 2:3])
    assert np.array_equal(alone.phi_group(), batch.phi_group()[:, 2:3])
    assert np.array_equal(alone.phi_group(['a', 'b', 'c', 'd', 'e', 'f']), batch.phi_group(['a', 'b', 'c', 'd', 'e', 'f'])[:, 2:3])


def test_spec_is_checked_and_the_vector_filled():
    for bad in (dict(x=0.0), dict(x=1.5), dict(p=0.0), dict(p=1.5), dict(theta=0.0), dict(phase='x'), dict(extra='E4'), dict(m=dict(zz=1.0)), dict(m=dict(a=-1.0))):
        with pytest.raises(ValueError):
            rp.check(bad, list(BASE))
    s = rp.check(dict(m=dict(g=0.1)), list(BASE))
    assert s['m'][6] == 0.1 and s['m'][0] == 1.0 and s['p'] == 0.75 and s['extra'] == 'E1' and s['phase'] == 'sequential'
    assert make(extra='E1').cap and not make(extra='E0').cap and not make(extra='E2').cap and not make(extra='E3').cap


def test_no_cut_before_both_reserves_are_at_target_then_once_started_the_fill_is_not_restarted():
    h = make(x=0.1)
    year(h, 0, S=12.0, L=11.0)                                                       # L under target: no cut
    year(h, 1, S=11.0, L=12.0)                                                       # S under target: no cut
    assert h.PHI[:2].sum() == 0.0 and not h.started[0]
    year(h, 2)                                                                       # both at 100%: started, and the first step is made that year
    assert h.started[0] and h.start_year[0] == 3 and h.PHI[2, 0, 0] == pytest.approx(0.1)
    year(h, 3, S=5.0, L=12.0)                                                        # S falls: no restart of the fill, the cut goes on (S is not the pause test)
    assert h.started[0] and h.start_year[0] == 3 and h.PHI[3, 0, 0] == pytest.approx(0.2)


def test_shock_to_l_pauses_cuts_and_recovery_resumes_them_without_restarting_the_fill():
    h = make(x=0.1, p=0.75)
    year(h, 0); year(h, 1)
    assert h.PHI[1, 0, 0] == pytest.approx(0.2)
    year(h, 2, L=8.0)                                                                # 8 < 0.75 x 12 = 9: paused
    year(h, 3, L=8.9)
    assert h.PAUSED[2:4, 0].all() and h.PHI[3, 0, 0] == pytest.approx(0.2) and h.PLANNED[2:4].sum() == 0.0
    year(h, 4, L=9.0)                                                                # at p L*: no longer paused
    assert not h.PAUSED[4, 0] and h.PHI[4, 0, 0] == pytest.approx(0.3) and h.start_year[0] == 1
    assert h.pauses()[0][0] == 2 and h.pauses()[1][0] == 2


def test_planned_step_is_a_fixed_share_of_the_original_and_its_cost_is_the_draw():
    h = make(x=0.1)
    d, delta = h.demand(0)
    assert d[0] == 0.0 and delta[0] == pytest.approx(0.1 * 60.0)                     # the cost of the next step, read before the fill is known
    planned, extra = h.after(0, ONE(100.0), ONE(12.0), ONE(12.0), ONE(0.0), ONE(12.0), ONE(12.0))
    assert planned[0] == pytest.approx(6.0) and extra[0] == 0.0
    d, delta = h.demand(1)
    assert d[0] == pytest.approx(6.0)                                                # revenue of taxes already cut a year
    for t in range(1, 30):
        year(h, t) if t > 1 else h.after(1, ONE(100.0), ONE(12.0), ONE(12.0), ONE(0.0), ONE(12.0), ONE(12.0))
        if t < 29:
            h.demand(t + 1)
    assert h.PHI.max() <= 1.0 + 1e-12 and np.allclose(np.diff(h.PHI[:10, :6, 0], axis=0), 0.1)


def test_extra_cut_cases_e0_to_e3():
    kw = dict(S=12.0, L=12.0, St=12.0, Lt=12.0)
    e0, e1 = make(x=0.1, extra='E0'), make(x=0.1, extra='E1')
    assert year(e0, 0, surplus=10.0, **kw)[1][0] == 0.0                              # E0: none
    p1, x1 = year(e1, 0, surplus=10.0, **kw)
    assert p1[0] == pytest.approx(6.0) and x1[0] == pytest.approx(4.0)               # E1: all surplus after the planned draw
    e2 = make(x=0.01, extra='E2')
    for t, sp in enumerate((10.0, 10.0, 10.0)):
        year(e2, t, surplus=sp, **kw)
    assert year(e2, 3, surplus=4.0, **kw)[1][0] == pytest.approx(np.mean([10.0, 10.0, 10.0, 4.0]) if (np.mean([10, 10, 10, 4]) <= 4.0 - 0.6) else 3.4)   # E2: the mean, never more than there is
    e3 = make(x=0.1, extra='E3')
    assert year(e3, 0, surplus=10.0, **kw)[1][0] == pytest.approx(4.0)               # E3: L at its target after the planned draw (cash paid it)
    e3b = make(x=0.1, extra='E3')
    assert year(e3b, 0, residual=0.0, surplus=10.0, **kw)[1][0] == 0.0               # the planned draw came from L: L under its target, no extra cut


def test_e3_tests_l_against_the_new_target_with_n_all_or_nothing():
    kw = dict(S=12.0, St=12.0, Lt=12.0)
    low = make(x=0.1, extra='E3', n=3.0)
    kw['surplus'] = 10.0                                                            # planned 6 leaves X = 4: new target max(12, 3 (0 + 6 + 4)) = 30
    planned, extra = year(low, 0, L=12.0, **kw)                                       # L = 12 meets this year's target (12) but not the new one (30)
    assert planned[0] == pytest.approx(6.0) and extra[0] == 0.0 and low.EXTRA[0, 0] == 0.0     # the planned step is made, no extra cut follows
    high = make(x=0.1, extra='E3', n=3.0)
    assert year(high, 0, L=30.0, **kw)[1][0] == pytest.approx(4.0)                    # L meets the new target: all of X
    zero = make(x=0.1, extra='E3', n=0.0)
    assert year(zero, 0, L=12.0, **kw)[1][0] == pytest.approx(4.0)                    # n = 0: the new target is this year's, as before
    assert rp.check(dict(n=3.0), list(BASE))['n'] == 3.0
    with pytest.raises(ValueError):
        rp.check(dict(n=-1.0), list(BASE))


def test_extra_cut_is_pro_rata_water_filled_and_opens_phase_two_when_the_six_complete():
    h = make(x=0.1, extra='E1')
    planned, extra = year(h, 0, surplus=200.0)
    assert h.PHI[0, :6, 0].min() == pytest.approx(1.0)                               # more surplus than the six hold: the six complete
    assert (h.PHI[0, 6:, 0] > 0).all()                                               # and phase two takes the rest in the same year
    left = 200.0 - planned[0] - extra[0]
    assert left == pytest.approx(0.0, abs=1e-6) or h.PHI[0].min() == pytest.approx(1.0)
    assert extra[0] <= 200.0 - planned[0] + 1e-9
    g = make(x=0.1, extra='E1')
    year(g, 0, surplus=30.0)
    assert np.allclose(g.PHI[0, :6, 0], g.PHI[0, 0, 0])                              # one share of the original to every eligible tax


def test_phase_rule_council_vector_and_never_marker():
    s = make(x=0.5, phase='sequential', extra='E0')
    year(s, 0); year(s, 1); year(s, 2)
    assert s.PHI[0, 6:, 0].sum() == 0.0 and s.PHI[1, :6, 0].min() == 1.0 and s.PHI[1, 6:, 0].sum() == 0.0 and s.PHI[2, 6:, 0].min() == 0.5
    o = make(x=0.1, phase='simultaneous', extra='E0')
    year(o, 0)
    assert o.PHI[0, 6:, 0].min() == pytest.approx(0.1)
    m = make(x=0.1, m=dict(g=0.1, h=0.1, i=0.1), extra='E0')
    for t in range(12):
        year(m, t)
    assert m.PHI[10, 6, 0] == pytest.approx(0.01 * 1) and m.PHI[10, 0, 0] == pytest.approx(1.0)     # the six complete in year 10; phase two opens the next year at m x
    n = make(x=0.01, extra='E0')
    for t in range(5):
        year(n, t)
    assert (n.time(1.0) == 0).all() and n.time(0.05, ['a'])[0] == 5 and n.result()['paused_years'][0] == 0


def test_outcomes_group_weights_start_year_and_pause_counts():
    h = make(x=0.2, extra='E0')
    for t in range(12):
        year(h, t)
    r = h.result()
    assert r['T'][('six', 1.0)][0] == 5 and r['T'][('all', 1.0)][0] == 10 and r['T'][('a', 0.5)][0] == 3 and r['start_year'][0] == 1
    assert r['phi_six'][4, 0] == pytest.approx(1.0) and set(r) >= {'T', 'phi', 'planned', 'extra', 'paused_years', 'longest_pause', 'start_year'}


def drive(rec, ref, hook, A=40.0, S0=120.0, L0=120.0, cfg=None):
    rec, ref = np.full((T, 1), float(rec)), np.full((T, 1), float(ref))
    return wf.waterfall_fund(rec, ref, np.zeros_like(rec), cfg=cfg, hook=hook, A=np.full_like(rec, A), S0=S0, L0=L0)


def test_constant_economy_fill_then_exact_steps_no_fund_failure_and_p3_zero():
    h = rp.Replacement(BASE, np.full((T, 1), 1000.0), dict(x=0.1, extra='E0', n_one=6))
    f = drive(120.0, 20.0, h, cfg=dict(cap=False))
    assert f['refund_unpaid_n'][0] == 0 and f['cost_unpaid_n'][0] == 0 and f['political_n'][0] == 0 and f['cap_violations'][0] == 0
    assert h.start_year[0] == 1 and (h.PHI >= 0).all() and (h.PHI <= 1 + 1e-12).all() and (np.diff(h.PHI, axis=0) >= -1e-12).all()
    assert np.allclose(np.diff(h.PHI[:10, :6, 0], axis=0), 0.1) and h.PHI[0, 0, 0] == pytest.approx(0.1)        # a step of exactly m_k x of the original a year
    assert f['dL_plan'][0, 0] + f['dL_S'][0, 0] >= 0 and f['L'][-1, 0] >= f['L_target'][-1, 0] - 1e-9


def test_a_year_that_exhausts_l_records_a_political_failure_and_no_unpaid_refund():
    h = rp.Replacement(BASE, np.full((T, 1), 1000.0), dict(x=1.0, extra='E0', n_one=6))
    f = drive(70.0, 20.0, h, cfg=dict(cap=False))                                    # the six cut in one year: 60 a year to replace from 50 of residual, L runs down
    assert f['political_n'][0] > 0 and f['political_year'][0] > 1 and f['refund_unpaid_n'][0] == 0
    assert f['unmet'].sum() > 0 and h.result(f)['political_years'][0] == f['political_n'][0]


def test_revenue_needs_the_waterfall_and_wires_the_shares_into_m1d_m1e_p5_and_p3():
    P = 2
    z = np.zeros((T, P))
    run = dict(tax=np.full((T, P), 100.0), refund=z, death_tax=z, heir=z, death_B=z, death_D=z, payers=z, entries=z, exits=z, fall_through=z, gdp_index=np.ones((T, P)), adults_k=np.ones((T, P)))
    args = (run, 1000.0, 0.0, {k: v for k, v in BASE.items() if k in 'abcdef'}, z, 0.0, 0.0)
    with pytest.raises(ValueError):
        rv.revenue(*args, repl=dict(bases={'g': 1.0}))
    on = rv.revenue(*args, waterfall={}, repl=dict(bases={'g': 1.0, 'h': 1.0, 'i': 0.5}, x=0.1, extra='E0'))
    assert set(on['M1e']) == set('abcdefghi') and on['P5'].shape == (P, 9) and on['P3'].shape == (P,) and on['M1d'].shape == (T, P)
    assert on['repl']['T'][('six', 1.0)].shape == (P,) and on['repl']['political_n'].shape == (P,) if 'political_n' in on['repl'] else on['repl']['political_years'].shape == (P,)
    assert np.allclose(on['M1'], on['M1a'] + on['M1b'] + on['M1c'] - on['M1d'])


SIX = list(BASE)[:6]                                                              # 276c: ascending by base receipts is e, f (5 pounds), b, c, d (10), a (20)


def test_the_order_is_off_by_default_and_the_option_is_checked():
    s = rp.check({}, list(BASE))
    assert (s['order'], s['pace']) == ('parallel', 'pounds') and list(make().queue) == [4, 5, 1, 2, 3, 0]
    for bad in (dict(order='x'), dict(pace='x'), dict(order='ascending', m=dict(a=0.0))):
        with pytest.raises(ValueError):
            rp.check(dict(bad, n_one=6), list(BASE))
    assert rp.check(dict(order='ascending', n_one=6, m=dict(g=0.0)), list(BASE))['m'][6] == 0.0     # a phase-two tax may be kept out


def test_ascending_at_the_share_pace_steps_one_tax_at_a_time_and_the_extra_cut_follows():
    h = make(order='ascending', pace='share', x=0.5, extra='E0')
    for t in range(4):
        year(h, t)
    assert np.allclose(h.PHI[:4, :6, 0], [[0, 0, 0, 0, .5, 0], [0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 1, .5], [0, 0, 0, 0, 1, 1]])
    e = make(order='ascending', pace='share', x=0.1, extra='E1')
    assert year(e, 0, surplus=8.0)[1][0] == pytest.approx(7.5) and np.allclose(e.PHI[0, :6, 0], [0, 0, 0, 0, 1, .6])


def test_ascending_at_the_pound_pace_hands_the_parallel_pounds_over_in_the_order():
    h = make(order='ascending', pace='pounds', x=0.1, extra='E0')
    assert year(h, 0)[0][0] == pytest.approx(6.0) and np.allclose(h.PHI[0, :6, 0], [0, 0, 0, 0, 1, .2])   # 6 pounds: all of e, a fifth of f
    for extra, phase in (('E0', 'sequential'), ('E1', 'sequential'), ('E1', 'simultaneous'), ('E2', 'sequential')):
        p, a = (make(x=0.07, extra=extra, phase=phase, m=dict(g=.1, h=.1, i=.1), **k) for k in ({}, dict(order='ascending')))
        for t in range(25):
            got = [year(r, t, surplus=3.0 + t % 4) for r in (p, a)]
            assert got[0][0][0] == pytest.approx(got[1][0][0], abs=1e-12) and got[0][1][0] == pytest.approx(got[1][1][0], abs=1e-12)
        assert np.allclose(p.m1d(), a.m1d(), rtol=0, atol=1e-12) and np.allclose(p.phi_group(SIX), a.phi_group(SIX)) and not np.allclose(p.PHI, a.PHI)


def carried(x, carry, ordered=True):
    """One path, E0, the six one at a time (ascending, share); the year's planned pounds are checked against the funded step of the tax open at its start."""
    h, over = make(x=x, extra='E0', carry=carry, **(dict(order='ascending', pace='share') if ordered else {})), []
    for t in range(T):
        i = next((j for j in h.queue if h.phi[j, 0] < 1.0 - 1e-9), None)
        year(h, t)
        if i is not None:
            over.append(h.PLANNED[t, 0] - x * h.pct[i] / 100.0 * 1000.0)
    return h, max(over)


def test_pace_carry_off_is_the_rule_as_it_was_on_an_integer_reciprocal_it_equals_off_and_otherwise_the_six_finish_sooner():           # 312c
    off, _ = carried(0.3, False)
    assert rp.check(dict(carry='off'), list(BASE))['carry'] is False and np.array_equal(carried(0.3, 'off')[0].PHI, off.PHI)
    assert np.array_equal(carried(0.25, True)[0].PHI, carried(0.25, False)[0].PHI)                                                   # 1/x = 4: no remainder, nothing carried
    on, over = carried(0.3, True)
    six = list(BASE)[:6]
    assert 0 < on.time(1.0, six)[0] < off.time(1.0, six)[0] <= 6 * 4 + 1                                                             # off: 6 ceil(1 / 0.3) = 24 steps; on: sooner
    assert over <= 1e-9                                                                                                                # the total step never exceeds the funded step
    assert on.PHI[on.time(1.0, six)[0] - 1, 6:, 0].sum() == 0.0                                                                       # the carry stops at the six: phase two opens the year after
    assert np.array_equal(carried(0.3, True, ordered=False)[0].PHI, carried(0.3, False, ordered=False)[0].PHI)                       # parallel: every tax is open, nothing waits


"""Brief 313c: the kernel's refund accessor (S1). The rule's tests follow in S2."""
import numpy as np
import pytest

from model_v3.core import kernel as K

FLAT = lambda x: np.full(np.shape(x), 0.1)


def year(book, g, idx=1.0):
    return dict(K.step_year(book, FLAT, idx, g, 0.0))['tax']


def test_P1_the_cap_is_the_envelope_and_the_claim_is_what_the_kernel_then_refunds():
    b = K.Book(1, {'A': 100.0})
    year(b, 0.5)                                                       # tax 5 paid in cash: the envelope is 5
    W = b.family_true()
    assert K.refund_cap(b)[0] == pytest.approx(5.0) and K.refund_cap(b)[0] == b.E_cash[0]
    claim = K.refund_claim(b, FLAT, 1.0, W, 0.3)                       # 0.1 x 0.3 x 145 = 4.35, under the envelope: uncapped
    assert claim[0] == pytest.approx(4.35)
    assert K.refund_claim(b, FLAT, 1.0, W, 0.6)[0] == pytest.approx(5.0)   # 8.7 capped at the envelope
    fl = year(b, -0.3)                                                 # the fall itself: the kernel refunds at most the claim, and at most the state's stake, which fell with it (5 x 0.7)
    assert -fl.credited['A'][0] == pytest.approx(min(claim[0], 5.0 * 0.7))


def test_P2_the_envelope_is_at_most_309cs_cap_and_a_line_below_the_threshold_owes_nothing():
    b = K.Book(3, {'A': np.array([100.0, 100.0, 100.0])})
    for g in (0.2, -0.1, 0.3):
        year(b, g)
        assert (K.refund_cap(b) <= b.paid - b.refunded + 1e-12).all()      # 309c's cap: cumulative net tax paid
    low = lambda x: np.where(np.asarray(x) * 1.0 >= 1e9, 0.1, 0.0)         # a rate that is zero at any wealth here: the line is below the threshold
    assert (K.refund_claim(b, low, 1.0, b.family_true(), 0.3) == 0.0).all()
    assert (K.refund_cap(K.Book(2, {'A': 1.0})) == 0.0).all()


# ---- S2: the lever and the gate -------------------------------------------------------------------------------------------------------------------------------
from dataclasses import replace

from model_v3.core import replacement as rp
from model_v3.core import revenue as rv
from model_v3.runner import runner as R
from test_revenue import env, paths  # noqa: F401  (the fixtures)

GDP = np.full((5, 2), 1000.0)


def gate(cover, liab, S, L, resid=0.0, t=0):
    """One year of the rule on two paths: a tax with base 10% of GDP (100), step 5% (5): the hook's `after` with S, L as passed after step 6."""
    r = rp.Replacement({'a': 10.0}, GDP, dict(n_one=1, x=0.05, extra='E0', cover=cover), None if liab is None else np.full((5, 2), float(liab)))
    r.demand(t)
    r.started = np.ones(2, bool)
    S, L = np.full(2, float(S)), np.full(2, float(L))
    planned, extra = r.after(t, np.full(2, float(resid)), S, L, np.full(2, resid), S, L)
    return r, planned


def test_G1_cover_zero_is_todays_rule_and_a_positive_cover_needs_the_series():
    off, p0 = gate(0.0, None, 20, 40)
    assert (p0 == 5.0).all() and np.allclose(off.phi, 0.05) and not off.PAUSED.any()
    with pytest.raises(ValueError, match='liability series'):
        rp.Replacement({'a': 10.0}, GDP, dict(n_one=1, cover=1.0))
    with pytest.raises(ValueError, match='not negative'):
        rp.Replacement({'a': 10.0}, GDP, dict(n_one=1, cover=-1.0), np.zeros((5, 2)))


def test_G2_the_gate_opens_a_step_only_if_the_reserve_after_it_is_at_least_c_times_the_liability():
    for cover, liab, S, L in [(1.0, 100, 20, 40), (1.0, 55, 20, 40), (2.0, 30, 20, 40), (0.5, 200, 20, 40), (1.0, 55.1, 20, 40)]:
        r, planned = gate(cover, liab, S, L)
        ok = S + L - 5.0 >= cover * liab - 1e-9                       # the reserve after the step's 5 is paid
        assert (planned == (5.0 if ok else 0.0)).all(), (cover, liab)
        assert (r.PAUSED[0] == (not ok)).all() and np.allclose(r.phi, 0.05 if ok else 0.0)
        assert (r.PHI[0][0] == r.phi[0]).all()


def test_G3_a_gated_step_waits_and_is_not_lost():
    r = rp.Replacement({'a': 10.0}, GDP, dict(n_one=1, x=0.05, extra='E0', cover=1.0), np.array([[100.0] * 2, [10.0] * 2, [10.0] * 2, [10.0] * 2, [10.0] * 2]))
    r.started = np.ones(2, bool)
    S = L = np.full(2, 30.0)
    z = np.zeros(2)
    for t in range(2):
        r.demand(t)
        r.after(t, z, S, L, z, S, L)
    assert np.allclose(r.PHI[:2, 0, 0], [0.0, 0.05]) and r.PAUSED[:2, 0].tolist() == [True, False]     # year 1 waits (60 - 5 < 100), year 2 goes (55 >= 10)


def test_G4_the_lever_reads_and_stays_off_at_zero():
    assert R.promise({}) is None and R.promise({'promise_cover': 0, 'promise_fall': 0.3}) is None
    assert R.promise({'promise_cover': 1.5}) == dict(cover=1.5, fall=0.3) and R.promise({'promise_cover': 1, 'promise_fall': 0.2})['fall'] == 0.2
    for bad in ({'promise_cover': -1}, {'promise_cover': True}, {'promise_cover': 1, 'promise_fall': 1.0}, {'promise_cover': 1, 'promise_fall': 0}):
        with pytest.raises(R.RunnerError, match='promise_cover'):
            R.promise(bad)


def test_G5_the_liability_series_leaves_every_other_flow_as_it_was_and_is_at_most_the_cap(env):   # noqa: F811
    g, gg = paths(env, P=6)
    a = rv.run_lines(env['b'], env['rate'], g, gg, env['c'])
    b = rv.run_lines(env['b'], env['rate'], g, gg, env['c'], claim_phi=0.3)
    assert 'claim' not in a and b['claim'].shape == g.shape and (b['claim'] >= 0).all() and b['claim'][1:].max() > 0
    assert all(np.array_equal(a[k], b[k]) for k in a if k != 'gdp_index' and isinstance(a[k], np.ndarray)) and np.array_equal(a['gdp_index'], b['gdp_index'])
    one = rv.run_lines(env['b'], env['rate'], g, gg, env['c'], claim_phi=0.3, batch=False)       # the phase loop and the batched walk record the same series
    assert np.allclose(one['claim'], b['claim'], rtol=1e-12, atol=1e-12)

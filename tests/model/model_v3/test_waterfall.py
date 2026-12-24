"""Tests for core/waterfall.py (brief 213c, swf-redesign.md sections 3, 4 and the year of 6; the six cases of OA-20261130-04): the order refunds, S, L, surplus; the L backstop apart by purpose;
the failure events; the cap flag; the 208c hook stub; the refusals. Numpy only. Hand numbers: r = 0, a given A = 4 so S* = L* = 12 (s = l = 3), one path."""
import inspect

import numpy as np
import pytest

from model_v3.core import fund_design as fd
from model_v3.core import revenue as rv
from model_v3.core import waterfall as wf


def run(rec, ref, A=4.0, S0=0.0, L0=0.0, cfg=None, hook=None, **k):
    rec, ref = np.array(rec, float)[:, None], np.array(ref, float)[:, None]
    return wf.waterfall_fund(rec, ref, np.zeros_like(rec), cfg=cfg, hook=hook, A=np.full_like(rec, A), S0=S0, L0=L0, **k)


def at(f, key, t):
    return float(f[key][t, 0])


def yr(f, key):
    return int(f[key + '_year'][0])


class Hook:
    def __init__(self, D, Delta=0.0, planned=0.0, extra=0.0):
        self.D, self.Delta, self.pl, self.ex = np.array([D]), np.array([Delta]), np.array([planned]), np.array([extra])
        self.targets = []

    def demand(self, t):
        return self.D, self.Delta

    def after(self, t, residual, S, L, surplus, St, Lt):
        self.targets.append((float(St[0]), float(Lt[0])))
        return self.pl, self.ex


def test_switch_is_off_by_default_and_a_design_and_waterfall_are_exclusive():
    assert inspect.signature(rv.revenue).parameters['waterfall'].default is None
    assert inspect.signature(rv.revenue).parameters['design'].default is None


def test_case_1_ordinary_year_refunds_paid_both_restored_surplus_released():
    f = run([10], [2], S0=24.0, L0=24.0, cfg=dict(s=3, l=3), A=8.0)                 # A = 8: S* = L* = 24
    assert at(f, 'S', 0) == 24 and at(f, 'L', 0) == 24 and at(f, 'release', 0) == pytest.approx(8.0)
    assert at(f, 'paidS', 0) == 2 and at(f, 'paidL', 0) == 0 and at(f, 'unpaid', 0) == 0
    assert all(yr(f, e) == 0 for e in wf.EVENTS)


def test_case_2_s_below_target_is_refilled_before_l_and_l_tops_it_up_only_for_the_shortfall():
    f = run([6], [2], S0=10.0, L0=12.0)                                              # S 8 after the refund, cash 6: S takes 4 (first), the rest 2 is surplus
    assert at(f, 'S', 0) == 12 and at(f, 'dL_S', 0) == 0 and at(f, 'L', 0) == 12 and at(f, 'release', 0) == pytest.approx(2.0)
    g = run([6], [2], S0=10.0, L0=6.0)                                               # same, L short: S is restored first, only the cash left goes to L
    assert at(g, 'S', 0) == 12 and at(g, 'L', 0) == 8 and at(g, 'release', 0) == 0 and yr(g, 'l_below') == 1 and yr(g, 's_below') == 0
    h = run([4], [2], S0=4.0, L0=14.0)                                               # S 2, cash 4 -> S 6, short 6 -> L tops S up by 6: S at target, a flag, L below its target
    assert at(h, 'S', 0) == 12 and at(h, 'dL_S', 0) == 6 and at(h, 'L', 0) == 8 and yr(h, 'l_tops_s') == 1 and yr(h, 's_below') == 0 and yr(h, 'l_below') == 1


def test_case_3_s_zero_after_refunds_l_pays_refunds_a_flag_then_residual_restores_s_before_l():
    f = run([10, 6], [6, 0], S0=0.0, L0=12.0)
    assert at(f, 'paidL', 0) == 6 and at(f, 'dL_refund', 0) == 6 and at(f, 'unpaid', 0) == 0      # L pays the refunds: a dated flag, not a failure
    assert yr(f, 's_zero_after_refunds') == 1 and yr(f, 'l_backstop') == 1 and yr(f, 'refund_unpaid') == 0
    assert at(f, 'S', 0) == 12 and at(f, 'L', 0) == 4 and at(f, 'dL_S', 0) == 2                   # cash 10 to S first, L tops the last 2 up
    assert at(f, 'dL_refund', 1) == 0 and at(f, 'S', 1) == 12 and at(f, 'L', 1) == 10             # year 2: no refunds from L; the cash 6 refills L (S is already at target)


def test_case_4_persistent_weak_receipts_warnings_but_no_false_failure_while_refunds_are_paid():
    f = run([2] * 12, [4] * 12, S0=12.0, L0=12.0)                                    # the stock falls 2 a year, S held at target while L lasts
    assert yr(f, 'l_below') == 1 and yr(f, 's_below') == 7                            # L runs out in year 6 (12 - 2 a year), S falls short in year 7
    assert yr(f, 'refund_unpaid') == 12 and (f['unpaid'][:11] == 0).all()             # unpaid only when S and L cannot meet the year's refunds: S holds 2 at the start of year 12
    assert at(f, 'S', 0) == 12 and at(f, 'L', 0) == 10
    assert yr(f, 'political') == 0


def test_case_5_severe_shock_unpaid_refund_is_a_fund_failure_carried_and_paid_first():
    f = run([4, 4, 4, 20], [4, 40, 4, 4], S0=12.0, L0=12.0)
    assert yr(f, 'refund_unpaid') == 2 and at(f, 'unpaid', 1) == 16                   # 40 due, 24 in S and L
    assert at(f, 'carried_paid', 1) == 4 and at(f, 'S', 1) == 0 and at(f, 'L', 1) == 0
    assert at(f, 'unpaid', 2) == 16                                                   # year 3: 4 + 12 carried, S and L are empty
    assert at(f, 'carried_paid', 3) == 16 and at(f, 'S', 3) == 4                      # year 4: the carried refund is paid first from the year's cash, S restored from what is left


def test_case_6_l_draw_for_replacement_is_apart_from_l_draw_for_refunds_and_a_shortfall_is_political():
    f = run([4], [0], S0=12.0, L0=12.0, hook=Hook(D=5.0))
    assert at(f, 'repl_paid', 0) == 5 and at(f, 'dL_repl', 0) == 1 and at(f, 'dL_refund', 0) == 0 and at(f, 'L', 0) == 11
    g = run([4], [0], S0=12.0, L0=0.0, hook=Hook(D=5.0))
    assert at(g, 'unmet', 0) == 1 and yr(g, 'political') == 1 and yr(g, 'refund_unpaid') == 0 and yr(g, 'cost_unpaid') == 0   # political, not a fund failure
    p = run([0], [0], S0=12.0, L0=12.0, hook=Hook(D=0.0, planned=3.0))
    assert at(p, 'dL_plan', 0) == 3 and at(p, 'dL_repl', 0) == 0                      # the planned draw is its own record (208c fills the hook)


def test_the_hook_is_given_the_years_targets_s_star_and_l_star():
    h = Hook(D=5.0, Delta=2.0)
    run([4, 4], [0, 0], S0=12.0, L0=12.0, cfg=dict(n=3.0), hook=h)
    assert h.targets == [(12.0, 21.0), (12.0, 21.0)]                                      # S* = s A = 12, L* = max(l A, n (D + Delta)) = 21


def test_l_target_is_the_larger_of_l_a_and_n_times_the_revenue_replaced():
    f = run([4], [0], S0=12.0, L0=12.0, cfg=dict(n=3.0), hook=Hook(D=5.0, Delta=2.0))
    assert at(f, 'Lt', 0) == 21.0                                                     # max(3 x 4, 3 x 7)
    assert run([4], [0], S0=12.0, L0=12.0, cfg=dict(n=3.0))['Lt'][0, 0] == 12.0      # no hook: D = Delta = 0, plain 3 A


def test_cap_flag_true_releases_the_surplus_false_holds_it_in_l_and_reports_it():
    on = run([30], [0], S0=12.0, L0=12.0)
    assert at(on, 'release', 0) == 30 and at(on, 'stock', 0) == 24 and at(on, 'L_above', 0) == 0
    off = run([30], [0], S0=12.0, L0=12.0, cfg=dict(cap=False))
    assert at(off, 'release', 0) == 0 and at(off, 'L', 0) == 42 and at(off, 'L_above', 0) == 30 and at(off, 'surplus', 0) == 30


def test_running_cost_is_basis_points_of_assets_at_the_start_of_the_year_after_the_return():
    one = lambda rec, r, o, S0, L0: wf.waterfall_fund(np.full((1, 1), rec), np.zeros((1, 1)), np.full((1, 1), r), cfg=dict(o=o), A=np.full((1, 1), 4.0), S0=S0, L0=L0)
    f = one(4.0, 0.0, 100.0, 12.0, 12.0)
    assert at(f, 'cost_paid', 0) == pytest.approx(0.24) and at(f, 'cost_unpaid', 0) == 0         # 100 bp of S + L = 24
    g = one(4.0, 0.10, 100.0, 12.0, 12.0)
    assert at(g, 'cost_paid', 0) == pytest.approx(0.264)                                           # the return first: (12 + 12) x 1.1 = 26.4
    assert at(one(4.0, 0.0, 0.0, 12.0, 12.0), 'cost_paid', 0) == 0                                  # zero by default and at o = 0
    assert at(one(0.0, 0.0, 5.0, 0.0, 0.0), 'cost_paid', 0) == 0                                    # an empty fund has no new cost


def test_a_cost_cash_and_l_cannot_pay_is_a_fund_failure_and_is_carried():
    f = wf.waterfall_fund(np.zeros((3, 1)), np.zeros((3, 1)), np.zeros((3, 1)), cfg=dict(o=1000.0), A=np.full((3, 1), 4.0), S0=1000.0, L0=0.0)
    assert at(f, 'cost_paid', 0) == 0 and at(f, 'cost_unpaid', 0) == pytest.approx(100.0)          # 10% of 1,000; no cash, L empty, S is for refunds only
    assert yr(f, 'cost_unpaid') == 1 and yr(f, 'refund_unpaid') == 0
    assert at(f, 'cost_paid', 1) == pytest.approx(12.0) and at(f, 'cost_unpaid', 1) == pytest.approx(90.4)   # next year: L (refilled to 12) pays what it holds of the carried 100 + 2.4 (10% of 24); the rest is carried again
    paid = wf.waterfall_fund(np.full((3, 1), 150.0), np.zeros((3, 1)), np.zeros((3, 1)), cfg=dict(o=1000.0), A=np.full((3, 1), 4.0), S0=1000.0, L0=0.0)
    assert at(paid, 'cost_unpaid', 0) == 0 and at(paid, 'cost_paid', 0) == pytest.approx(100.0)     # cash pays it
    assert (run([4], [0], S0=12.0, L0=12.0)['cost_paid'] == 0).all()


@pytest.mark.parametrize('cap', [True, False])
def test_budget_identity_cap_invariant_and_release_sign_on_random_paths(cap):
    rng = np.random.default_rng(4)
    T, P = 40, 8
    ref = np.abs(1.0 + 1.0 * rng.standard_normal((T, P)))
    rec = ref + 2.0 + 2.0 * rng.standard_normal((T, P))
    r = 0.02 + 0.08 * rng.standard_normal((T, P))
    f = wf.waterfall_fund(rec, ref, r, cfg=dict(cap=cap, a='A2'))
    assert (f['release'] >= 0).all() and (f['unpaid'] >= -1e-12).all() and (f['L'] >= -1e-9).all() and (f['S'] >= -1e-9).all()
    if cap:
        assert f['cap_violations'].sum() == 0 and (f['stock'] <= f['cap'] + 1e-9).all()
    prev = np.vstack([np.zeros((1, P)), f['stock'][:-1]])
    out = f['paidS'] + f['paidL'] + f['carried_paid'] + f['cost_paid'] + f['repl_paid'] + f['release']
    assert np.allclose(f['stock'], prev * (1.0 + r) + rec - out)                      # nothing leaves the fund but refunds, costs, replacement and the release


def test_5_then_6_and_6_then_5_leave_the_same_stock_on_the_constant_path():
    D = Hook(D=5.0)
    a = run([10] * 6, [2] * 6, S0=12.0, L0=12.0, hook=D)
    b = run([10] * 6, [2] * 6, S0=12.0, L0=12.0, hook=D, swap56=True)
    assert np.allclose(a['S'], b['S']) and np.allclose(a['L'], b['L']) and np.allclose(a['release'], b['release'])


def test_s_b_without_refunds_is_refused_not_a_zero_target():
    net = np.full((10, 2), 2.0)
    for fn in (lambda: fd.capped_fund(net, np.zeros((10, 2)), dict(s_b=1.5)), lambda: fd.capped_fund(net, np.zeros((10, 2)), dict(s_b=1.5), np.zeros((10, 2))),
               lambda: wf.waterfall_fund(net, np.zeros((10, 2)), np.zeros((10, 2)), cfg=dict(s_b=1.5))):
        with pytest.raises(ValueError):
            fn()


def test_refusals_household_ledger_shapes_and_values():
    z = np.zeros((5, 1))
    with pytest.raises(ValueError, match='214c'):
        wf.waterfall_fund(z + 1, z, z, led={'rc': {}})
    with pytest.raises(ValueError):
        wf.waterfall_fund(z + 1, np.zeros((4, 1)), z)
    for bad in (dict(n=-1.0), dict(o=-1.0), dict(a='A4')):
        with pytest.raises(ValueError):
            wf.check(bad)
    assert wf.waterfall_fund(z + 1, z, z, cfg=dict(o=1.0))['S'].shape == z.shape                  # o no longer needs gdp (219c)


def test_fund_view_carries_fund_keys_and_the_failure_years():
    f = wf.waterfall_view(run([4, 4, 4, 20], [4, 40, 4, 4], S0=12.0, L0=12.0))
    for k in ('S', 'R', 'A', 'rr', 'srr', 'fill', 'srr_fill', 'unfilled', 'ring_year', 'insolvent_year', 'unmet_year'):
        assert k in f
    assert int(f['insolvent_year'][0]) == 2 and np.array_equal(f['S'], f['stock'])


def test_view_s_is_the_whole_stock_s_short_the_short_reserve():
    raw = run([20, 20, 20, 20], [0, 0, 0, 0], S0=12.0)             # receipts above the targets: S full at 12, the rest goes to L
    v = wf.waterfall_view(raw)
    assert (raw['L'] > 0).any()                                    # so the two meanings differ
    assert np.allclose(v['S_short'], raw['S']) and np.allclose(v['S'], raw['S'] + raw['L']) and np.allclose(v['S'], raw['stock'])
    assert (v['S'] > v['S_short']).any() and (v['S_short'] <= raw['S_target'] + 1e-9).all()


def test_government_grant_and_claim_304c():
    z, gov = np.zeros((4, 1)), lambda **g: dict(share=1.0, years=2, floor=0.0, cooperates=True) | g
    one = lambda g=None: wf.waterfall_fund(z, z, z, cfg=dict(o=1000.0) | ({} if g is None else dict(gov=g)), A=np.full((4, 1), 4.0), S0=1000.0)   # year 0: no cash, L empty (S releases 988 only after the cost): the fund can pay nothing itself
    own, full, half, off = one(), one(gov()), one(gov(share=0.5, years=4)), one(gov(cooperates=False))
    assert at(own, 'cost_unpaid', 0) == pytest.approx(100.0) and (own['gov_claim'] == 0).all() and yr(own, 'gov_claim') == 0         # own: today's failure, no claim
    for f in (full, half, off):
        assert (f['cost_unpaid'] == 0).all() and yr(f, 'cost_unpaid') == 0 and np.allclose(f['gov_grant'] + f['gov_claim'] + f['cost_paid'], f['cost_due'])   # no unpaid cost; the parts sum to the cost
    assert (at(full, 'gov_grant', 0), at(full, 'gov_claim', 0), at(full, 'cost_paid', 0)) == pytest.approx((100.0, 0.0, 0.0)) and yr(full, 'gov_claim') == 0   # g = 1: the cost never reaches L; from year 3 L pays it, no claim
    assert (at(half, 'gov_grant', 0), at(half, 'gov_claim', 0)) == pytest.approx((50.0, 50.0)) and yr(half, 'gov_claim') == 1             # half granted, the rest L could not meet is claimed
    assert (at(off, 'gov_grant', 0), at(off, 'gov_claim', 0)) == pytest.approx((0.0, 100.0)) and (off['gov_grant'] == 0).all()            # no cooperation: everything unmet is claimed
    assert wf.check(dict(o=1.0, gov=gov()))[2] == 1.0                                                                                       # check ignores the key


def test_the_short_reserve_earns_its_own_rate_495c():
    """S 6, L 10, no flows, S's target set to what S is expected to be, so any other return would move cash between S and L: in a fall of 50% S grows at 1.46% and L falls; under the floor S takes the loss and drops the gain; a shift of the fund's return leaves S alone."""
    z = np.zeros((1, 1))

    def one(r, s, **kw):
        f = wf.waterfall_fund(z, z, np.full((1, 1), r), cfg=dict(cap=False, s=s, **kw), A=np.ones((1, 1)), S0=6.0, L0=10.0)
        return f['S'].item(), f['L'].item()
    flat, floor = dict(rate=0.0146, floor=False), dict(rate=0.0146, floor=True)
    assert one(-0.5, 3.0) == pytest.approx((3.0, 5.0))
    assert one(-0.5, 6.0876, s_return=flat) == pytest.approx((6.0876, 5.0))
    assert one(-0.5, 3.0, s_return=floor) == pytest.approx((3.0, 5.0)) and one(0.5, 6.0876, s_return=floor) == pytest.approx((6.0876, 15.0))
    assert one(0.0, 6.0, s_return=floor, return_shift=-0.1) == pytest.approx((6.0, 9.0))
    with pytest.raises(ValueError, match='safe_share'):
        wf.waterfall_fund(z, z, z, cfg=dict(s_return=flat), safe=z, safe_share=0.5)


def test_m1c_credits_s_at_its_own_rate_497c():
    """M1c is the fund's income less its growth: S's part at S's rate, L's at the fund's return."""
    T, P = 4, 1
    z = np.zeros((T, P))
    r = np.full((T, P), 0.10)
    f = wf.waterfall_fund(np.full((T, P), 20.0), z, r, cfg=dict(cap=False, s_return=dict(rate=0.0146, floor=False)), A=np.full((T, P), 4.0))
    assert np.allclose(f['S_rate'], 0.0146) and 'S_rate' not in wf.waterfall_fund(z, z, r, cfg=dict(cap=False), A=z)

"""Brief 481c: the funding level, the target forms, the priority rule and the release (core/council_policy.py; results/479c-council-design/design.md 2.1 to 2.3). Numpy only: toy waterfalls, no run."""
import numpy as np
import pytest

from model_v3 import numerics  # noqa: F401
from model_v3.core import council_policy as cpo
from model_v3.core import fund_gap as fg
from model_v3.core import levy as lv
from model_v3.core import replacement as rp
from model_v3.core import waterfall as wf

ONE = lambda v: np.array([v])
BASE = dict(a=9.0, b=6.0, c=7.0)
CTL = dict(levels=5, r_low=10.0, r_high=30.0, lag=1)


def pol(T=12, P=1, lag=0, **k):
    s = {**cpo.DEFAULT, 'target': None, 'release': 0.0, **k}
    return cpo.Policy(s, T, P, lag)


def step(p, t, j=0, run=20.0, z=None, prev=0, started=True, done=False, failed=False):
    if z is not None:
        p.Z[t] = z
    p.failed = np.array([failed])
    return int(p.decide(t, ONE(j), ONE(run), 10.0, 30.0, 2, ONE(prev), ONE(started), ONE(done))[0])


def test_settings_off_defaults_and_refusals():
    assert cpo.setting({}) is None and cpo.setting(dict(council_policy='off', council_target='off', fund_release=0)) is None
    s = cpo.setting(dict(council_policy=dict(policy='light', rate_floor=0.5), council_target=dict(form='T2', k=1.5), fund_release=0.25))
    assert (s['policy'], s['rate_floor'], s['band'], s['dwell'], s['x_max'], s['release']) == ('light', 0.5, 0.2, 3, None, 0.25) and s['target'] == dict(form='T2', m=10, k=1.5, s=None, mean=3)
    on = dict(council_policy=dict())
    for bad in (dict(council_target=dict()), dict(fund_release=0.1), dict(council_policy=dict(policy='slow')), dict(council_policy=dict(rate_floor=0)), {**on, 'council_target': dict(form='T0')},
                {**on, 'fund_release': 0.1}, {**on, 'council_target': dict(), 'fund_release': 2}):
        with pytest.raises(ValueError):
            cpo.setting(bad)
    with pytest.raises(ValueError, match='council_control'):
        rp.check(dict(policy=cpo.setting(on)), list(BASE))
    assert rp.check(dict(policy=cpo.setting(dict(council_policy=dict(x_max=0.2))), council=CTL), list(BASE))['x'] == 0.2
    assert cpo.RG_MIN == fg.RG_MIN


def test_with_no_target_and_no_other_instrument_the_rule_changes_nothing():
    p = pol()
    for t, (j, run) in enumerate([(2, 50.0), (-2, 5.0), (1, 22.0), (-1, 12.0)]):
        assert step(p, t, j=j, run=run, prev=2, failed=True) == j and p.MODE[t, 0] == 0


def test_strain_takes_one_instrument_a_year_pause_threshold_rate_levy_then_reinstatement():
    p = pol(T=14, thr=(1, 0, True), rate=(2, 1), levy=True)
    p.levy_max = 1
    got = [(step(p, t, j=-2, run=5.0, prev=2 if t == 0 else 0), int(p.thr_k[0]), int(p.rate_k[0]), int(p.levy_k[0])) for t in range(5)]
    assert got == [(0, 0, 1, 0), (0, 1, 1, 0), (0, 1, 2, 0), (0, 1, 2, 1), (-2, 1, 2, 1)]
    assert p.RATE[:4, 0].tolist() == [1, 1, 1, 2]                                             # the level of year t is the one set before t


def test_on_the_calendar_the_position_runs_each_year_and_the_rule_only_hurries_or_slows_it():
    p = pol(T=14, thr=(30, 0, True, (0, 2)), target=cpo.TARGET)
    for t, z in enumerate((1.0, 0.5, 0.5, 1.0)):
        step(p, t, z=z)
    assert p.THR[:4, 0].tolist() == [0, 1, 3, 5] and p.thr_k[0] == 6                              # a plain year 1, a hurried year 2
    step(p, 4, z=2.0, done=True)
    assert p.thr_k[0] == 6                                                                        # slowed: the calendar holds
    p.thr_k[:] = 29
    step(p, 5, z=0.5)
    assert p.thr_k[0] == 30


def test_surplus_fast_steps_up_releases_at_the_top_and_lowers_the_rate_only_when_done():
    p = pol(T=14, rate=(2, 1), thr=(2, 1, True), target=cpo.TARGET, release=0.5)
    assert step(p, 0, j=0, z=2.0, prev=0) == 1 and not p.REL[0, 0] and p.rate_k[0] == 1
    assert step(p, 1, j=0, z=2.0, prev=2) == 2 and p.REL[1, 0]                                 # at the top and not done: release
    step(p, 2, z=2.0, prev=2, done=True)
    assert p.rate_k[0] == 0 and not p.REL[2, 0] and p.thr_k[0] == 1                            # done: the rate first, one instrument
    step(p, 3, z=2.0, prev=2, done=True)
    assert p.thr_k[0] == 0


def test_surplus_light_lowers_the_rate_then_slows_the_threshold_then_retires():
    p = pol(T=14, policy='light', rate=(2, 1), thr=(2, 1, True), target=cpo.TARGET)
    assert [(step(p, t, j=2, z=2.0, prev=0), int(p.rate_k[0]), int(p.thr_k[0])) for t in range(3)] == [(0, 0, 1), (0, 0, 0), (2, 0, 0)]


def test_dead_band_dwell_after_a_reversal_and_the_tier_one_pause():
    p = pol(T=14, rate=(6, 3), target=cpo.TARGET)
    for t, z in enumerate((0.8, 1.2, 1.0)):
        assert step(p, t, j=1, z=z) == 1 and p.MODE[t, 0] == 0 and p.rate_k[0] == 3                # on the band's edges and inside: nothing moves
    step(p, 3, z=0.5)
    assert p.rate_k[0] == 4 and p.MODE[3, 0] == 1
    step(p, 4, z=2.0, done=True)
    assert p.rate_k[0] == 3 and p.turned[0] == 4                                                  # a reversal: the move is made, then 3 years of rest
    for t in (5, 6, 7):
        step(p, t, z=0.5)
        assert p.rate_k[0] == 3
    step(p, 8, z=0.5)
    assert p.rate_k[0] == 4
    assert step(p, 9, j=2, z=2.0, prev=2, failed=True) == 0 and p.MODE[9, 0] == 1                  # tier 1 last year: pause at once
    assert step(p, 10, j=2, z=0.5, started=False) == 2                                             # before the cuts start: nothing


def test_the_target_forms_by_hand_and_no_later_year():
    def see(form, t=0, **k):
        p = pol(P=1, target={**cpo.TARGET, 'form': form, **k})
        gdp = 1000.0 * 1.02 ** np.arange(t + 1)[:, None]
        p.see(t, ONE(100.0), ONE(50.0), ONE(4.0), ONE(1.0), ONE(30.0), ONE(5.0), ONE(15.0), ONE(10.0), np.full((t + 1, 1), 0.05), gdp, 0.0, ONE(False))
        return p
    assert see('T1').GOAL[0, 0] == 50.0 and see('T1').Z[0, 0] == 3.0                               # 10 x (4 + 1); F = 150
    assert see('T1', m=2).GOAL[0, 0] == 15.0 and see('T1', m=2, s=6.0).GOAL[0, 0] == 30.0          # never below S* (15), or s x A (6 x 5)
    assert see('T2').GOAL[0, 0] == pytest.approx((30.0 - 10.0) / cpo.RG_MIN)                        # year 1 sees no growth: the floor
    assert see('T2', k=1.5).GOAL[0, 0] == pytest.approx(1.5 * 2000.0)


def test_the_levy_moves_both_ways_and_never_below_the_base():
    top = lv.TopUp({**lv.TOP_UP, 'tau_f': False}, np.ones((4, 2)), {'I-D7j': 0.0, 'I-D7i': 0.0, 'I-D7g': 20.0, 'I-D7h': 1.0})
    assert np.all(top.move(0, np.array([-1, 1]))[:1] == 0.0) and top.k.tolist() == [0, 1]
    assert top.move(1, np.array([0, 99]))[1] > 0 and top.k[1] == top.k_max


def fund(T=60, P=4, spec=None, **cfg):
    gdp = 1000.0 * np.cumprod(np.full((T, P), 1.015), axis=0)
    g = np.random.default_rng(481)
    hook = rp.Replacement(BASE, gdp, dict(n_one=3, x=0.05, council=CTL, **(spec or {})))
    f = wf.waterfall_fund(0.08 * gdp * g.uniform(0.8, 1.2, (T, P)), 0.01 * gdp * g.uniform(0, 1, (T, P)), g.normal(0.05, 0.1, (T, P)), gdp, dict(cap=False, n=3, **cfg), hook)
    return f, hook


def test_fast_with_t0_and_no_other_instrument_is_the_pace_council_bit_for_bit():
    a, ha = fund()
    b, hb = fund(spec=dict(policy=cpo.setting(dict(council_policy=dict()))))
    assert np.array_equal(ha.PHI, hb.PHI) and np.array_equal(ha.ctl.LEVEL, hb.ctl.LEVEL) and all(np.array_equal(a[k], b[k]) for k in ('S', 'L', 'D', 'unmet'))


def test_a_target_is_read_and_the_release_cuts_more_and_never_takes_l_under_its_target():
    spec = lambda **k: dict(policy=cpo.setting(dict(council_policy=dict(), council_target=dict(m=1), **k)))
    a, ha = fund(spec=spec())
    b, hb = fund(spec=spec(fund_release=1.0))
    t = int(np.argmax((b['release_cut'] > 0).any(axis=1)))                                     # the first release year: the same history up to it
    assert hb.policy.REL.any() and b['release_cut'][t].sum() > 0 and hb.PHI[t].sum() > ha.PHI[t].sum() and 'release_cut' not in a
    cut = b['release_cut'] > 0
    assert (b['L'][cut] >= b['Lt'][cut] - 1e-9).all()

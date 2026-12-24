"""Brief 399c: the council's third instrument, the rate multiplier (core/threshold.py `rate_control`, `rate_ladder`, `rate_start`; core/revenue.py `_scaled`), the ordering sweep (core/council.py `staggered`) and the identities
(results/399c-multi-instrument-council/design.md). The run-level identity (m_lo = m_hi = 1 equals the run without the control) is `lever_smoke/`'s pair and was compared on the outputs; here the pieces."""
import numpy as np
import pytest

from model_v3.core import council as cn
from model_v3.core import revenue as rv
from model_v3.core import threshold as ths


def test_the_ladder_launches_at_exactly_one_and_the_default_top_is_the_cap():
    c = ths.rate_control(dict(m_lo=0.75), top=0.7)                                             # the old range, still a setting
    lad = ths.rate_ladder(c)
    assert len(lad) == 7 and lad[ths.rate_start(c)] == 1.0 and lad[0] == 0.75 and np.isclose(lad[-1], 1 / 0.7) and np.all(np.diff(lad) > 0)
    d = ths.rate_ladder(ths.rate_control({}, top=0.7))                                          # the ruled default: 1.0 to the cap, the rate only rises
    assert d.min() == 1.0 and np.isclose(d[-1], 1 / 0.7) and (np.diff(d) >= 0).all() and (d[:ths.rate_start(c) + 1] == 1.0).all()
    assert np.isclose(0.7 * lad[-1], 1.0)                                                       # the top rate reaches 1.0 and no more
    assert ths.rate_control(dict(m_hi=1.2), top=0.7)['m_hi'] == 1.2
    assert (ths.rate_ladder(ths.rate_control(dict(m_lo=1.0, m_hi=1.0, steps=2))) == 1.0).all()   # the identity setting


@pytest.mark.parametrize('bad', [dict(m_lo=1.2), dict(m_hi=0.9), dict(steps=1), dict(r_low=50.0), dict(up=1), dict(nope=1), dict(lag=-1)])
def test_a_bad_rate_control_is_refused(bad):
    with pytest.raises(ValueError, match='rate_control'):
        ths.rate_control(bad)


def test_rate_levels_hand_case():
    """Three levels (0.75, 1, m_hi), launch at level 1; runway seen in years 1 to 6: 50, 28, 18, 9, 35, 45, bands 30 and 45, read a year late."""
    c = ths.rate_control(dict(m_lo=0.75, steps=2, r_low=30.0, r_high=45.0), top=0.7)
    raw, up = np.array([50, 28, 18, 9, 35, 45], float)[:, None], np.ones((6, 1), bool)
    k, pend = ths.control_levels(raw, up, c, ths.rate_start(c))
    assert k[:, 0].tolist() == [1, 0, 1, 2, 2, 2]
    assert k[:, 0].tolist() == [1, 0, 1, 2, 2, 2]
    assert ths.control_levels(raw, up, {**c, 'up': False}, 1)[0][:, 0].tolist() == [1, 1, 2, 2, 2, 2]     # one-way: the rate never falls


def test_the_rate_reads_only_earlier_years():
    c = ths.rate_control(dict(steps=2, r_low=30.0, r_high=45.0))
    a = np.array([50, 28, 18, 9, 35, 45], float)[:, None]
    b = a.copy()
    b[3:] = [[99.0], [1.0], [1.0]]
    up = np.ones((6, 1), bool)
    assert np.array_equal(ths.control_levels(a, up, c, 1)[0][:4], ths.control_levels(b, up, c, 1)[0][:4])


def test_scaled_rate_is_capped_continuous_and_zero_below_the_threshold():
    rate = lambda W: np.where(np.asarray(W) >= 1.0, 0.4 + 0.3 * np.minimum((np.asarray(W) - 1.0) / 4.0, 1.0), 0.0)
    W = np.array([0.5, 1.0, 3.0, 9.0])
    assert rv._scaled(rate, None) is rate
    assert np.array_equal(rv._scaled(rate, np.ones(4))(W), rate(W))                              # multiplier 1: the rate as it is, bit for bit
    s = rv._scaled(rate, np.full(4, 1.5))(W)
    assert s[0] == 0.0 and np.allclose(s[1:], [0.6, 0.825, 1.0]) and (s <= 1.0).all()           # the cap of 100% of the gain


def test_ordering_sweep_moves_the_bands_by_the_stagger():
    pace, thr, rate = dict(levels=5), dict(r_low=20.0, r_high=40.0), dict(r_low=20.0, r_high=40.0)
    o = cn.staggered('rate_first', pace, thr, rate)
    assert (o['rate']['r_low'], o['pace']['r_low'], o['threshold']['r_low']) == (40.0, 20.0, 20.0)      # rank 0: +20; pace (default 10) rank 1: +10; threshold rank 2: +0
    assert (o['pace']['r_high'], o['threshold']['r_high']) == (40.0, 40.0)
    t = cn.staggered('threshold_first', pace, thr, rate)
    assert (t['threshold']['r_low'], t['pace']['r_low'], t['rate']['r_low']) == (40.0, 20.0, 20.0)
    p = cn.staggered('pace_first', pace, thr, rate, s=5.0)
    assert (p['pace']['r_low'], p['threshold']['r_low'], p['rate']['r_low']) == (20.0, 25.0, 20.0)
    assert cn.staggered('together', pace, thr, rate) == {'pace': dict(levels=5, r_low=10.0, r_high=30.0), 'threshold': thr, 'rate': rate}
    assert cn.staggered('rate_first', None, thr, None)['pace'] is None
    with pytest.raises(ValueError, match='order'):
        cn.staggered('nope', pace, thr, rate)

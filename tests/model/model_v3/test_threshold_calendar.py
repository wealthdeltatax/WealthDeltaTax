"""Brief 482c: the threshold calendar with the council's adjustment (core/threshold.py, `controlled` with `years`): off is the 386c ladder; a council that never acts is the descending path; a long runway holds the calendar, a short one hurries it; it never goes back."""
import numpy as np
import pytest

from model_v3.core import threshold as ths
from test_revenue import env, full, paths  # noqa: F401  (the fixture)

CAL = dict(path='controlled', w_start=67.0, years=6, shape='slow_late')
RUN = np.array([50, 30, 15, 12, 30, 50, 10, 10], float)[:, None]
UP = np.ones((8, 1), bool)


def lv(raw=RUN, started=UP, **c):
    return ths.control_levels(raw, started, ths.control({**CAL, **c}))


def test_off_by_default_and_the_ladder_keys_are_as_before():
    c = ths.control({'path': 'controlled'})
    assert c['years'] is None and ths.ladder(c).round(2).tolist() == [4.0, 2.83, 2.0, 1.41, 1.0, 0.71, 0.5] and ths.pass0_levels(5, c) == 4
    assert np.array_equal(ths.phase(5, {'path': 'controlled'}), np.ones(5))


def test_bad_settings_are_refused():
    assert ths.control(ths.control(CAL)) == ths.control(CAL) and ths.control(ths.control({'path': 'controlled'}))
    for bad in (dict(years=0), dict(slow=2), dict(fast=0), dict(w_start=0.6), dict(shape='steep'), dict(steps=4), dict(start=2.0), dict(w_low=0.25)):
        with pytest.raises(ValueError, match='controlled'):
            ths.control({**CAL, **bad})
    with pytest.raises(ValueError, match='need years'):
        ths.control({'path': 'controlled', 'slow': 1})


@pytest.mark.parametrize('shape', ['log_linear', 'slow_late'])
def test_a_council_that_never_acts_is_the_descending_calendar(shape):
    s = dict(CAL, shape=shape)
    want = ths.phase(12, dict(path='descending', w_start=67.0, years=6, shape=shape))
    k, pend = lv(np.full((12, 2), 30.0), np.ones((12, 2), bool), shape=shape)          # the runway in the dead band
    assert np.array_equal(ths.phase(12, s), want) and np.array_equal(ths.phase(12, {**s, 'k': k}), np.stack([want, want], 1)) and not pend.any()
    assert np.array_equal(k, np.broadcast_to(ths.pass0_levels(12, ths.control(s)), k.shape))
    off, _ = lv(np.full((12, 2), 1.0), np.zeros((12, 2), bool), shape=shape)           # short runway, but the cuts have not started
    assert np.array_equal(off, k)


def test_hand_case_hold_run_and_hurry():
    k, pend = lv()
    assert k[:, 0].tolist() == [0, 0, 1, 3, 5, 6, 6, 6] and pend[:, 0].tolist() == [0, -1, 0, 1, 1, 0, 0, 0]
    assert lv(up=False)[0][:, 0].tolist() == [0, 1, 2, 4, 6, 6, 6, 6]                  # never slows
    assert lv(slow=1, fast=1)[0][:, 0].tolist() == [0, 1, 2, 3, 4, 5, 6, 6]            # the calendar, whatever the runway
    assert lv(dwell=3)[0][:, 0].tolist() == [0, 0, 1, 3, 4, 5, 6, 6]                   # slow to hurry is a direction change: held 3 years after it, the calendar running


def test_the_calendar_position_reads_only_earlier_years():
    b = RUN.copy()
    b[4:] = 99.0
    assert np.array_equal(lv()[0][:5], lv(b)[0][:5])


def test_the_walk_with_no_positions_equals_the_descending_walk(env):  # noqa: F811
    g, gg = (x[:, :4] for x in paths(env))
    a, _ = full(env, g, gg, threshold_path=dict(path='descending', w_start=67.0, years=6, shape='slow_late'))
    b, _ = full(env, g, gg, threshold_path=CAL)
    k = np.broadcast_to(ths.pass0_levels(len(g), ths.control(CAL)), g.shape)
    c, _ = full(env, g, gg, threshold_path=dict(CAL, k=k))
    for key in a:
        assert np.array_equal(a[key], b[key]) and np.array_equal(a[key], c[key]), key

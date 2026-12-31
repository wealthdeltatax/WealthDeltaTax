"""Brief 386c: the council's threshold control (core/threshold.py `control_levels`, `stable_years`; results/386c-proactive-council-threshold/design.md): the hand cases of the design note (two-way, one-way, dwell, smoothing, the start gate), that a level reads only the runway of
earlier years and never the situation, that a control that never moves is the fixed path, and that a watching control leaves the replacement as it is. Numpy only."""
import inspect
import types

import numpy as np
import pytest

from model_v3.core import replacement as rp
from model_v3.runner import runner as rn
from model_v3.core import threshold as ths

C = dict(w_start=4.0, w_low=0.5, steps=6, start=1.0, r_low=20.0, r_high=40.0)
RUN = np.array([50, 30, 15, 12, 18, 10, 45, 45], float)[:, None]
UP = np.ones((8, 1), bool)


def lv(raw=RUN, started=UP, **c):
    return ths.control_levels(raw, started, ths.control({**C, **c}))


def test_ladder_and_start_level():
    c = ths.control(C)
    assert ths.ladder_c(c).round(2).tolist() == [4.0, 2.83, 2.0, 1.41, 1.0, 0.71, 0.5] and ths.start_level(c) == 4
    for bad in (dict(start=5.0), dict(w_low=0.0), dict(r_low=50.0), dict(steps=0), dict(up=1), dict(nope=1)):
        with pytest.raises(ValueError, match='controlled'):
            ths.control({**C, **bad})


def test_two_way_hand_case():
    k, pend = lv()
    assert k[:, 0].tolist() == [4, 3, 3, 4, 5, 6, 6, 5] and pend[:, 0].tolist() == [0, -1, 0, 1, 1, 1, 0, -1]


def test_one_way_never_raises():
    assert lv(up=False)[0][:, 0].tolist() == [4, 4, 4, 5, 6, 6, 6, 6]


def test_dwell_holds_after_a_direction_change():
    assert lv(dwell=2)[0][:, 0].tolist() == [4, 3, 3, 4, 4, 4, 5, 4]


def test_smoothing_delays_the_move():
    r, k = np.array([50, 10, 10, 10, 10], float)[:, None], None
    assert lv(r, UP[:5], ewma=1)[0][:, 0].tolist() == [4, 3, 4, 5, 6] and lv(r, UP[:5], ewma=3)[0][:, 0].tolist() == [4, 3, 3, 4, 5]


def test_the_level_waits_for_the_cuts_and_reads_late_when_told_to():
    st = UP.copy()
    st[:2] = False                                                                         # started in year 3: year 3 reads year 2 (not started): the start level
    assert lv(started=st)[0][:, 0].tolist() == [4, 4, 4, 5, 6, 6, 6, 5]
    assert lv(lag=1)[0][:, 0].tolist() == [4, 4, 3, 3, 4, 5, 6, 6]


def test_a_level_reads_only_the_runway_of_earlier_years_never_the_situation():
    a, b = RUN.copy(), RUN.copy()
    b[4:] = [[1.0], [99.0], [1.0], [1.0]]                                                   # the futures differ from year 5 on: the levels of years 1 to 5 may not
    assert np.array_equal(lv(a)[0][:5], lv(b)[0][:5])
    assert list(inspect.signature(ths.control_levels).parameters) == ['raw', 'started', 'c', 'k0']
    src = inspect.getsource(ths.control_levels).lower()
    assert not any(w in src for w in ('situation', 'label', 'growth', 'gdp', 'wealth'))


def test_stable_and_settled_years():
    ok = np.array([0, 1, 1, 1, 1, 1, 1], bool)[:, None]
    lvl = np.array([0, 1, 1, 2, 2, 2, 2])[:, None]
    assert [int(v[0]) for v in ths.stable_years(ok, lvl, 3)] == [4, 4]
    assert [int(v[0]) for v in ths.stable_years(ok, lvl, 5)] == [0, 0]


def test_a_control_that_never_moves_is_the_fixed_path_and_the_start_level_is_the_unmoved_calendar():
    s = dict(w_start=2.0, w_low=0.5, steps=2, path='controlled')
    assert np.array_equal(ths.phase(12, s), np.ones(12))
    k, _ = ths.control_levels(np.full((12, 3), 30.0), np.ones((12, 3), bool), ths.control(s))
    assert (k == 1).all() and np.array_equal(ths.phase(12, {**s, 'k': k}), np.ones((12, 3)))


def test_a_watching_control_leaves_the_replacement_as_it_is():
    base, gdp = dict(a=2.0, b=1.0, c=1.0, d=1.0, e=0.5, f=0.5, g=1.0, h=1.0, i=0.5), np.full((6, 1), 1000.0)
    a, b = (rp.Replacement(base, gdp, dict(x=0.1, n_one=6, **extra)) for extra in ({}, dict(council=dict(watch=True))))
    for t in range(6):
        for h in (a, b):
            h.observe(t, np.array([40.0]), np.array([12.0]), np.array([30.0]))
            h.demand(t)
            h.after(t, np.array([100.0]), np.array([12.0]), np.array([30.0]), np.array([0.0]), np.array([12.0]), np.array([12.0]))
    assert a.spec['extra'] == b.spec['extra'] == 'E1' and np.array_equal(a.PHI, b.PHI) and b.result()['runway'].shape == (6, 1) and 'runway' not in a.result()


def test_ladder_reads_the_controlled_multiples_for_the_output_code():
    s = dict(C, path='controlled')
    assert np.array_equal(ths.ladder(s), ths.ladder_c(ths.control(s)))


@pytest.mark.parametrize('thr', (dict(path='descending'), dict(path='triggered'), dict(path='fixed', index='asset')))
def test_530c_rate_control_refuses_a_threshold_path_the_walk_would_drop(thr):
    ctx = types.SimpleNamespace(rate=dict(dwell=2), thr=thr)
    with pytest.raises(ValueError, match='would be dropped'):
        rn.core_run(ctx, None, None, None, None)

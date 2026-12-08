"""Brief 317c: the triggered threshold (core/threshold.py levels, the per-path phase in the revenue walks). Default fixed is untouched (test_threshold.py); the always-met trigger is the staircase calendar; a step never occurs while a condition fails."""
import numpy as np
import pytest

from model_v3.core import revenue as rv
from model_v3.core import threshold as th
from test_revenue import env, full, paths  # noqa: F401  (the fixture)

TRG = dict(path='triggered', w_start=20.0, steps=5, dwell=3, shape='log_linear', milestone=1.0, floor=0.5)


def test_the_ladder_runs_from_w_start_to_one_in_steps():
    lad = th.ladder(TRG)
    assert len(lad) == 6 and lad[0] == pytest.approx(20.0) and lad[-1] == pytest.approx(1.0) and (np.diff(lad) < 0).all()
    assert th.ladder(dict(TRG, steps=14, w_start=67.0)).shape == (15,)


def test_the_always_met_trigger_is_the_staircase_calendar():
    T, P = 40, 3
    s = dict(TRG, milestone=0.0, floor=0.0)
    k, wait = th.levels(s, np.zeros((T, P)), np.zeros((T, P)))
    want = np.minimum(np.arange(T) // s['dwell'], s['steps'])
    assert (k == want[:, None]).all() and ((wait & 3) == 0).all() and np.array_equal(th.phase_levels(T, s)[:, 0], want)
    assert np.array_equal(th.phase(T, s), th.ladder(s)[want])                                  # the (T,) calendar, no levels given
    assert np.array_equal(th.phase(T, dict(s, k=k)), th.ladder(s)[k])                          # the same with the levels given: (T, P)


def test_a_step_never_occurs_while_a_condition_fails():
    rng = np.random.default_rng(7)
    T, P = 60, 50
    phi, ratio = np.sort(rng.random((T, P)), axis=0), rng.random((T, P)) * 2.0
    k, wait = th.levels(TRG, phi, ratio)
    prev = np.vstack([np.zeros((1, P), int), k[:-1]])
    stepped = k > prev
    assert (k - prev <= 1).all() and (k >= prev).all() and k.max() <= TRG['steps']                # one step a year, never up
    last = np.ones(P, int)
    for t in range(1, T + 1):
        s_ = stepped[t - 1]
        if t > 1:
            assert (phi[t - 2][s_] >= TRG['milestone'] * prev[t - 1][s_] / TRG['steps'] - 1e-9).all()    # (a) the milestone of the level left
            assert (ratio[t - 2][s_] >= TRG['floor'] - 1e-9).all()                                        # (b) the fund floor
        assert ((t - last)[s_] >= TRG['dwell']).all()                                                    # (c) the dwell
        last = np.where(s_, t, last)
        held = (prev[t - 1] < TRG['steps']) & ~s_
        assert (wait[t - 1][held] > 0).all() and (wait[t - 1][~held] == 0).all()                      # every wait names a condition, a step or the end names none
    assert stepped.any() and (wait > 0).any()


def test_an_unmet_milestone_holds_after_the_free_first_step_and_an_unmet_floor_holds_every_step():
    T, P = 30, 2
    k, wait = th.levels(TRG, np.zeros((T, P)), np.ones((T, P)))                                   # fund met, nothing replaced
    assert k.max() == 1 and (k[TRG['dwell']:] == 1).all()                                          # level 0 leaves free (milestone x 0); level 1 needs 1/5 of the six
    assert ((wait[TRG['dwell'] + 1:] & 1) == 1).all() and ((wait & 2) == 0).all()                  # the milestone (a) holds, the floor never fails
    k, wait = th.levels(TRG, np.ones((T, P)), np.zeros((T, P)))                                    # all replaced, fund empty
    assert k.max() == 0 and ((wait[1:] & 2) == 2).all() and ((wait & 1) == 0).all()               # the floor (b) holds from the first step


def test_a_bad_ladder_is_refused():
    for s in (dict(TRG, steps=0), dict(TRG, dwell=0), dict(TRG, w_start=0.5), dict(TRG, shape='steep')):
        with pytest.raises(ValueError):
            th.phase(5, s)


def test_the_walk_reads_a_per_path_phase_and_a_shared_one_alike(env):  # noqa: F811
    g, gg = paths(env, 6)
    T, P = g.shape
    s = dict(TRG, milestone=0.0, floor=0.0, w_start=30.0)
    cal = rv.run_lines(env['b'], env['rate'], g, gg, env['c'], threshold_path=s)               # (T,) staircase
    k = np.tile(th.phase_levels(T, s), (1, P))
    per = rv.run_lines(env['b'], env['rate'], g, gg, env['c'], threshold_path=dict(s, k=k))     # (T, P), the same levels on every path
    assert all(np.array_equal(cal[x], per[x]) for x in cal if x != 'ledger')
    hold = k.copy()
    hold[:, 1:] = 0                                                                              # paths 1 and up never step: they pay on the start threshold
    mix = rv.run_lines(env['b'], env['rate'], g, gg, env['c'], threshold_path=dict(s, k=hold))
    assert np.allclose(mix['tax'][:, 0], cal['tax'][:, 0], rtol=1e-12, atol=1e-12)               # path 0 is as it was on the calendar
    assert mix['payers'][-1, 1:].sum() <= cal['payers'][-1, 1:].sum() and not np.array_equal(mix['tax'][:, 1:], cal['tax'][:, 1:])

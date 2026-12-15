"""Brief 409c: the council's two phases (core/council.py `phase2_*`, core/replacement.py `observe`). Off is today byte for byte; a cap of 1 is the same; the cap binds a positive f from the switch year or the fund's size, for good, and never a reversal. Numpy only."""
import numpy as np
import pytest

from model_v3.core import council as cn
from model_v3.core import replacement as rp

T = 12
BASE = dict(a=2.0, b=1.0, c=1.0, d=1.0, e=0.5, f=0.5, g=1.0, h=1.0, i=0.5)
ONE = lambda v: np.array([float(v)])


def run(**c):
    h = rp.Replacement(BASE, np.full((T, 1), 1000.0), dict(x=0.1, extra='E0', n_one=6, council=dict(levels=5, **c)))
    for t in range(T):
        h.observe(t, ONE(60.0), ONE(12.0), ONE(500.0))                                  # a rich fund: the top level
        h.demand(t)
        h.after(t, ONE(100.0), ONE(12.0), ONE(500.0), ONE(0.0), ONE(12.0), ONE(12.0))
    return h


def same(a, b):
    return all(np.array_equal(getattr(a, k), getattr(b, k)) for k in ('phi', 'PLANNED', 'REINST')) and np.array_equal(a.ctl.LEVEL, b.ctl.LEVEL)


def test_off_and_a_cap_of_one_are_the_single_phase_council_bit_for_bit():
    base = run()
    assert same(base, run(phase2_f=None))
    assert same(base, run(phase2_f=1.0, phase2_year=1)) and same(base, run(phase2_f=1.0, phase2_cover=0.0001))


def test_the_cap_binds_from_the_switch_year_and_slows_the_cuts():
    one, two = run(), run(phase2_f=0.5, phase2_year=4)
    assert one.ctl.f[0] == 1.0 and two.ctl.f[0] == 0.5 and np.array_equal(one.PLANNED[:3], two.PLANNED[:3])     # years 1 to 3 as before
    assert two.PLANNED[3:7, 0].tolist() == [3.0] * 4 and one.PLANNED[3:7, 0].tolist() == [6.0] * 4        # half the planned step a year once the cap binds
    assert two.ctl.p2[0] and not run(phase2_f=0.5, phase2_year=T + 5).ctl.p2[0]


def test_the_cover_switch_reads_l_over_d_and_stays_set():
    h = rp.Replacement(BASE, np.full((T, 1), 1000.0), dict(x=0.1, extra='E0', n_one=6, council=dict(levels=5, phase2_f=0.0, phase2_cover=2.0)))
    h.phi[:] = 0.5                                                                      # D 42.5: a cover of 2 years is 85
    for t, L in enumerate([50.0, 84.0, 85.0, 20.0]):
        h.observe(t, ONE(60.0), ONE(12.0), ONE(L))
        assert bool(h.ctl.p2[0]) == (t >= 2) and (h.ctl.f[0] == 0.0 if t >= 2 else h.ctl.f[0] > 0.0)
    h0 = rp.Replacement(BASE, np.full((T, 1), 1000.0), dict(x=0.1, extra='E0', n_one=6, council=dict(levels=5, phase2_f=0.0, phase2_cover=2.0)))
    h0.observe(0, ONE(60.0), ONE(12.0), ONE(500.0))
    assert not h0.ctl.p2[0]                                                             # nothing replaced yet (D 0): no switch


def test_a_reversal_is_not_capped_and_the_settings_are_checked():
    c = cn.check(dict(phase2_f=0.5, phase2_year=1))
    ctl = cn.Control(c, 3, 1)
    ctl.observe(0, ONE(0.0), ONE(0.0), ONE(40.0))                    # R 0: level -2, f = -1
    assert ctl.f[0] == -1.0
    for bad in (dict(phase2_year=3), dict(phase2_f=0.5), dict(phase2_f=0.5, phase2_year=2, phase2_cover=5.0), dict(phase2_f=1.5, phase2_year=2), dict(phase2_f=0.5, phase2_year=0), dict(phase2_f=0.5, phase2_cover=-1.0)):
        with pytest.raises(ValueError, match='council_control'):
            cn.check(bad)

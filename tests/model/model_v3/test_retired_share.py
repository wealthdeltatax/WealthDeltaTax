"""Brief 443c S2: the cap on phi for the last three taxes (`retired_share`, `Replacement.retired_cap`). Off is the rule as it was, bit for bit; a number is a cap; the pace is the council's own; the retired part completes at the cap."""
import numpy as np
import pytest

from model_v3.core import replacement as rp
from test_replacement import BASE, T, make, year

SIX, THREE = list('abcdef'), list('ghi')


def run(h, years=40, surplus=0.0):
    for t in range(years):
        year(h, t, surplus=surplus)
    return h


def test_default_and_explicit_ones_are_bit_identical():
    ref = run(make(x=0.1), surplus=3.0)
    for rs in (None, 1.0, {k: 1.0 for k in THREE}):
        got = run(make(x=0.1, retired_share=rs), surplus=3.0)
        assert np.array_equal(got.PHI, ref.PHI) and np.array_equal(got.EXTRA, ref.EXTRA) and np.array_equal(got.years(), ref.years())
        assert got.time(1.0) == pytest.approx(ref.time(1.0)) and np.array_equal(got.time(0.5, THREE), ref.time(0.5, THREE))
    assert np.array_equal(make(x=0.1, retired_share=None).retired_cap, np.ones((9, 1)))


def test_a_cap_stops_the_three_at_rho_and_leaves_the_pace_and_the_six_alone():
    ref, cap = run(make(x=0.1)), run(make(x=0.1, retired_share=0.5))
    assert np.array_equal(cap.PHI[:, :6], ref.PHI[:, :6])                              # the six: the same path
    three = cap.PHI[:, 6:, 0]
    assert three.max() == pytest.approx(0.5) and np.allclose(three[-1], 0.5)
    first = np.argmax(ref.PHI[:, 6, 0] > 0)                                            # the step is 0.1 a year as uncapped, so the cap is reached in 5 years
    assert np.allclose(three[first:first + 5, 0], np.arange(1, 6) * 0.1) and np.allclose(three[first + 5:, 0], 0.5)
    assert cap.PHI[:, 6:, 0].max() <= ref.PHI[:, 6:, 0].max() and (ref.PHI[:, 6:, 0].max() == pytest.approx(1.0))


def test_the_extra_cut_cannot_pass_the_cap_either():
    h = run(make(x=0.1, retired_share={'g': 0.3, 'h': 0.6}), surplus=50.0)
    assert h.PHI[-1, 6, 0] == pytest.approx(0.3) and h.PHI[-1, 7, 0] == pytest.approx(0.6) and h.PHI[-1, 8, 0] == pytest.approx(1.0)
    assert h.PHI.max(axis=0)[:6].min() == pytest.approx(1.0)


def test_the_retired_part_completes_at_rho():
    h = run(make(x=0.1, retired_share=0.5))
    assert (h.years() > 0).all()                                                       # every tax reached its cap: a year, not 'never'
    assert h.time(1.0)[0] > 0 and h.time(1.0, THREE)[0] > 0                            # q is a share of what the caps allow
    assert (run(make(x=0.1, retired_share=0.0)).years()[0, 6:] == 1).all()                  # rho 0: a cap of 0 is reached from year 1 (nothing to retire)
    uncapped = run(make(x=0.1))
    assert (h.years()[0, :6] == uncapped.years()[0, :6]).all() and (h.years()[0, 6:] < uncapped.years()[0, 6:]).all()


def test_rho_zero_never_opens_the_three_and_the_full_demand_is_the_six():
    h = run(make(x=0.1, retired_share=0.0))
    assert (h.PHI[:, 6:] == 0).all() and np.allclose(h.PHI[-1, :6], 1.0)
    pct = np.array(list(BASE.values())) / 100.0 * 1000.0
    assert h.full_demand(0)[0] == pytest.approx(pct[:6].sum()) and make(x=0.1).full_demand(0)[0] == pytest.approx(pct.sum())


def test_the_spec_is_checked():
    for bad in (1.5, -0.1, True, {'a': 0.5}, {'zz': 0.5}, {'g': 2.0}, 'x'):
        with pytest.raises(ValueError):
            rp.check(dict(retired_share=bad), list(BASE))
    assert rp.check(dict(retired_share={'h': 0.4}), list(BASE))['retired_share'][:, 0].tolist() == [1.0] * 7 + [0.4, 1.0]


def test_a_time_series_cap_is_read_by_the_year():
    h = make(x=0.1)
    h.retired_cap = np.vstack([np.ones((6, T)), np.full((3, T), 0.2)])
    h.retired_cap[6:, 15:] = 0.6                                                       # the council raises rho in year 16
    run(h)
    assert h.PHI[14, 6:, 0].max() == pytest.approx(0.2) and h.PHI[-1, 6:, 0].min() == pytest.approx(0.6)


def test_the_r_arm_lowers_the_funding_need_and_no_households_relief():
    """443c: R (the factor on the nine's receipts, 410c's wrapper) scales D only: with the funding not binding the shares phi are the same, D falls by the factor, and the relief `phi x incidence` does not read the factor at all."""
    from model_v3.core import support as su
    ref, rr = make(x=0.1, retired_share=0.5), make(x=0.1, retired_share=0.5)
    rr.F = np.vstack([np.full((1, 1), 1.0), np.full((T - 1, 1), 0.8)])
    run(ref, surplus=50.0), run(rr, surplus=50.0)
    assert np.array_equal(ref.PHI, rr.PHI) and np.allclose(rr.m1d()[5:], 0.8 * ref.m1d()[5:])
    inc = np.random.default_rng(1).random((9, 10)) * 1000
    assert np.array_equal(su.relief(ref.PHI, inc), su.relief(rr.PHI, inc))

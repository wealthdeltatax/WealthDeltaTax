"""449c: invariant I1 allows the rounding of a wiped line's huge units and nothing more. The 444c sweep's failing line: a pension-only line (0.0378 million pounds), flat rate 0.381, lien on, units of 1e8 to 1e13 left by a rescale near zero."""
import numpy as np
import pytest

from model_v3.runner import booking
from model_v3.runner.arm import CLASSES, HouseholdHook


class Book:
    def __init__(self, f, V, pen):
        self.R = {'A': {'f': np.array([f]), 'V': np.array([V])}, 'Cv': {'f': np.array([-f]), 'V': np.array([V])}}
        self.pen = np.array([pen])
        self._fam = None

    def family_true(self):
        return np.array([self._fam]) if self._fam is not None else sum(x['f'] * x['V'] for x in self.R.values())


def hook(pl, pen):
    h = object.__new__(HouseholdHook)
    h.c, h.PL, h.PK, h.PG = None, np.array([pl]), np.array([0.0]), np.array([0.0])
    h.q = {k: np.array([0.0]) for k in CLASSES}
    h.q['pension'] = np.array([pen])
    return h


def test_the_failing_line_passes_with_its_rounding():
    b = Book(5.4e8, 0.5, 0.0377538)
    b._fam = -0.0018124580383300781                       # the book's value; the lien is 0.0017838700620223826: a gap of 2.86e-5 (29 pounds)
    hook(0.0017838700620223826, 0.0377538)._check(b)      # units of 5e8: allowed


def test_the_same_gap_on_a_line_of_ordinary_units_still_fails():
    b = Book(0.01, 0.5, 0.0377538)
    b._fam = -0.0018124580383300781
    with pytest.raises(ValueError, match='I1 fails'):
        hook(0.0017838700620223826, 0.0377538)._check(b)


def test_a_gap_beyond_the_units_rounding_fails_even_on_huge_units():
    b = Book(5.4e8, 0.5, 0.0377538)
    b._fam = -0.0018124580383300781 - 0.01                 # 10,000 pounds: not rounding
    with pytest.raises(ValueError, match='I1 fails'):
        hook(0.0017838700620223826, 0.0377538)._check(b)


def test_a_huge_lien_passes_with_its_rounding_and_no_more():
    """508c: a lien of 1e12 is spaced 1.2e-4 apart; the family value may differ from the classes net of it by a few spacings."""
    pl = 1e12
    for k, ok in ((3, True), (20, False)):
        h = hook(pl, 2.0)
        h.PK, h.PG = np.array([pl - 1.0]), np.array([pl - 1.0])       # almost all of the lien is netted from the kernel's pension; PL - PK = 1 is netted from the units
        b = Book(0.01, 0.5, 2.0 - (h.PK[0] - h.PG[0]))
        b._fam = float(-(h.PL[0] - h.PK[0]) + k * np.spacing(pl))           # no non-pension classes: the family value is minus the unit part, about -1
        if ok:
            h._check(b)
        else:
            with pytest.raises(ValueError, match='I1 fails'):
                h._check(b)


def test_a_refused_line_within_the_rounding_of_the_amounts_moved_is_restated_and_beyond_it_fails():
    """508c: the gap is measured against the largest amount the line held or moved this year (`big`); 1024 float spacings of it pass."""
    for k, ok in ((100, True), (5000, False)):
        h = hook(0.0, 2.0)
        h.q['net_financial'] = np.array([1.0])
        b = Book(1.0, 1.0, 2.0)
        b.R = {'A': {'f': np.array([1.0]), 'V': np.array([1.0])}}
        h.big = np.array([1e10])                                                 # moved earlier in the year
        b.R['A']['V'] = 1.0 + k * np.spacing(h.big)
        if ok:
            h._check(b)
            assert np.isclose(b.family_true()[0], 1.0, rtol=1e-15)
        else:
            with pytest.raises(ValueError, match='I1 fails'):
                h._check(b)


def test_508c_a_rounding_residue_around_zero_is_restated_to_the_class_total_of_either_sign():
    """A line with no classes left whose lien parts differ by one spacing: the total is 0 or just below it, and the units' value is rounding noise above it."""
    for total in (0.0, -2.44140625e-4):
        h = hook(-total, 2.0)
        h.q['net_financial'] = np.array([0.0])
        b = Book(1.0, 1.0, 2.0)
        b.R = {'A': {'f': np.array([1.0]), 'V': np.array([8e-5])}}
        h.big = np.array([1.2e12])
        h._check(b)
        assert np.isclose(b.family_true()[0], total, atol=1e-18)


def test_the_dead_line_floor_includes_the_liens_float_spacing():
    """508c: N holds PL - PK, so with a large lien an empty line can show a class total above 1e-7 (the four failed cells: 1, 7, 520 and 4,600 spacings)."""
    PL = np.array([1e9, 1.8e5, 1e9, 0.0, 0.0])
    N = np.array([-np.spacing(1e9), -4600 * np.spacing(1.8e5), 1e-2, 5e-8, 2e-7])
    assert booking.empty(N, PL, PL).tolist() == [True, True, False, True, False]

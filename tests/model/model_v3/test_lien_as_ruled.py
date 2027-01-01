"""Brief 554c: every fall reduces the pension lien first (WDT.md 5.1) and liens carry the path's return (4.10); both off by default."""
import numpy as np
import pytest

from model_v3.core import kernel as K
from model_v3.runner import arm, switches as sw

FLAT = lambda w: 0.5 + 0.0 * w
ZERO = dict(property=0.0, net_financial=0.0, physical=0.0, pension=0.0)


def test_the_levers_are_off_by_default():
    b = K.Book(1, {'A': np.array([1.0])})
    assert (b.pg_falls, b.lien_fund) == (False, False)
    assert sw.settlement(dict(lien_falls_pension='off', lien_rate_fund='off')) is None
    assert sw.settlement(dict(lien_falls_pension='on', lien_rate_fund='on')) == dict(pg_falls=True, lien_fund=True)


@pytest.mark.parametrize('on', (False, True))
def test_a_fall_on_a_line_with_no_route_units_takes_the_lien_without_cash(on):
    """No units on A; the pension (net of a lien of 0.3) falls from 1.0 to 0.6 at a rate of 0.5: 0.2 is owed back and no route can carry it."""
    b = K.Book(1, {'A': np.array([1.0])}, pg_falls=on)
    b.R['A']['f'], b.R['A']['Wp'] = np.array([0.0]), np.array([0.0])
    b.pen, b.penp, b.lien_room = np.array([0.6]), np.array([1.0]), np.array([0.3])
    fl = K.assess(b, FLAT, 1.0)
    assert np.isclose(fl.L[0], -0.2) and b.refunded[0] == 0.0
    assert np.isclose(b.to_lien[0], 0.2 if on else 0.0) and np.isclose(b.lien_room[0], 0.1 if on else 0.3)


def test_the_cancelled_part_is_not_paid_in_cash_and_the_cap_does_not_limit_it():
    """A falls by 0.4: 0.2 owed, 0.15 of lien. Nothing was ever paid in (the cap is 0): the lien still falls."""
    b = K.Book(1, {'A': np.array([1.0])}, pg_falls=True)
    b.lien_room = np.array([0.15])
    b.R['A']['V'] = np.array([0.6])
    b.R['A']['dd'] = b.R['A']['V']
    K.assess(b, FLAT, 1.0)
    assert np.isclose(b.to_lien[0], 0.15) and b.refunded[0] == 0.0 and np.isclose(b.lost_refund[0], 0.05)


@pytest.mark.parametrize('on', (False, True))
def test_the_lien_carries_the_paths_return(on):
    b = K.Book(1, {'B': np.array([1.0])}, b_mode='lien', r_def=0.02, lien_fund=on)
    b.LB, b.LBp = np.array([1.0]), np.array([1.0])
    K.step_year(b, FLAT, 1.0, np.array([-0.1]), 0.0)
    assert np.isclose(b.r_def if np.ndim(b.r_def) == 0 else b.r_def[0], -0.1 if on else 0.02)


def test_the_hook_takes_the_cancelled_part_off_the_pension_lien_and_the_ledger_shows_it():
    pos = dict(property=np.array([0.0]), net_financial=np.array([1.0]), physical=np.array([0.0]), pension=np.array([1.0]))
    h = arm.HouseholdHook(dict(pos=pos, income=np.array([0.0]), sav=np.array([0.0]), acc=np.array([0.0])), ZERO, 0.0)
    b = K.Book(1, {'A': np.array([1.0])}, pg_falls=True)
    b.pen = b.penp = np.array([1.0])
    h.pre(b, 1, 0.0)
    h.PL, h.PK = np.array([0.3]), np.array([0.3])                       # a lien netted from the kernel's pension
    b.pen = b.penp = np.array([0.7])
    b.to_lien = np.array([0.2])
    h._unit_lien(b)
    assert np.isclose(h.PL[0], 0.1) and np.isclose(h.wo[0], 0.2) and np.isclose(b.pen[0], 0.9) and np.isclose(b.lien_room[0], 0.0)
    assert np.isclose(h.capped[0], 0.2)                                  # in the year's account too, or its residual opens

"""Brief 133c, block 1: the tax a route cannot pay is carried as a lien (the kernel's cap callback, default off) and settled."""
import numpy as np
import pytest

from model_v3.core import kernel as K
from model_v3.runner import arm, booking

POS = dict(property=np.array([0.04]), net_financial=np.array([0.01]), physical=np.array([0.0]), pension=np.array([5.0]))
ST = dict(pos=POS, income=np.array([0.0]), sav=np.array([0.0]), acc=np.array([0.0]))
GAIN = dict(property=0.0, net_financial=0.0, physical=0.0, pension=0.2)            # the pension gains 1.0 a year, the units hold 0.05


def test_the_cap_records_in_unpaid_b_by_default_and_hands_the_excess_to_a_callback_when_one_is_set():
    book, seen = K.Book(1, {'A': np.array([1.0])}), []
    assert np.array_equal(K._cap(book, np.array([3.0]), np.array([1.0])), [1.0]) and np.array_equal(book.unpaid_B, [2.0]) and K.shortfall_lines(book) == 1
    book = K.Book(1, {'A': np.array([1.0])})
    book.cap_cb = lambda b, ex: seen.append(ex.copy())
    assert np.array_equal(K._cap(book, np.array([3.0]), np.array([1.0])), [1.0]) and np.array_equal(seen[0], [2.0]) and K.shortfall_lines(book) == 0
    assert np.array_equal(K._cap(book, np.array([0.5]), np.array([1.0])), [0.5]) and np.array_equal(seen[1], [0.0])


def run(years, rates, r_def=0.0):
    h = arm.HouseholdHook(ST, GAIN, 0.0)
    book = K.Book(1, {'A': np.array([0.05])}, r_def=r_def)
    for t in range(1, years + 1):
        K.step_year(book, lambda w, r=rates[t - 1]: r + 0.0 * w, 1.0, np.zeros(1), 0.0, hook=h, t=t)
    return h, book


def test_the_excess_is_carried_accrues_and_settles_from_the_pension_with_the_account_closed():
    h, book = run(1, [0.5])
    ex = h.PL[0]
    assert ex > 0.4 and np.isclose(ex, 0.5 * 1.0 - 0.05, atol=1e-9) and h.PK[0] == ex and K.shortfall_lines(book) == 0 and book.unpaid_B[0] == 0
    a = h.account()
    assert abs(a['residual'][0]) < 1e-9 and np.isclose(a['T_WDT'][0], 0.05, atol=1e-12) and np.isclose(book.pen[0], 5.0 + 1.0 - ex, atol=1e-12)    # the kernel's pension is net of the lien
    assert np.isclose(h.lien()['new'][0], ex) and h.lien()['bal'][0] == ex
    h.settle(book)                                                                                  # the horizon: no class holds anything, the one-off draw takes it from the pension
    assert h.PL[0] == 0 and np.isclose(h.set_p[0], ex) and np.isclose(h.q['pension'][0], 6.0 - ex) and np.isclose(book.pen[0], 6.0 - ex) and h.unpaid[0] == 0


def test_the_lien_accrues_at_r_def_and_the_ledger_ties():
    h, book = run(2, [0.5, 0.0], r_def=0.1)                                                         # year 2 assesses nothing; the units are gone, so the 127c floor stands (reported separately)
    ex = 0.5 * 1.0 - 0.05
    assert np.isclose(h.PL[0], ex * 1.1, atol=1e-9) and np.isclose(h.lien()['accr'][0], 0.1 * ex, atol=1e-9)
    h.settle(book)
    assert np.isclose(h.set_p[0], ex * 1.1, atol=1e-9) and h.PL[0] == 0


def test_a_dead_lines_written_off_lien_leaves_no_room_for_a_unit_refund():
    """508c: `pre` writes off the lien of a line with no units; a unit refund later in the year must not pay it again."""
    h, book = arm.HouseholdHook(ST, GAIN, 0.0), K.Book(1, {'A': np.array([0.05])}, refund_units=True)
    book.lien_refunds = True
    h._start(book)
    h.q = {k: (v if k == 'pension' else 0.0 * v) for k, v in h.q.items()}
    h.q['net_financial'] = np.array([0.01])                                       # classes of 0.01 against a lien of 0.01 netted from the units: no units left
    h.reconcile = lambda b: None                                                  # the lien is planted below, with nothing to pay it from
    h.PL = np.array([0.01])
    h.pre(book, 1, np.zeros(1))
    assert h.PL[0] == 0.0 and h.wo[0] == 0.01 and book.lien_room[0] == 0.0


def lien_on(floor, owed, pension=5.0, cash=0.01):
    """A line with `cash` in units and classes and a pension, carrying a lien `owed` netted from the kernel's pension, under a threshold of `floor` (None: no floor)."""
    h, book = arm.HouseholdHook(ST, GAIN, 0.0), K.Book(1, {'A': np.array([0.05])}, floor=floor is not None)
    h._start(book)
    book.floor_now = None if floor is None else np.array([floor])
    h.q = {**h.q, 'property': np.array([0.0]), 'net_financial': np.array([cash]), 'pension': np.array([pension])}
    h._scale(book, cash / book.family_true())
    h.PL, h.PK, book.pen, book.penp = np.array([owed]), np.array([owed]), np.array([pension - owed]), np.array([pension - owed])
    h.set_c, h.wo, h.capped = 0.0, 0.0, 0.0
    return h, book


def test_508c_the_lien_is_capped_at_what_leaves_net_worth_at_the_threshold_and_the_rest_is_written_off():
    h, book = lien_on(0.15, 100.0)
    booking.cap_lien(h, book)
    h._check(book)
    assert np.isclose(h.PL[0], 5.01 - 0.15) and np.isclose(book.family_true()[0] + book.pen[0], 0.15) and np.isclose(h.wo[0], 100.0 - 4.86)
    assert np.isclose(book.written_off[0], h.wo[0]) and h.set_c[0] == 0.0 and np.isclose(book.penp[0], book.pen[0])      # the write-off is no gain


def test_508c_a_line_already_below_the_threshold_has_its_whole_lien_written_off():
    h, book = lien_on(10.0, 3.0)
    booking.cap_lien(h, book)
    h._check(book)
    assert h.PL[0] == 0.0 and np.isclose(book.pen[0], 5.0) and h.wo[0] == 3.0


def test_508c_a_lien_within_the_cap_and_a_book_without_the_floor_are_left_as_they_were():
    for floor in (0.15, None):
        h, book = lien_on(floor, 2.0 if floor else 100.0)
        before = (h.PL.copy(), book.pen.copy(), book.family_true().copy())
        booking.cap_lien(h, book)
        assert all(np.array_equal(a, b) for a, b in zip(before, (h.PL, book.pen, book.family_true())))


def test_508c_route_b_and_forced_route_d_liens_are_capped_after_the_pension_lien_and_the_write_off_is_no_gain():
    h, book = lien_on(0.15, 2.0)                                                 # 5.01 of net assets: 4.86 above the threshold
    book.LB, book.LBp, book.LD, book.LDp = (np.array([x]) for x in (3.0, 3.0, 4.0, 4.0))
    booking.cap_lien(h, book)
    h._check(book)
    assert h.PL[0] == 0.0 and book.LB[0] == 3.0 and np.isclose(book.LD[0], 1.86) and np.isclose(book.LDp[0], 1.86)
    assert np.isclose(book.written_off[0], 2.0 + 2.14) and np.isclose(K.net_worth(book)[0], 0.15)


def test_508c_cash_redeemed_into_a_line_with_next_to_no_family_value_stays_as_units():
    h, book = lien_on(None, 0.0)
    h._scale(book, 4e-6 / book.family_true())
    h.q = {**h.q, 'net_financial': np.array([4e-6]), 'pension': np.array([0.0])}
    book.U, book.price, book.u_redeemed = np.array([10.0]), np.array([1000.0]), np.array([10000.0])
    V = book.R['A']['V'].copy()
    assert h.redeem(book, np.array([10000.0]))[0] == 0.0
    assert book.U[0] == 20.0 and book.u_redeemed[0] == 0.0 and np.array_equal(book.R['A']['V'], V)


def test_508c_a_lien_written_off_or_paid_leaves_no_more_room_for_a_unit_refund_than_is_still_owed():
    h, book = lien_on(0.15, 100.0)
    book.lien_refunds, book.refund_units, book.lien_room = True, True, np.array([100.0])
    booking.cap_lien(h, book)
    assert np.isclose(book.lien_room[0], h.PL[0])
    book.to_lien = np.array([1.0])                                                  # a unit refund's payment, not yet taken off
    book.lien_room = book.lien_room - book.to_lien
    h._unit_lien(book)
    assert np.isclose(book.lien_room[0], h.PL[0]) and book.lien_room[0] <= h.PL[0] + 1e-12


def test_560c_a_correction_on_a_line_with_no_units_never_pays_the_lien():
    """Classes 0.0015 under the netted lien and no units: `reconcile` brings the class total to 0 net of the lien, and the lien is not reduced (it raised I1 under `lien_refunds`)."""
    h, book = lien_on(None, 1.0)
    book.lien_refunds = True
    h._scale(book, 0.0)
    h.PK, book.pen, book.penp = np.array([0.0]), np.array([5.0]), np.array([5.0])      # the lien is netted from the units and classes, not the pension
    h.q['net_financial'] = np.array([0.9985])
    h.T, h.new, h.unpaid, h.big = 0.0, 0.0, 0.0, 0.0
    h.reconcile(book)
    assert h.PL[0] == 1.0 and h.PK[0] == 0.0 and h.set_c == 0.0 and np.isclose(h.q['net_financial'][0], 1.0, atol=1e-12) and np.isclose(h.T[0], -0.0015)


def test_560c_a_refund_on_a_line_with_units_still_pays_the_lien():
    h, book = lien_on(None, 1.0, cash=2.0)
    book.lien_refunds = True
    h._scale(book, 1.2)                                                            # the kernel gave units back: 2.4 against classes of 2.0 less the lien of 1.0
    h.PK, book.pen, book.penp = np.array([0.0]), np.array([5.0]), np.array([5.0])      # the lien is netted from the units and classes, not the pension
    h.q['net_financial'] = np.array([3.0])                                         # classes 3.0 less the lien is 2.0: a refund of 0.4
    h.T, h.new, h.unpaid, h.big = 0.0, 0.0, 0.0, 0.0
    h.reconcile(book)
    assert np.isclose(h.PL[0], 0.6) and np.isclose(h.set_c[0], 0.4)


def test_560c_a_unit_refund_on_a_line_with_no_units_comes_off_the_pensions_part_of_the_lien():
    """The classes hold the 0.01 netted from the units and there are no units: a unit refund of 0.4 leaves that part in place, so I1 holds."""
    h, book = lien_on(None, 1.0)
    h._scale(book, 0.0)
    h.PK, book.pen, book.penp = np.array([0.99]), np.array([4.01]), np.array([4.01])
    h.q['net_financial'] = np.array([0.01])
    h.T, h.new, h.unpaid, h.big, book.to_lien = 0.0, 0.0, 0.0, 0.0, np.array([0.4])
    h.reconcile(book)
    assert np.isclose(h.PL[0], 0.6) and np.isclose(h.PK[0], 0.59) and np.isclose(book.pen[0], 4.41) and np.isclose(h.wo[0], 0.4)


@pytest.mark.parametrize('units_part,pension_part', [(2.0, 1.0), (3.0, 0.0), (0.0, 3.0)])
def test_563c_pension_lien_interest_is_no_fall(units_part, pension_part):
    """A3: a lien of 3 at 10% is 3.3 a year later; wherever it is netted, the 0.3 is neither a fall nor refunded."""
    st = dict(pos=dict(property=np.array([10.0]), net_financial=np.array([0.0]), physical=np.array([0.0]), pension=np.array([5.0])), income=np.array([0.0]), sav=np.array([0.0]), acc=np.array([0.0]))
    h = arm.HouseholdHook(st, dict(property=0.0, net_financial=0.0, physical=0.0, pension=0.0), 0.0)
    book = K.Book(1, {'A': np.array([10.0])}, r_def=0.1)
    h._start(book)
    h.PL, h.PK = np.array([units_part + pension_part]), np.array([pension_part])
    book.pen = book.penp = np.array([5.0 - pension_part])
    h._scale(book, (10.0 - units_part) / 10.0)
    h.reconcile = lambda b: None
    fl = K.step_year(book, lambda w: 0.5 + 0.0 * w, 1.0, np.zeros(1), 0.0, hook=h, t=1)[-1][1]
    assert np.isclose(h.PL[0], 3.3) and abs(fl.delta[0]) < 1e-12 and book.refunded[0] == 0.0

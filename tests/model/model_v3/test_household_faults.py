"""Brief 223c: the two household-arm faults of 221c part A, fixed. A settlement that leaves a remainder inside the dead-line floor leaves prices of exactly 0 (not a rescale to 1e-34); a refund is at least zero."""
import numpy as np

from model_v3.core import kernel as K
from test_cap_lien import run


V0 = {}


def settled(left, lien):
    """The one-year household book of test_cap_lien with its classes set to `left + lien` and a lien of `lien`: the settlement pays the lien from the classes and leaves `left`."""
    h, book = run(1, [0.5])
    h.q = {**h.q, 'property': np.array([left + lien]), 'net_financial': np.zeros(1), 'physical': np.zeros(1)}
    h.PL, h.PK = np.array([lien]), np.zeros(1)
    x = book.R['A']
    V0['A'] = float(x['V'][0])
    x['f'] = (left + lien) / x['V']                                                                 # the book's family value is the classes' total, so that a rescale has a value to scale
    h.settle(book)
    return h, book


def test_a_settlement_that_leaves_a_remainder_inside_the_floor_leaves_prices_of_zero():
    h, book = settled(1e-30, 1e-30)
    assert all(np.all(x[k] == 0.0) for x in book.R.values() for k in ('V', 'dd', 'Wp', 'ppu'))      # not 1e-34: a restart at that price would buy 1e33 units
    assert h.PL[0] == 0 and abs(h._n(h.q)[0] - 1e-30) < 1e-40                                       # nothing else moved: the lien is paid, the remainder stays in the classes
    h._restart(book, np.array([True]))                                                              # the line later restarts: prices come back from the opening mix, units are about 1 / price, not 1e33
    assert max(np.abs(x['f']).max() for x in book.R.values()) < 1e3 and np.isclose(book.family_true()[0], 1.0, rtol=1e-9)


def test_a_settlement_that_leaves_more_than_the_floor_keeps_its_prices():
    h, book = settled(1e-3, 1e-3)
    v = V0['A']
    assert np.isclose(book.family_true()[0], 1e-3, rtol=1e-9) and np.isclose(book.R['A']['V'][0], 0.5 * v, rtol=1e-9)           # the prices are rescaled to the class total, not zeroed


def test_a_negative_stake_gives_a_refund_of_zero_not_a_charge():
    book = K.Book(1, {'A': np.array([100.0])})
    book.R['A']['s'] = np.array([0.5])                                                              # the state holds half the route's units
    book.E_cash, book.ledger = np.array([10.0]), {'A': np.array([-5.0])}                            # the state's account for the line is below zero: stake -5
    fl = K.Flows(1)
    K._refund_cash(book, fl, 'A', np.array([3.0]))
    assert fl.credited['A'][0] == 0.0 and book.E_cash[0] == 10.0 and book.lost_refund[0] == 3.0 and book.paid[0] == 0.0
    book.ledger = {'A': np.array([2.0])}                                                            # a positive stake still caps the refund
    K._refund_cash(book, fl, 'A', np.array([3.0]))
    assert np.isclose(fl.credited['A'][0], -2.0) and np.isclose(book.E_cash[0], 8.0)


def test_a_negative_stake_gives_a_refund_of_zero_on_the_legacy_arm_too():
    book = K.Book(1, {'A': np.array([100.0])})                                                      # no ledger: the legacy arm
    book.R['A']['s'], book.E_cash = np.array([-0.5]), np.array([10.0])                              # the stake s * V is -50
    K._refund_cash(book, K.Flows(1), 'A', np.array([3.0]))
    assert book.ledger is None and book.E_cash[0] == 10.0 and book.lost_refund[0] == 3.0 and book.paid[0] == 0.0

"""549c: the lever inflation_tax (results/549c-inflation/list.md): the hand case, off is byte for byte, the stored sums that erode and those that do not, the setting."""
import numpy as np
import pytest

from model_v3.core import kernel as K
from model_v3.runner import switches as sw

P = 0.04
flat = lambda W: np.full(np.shape(W), 0.10)


def _line(p, **kw):
    return K.Book(1, {'A': np.array([100.0])}, inflation=p, **kw)


def test_hand_case():
    """A rise, a small real fall and a large fall on one Route A line (the table of list.md); in the last year the state's stake on the route, not the cap, binds."""
    book = _line(P)
    want = [(110.0, 13.846154, 1.384615, 1.384615, 108.615385),
            (107.529231, 3.091361, 0.309136, 1.640497, 107.220095),
            (75.054066, -28.042179, -1.175934, 0.401467, 76.230000)]                 # value, change, paid (+) or refunded (-), cap, after
    for t, (g, w) in enumerate(zip((0.10, -0.01, -0.30), want), 1):
        fl = dict(K.step_year(book, flat, 1.0, g, 0.0, t=t))['tax']
        value, change, paid, cap, after = w
        assert fl.delta[0] == pytest.approx(change, abs=1e-5)
        assert fl.credited['A'][0] == pytest.approx(paid, abs=1e-5)
        assert book.E_cash[0] == pytest.approx(cap, abs=1e-5)
        assert book.family_true()[0] == pytest.approx(after, abs=1e-5)
    assert book.lost_refund[0] == pytest.approx(2.804218 - 1.175934, abs=1e-5)


def test_zero_is_byte_for_byte():
    g = np.random.default_rng(1).normal(0.03, 0.12, (60, 5))
    V0 = {r: np.full(5, 25.0) for r in 'ABCD'}
    kw = dict(G=30, consumption=0.01, lam_C=0.1, lam_D=0.1, b_mode='lien', r_def=0.02)
    a, b = K.run_lines(flat, g, V0, **kw), K.run_lines(flat, g, V0, inflation=0.0, **kw)
    for k in ('paid', 'refunded', 'E_cash', 'EC', 'LB', 'lost_refund'):
        assert np.array_equal(getattr(a, k), getattr(b, k))
    assert np.array_equal(a.family_true(), b.family_true())


def test_what_erodes_and_what_does_not():
    book = K.Book(1, {r: np.array([25.0]) for r in 'ABCD'}, inflation=P, d_timing='reset', b_mode='lien')
    for a in ('E_cash', 'EC', 'A_D', 'inc_paid', 'LB', 'LBp', 'LD', 'LDp', 'U', 'paid'):
        setattr(book, a, np.array([5.0]))
    book.uo['C'], book.start = np.array([5.0]), np.array([5.0])
    K.deflate(book)
    k = 1.0 + P
    assert [x[0] for x in (book.E_cash, book.EC, book.A_D, book.inc_paid, book.LBp, book.LDp, book.start)] == pytest.approx([5 / k] * 7)
    assert book.R['A']['Wp'][0] == pytest.approx(25 / k) and book.R['D']['bp'][0] == pytest.approx(25 / k)
    assert [x[0] for x in (book.LB, book.LD, book.U, book.paid, book.uo["C"])] == [5.0] * 5
    assert book.R['A']['V'][0] == 25.0 and book.R['A']['f'][0] == 1.0


def test_share_tranches_keep_the_lower_of_cash_received_and_cash_value_now():
    book = K.Book(1, {'C': np.array([100.0])}, inflation=P, refund_units=True, cap_shares='lower')
    book.tr_R[0, 1], book.EC, book.t = 10.0, np.array([10.0]), 1
    K.deflate(book)
    book.asset_p = book.asset_p * 1.10                                          # the share's real price rises 10%: nominal value 14.4% up, the cap stays the cash received
    K._share_cut(book)
    assert (book.EC - book.cut)[0] == pytest.approx(10 / (1 + P), rel=1e-6)


def test_the_refund_claim_is_the_taxed_fall():
    book = _line(P)
    book.E_cash = np.array([100.0])
    W = np.array([100.0])
    assert K.refund_claim(book, flat, 1.0, W, 0.2)[0] == pytest.approx(0.10 * (0.2 - P / (1 + P)) * 100)
    assert K.refund_claim(book, flat, 1.0, W, 0.02)[0] == 0.0


def test_the_setting():
    assert sw.inflation({}) is None and sw.inflation({'inflation_tax': 0}) is None and sw.inflation({'inflation_tax': 0.02}) == 0.02
    for v in (-0.01, 1, True, '2'):
        with pytest.raises(ValueError):
            sw.inflation({'inflation_tax': v})
    with pytest.raises(ValueError):
        _line(1.0)

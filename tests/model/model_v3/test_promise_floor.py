"""Brief 313c: the kernel's refund accessor (S1). The rule's tests follow in S2."""
import numpy as np
import pytest

from model_v3.core import kernel as K

FLAT = lambda x: np.full(np.shape(x), 0.1)


def year(book, g, idx=1.0):
    return dict(K.step_year(book, FLAT, idx, g, 0.0))['tax']


def test_P1_the_cap_is_the_envelope_and_the_claim_is_what_the_kernel_then_refunds():
    b = K.Book(1, {'A': 100.0})
    year(b, 0.5)                                                       # tax 5 paid in cash: the envelope is 5
    W = b.family_true()
    assert K.refund_cap(b)[0] == pytest.approx(5.0) and K.refund_cap(b)[0] == b.E_cash[0]
    claim = K.refund_claim(b, FLAT, 1.0, W, 0.3)                       # 0.1 x 0.3 x 145 = 4.35, under the envelope: uncapped
    assert claim[0] == pytest.approx(4.35)
    assert K.refund_claim(b, FLAT, 1.0, W, 0.6)[0] == pytest.approx(5.0)   # 8.7 capped at the envelope
    fl = year(b, -0.3)                                                 # the fall itself: the kernel refunds at most the claim, and at most the state's stake, which fell with it (5 x 0.7)
    assert -fl.credited['A'][0] == pytest.approx(min(claim[0], 5.0 * 0.7))


def test_P2_the_envelope_is_at_most_309cs_cap_and_a_line_below_the_threshold_owes_nothing():
    b = K.Book(3, {'A': np.array([100.0, 100.0, 100.0])})
    for g in (0.2, -0.1, 0.3):
        year(b, g)
        assert (K.refund_cap(b) <= b.paid - b.refunded + 1e-12).all()      # 309c's cap: cumulative net tax paid
    low = lambda x: np.where(np.asarray(x) * 1.0 >= 1e9, 0.1, 0.0)         # a rate that is zero at any wealth here: the line is below the threshold
    assert (K.refund_claim(b, low, 1.0, b.family_true(), 0.3) == 0.0).all()
    assert (K.refund_cap(K.Book(2, {'A': 1.0})) == 0.0).all()

"""537c: the share tranches are updated in place, on the years filled so far and the lines a refund used; the results are those of the whole-array form, bit for bit."""
from types import SimpleNamespace

import numpy as np

from model_v3.core import kernel as K


def _book(n=40, t=7):
    rng = np.random.default_rng(537)
    tr_R, tr_p = np.zeros((n, K.SHARE_YEARS), np.float32), np.ones((n, K.SHARE_YEARS), np.float32)
    tr_R[:, :t + 1] = rng.random((n, t + 1)) * 10
    tr_p[:, :t + 1] = rng.random((n, t + 1)) + 0.5
    return SimpleNamespace(n=n, t=t, tr_R=tr_R, tr_p=tr_p, sold=rng.random(n), EC=tr_R.sum(axis=1, dtype=float) + 1.0, cut=rng.random(n), E_cash=rng.random(n) - 0.2, asset_p=rng.random(n) + 0.5)


def test_spend_equals_the_whole_array_form():
    b = _book()
    val = np.where(np.arange(b.n) % 2 == 0, 0.0, np.linspace(0.0, 30.0, b.n))        # lines with no refund, refunds paid in cash and refunds that use shares
    a = np.minimum(val, np.maximum(b.E_cash, 0.0))
    e = val - a
    left = 1.0 - np.clip(K._div(e, b.EC - b.cut), 0.0, 1.0)
    assert (left == 1.0).any() and (left < 1.0).any()
    tr_R, sold, EC = (b.tr_R * left[:, None]).astype(np.float32), b.sold * left, b.EC - e
    K._spend(b, val)
    assert b.tr_R.dtype == np.float32 and b.tr_R.tobytes() == tr_R.tobytes()
    assert b.sold.tobytes() == sold.tobytes() and b.EC.tobytes() == EC.tobytes()


def test_receipt_equals_the_copying_form():
    b = _book()
    val = np.where(np.arange(b.n) % 3 == 0, 0.0, 2.5)
    tr_R, tr_p = b.tr_R.copy(), b.tr_p.copy()
    tr_R[:, b.t] += val
    tr_p[:, b.t] = np.where(val > 0.0, b.asset_p, tr_p[:, b.t])
    K._share_receipt(b, val)
    assert b.tr_R.tobytes() == tr_R.tobytes() and b.tr_p.tobytes() == tr_p.tobytes()

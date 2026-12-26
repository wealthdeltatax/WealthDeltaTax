"""Brief 519c: an end-point bill stops at the threshold under `settlement_floor`, and the walk's payer and base records count units held."""
from types import SimpleNamespace

import numpy as np

from model_v3.core import kernel as K
from model_v3.core import revenue as rv
from model_v3.core import schedule as sc

THR = 0.15          # GBP m
RATE = sc.rate_function(1.0, 0.04, 0.9, THR, 'logistic_ln')


def _heir(floor):
    """516c H2: 151,000 pounds received against a 150,000 threshold, end-point."""
    b = K.Book(1, {'A': 0.151}, floor=floor)
    b.floor_w = b.floor_now = THR
    fl = K.assess(b, RATE, 1.0, None, {'A': np.zeros(1)})
    return b, fl


def test_an_endpoint_bill_stops_at_the_threshold():
    b, fl = _heir(True)
    np.testing.assert_allclose(fl.L, 0.001)
    np.testing.assert_allclose(K.net_worth(b), THR)
    np.testing.assert_allclose(b.written_off, 0.151 * RATE(0.151) - 0.001)


def test_floor_off_keeps_the_whole_bill():
    b, fl = _heir(False)
    np.testing.assert_array_equal(fl.L, RATE(np.array([0.151])) * 0.151)
    assert b.written_off[0] == 0.0


def _run(batch, **kw):
    base = SimpleNamespace(labels=['low', 'high'], adults_k=np.array([1.0, 1.0]), weights=np.array([0.5, 0.5]), wealth=np.array([0.1, 1.0]),
                           V0={'A': np.array([0.1, 1.0])}, w_min=THR)
    g = np.zeros((3, 2))
    return rv.run_lines(base, RATE, g, g, 0.0, n_phase=2, batch=batch, **kw)


def test_units_put_a_holder_above_the_threshold_in_the_records(monkeypatch):
    for batch in (True, False):
        bare = _run(batch, refund_units=True)
        with monkeypatch.context() as m:                          # one unit of value for the walk's records only: the kernel is as it was
            m.setattr(rv, 'K', SimpleNamespace(**{**vars(K), 'unit_value': lambda book: np.ones(book.n)}))
            held = _run(batch, refund_units=True)
        np.testing.assert_allclose(bare['payers'][0], 1.0)        # only the high line
        np.testing.assert_allclose(held['payers'][0], 2.0)        # the low line, 0.1 of wealth and 1 of units, counts
        assert np.all(held['wbase'][0] > bare['wbase'][0]) and np.all(held['wtau'][0] > bare['wtau'][0])
        np.testing.assert_array_equal(held['tax'], bare['tax'])   # no tax moves

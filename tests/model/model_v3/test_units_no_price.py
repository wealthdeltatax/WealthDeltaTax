"""Brief 511c: no unit is issued at no price, and death and type wealth count units held."""
from types import SimpleNamespace

import numpy as np

from model_v3.core import kernel as K
from model_v3.core import revenue as rv
from model_v3.core import units as un
from model_v3.runner import runner as R
from test_fund_units import LOAN, UNITS
from test_stepping import built


def test_the_walk_gets_no_price_from_an_empty_long_reserve():
    u = un.Units(LOAN, 100.0, np.zeros((2, 2)), np.zeros((2, 2)))
    u.strike(0, np.array([0.0, 10.0]), np.zeros(2))
    np.testing.assert_array_equal(u.walk_price(0), [0.0, 10.0])
    assert np.all(u.price[0] > 0)                                       # the ledger still divides


def test_a_refund_at_no_price_is_cash_and_issues_no_units():
    rate = lambda x: np.full(np.shape(x), 0.3)
    book = K.Book(2, {'A': np.array([10.0, 10.0]), 'C': np.array([10.0, 10.0])}, refund_units=True, unit_share=1.0)
    book.price_given, book.price = True, np.array([1.0, 1.0])
    K.step_year(book, rate, 1.0, 0.5, 0.0, t=1)                          # a gain, taxed: the cap has something in it
    held, V = book.family_true(), book.R['A']['V'].copy()
    book.price = np.array([0.0, 1.0])
    K.step_year(book, rate, 1.0, -0.2, 0.0, t=2)
    assert book.U[0] == 0.0 and book.u_issued[0] == 0.0 and book.U[1] > 0.0
    assert book.family_true()[0] > held[0] * 0.8 and book.refunded[0] > 0.0      # paid back in value
    assert np.isfinite(book.U).all() and V[0] > 0


def _walk():
    """The walk under a declaration of one honest type: death and type wealth are recorded."""
    ctx, spec, g, gdp = built(dict(UNITS, declaration=dict(alpha=[1.0], share=[1.0], years=[40])))
    return R.core_run(ctx, ctx.centre, spec, g, gdp).run


def test_death_and_type_wealth_count_units(monkeypatch):
    full = _walk()
    monkeypatch.setattr(rv, 'K', SimpleNamespace(**{**vars(K), 'unit_value': lambda book: 0.0 * book.U}))      # only the walk's records lose the units; the kernel is as it was
    bare = _walk()
    assert full['unit_held'][39].sum() > 0
    for a, b in ((full['type_wealth'][40], bare['type_wealth'][40]), (full['death_wealth'], bare['death_wealth'])):
        d = np.nan_to_num(a - b)
        assert np.all(d >= -1e-12) and d.sum() > 0

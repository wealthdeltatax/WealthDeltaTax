"""Brief 518c: the refund from the final assessment at death (`estate_refund`), declared values at a Route D reset, and `route_d_auctions`."""
import numpy as np
import pytest

from model_v3.core import kernel as K
from model_v3.runner import switches as sw

RATE = 0.5


def rate(w):
    return np.full(np.shape(w), RATE)


def book(**kw):
    """One line, Route D only, value 100, under reset timing."""
    return K.Book(1, {'D': 100.0}, **{'d_timing': 'reset', **kw})


def year(b, g=0.0, t=1, alpha=1.0, lam=0.0):
    return dict(K.step_year(b, rate, 1.0, g, 0.0, 1.0, alpha, 0.0, lam, False, None, t))


def one(fl, key='credited'):
    return float(sum(getattr(fl, key).values())[0]) if getattr(fl, key) else 0.0


def test_levers():
    assert sw.settlement(dict(estate_refund='off', route_d_auctions='off')) is None
    assert sw.settlement(dict(estate_refund='on', route_d_auctions='on')) == dict(estate_refund=True, auctions=True)
    for bad in (dict(estate_refund=True), dict(route_d_auctions='up')):
        with pytest.raises(ValueError):
            sw.settlement(bad)


# the estate. A rise is taxed in a reset year, then the value falls and only the death auction sees it
def fallen(**kw):
    b = book(d_resets='soft5', **kw)
    year(b, g=1.0, t=5)                      # reset: basis 200, bill 0.5 x 100
    year(b, g=-0.5, t=6)                     # value falls by half; the basis stays
    return b


@pytest.mark.parametrize('on', [False, True])
def test_a_fall_at_the_death_auction_is_refunded_and_the_heir_is_taxed_on_it(on):
    b = fallen(estate_refund=on)
    family = float(b.family_true()[0])
    ops = dict(K.step_death(b, rate, 1.0))
    assert -one(ops['tax_death']) == pytest.approx(25.0)                        # the fall of 75 earns 37.5; capped at the state's stake, 0.25 of a unit worth 100
    assert family == 75.0 and float(ops['tax_heir'].W_new[0]) == pytest.approx(100.0)      # the refund is in the inheritance
    assert float(ops['tax_heir'].L[0]) == pytest.approx(RATE * 100.0)


def test_an_estate_with_no_change_refunds_nothing():
    b = book(estate_refund=True)
    year(b)
    ops = dict(K.step_death(b, rate, 1.0))
    assert one(ops['tax_death']) == 0.0
    assert one(ops['tax_heir']) == pytest.approx(50.0)      # the passing is taxed on the heir, nothing is refunded for it


def test_a_unit_refund_that_pays_the_pension_lien_is_in_the_inheritance():
    """A lien of 30 the household owes: the unit refund of 37.5 (the fall of 75) pays it first (no units for that part), and with the lever the heir's base has it."""
    base = {}
    for on in (False, True):
        b = fallen(estate_refund=on, refund_units=True, unit_share=1.0, lien_refunds=True)
        family, b.lien_room = float(b.family_true()[0]), np.array([30.0])
        heir = dict(K.step_death(b, rate, 1.0))['tax_heir']
        assert float(b.to_lien[0]) == pytest.approx(30.0) and float(b.u_issued[0]) == pytest.approx(7.5)
        assert float(b.pen[0]) == 0.0                                           # the hook takes the lien off (reconcile), not the kernel
        base[on] = float(heir.W_new[0]) - family
    assert base[False] == pytest.approx(7.5) and base[True] == pytest.approx(37.5)


# declared values under reset
@pytest.mark.parametrize('alpha', [0.5, 1.0, 2.0])
def test_a_reset_declares_alpha_times_the_value_and_death_reveals_it(alpha):
    b = book(d_resets='soft5')
    year(b, g=1.0, t=5, alpha=alpha)
    assert b.R['D']['bp'][0] == pytest.approx(alpha * 200.0)
    K.step_death(b, rate, 1.0)
    assert b.R['D']['dd'][0] == pytest.approx(b.R['D']['V'][0])


# auctions
@pytest.mark.parametrize('timing', ['annual', 'reset'])
@pytest.mark.parametrize('alpha', [0.5, 1.0, 2.0])
def test_auctions_move_up_only(timing, alpha):
    out = {}
    for on in (False, True):
        b = K.Book(1, {'D': 100.0}, alpha0={'D': alpha}, d_timing=timing, auctions=on)
        fl = year(b, g=0.0 if timing == 'annual' else 1.0, alpha=alpha, lam=0.25)['tax']
        out[on] = float(fl.L[0])
        assert not (on and out[on] < 0)
    if timing == 'reset':                                    # value 200, basis alpha x 100: a quarter of the gap, up only
        assert out[False] == 0.0 and out[True] == pytest.approx(RATE * 0.25 * max(200.0 - alpha * 100.0, 0.0))
    elif alpha < 1:
        assert out[True] == out[False] > 0
    elif alpha > 1:
        assert out[False] < 0 and out[True] == 0.0           # off: the auction refunds the high declarer; on: no
    else:
        assert out[True] == out[False] == 0.0


# the walk: the household arm, the runner's levers
def walk(**levers):
    from test_stepping import built

    from model_v3.runner import runner as R
    ctx, spec, g, gdp = built(dict(rate_control=dict(max_passes=40), route_d_timing='reset', route_d_resets='soft5', death_waiver='any', **levers))
    return R.core_run(ctx, ctx.centre, spec, g, gdp).run


def total(r, *keys):
    return float(sum(np.sum(r[k]) for k in keys))


def test_alpha_one_is_declaration_off_under_reset():
    a, b = walk(), walk(declaration=dict(alpha=1.0))
    for k in ('tax', 'refund', 'death_tax', 'heir', 'payers'):
        assert np.allclose(a[k], b[k], rtol=1e-9, atol=1e-9), k


def test_auctions_raise_what_honest_and_low_declarers_pay():
    for more in (dict(), dict(declaration=dict(alpha=0.5))):
        off, on = (walk(route_d_auctions=v, **more) for v in ('off', 'on'))
        assert total(on, 'tax') > total(off, 'tax')


def test_a_cash_refund_pays_the_pension_lien_before_any_cash_reaches_the_classes():
    """The household hook at a death (reconcile calls `_pay`): a refund of 37.5 against a lien of 30 leaves 7.5 for the classes."""
    from model_v3.runner import arm as ab
    h = ab.HouseholdHook.__new__(ab.HouseholdHook)
    h.book = book(lien_refunds=True)
    zero = np.zeros(1)
    h.PL, h.PK, h.PG, h.T, h.new, h.set_c = np.array([30.0]), zero, zero, zero, zero, zero
    q = dict(property=zero + 40.0, net_financial=zero + 60.0, physical=zero, pension=zero + 10.0, debt=zero)
    h.rcv = {k: zero for k in ab.CLASSES[:3]}
    q1 = h._pay(q, np.array([-37.5]))
    assert h.PL[0] == 0.0 and sum(q1[k][0] for k in ab.CLASSES[:3]) == pytest.approx(107.5)

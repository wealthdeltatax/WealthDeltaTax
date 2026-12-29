"""Brief 534c: the three levers that close the model's differences from WDT.md (5.1, 4.7, 7.6), each a hand case and off by default."""
import numpy as np
import pytest

from model_v3.core import kernel as K
from model_v3.core import revenue as rv
from model_v3.runner import arm, booking, switches as sw

FLAT = lambda w: 0.5 + 0.0 * w


def book(**kw):
    """A line on Routes A and B, one each, assessed once at its opening values."""
    return K.Book(1, {'A': np.array([1.0]), 'B': np.array([1.0])}, b_mode='lien', **kw)


def test_the_levers_are_off_by_default_and_read_from_the_lever_file():
    b = book()
    assert (b.lien_refunds_routes, b.auction_fall, b.units_in_base) == (False, False, False)
    assert sw.settlement({}) is None and sw.settlement(dict(lien_refunds_routes='off', auction_fall='off', units_in_base='off')) is None
    got = sw.settlement(dict(lien_refunds_routes='on', units_in_base='on', auction_fall='on', route_d_auctions='on'))
    assert got == dict(lien_refunds_routes=True, units_in_base=True, auction_fall=True, auctions=True)
    with pytest.raises(ValueError, match='route_d_auctions'):
        sw.settlement(dict(auction_fall='on'))


@pytest.mark.parametrize('on', (False, True))
def test_a_refund_on_route_a_reduces_the_route_b_lien_first(on):
    """A falls by 0.4 at a rate of 0.5: 0.2 is owed back. A lien of 0.15 stands on B. On: the lien goes and 0.05 is paid; off: the lien stays and 0.2 is paid."""
    b = book(lien_refunds_routes=on)
    b.LB, b.LBp = np.array([0.15]), np.array([0.15])
    b.E_cash = np.array([1.0])
    b.R['A']['V'] = np.array([0.6])
    b.R['A']['dd'] = b.R['A']['V']
    b.R['A']['s'] = np.array([1.0])                                                 # the state's stake covers the refund
    fl = K.assess(b, FLAT, 1.0)
    assert np.isclose(fl.L[0], -0.2)
    assert np.isclose(b.LB[0], 0.0 if on else 0.15) and np.isclose(b.refunded[0], 0.05 if on else 0.2)
    assert np.isclose(b.E_cash[0], 1.0 - (0.05 if on else 0.2)) and b.LBp[0] == b.LB[0]      # a cancelled lien takes nothing from the cap


def test_a_refund_beyond_the_cap_still_cancels_the_lien_and_takes_the_forced_d_lien_next():
    b = K.Book(1, {'A': np.array([1.0]), 'B': np.array([1.0]), 'D': np.array([1.0])}, b_mode='lien', lien_refunds_routes=True, forced_lien=True)
    b.LB, b.LD = np.array([0.1]), np.array([0.1])
    assert np.isclose(K._liens_first(b, np.array([-0.15]))[0], 0.0) and b.LB[0] == 0.0 and np.isclose(b.LD[0], 0.05)     # no cash was ever paid in: the cap is 0 and the lien still falls
    assert K._liens_first(b, np.array([0.3]))[0] == 0.3 and np.isclose(b.LD[0], 0.05)                                    # a bill touches no lien


@pytest.mark.parametrize('timing', ('reset', 'annual'))
def test_a_lower_bid_moves_the_basis_down_and_the_fall_is_not_refunded(timing):
    """Declared at 1.5 times a value of 1, the auction takes the whole holding (lam_D 1). WDT 4.7: the basis is 1 and nothing is refunded."""
    for fall in (False, True):
        b = K.Book(1, {'D': np.array([1.0])}, alpha0={'D': 1.5}, d_timing=timing, auctions=True, auction_fall=fall)
        b.E_cash = np.array([1.0])
        b.R['D']['s'] = np.array([1.0])
        K.declare(b, 1.0, 1.5, lam_D=1.0)
        assert np.isclose(b.R['D']['dd'][0], 1.0 if fall else 1.5)                  # off: an auction never lowers a value (518c)
        fl = K.assess(b, FLAT, 1.0)
        assert np.isclose(fl.delta[0], 0.0) and np.isclose(fl.L[0], 0.0) and b.refunded[0] == 0.0
        if fall:
            K.rebase(b)
            b.R['D']['dd'] = np.array([2.0])
            assert np.isclose(K.assess(b, FLAT, 1.0).delta[0], 1.0)                 # a later rise is billed from the bid


def test_units_count_in_the_asset_threshold_index_and_the_refund_claim():
    W0, a1 = np.array([2.0]), {}
    w = np.array([1.0])
    rv._threshold(np.ones(1), W0, w, 1, 1, 1, a1, True)
    assert rv._threshold(np.ones(1), W0 + 1.0, w, 1, 1, 1, a1, True)[0] == 1.5      # the walk hands the index W0 + units when units_in_base
    b = K.Book(1, {'A': np.array([1.0])})
    b.E_cash = np.array([10.0])
    assert K.refund_claim(b, FLAT, 1.0, np.array([2.0]), 0.5)[0] == 0.5 and K.refund_claim(b, FLAT, 1.0, np.array([3.0]), 0.5)[0] == 0.75


def test_the_yearly_cap_of_the_liens_still_writes_off_with_the_new_levers_on():
    """508c's write-off down to the threshold (every lien, Route B included) stands beside lien_refunds_routes."""
    pos = dict(property=np.array([0.0]), net_financial=np.array([1.0]), physical=np.array([0.0]), pension=np.array([0.0]))
    h = arm.HouseholdHook(dict(pos=pos, income=np.array([0.0]), sav=np.array([0.0]), acc=np.array([0.0])), dict(property=0.0, net_financial=0.0, physical=0.0, pension=0.0), 0.0)
    b = K.Book(1, {'A': np.array([1.0])}, lien_refunds_routes=True, floor=True)
    h._start(b)
    b.floor_now, b.LB, b.LBp = 0.6, np.array([0.7]), np.array([0.7])
    booking.cap_lien(h, b)
    assert np.isclose(b.LB[0], 0.4) and np.isclose(b.written_off[0], 0.3)


@pytest.mark.parametrize('on', (False, True))
def test_a_lien_the_classes_cannot_pay_stays_in_the_floors_record_when_units_count(on):
    """548c: classes 1, units 10, threshold 0.5, pension lien 3. Whatever is not collected is in `written_off`: 2.5 without units in the room, 2.0 with them."""
    pos = dict(property=np.array([0.0]), net_financial=np.array([1.0]), physical=np.array([0.0]), pension=np.array([0.0]))
    h = arm.HouseholdHook(dict(pos=pos, income=np.array([0.0]), sav=np.array([0.0]), acc=np.array([0.0])), dict(property=0.0, net_financial=0.0, physical=0.0, pension=0.0), 0.0)
    b = K.Book(1, {'A': np.array([1.0])}, floor=True, units_in_base=on, refund_units=True)
    h._start(b)
    h.set_c, h.set_p, h.wo, h.PK, h.PG, h.rcv = *(np.zeros(1) for _ in range(5)), {k: np.zeros(1) for k in arm.CLASSES[:3]}
    b.floor_now, b.price, b.U, h.PL = 0.5, np.array([1.0]), np.array([10.0]), np.array([3.0])
    h.settle(b)
    assert np.isclose(b.written_off[0], 2.0 if on else 2.5) and np.isclose(h.wo[0], b.written_off[0])


@pytest.mark.parametrize('on', (False, True))
def test_at_death_the_refund_reduces_the_forced_d_lien_before_it_is_collected(on):
    """548c: A and D worth 1, a forced D lien of 0.2, A at 0.6 in the death year and never billed. On: the 0.2 refund cancels the lien and nothing is sold; off: the lien is collected."""
    b = K.Book(1, {'A': np.array([1.0]), 'D': np.array([1.0])}, forced_lien=True, lien_refunds_routes=on)
    b.LD, b.LDp = np.array([0.2]), np.array([0.2])
    b.R['A']['V'] = np.array([0.6])
    b.R['A']['dd'] = b.R['A']['V']
    K.step_death(b, FLAT, 1.0)
    assert b.LD[0] == 0.0 and np.isclose(b.R['D']['f'][0], 1.0 if on else 0.8)

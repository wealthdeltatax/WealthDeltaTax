"""Brief 536c: the route moves of model-specs/route-moves.md, B to D (1.3) and sales (3.1, 2.3), each off by default, with the spec's hand cases on the study schedule (threshold 0.15, entry 4%, ceiling 90%, area rule; amounts in millions)."""
import numpy as np
import pytest

from model_v3.core import kernel as K
from model_v3.core import schedule as sc
from model_v3.runner import switches as sw

ARGS = (1.0, 0.04, 0.9, 0.15, 'logistic_ln')
RATE = sc.with_area(sc.rate_function(*ARGS), sc.area_function(*ARGS), 0.9)
F = RATE.area


def test_both_shares_are_off_by_default_and_need_route_d_to_carry_a_basis():
    assert sw.settlement({}) is None and sw.settlement(dict(route_b_to_d_share=0, route_d_sale_share=0.0)) is None
    assert sw.settlement(dict(route_d_timing='reset', route_b_to_d_share=0.1, route_d_sale_share=0.2)) == dict(d_timing='reset', b_to_d=0.1, d_sale=0.2)
    for bad in (dict(route_b_to_d_share=0.1), dict(route_d_timing='reset', route_d_sale_share=1.5), dict(route_d_timing='reset', route_b_to_d_share=True)):
        with pytest.raises(ValueError):
            sw.settlement(bad)
    with pytest.raises(ValueError, match='reset'):
        K.Book(1, {'B': np.array([10.0]), 'D': np.array([1.0])}, b_to_d=0.1)


def holding(route, **kw):
    """One holding recorded at 10 on `route` (spec 0: the holder's whole net worth), with empty Route A and D or B beside it."""
    V0 = {r: np.array([10.0]) for r in ('A', 'B', 'D')}
    b = K.Book(1, V0, d_timing='reset', **kw)
    for r, x in b.R.items():
        if r != route:
            x['f'], x['tot'], x['Wp'] = 0.0 * x['f'], 0.0 * x['tot'], 0.0 * x['Wp']
    return b


def test_the_spec_1_3_case_a_move_to_d_declaring_the_record_bills_nothing_and_the_sale_later_bills_the_gain():
    """Record 10, professional value now 12, the whole holding moves declaring 10: nothing due, basis 10. A sale at 14 later bills F(14) - F(10) = 2.833 (3.1)."""
    b = holding('B', b_to_d=1.0)
    b.R['B']['V'] = np.array([12.0])
    b.R['B']['dd'] = b.R['B']['V'].copy()
    K.move_b_to_d(b)
    K.declare(b, 1.0, 1.0)
    fl = K.assess(b, RATE, 1.0)
    assert b.R['B']['f'][0] == 0.0 and np.isclose((b.R['D']['f'] * b.R['D']['bp'])[0], 10.0) and np.isclose(b.family_true()[0], 12.0)
    assert np.isclose(fl.L[0], 0.0, atol=1e-12) and np.isclose(fl.delta[0], 0.0, atol=1e-12)
    K.rebase(b)
    for r in ('A', 'B', 'D'):
        b.R[r]['V'] = b.R[r]['V'] * (14.0 / 12.0)
    b.d_sale = 1.0
    K.sell(b)
    K.declare(b, 1.0, 1.0)
    fl = K.assess(b, RATE, 1.0)
    assert np.isclose(fl.delta[0], 4.0) and np.isclose(fl.L[0], F(14.0) - F(10.0)) and abs(fl.L[0] - 2.833) < 5e-3


@pytest.mark.parametrize('price, owed', ((14.0, 2.833), (7.0, -1.953)))
def test_the_spec_3_1_sale_is_billed_on_price_less_basis_and_the_cash_joins_route_a(price, owed):
    b = holding('D', d_sale=1.0)
    for x in b.R.values():
        x['V'] = x['V'] * (price / 10.0)
    b.E_cash = np.array([1.324])
    b.R['A']['s'] = np.array([10.0])                                  # the state's stake covers a refund
    b.R['A']['tot'] = b.R['A']['tot'] + 10.0
    K.sell(b)
    K.declare(b, 1.0, 1.0)
    fl = K.assess(b, RATE, 1.0)
    assert b.R['D']['f'][0] == 0.0 and abs(fl.L[0] - owed) < 5e-3


def test_a_part_moves_and_the_rest_keeps_its_route_and_value():
    b = holding('B', b_to_d=0.25)
    K.move_b_to_d(b)
    assert np.isclose(b.R['B']['f'][0] * b.R['B']['V'][0], 7.5) and np.isclose(b.R['D']['f'][0] * b.R['D']['V'][0], 2.5) and np.isclose(b.family_true()[0], 10.0)
    assert np.isclose(sum(x['Wp'][0] for x in b.R.values()), 10.0) and b.check()['units'] < 1e-12


def test_a_sale_makes_the_route_b_lien_due_from_its_proceeds_and_leaves_the_payment_out_of_the_change():
    """A lien of 1 on a holding of 10, half sold: the 5 of proceeds pay it whole. Net worth of record before and after: 9 and 9."""
    b = holding('B', b_mode='lien', d_sale=0.5)
    b.LB, b.LBp = np.array([1.0]), np.array([1.0])
    ops = dict(K.step_year(b, RATE, 1.0, np.zeros(1), 0.0))
    assert b.LB[0] == 0.0 and b.LBp[0] == 0.0 and np.isclose(b.family_true()[0], 9.0) and np.isclose(b.paid[0], 1.0)
    assert np.isclose(ops['tax'].delta[0], 0.0, atol=1e-12) and np.isclose(sum(x['Wp'][0] for x in b.R.values()), 9.0)


def test_a_lien_that_moved_to_d_falls_due_when_d_is_sold():
    """548c: a lien of 0.3, the whole B holding moved to D, half of D sold: the lien is paid from the proceeds."""
    b = holding('B', b_mode='lien', b_to_d=1.0, d_sale=0.5)
    b.LB, b.LBp = np.array([0.3]), np.array([0.3])
    K.move_b_to_d(b)
    K.step_year(b, RATE, 1.0, np.zeros(1), 0.0)
    assert b.LB[0] == 0.0 and np.isclose(b.paid[0], 0.3)


def test_a_loss_on_a_d_sale_is_refunded_from_the_stake_that_moves_with_it():
    """548c: A and D worth 1, A never billed, the state holds 0.2 of the D units, D at 0.6, all of D sold. 0.16 is owed; the stake covers 0.12, as a reset does."""
    b = K.Book(1, {'A': np.array([1.0]), 'D': np.array([1.0])}, d_timing='reset', d_sale=1.0)
    x = b.R['D']
    x['f'], x['s'], x['V'] = x['f'] - 0.2, x['s'] + 0.2, np.array([0.6])
    x['Wp'] = x['f'] * x['bp']
    b.E_cash = np.array([1.0])
    K.sell(b)
    K.declare(b, 1.0, 1.0)
    fl = K.assess(b, lambda w: 0.5 + 0.0 * w, 1.0)
    assert np.isclose(fl.L[0], -0.16) and np.isclose(b.refunded[0], 0.12) and b.check()['units'] < 1e-12


@pytest.mark.parametrize('waiver, years, dd', (('any', 5, 10.0), ('any', 0, 14.0), ('hard', 5, 14.0), ('none', 5, 14.0)))
def test_557c_a_move_at_year_1_is_within_grace_at_a_death_in_year_2(waiver, years, dd):
    """548c's case: record 10, true value 14 at death. Waived, the holding keeps 10 and nothing is billed."""
    b = holding('B', b_to_d=1.0, death_waiver=waiver, waiver_years=years)
    b.t = 1
    K.move_b_to_d(b)
    K.declare(b, 1.0, 1.0)
    K.assess(b, RATE, 1.0)
    K.rebase(b)
    b.t, b.b_to_d = 2, 0.0
    for x in b.R.values():
        x['V'] = x['V'] * 1.4
    fl = dict(K.step_death(b, RATE, 1.0))['tax_death']
    assert np.isclose(fl.delta[0], dd - 10.0)


def test_557c_the_part_moved_is_waived_and_the_older_unreset_holding_is_not():
    """Route D holds 10 on a record of 10, B the same; B moves whole. Both are worth 14 at death: only the older half is auctioned (+4)."""
    b = holding('D', b_to_d=1.0, death_waiver='any')
    x = b.R['B']
    x['f'], x['tot'], x['Wp'] = np.ones(1), np.ones(1), np.array([10.0])
    b.t = 1
    K.move_b_to_d(b)
    for x in b.R.values():
        x['V'] = x['V'] * 1.4
    fl = dict(K.step_death(b, RATE, 1.0))['tax_death']
    assert np.isclose(fl.delta[0], 4.0) and not b.moved_q.any()


def test_557c_units_bought_after_a_move_are_not_waived():
    b = holding('B', b_to_d=1.0, death_waiver='any')
    b.t = 1
    K.move_b_to_d(b)
    K.grow_and_consume(b, 0.0, 0.0, share=np.ones(1))
    assert np.isclose(b.moved_q[0].sum() * b.R['D']['f'][0], 1.0)

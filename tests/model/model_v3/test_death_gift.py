"""Brief 561c: a share of each estate is given just before the death (`death_gift_share`; WDT.md 3.2, 4.6)."""
import numpy as np
import pytest

from model_v3.core import kernel as K
from model_v3.runner import switches as sw

FLAT = lambda w: 0.1 + 0.0 * w


def line(route, s, **kw):
    """One line: 100 doubles in a year at a flat 10%, then the holder dies. Returns (book, flows of the death)."""
    b = K.Book(1, {route: np.array([100.0])}, death_gift=s, **kw)
    K.step_year(b, FLAT, 1.0, np.array([1.0]), 0.0)
    ops = K.step_death(b, FLAT, 1.0)
    return b, ops


def test_off_by_default():
    assert K.Book(1, {'A': np.array([1.0])}).death_gift == 0.0
    assert sw.settlement(dict(death_gift_share=0)) is None
    assert sw.settlement(dict(death_gift_share=0.25)) == dict(death_gift=0.25)
    for bad in (-0.1, 1.5, True, '1'):
        with pytest.raises(ValueError):
            sw.settlement(dict(death_gift_share=bad))


@pytest.mark.parametrize('s, kept', ((0.0, 171.0), (0.25, 175.275), (1.0, 180.0)))
def test_given_against_left(s, kept):
    """100 -> 200, tax 10, 190 held. Left: the heir pays 19. Given whole: the fall of 190 is owed 19, capped at the 10 paid; 200 passes and the heir pays 20.
    A quarter: 4.75 back, 194.75 passes, 19.475 tax."""
    b, _ = line('A', s)
    assert np.isclose(b.family_true()[0], kept)


def test_route_d_reset_gain_is_netted_and_the_heir_takes_the_true_value():
    """Route D under reset timing, nothing paid in life. Left: the death auction bills 10 on the gain of 100 and the heir pays 19 on 190. Given whole: the gain is billed and the fall refunded in one year (net 10 back, capped at the
    nothing paid), so no money moves; the heir pays 20 on 200."""
    left, _ = line('D', 0.0, d_timing='reset')
    gift, ops = line('D', 1.0, d_timing='reset')
    assert np.isclose(left.family_true()[0], 171.0) and np.isclose(gift.family_true()[0], 180.0)
    assert [k for k, _ in ops].count('tax_death') == 2 and np.isclose(gift.R['D']['bp'][0], gift.R['D']['V'][0])


def test_a_waived_reset_price_is_not_kept_on_the_part_given():
    """A soft reset waived at death: left, the heir takes the recorded 100 and pays 10; given, the gift is at 200, the heir pays 20, and nothing was paid to refund."""
    def end(s):
        b = K.Book(1, {'D': np.array([100.0])}, d_timing='reset', death_waiver='any', death_gift=s)
        K.step_year(b, FLAT, 1.0, np.array([1.0]), 0.0)
        b.t_reset = np.zeros(1) + b.t
        K.step_death(b, FLAT, 1.0)
        return b.family_true()[0]
    assert end(0.0) > end(1.0)


def test_the_refund_pays_the_lien_first():
    b = K.Book(1, {'B': np.array([100.0])}, b_mode='lien', lien_refunds_routes=True, death_gift=1.0)
    K.step_year(b, FLAT, 1.0, np.array([1.0]), 0.0)
    assert b.LB[0] > 0
    ops = dict(K.step_death(b, FLAT, 1.0))
    assert not np.any(ops['death_B'].value.get('B', 0.0)) and b.refunded[0] == 0      # the old lien of 10 is cancelled, not collected or paid in cash
    assert np.isclose(b.LB[0], 20.0)                                                 # what is left is the heir's own tax on 200

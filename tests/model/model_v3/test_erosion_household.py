"""Brief 564c: the household side of a lost base (`effect_erosion_household`). The hand case: a constant share that has left takes exactly that share of every record a line gives; the units keep an exact share."""
import dataclasses

import numpy as np
import pytest

from model_v3.core import effects as ef
from test_erosion import run


def test_off_and_the_ranges():
    assert ef.erosion(dict(effect_erosion_household='on')) is None
    assert 'household' not in ef.erosion(dict(effect_erosion_pct=-12))
    assert ef.erosion(dict(effect_erosion_pct=-100, effect_migration_pct=-100, effect_erosion_household='on'))['household']
    for bad in (dict(effect_erosion_pct=-60), dict(effect_erosion_pct=-101, effect_erosion_household='on'), dict(effect_erosion_household='yes')):
        with pytest.raises(ValueError, match='effect_'):
            ef.erosion(bad)


def test_the_units_by_hand():
    """Issue 100 with 80% there: 80. Then (at unchanged prices) issue 100 with 50% there: the line holds 130 of 200, a share 0.65. Redeem 40: 26 of it was still there; 104 held = 80 + 50 - 26."""
    e = ef.Erosion(dict(ef.erosion(dict(effect_erosion_pct=-12, effect_erosion_household='on')), d=0.12), 1, np.array([False]))
    assert e.units(0.8, np.array([0.0]), np.array([100.0]))[0] == pytest.approx(0.8)
    phi = e.units(0.5, np.array([100.0]), np.array([100.0]))[0]
    assert phi == pytest.approx(0.65) and phi * (200 - 40) == pytest.approx(80 + 0.5 * 100 - phi * 40)
    assert e.units(0.0, np.array([0.0]), np.array([0.0]))[0] == phi                    # nothing held, nothing issued: as it was


def test_a_constant_share_by_hand(monkeypatch):
    """Without a council nothing feeds back, so with 60% of each line there from year 1 every record is 0.6 of the run without loss."""
    off = run()
    monkeypatch.setattr(ef.Erosion, 'factor', lambda self, t: np.full(self.hist.shape[1], 0.6))
    on, cut = run(effect_erosion_pct=-12, effect_erosion_household='on'), run(effect_erosion_pct=-12)
    for k in ('tax', 'refund', 'assessed', 'wbase', 'wtau', 'payers', 'entries', 'exits', 'death_tax', 'death_D'):
        assert np.allclose(on.run[k], 0.6 * off.run[k]), k
    for k in ('tax', 'refund'):
        assert np.array_equal(on.run[k], cut.run[k]), k                               # the receipts are 496c's
    assert np.array_equal(cut.run['wbase'], off.run['wbase'])                          # and 496c left the households as they were


def test_departures_at_launch():
    """A share of the launch payer lines gone from year 1: those lines count for the rest, the others whole, and no rate or ramp moves it."""
    with pytest.raises(ValueError, match='effect_exit_pct'):
        ef.erosion(dict(effect_exit_pct=10))
    s = dict(ef.erosion(dict(effect_exit_pct=40, effect_erosion_household='on')), d=0.12)
    e = ef.Erosion(s, 2, np.array([False, False]), np.array([True, False]))
    assert np.allclose(e.factor(1), [0.6, 1.0]) and np.allclose(e.factor(50), [0.6, 1.0])
    off, gone = run(), run(effect_exit_pct=100, effect_erosion_household='on')
    assert gone.run['tax'][0].sum() < 0.01 * off.run['tax'][0].sum() and gone.run['wbase'][0].sum() < 0.01 * off.run['wbase'][0].sum()

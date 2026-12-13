"""Brief 391c: the fund cap in GDP terms (lever fund_cap_gdp) and its use with the proactive council: the setting, the ceiling g x GDP by hand, the identity with a cap above L, and a council reversal year skipping the release."""
import numpy as np
import pytest

from model_v3.core import replacement as rp, waterfall as wf
from test_council import BASE, T, make

one = lambda v: np.array(v, float)[:, None]
GDP = np.full((T, 1), 1000.0)


def go(g=None, hook=None, rec=120.0, ref=20.0, r=0.0, **cfg):
    rec, ref = np.full((T, 1), rec), np.full((T, 1), ref)
    fc = dict(fund_cap=dict(multiple=g, use='replace', gdp=True)) if g is not None else {}
    return wf.waterfall_fund(rec, ref, np.full_like(rec, r), gdp=GDP, cfg=dict(cap=False, **fc, **cfg), hook=hook, A=np.full_like(rec, 40.0), S0=120.0, L0=120.0)


def test_the_setting_and_its_refusals():
    assert wf.cap_setting({}) is None and wf.cap_setting(dict(fund_cap_gdp='off')) is None
    assert wf.cap_setting(dict(fund_cap_gdp=0.5)) == dict(multiple=0.5, use='replace', gdp=True)
    assert wf.cap_setting(dict(fund_cap=2)) == dict(multiple=2.0, use='replace')           # the L* form's dict is as before
    for bad in (dict(fund_cap_gdp=0), dict(fund_cap_gdp=-1), dict(fund_cap_gdp=True), dict(fund_cap_gdp='2'), dict(fund_cap_gdp=1, fund_cap=2)):
        with pytest.raises(ValueError, match='fund_cap'):
            wf.cap_setting(bad)
    with pytest.raises(ValueError, match='needs gdp'):
        wf.waterfall_fund(one([0.0]), one([0.0]), one([0.0]), cfg=dict(cap=False, fund_cap=dict(multiple=1.0, use='rebate', gdp=True)), A=one([4.0]), S0=12.0, L0=100.0)


def test_the_release_is_what_is_above_g_times_gdp_by_hand():
    f = wf.waterfall_fund(one([0.0]), one([0.0]), one([0.0]), gdp=one([10.0]), cfg=dict(cap=False, fund_cap=dict(multiple=3.0, use='rebate', gdp=True)), A=one([4.0]), S0=12.0, L0=100.0)
    assert f['rebate'][0, 0] == pytest.approx(70.0) and f['L'][0, 0] == pytest.approx(30.0) and f['cap_bound_year'][0] == 1 and f['cap_skipped'][0, 0] == 0.0


def test_a_cap_above_L_changes_nothing_with_the_council_on_and_off():
    for hook in (lambda: make(), lambda: rp.Replacement(BASE, GDP, dict(x=0.1, extra='E0', n_one=6)), lambda: rp.Replacement(BASE, GDP, dict(x=0.1, extra='E0', n_one=6, council=dict(watch=True)))):
        a, b = go(None, hook()), go(1e9, hook())
        assert all(np.array_equal(a[k], b[k]) for k in a if isinstance(a[k], np.ndarray) and a[k].dtype != object)
        assert b['cap_cut'].sum() == 0 and b['cap_skipped'].sum() == 0 and b['cap_bound_year'][0] == 0


def test_a_binding_cap_with_the_council_adds_cuts_and_a_reversal_year_skips_it():
    h = make()
    f = go(0.05, h, rec=60.0, ref=20.0, r=0.3)                                              # L is held near 50 (5% of GDP) and regrows 30% a year: the release binds, and in the years the runway is short the council reverses
    cut, skip = f['cap_cut'][:, 0], f['cap_skipped'][:, 0]
    assert cut.sum() > 0 and skip.sum() > 0 and not (cut > 0)[skip > 0].any()                  # a skipped year releases nothing
    assert (np.asarray(h.REINST)[:, 0][skip > 0] > 0).all()                                    # and every skipped year is a reinstatement year
    g = go(0.05, make(), rec=60.0, ref=20.0, r=0.3)
    assert np.array_equal(f['L'], g['L'])                                                      # deterministic
    with pytest.raises(ValueError, match='fund_cap'):                                           # the L* form stays refused with the council
        wf.waterfall_fund(one([120.0] * 3), one([20.0] * 3), one([0.0] * 3), cfg=dict(cap=False, fund_cap=dict(multiple=2.0, use='replace')), hook=make(), A=one([40.0] * 3), S0=120.0, L0=120.0)

"""Brief 426c: the fund-size terms (core/fund_size.py). The setting is None off and refuses bad values; the four terms add to the target; the stress rises with confidence and horizon."""
import numpy as np
import pytest

from model_v3.core import fund_size as fz, waterfall as wf


def test_setting_off_is_none_and_bad_values_are_refused():
    assert fz.setting({}) is None and fz.setting(dict(fund_size_rule='off', commit_share=7)) is None
    assert fz.setting(dict(fund_size_rule='on', commit_basis='full')) == dict(n=20.0, h=1, share=0.5, basis='full')
    for bad in (dict(fund_size_rule='yes'), dict(fund_size_rule='on'), dict(fund_size_rule='on', commit_basis='both'), dict(fund_size_rule='on', commit_basis='full', fund_size_confidence=1), dict(fund_size_rule='on', commit_basis='full', fund_size_horizon=0),
                dict(fund_size_rule='on', commit_basis='full', fund_size_horizon=1.5), dict(fund_size_rule='on', commit_basis='full', commit_share=1.2), dict(fund_size_rule='on', commit_basis='full', commit_share=True)):
        with pytest.raises(ValueError, match='fund_size'):
            fz.setting(bad)


def draws(T=12, P=2000, seed=3):
    g = np.random.default_rng(seed)
    return g.normal(0.03, 0.15, (T, P)), np.abs(g.normal(1.0, 0.4, (T, P))), np.ones((T, P)) * np.linspace(100, 130, T)[:, None]


def test_stress_rises_with_confidence_and_horizon():
    r, ref, gdp = draws()
    lam6, sh6, _ = fz.stress(r, ref, gdp, 6, 1)
    lam200, sh200, _ = fz.stress(r, ref, gdp, 200, 1)
    lam200h5, _, _ = fz.stress(r, ref, gdp, 200, 5)
    assert (lam200[:-5] > lam6[:-5]).all() and (sh200[:-5] > sh6[:-5]).all() and (lam200h5[:-5] > lam200[:-5]).all()
    assert (lam200 <= fz.LAM_MAX).all() and (fz.stress(r, ref, gdp, 20, 2)[2] >= fz.RG_MIN).all()


def test_the_terms_add_to_the_target_and_each_term_is_what_it_says():
    ref, unpaid, cost, planned, D, take, gdp = (np.array([v]) for v in (10.0, 1.0, 2.0, 3.0, 8.0, 5.0, 100.0))
    t = fz.terms(ref, unpaid, cost, planned, D, take, gdp, 0.2, 0.05, 0.02, 0.5)
    assert t['a'][0] == fz.SETTLE * 10.0 + 1.0 and t['b'][0] == (1 + fz.BUFFER) * 15.0 and t['d'][0] == pytest.approx(3.0 / 0.02)
    assert t['T'][0] == pytest.approx((t['a'][0] + t['b'][0] + 5.0 + 0.5 * t['d'][0]) / 0.8)
    assert t['a'][0] + t['b'][0] + t['c'][0] + 0.5 * t['d'][0] == pytest.approx(t['T'][0])
    assert fz.terms(ref, unpaid, cost, planned, D, take + 50, gdp, 0.2, 0.05, 0.02, 1.0)['d'][0] == 0.0         # receipts above D: nothing to commit


one = lambda v: np.array(v, float)[:, None]
SIZE = dict(n=20.0, h=1, share=0.0, basis='as_built')


def go(fund_cap=None, T=6, rec=30.0, ref=20.0, r=0.1, S0=50.0, L0=400.0):
    ones = np.ones((T, 1))
    return wf.waterfall_fund(ones * rec, ones * ref, ones * r, gdp=ones * 1000.0, cfg=dict(cap=False, **({} if fund_cap is None else dict(fund_cap=fund_cap))), A=ones * 40.0, S0=S0, L0=L0)


def test_cap_setting_takes_the_rule_and_refuses_a_second_cap():
    assert wf.cap_setting({}) is None
    assert wf.cap_setting(dict(fund_size_rule='on', commit_basis='full', fund_size_horizon=3)) == dict(multiple=1.0, use='replace', size=dict(n=20.0, h=3, share=0.5, basis='full'))
    assert wf.cap_setting(dict(fund_size_rule='on', commit_basis='full', cap_release='rebate'))['use'] == 'rebate'
    for second in (dict(fund_cap=2), dict(fund_cap_gdp=3)):
        with pytest.raises(ValueError, match='forms of one cap'):
            wf.cap_setting(dict(fund_size_rule='on', commit_basis='full', **second))


def test_the_rule_releases_what_is_above_the_target_and_off_changes_nothing():
    base = go()
    assert go(None)['L'].tolist() == base['L'].tolist()
    f = go(dict(multiple=1.0, use='rebate', size=SIZE))
    assert (f['rebate'] > 0).any() and f['L'][-1, 0] < base['L'][-1, 0] / 2 and f['size_T'][-1, 0] > 0
    assert np.allclose(f['size_a'] + f['size_b'] + f['size_c'] + f['size_d'], f['size_T'])
    assert (f['L'][:, 0] <= np.maximum(f['size_T'][:, 0] - f['S'][:, 0], f['L_target'][:, 0]) + 1e-9).all()      # L is held at T less S or its own target L*, whichever is more (S, the short reserve, keeps its own target)
    tight = go(dict(multiple=1.0, use='rebate', size=dict(n=200.0, h=5, share=1.0, basis='as_built')))
    assert tight['rebate'].sum() <= f['rebate'].sum()                                          # more capital, a higher target, less released


class Plan:
    """A stand-in council hook: a planned step of 6 and a full schedule of 500 (pounds)."""
    delta = 6.0
    full_demand = staticmethod(lambda t: np.array([500.0]))


def test_the_bases_differ_as_stated():
    def ceil(basis, council):
        h = fz.hook(dict(size=dict(n=20.0, h=1, share=1.0, basis=basis)), *draws(4, 1), T=4, P=1)
        y = type('Y', (), dict(U=np.zeros(1), Uo=np.zeros(1), cost=np.ones(1), planned=np.zeros(1), D=np.array([10.0]), rec=np.zeros((4, 1)), S=np.zeros(1), Lt=np.zeros(1), council=council))()
        return float(h(0, y)['ceil'][0])
    none = type('N', (), {})()
    asb, inc, full = ceil('as_built', none), ceil('incremental', Plan()), ceil('full', Plan())
    assert ceil('incremental', none) == asb and inc > asb and full > inc                      # the guard adds the next step's commitment; the full base counts the whole schedule from launch
    assert ceil('full', none) == asb                                                           # no council: no schedule, D stands

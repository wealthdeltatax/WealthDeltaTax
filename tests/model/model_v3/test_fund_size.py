"""Brief 426c: the fund-size terms (core/fund_size.py). The setting is None off and refuses bad values; the four terms add to the target; the stress rises with confidence and horizon."""
import numpy as np
import pytest

from model_v3.core import fund_size as fz


def test_setting_off_is_none_and_bad_values_are_refused():
    assert fz.setting({}) is None and fz.setting(dict(fund_size_rule='off', commit_share=7)) is None
    assert fz.setting(dict(fund_size_rule='on')) == dict(n=20.0, h=1, share=0.5)
    for bad in (dict(fund_size_rule='yes'), dict(fund_size_rule='on', fund_size_confidence=1), dict(fund_size_rule='on', fund_size_horizon=0), dict(fund_size_rule='on', fund_size_horizon=1.5),
                dict(fund_size_rule='on', commit_share=1.2), dict(fund_size_rule='on', commit_share=True)):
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

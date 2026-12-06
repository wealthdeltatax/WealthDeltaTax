"""Tests of core/levy.py (brief 284c, model-specs/corporate-levy.md): the rule by hand, the loss year, the two ends of the inside share, the wiring into revenue."""
import numpy as np
import pytest

from model_v3.core import levy as lv
from model_v3.core import revenue as rv
from test_revenue import make_env, paths   # noqa: E402  (the same pack, register and paths as the revenue tests)
from model_v3.core import pack as pk
from pathlib import Path

ROOT = Path(__file__).parents[3]
G = np.array([[0.10, -0.05], [-0.02, 0.0], [0.20, 0.04]])      # (T = 3, P = 2) real returns: gains, a loss, an exact zero
GG = np.full((3, 2), 0.02)
CFG = dict(tau=0.04)
TH = {'I-D7e': 84.1, 'I-D7f': 30.0, 'I-D7a': 2.82}


def test_L1_hand_case_gross_credit_and_net():
    o = lv.lines(CFG, TH, G, GG)
    gross = 100 * 0.04 * 0.841 * 0.10 / 1.02
    assert o['gross'][0, 0] == pytest.approx(gross, rel=1e-14) and o['credit'][0, 0] == pytest.approx(0.3 * gross, rel=1e-14) and o['net'][0, 0] == pytest.approx(0.7 * gross, rel=1e-14)
    assert np.allclose(o['gross'], o['credit'] + o['net'], rtol=0, atol=1e-15)


def test_L2_a_loss_year_and_a_zero_return_are_exactly_zero():
    o = lv.lines(CFG, TH, G, GG)
    for k in o:
        assert (o[k][G <= 0.0] == 0.0).all() and (o[k][G > 0.0] > 0.0).all()


def test_L3_inside_share_one_gives_no_receipt_and_zero_gives_the_gross():
    one, zero = lv.lines(CFG, {**TH, 'I-D7f': 100.0}, G, GG), lv.lines(CFG, {**TH, 'I-D7f': 0.0}, G, GG)
    assert (one['net'] == 0.0).all() and np.array_equal(zero['net'], zero['gross']) and (zero['credit'] == 0.0).all() and np.array_equal(one['gross'], zero['gross'])


def test_L4_anchored_keeps_the_ratio_and_compounding_moves_it_with_the_year_before():
    a, c = lv.lines(CFG, TH, G, GG), lv.lines({**CFG, 'mc': 'compound'}, TH, G, GG)
    assert np.array_equal(a['gross'][0], c['gross'][0])                                   # year 1 reads m_0 in both
    m1 = 0.841 * (1.10 / 1.02)
    assert c['gross'][2, 0] == pytest.approx(100 * 0.04 * (m1 * 0.98 / 1.02) * 0.20 / 1.02, rel=1e-14)               # year 3: m_2 = m_0 (1.10 / 1.02) (0.98 / 1.02)
    with pytest.raises(ValueError):
        lv.lines({**CFG, 'mc': 'drift'}, TH, G, GG)


def test_L5_setting_reads_the_lever_and_refuses_what_it_cannot_run():
    ax = {'tau_0': [0.04]}
    assert lv.setting({'axes': ax}) is None and lv.setting({'corporate_levy': 'constant', 'axes': ax}) is None
    assert lv.setting({'corporate_levy': 'credited', 'axes': ax}) == dict(tau=0.04)
    with pytest.raises(ValueError):
        lv.setting({'corporate_levy': 'credited', 'axes': {'tau_0': [0.04, 0.05]}})
    with pytest.raises(ValueError):
        lv.setting({'corporate_levy': 'gross', 'axes': ax})
    assert lv.net(None, TH, G, GG) == 2.82


def test_L6_revenue_takes_the_net_into_m1b_and_the_fund_and_the_memo_adds_nothing():
    env = make_env(pk.load_pack(ROOT / 'data' / 'country-packs' / 'GBR'), pk.load_register(ROOT / 'data' / 'input-register' / 'inputs.json'))
    g, gg = paths(env, 6)
    run = rv.run_lines(env['b'], env['rate'], g, gg, env['c'])
    f = lambda levy: rv.revenue(run, env['gdp0'], levy, env['rec'], g, env['exp'], env['c'])
    o = lv.lines(CFG, TH, g, gg)
    cred, const = f(o), f(2.82)
    assert np.array_equal(cred['M1b'], o['net']) and np.allclose(cred['M1'], cred['M1a'] + cred['M1b'] + cred['M1c'] - cred['M1d'], atol=1e-12)
    assert np.allclose(cred['levy_gross'], cred['levy_credit'] + cred['M1b'], atol=1e-12) and 'levy_gross' not in const
    same = f(dict(net=o['net'], gross=2 * o['gross'], credit=o['credit'] + o['gross']))      # the memo lines change, the net does not
    assert np.array_equal(same['M1'], cred['M1']) and np.array_equal(same['fund']['S'], cred['fund']['S'])
    assert (cred['M1b'][g <= 0.0] == 0.0).all() and np.array_equal(f(dict(net=2.82))['fund']['S'], const['fund']['S'])

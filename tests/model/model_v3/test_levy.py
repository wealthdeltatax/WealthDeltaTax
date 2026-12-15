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


TT = {**TH, 'I-D7g': 15.0, 'I-D7h': 2.0, 'I-D7i': 50.0, 'I-D7j': 41.2}     # 293c: the tranche rows (tau_f 15%, tau_h 30%, half the foreign holdings attributed, n 41.2%)
TR = dict(tau=0.04, kind='tranche', tau_m=0.9)


def test_T1_special_cases_equal_credited_and_n_one_gives_no_receipt():
    cr0 = lv.lines(CFG, {**TH, 'I-D7f': 0.0}, G, GG)
    t0 = lv.lines(TR, {**TT, 'I-D7j': 0.0, 'I-D7i': 0.0, 'I-D7g': 4.0, 'I-D7h': 1.0}, G, GG)         # n 0, a 0, tau_h = tau_0: credited at s_in 0, bit for bit
    assert all(np.array_equal(t0[k], cr0[k]) for k in cr0)
    t1 = lv.lines(TR, {**TT, 'I-D7j': 100.0}, G, GG)
    assert (t1['net'] == 0.0).all() and np.array_equal(t1['credit'], cr0['gross']) and np.array_equal(t1['gross'], cr0['gross'])
    eq = lv.lines(TR, {**TT, 'I-D7g': 4.0, 'I-D7h': 1.0, 'I-D7j': 30.0}, G, GG)                      # tau_f = tau_h = tau_0 and n = s_in: credited at s_in 30
    cr = lv.lines(CFG, TH, G, GG)
    assert all(np.allclose(eq[k], cr[k], rtol=1e-13, atol=0) for k in cr)


def test_T2_hand_case_and_the_blend():
    o, u = lv.lines(TR, TT, G, GG), 100 * 0.841 * 0.10 / 1.02
    net, cred = 0.588 * (0.5 * 0.15 + 0.5 * 0.30) * u, 0.412 * 0.04 * u
    assert o['net'][0, 0] == pytest.approx(net, rel=1e-13) and o['credit'][0, 0] == pytest.approx(cred, rel=1e-13) and o['gross'][0, 0] == pytest.approx(net + cred, rel=1e-13)
    assert o['gross'][0, 0] / u == pytest.approx(0.412 * 0.04 + 0.588 * 0.225, rel=1e-13)           # tau_prov is the blend, an output
    for k in o:
        assert (o[k][G <= 0.0] == 0.0).all()


def test_T3_the_run_sees_only_K_equal_K_equal_net_and_different_memo():
    k = 0.588 * 0.2 * 84.1                                                                            # n 41.2, a 0, tau_h 20%, m 84.1
    A = lv.lines(TR, {**TT, 'I-D7i': 0.0, 'I-D7g': 10.0, 'I-D7h': 2.0}, G, GG)
    B = lv.lines(TR, {**TT, 'I-D7j': 0.0, 'I-D7i': 100.0, 'I-D7e': 63.6, 'I-D7g': k / 63.6 * 100.0, 'I-D7h': 1.0}, G, GG)
    assert np.allclose(A['net'], B['net'], rtol=1e-13, atol=0) and not np.allclose(A['gross'], B['gross'])


def test_T4_refusals_and_the_setting():
    for bad in ({'I-D7g': 50.0, 'I-D7h': 2.0}, {'I-D7j': 101.0}, {'I-D7i': -1.0}, {'I-D7h': 0.5}):
        with pytest.raises(ValueError):
            lv.lines(TR, {**TT, **bad}, G, GG)
    ax = {'tau_0': [0.04], 'tau_m': [0.5, 0.7, 0.9]}
    assert lv.setting({'corporate_levy': 'tranche', 'axes': ax}) == TR and lv.setting({'corporate_levy': 'credited', 'axes': ax}) == dict(tau=0.04)


def test_T5_revenue_takes_the_tranche_net():
    env = make_env(pk.load_pack(ROOT / 'data' / 'country-packs' / 'GBR'), pk.load_register(ROOT / 'data' / 'input-register' / 'inputs.json'))
    g, gg = paths(env, 6)
    run, o = rv.run_lines(env['b'], env['rate'], g, gg, env['c']), lv.lines(TR, TT, g, gg)
    r = rv.revenue(run, env['gdp0'], o, env['rec'], g, env['exp'], env['c'])
    assert np.array_equal(r['M1b'], o['net']) and np.allclose(r['levy_gross'], r['levy_credit'] + r['M1b'], atol=1e-12)



# ---- brief 301c: the phase-in (model-specs/corporate-levy.md, Phase-in)
AXP = {'tau_0': [0.04], 'tau_m': [0.5, 0.7, 0.9]}


def _lv(**kw):
    return {'corporate_levy': 'tranche', 'axes': AXP, **kw}


def test_P1_fixed_is_todays_bit_for_bit_and_ramp_P0_equals_fixed():
    base = lv.setting(_lv())
    assert base == TR and lv.setting(_lv(levy_phase='fixed')) == base and lv.setting(_lv(levy_phase='fixed', levy_phase_years=10)) == base
    assert lv.setting(_lv(levy_phase='ramp', levy_phase_years=0)) == base and 'phase_years' not in base
    a, b = lv.lines(base, TT, G, GG), lv.lines(lv.setting(_lv(levy_phase='ramp', levy_phase_years=0)), TT, G, GG)
    for k in a:
        assert np.array_equal(a[k], b[k])
    cr = lv.setting({'corporate_levy': 'credited', 'axes': AXP, 'levy_phase': 'ramp', 'levy_phase_years': 0})
    assert cr == dict(tau=0.04) and lv.setting({'corporate_levy': 'constant', 'levy_phase': 'ramp', 'levy_phase_years': 0}) is None


def test_P2_ramp_hand_case_min_t_over_P_on_every_line():
    g = np.full((6, 2), 0.10)
    g[2, 1] = -0.1                                                  # a loss year stays zero under the ramp
    gg = np.full((6, 2), 0.02)
    full = lv.lines(TR, TT, g, gg)
    for cfg in (lv.setting(_lv(levy_phase='ramp', levy_phase_years=4)), {**dict(tau=0.04), 'phase_years': 4}):
        full = lv.lines({k: v for k, v in cfg.items() if k != 'phase_years'}, TT, g, gg)
        o = lv.lines(cfg, TT, g, gg)
        s = np.array([0.25, 0.5, 0.75, 1.0, 1.0, 1.0])[:, None]
        for k in o:
            assert np.allclose(o[k], full[k] * s, rtol=1e-14, atol=0)
        assert o['net'][2, 1] == 0.0 and np.allclose(o['gross'], o['credit'] + o['net'], atol=1e-15)


def test_P3_refusals():
    with pytest.raises(ValueError, match='effect_debt_pct'):
        lv.setting(_lv(levy_phase='with_retirement', effect_debt_pct=0.3))
    with pytest.raises(ValueError):
        lv.setting({'corporate_levy': 'constant', 'axes': AXP, 'levy_phase': 'ramp', 'levy_phase_years': 10})
    for bad in ({'levy_phase': 'slow'}, {'levy_phase': 'ramp', 'levy_phase_years': -1}, {'levy_phase': 'ramp', 'levy_phase_years': 2.5}):
        with pytest.raises(ValueError):
            lv.setting(_lv(**bad))

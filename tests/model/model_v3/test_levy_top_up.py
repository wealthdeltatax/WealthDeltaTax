"""Tests of `levy_top_up` (brief 412c, model-specs/corporate-levy.md, Temporary top-up): off adds nothing, a trigger never met gives today's numbers (to rounding), the level by hand, the receipt by hand, the wiring through revenue."""
import numpy as np
import pytest

from model_v3.core import levy as lv
from model_v3.core import revenue as rv

T, P = 30, 4
AXP = {'tau_0': [0.04], 'tau_m': [0.7, 0.9]}
TH = {'I-D7e': 84.1, 'I-D7g': 15.0, 'I-D7h': 2.0, 'I-D7i': 50.0, 'I-D7j': 41.2, 'I-D7a': 2.82}


def _lever(**kw):
    return {'corporate_levy': 'tranche', 'axes': AXP, **kw}


def test_U1_off_is_today_and_bad_settings_are_refused():
    assert lv.setting(_lever()) == lv.setting(_lever(levy_top_up='off')) and 'topup' not in lv.setting(_lever())
    assert lv.setting(_lever(levy_top_up={}))['topup'] == lv.TOP_UP
    for bad in ({'step': 0}, {'ceiling': 0.95}, {'dwell': -1}, {'trigger': -1}, {'tau_f': 1}, {'x': 1}):
        with pytest.raises(ValueError):
            lv.setting(_lever(levy_top_up=bad))
    with pytest.raises(ValueError):
        lv.setting({'corporate_levy': 'credited', 'axes': AXP, 'levy_top_up': {}})


def test_U2_the_level_by_hand_and_the_receipt_acts_through_K():
    top = lv.TopUp({**lv.TOP_UP, 'step': 0.25, 'ceiling': 0.7, 'dwell': 1, 'trigger': 0.5}, np.full((8, 1), 2.0), TH)
    short = [0.0, 1.0, 1.0, 1.0, 0.5, 0.0, 1.0, 0.0]          # tau_h 0.3: k_max 2 (0.55, then the ceiling 0.7)
    got = [top.year(t, np.array([s]))[0] for t, s in enumerate(short)]
    assert top.LEVEL[:, 0].tolist() == [0, 1, 2, 2, 2, 0, 1, 1]
    per = 2.0 * (1 - 0.412) * 0.5                             # unit x f x (1 - a)
    assert np.allclose(got, [per * d for d in (0, 0.25, 0.4, 0.4, 0.4, 0, 0.25, 0.25)], rtol=0, atol=1e-12)
    both = lv.TopUp({**lv.TOP_UP, 'step': 0.1, 'tau_f': True}, np.full((1, 1), 2.0), TH).year(0, np.array([1.0]))
    assert both[0] == pytest.approx(2.0 * (1 - 0.412) * (0.5 * 0.1 + 0.5 * 0.1))


def _run(levy, share=0.3):
    z, one = np.zeros((T, P)), np.ones((T, P))
    rng = np.random.default_rng(412)
    run = dict(tax=np.full((T, P), 5.0), refund=-rng.uniform(0, 60, (T, P)) * share, death_tax=z, heir=z, death_B=z, death_D=z, payers=z, entries=z, exits=z, fall_through=z, gdp_index=one, adults_k=one)
    g = rng.normal(0.02, 0.2, (T, P))
    return rv.revenue(run, 1000.0, levy(g), {'x': 1.0}, g, 0.0, 0.0, waterfall={}), g


def _levy(**top):
    cfg = lv.setting(_lever(**({'levy_top_up': top} if top else {})))
    return lambda g: lv.net(cfg, TH, g, np.full((T, P), 0.015))


def test_U3_a_trigger_never_met_changes_nothing_and_a_met_one_adds_to_M1b():
    base, _ = _run(_levy())
    never, _ = _run(_levy(trigger=1e9))
    for k in ('M1b', 'levy_gross', 'levy_credit'):
        assert np.array_equal(never[k], base[k]), k
    for a, b in ((never['M1'], base['M1']), (never['fund']['S'], base['fund']['S'])):          # the levy joins the receipts inside the year loop: the last bits can differ
        assert np.allclose(a, b, rtol=1e-12, atol=1e-9)
    assert (never['levy_topup'] == 0).all()
    on, g = _run(_levy(step=0.2))
    short = 100.0 * (on['fund']['unmet'] + on['fund']['unpaid']) / on['gdp']
    assert short.max() > 0 and on['levy_topup'].max() > 0 and (on['levy_topup'][0] == 0).all()
    assert np.array_equal(on['M1b'], base['M1b'] + on['levy_topup']) and np.array_equal(on['levy_credit'], base['levy_credit'])
    assert (on['levy_topup'][g <= 0] == 0).all()                                        # a loss year pays nothing
    assert ((on['levy_topup_level'][1:] > 0) == (short[:-1] > 0)).all()                 # dwell 0: up only in the year after a shortfall

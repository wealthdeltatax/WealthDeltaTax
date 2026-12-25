"""503c: top spending and gifts (runner/transfers.py)."""
import numpy as np
import pytest

from model_v3.runner import transfers as tx

GIFT = dict(share=10, to=9, every='once', wealth=10.0)


def q(n, gain):
    return dict(property=np.full(n, 6.0), net_financial=np.full(n, 3.0), physical=np.full(n, 1.0), pension=np.full(n, 2.0), debt=np.zeros(n), _gain=np.full(n, gain))


def total(x):
    return sum(x[k] for k in (*tx.CLASSES, 'pension'))


def test_off_and_refusals():
    assert tx.setting({}) is None and tx.setting(dict(top_spending='off', top_gift='off')) is None and tx.split('b', None) == ('b', None) and tx.hooked('a', 'b', None) == 'a'
    for bad in (dict(top_spending={'return': 2}), dict(top_gift=dict(GIFT, every='daily')), dict(top_spending={'return': 1}, top_gift=GIFT)):
        with pytest.raises(ValueError):
            tx.setting(bad)


def test_spending_takes_the_gain_and_the_capital_from_the_top_lines_only():
    plan = dict(spend=(0.5, 0.02), gift=None, top=[1], pairs=[])
    q1, net = tx.move(q(4, 1.0), plan, 2, 5)
    assert np.allclose(net, [0, -0.74, 0, -0.74]) and np.allclose(total(q1) - 12.0, net) and np.allclose(q1['pension'], 2.0)
    assert np.allclose(tx.move(q(2, -1.0), plan, 2, 5)[1], [0, -0.24])                # a loss year: only the capital part


def test_a_gift_moves_wealth_to_the_recipients_line_and_conserves_it():
    plan = dict(tx.setting(dict(top_gift=GIFT)), top=[], pairs=[(1, 0)])              # line 1 gives to line 0, nine recipients a donor adult
    q1, net = tx.move(q(4, 0.0), plan, 2, 1)
    assert np.allclose(net, [1.2 / 9, -1.2, 1.2 / 9, -1.2]) and np.allclose(total(q1) - 12.0, net) and np.allclose(net[1] + 9 * net[0], 0.0)
    assert np.allclose(tx.move(q(4, 0.0), plan, 2, 2)[1], 0.0)                       # once: nothing after year 1
    yearly = dict(plan, gift=dict(plan['gift'], every='yearly'))
    assert np.allclose(tx.move(q(4, 0.0), yearly, 2, 2)[1], net)


@pytest.mark.parametrize('wealth,host', [(0.3, 'D8'), (10.0, 'D10b')])
def test_the_carved_lines_keep_adults_and_wealth(wealth, host):
    from model_v3.core import base as bs, pack as pk
    from pathlib import Path
    root = Path(__file__).resolve().parents[3]
    b0 = bs.build_base(pk.load_pack(root / 'data' / 'country-packs' / 'GBR'), pk.load_register(root / 'data' / 'input-register' / 'inputs.json'), 0.5)
    b, plan = tx.split(b0, tx.setting(dict(top_gift=dict(GIFT, wealth=wealth))))
    assert len(b.labels) == len(b0.labels) + 3 and len(plan['pairs']) == 3
    assert np.isclose(b.adults_k.sum(), b0.adults_k.sum()) and np.isclose(b.wealth_bn.sum(), b0.wealth_bn.sum()) and np.isclose(b.weights.sum(), 1.0)
    for d, r in plan['pairs']:
        assert b.labels[d].startswith('RL') and b.labels[r] == host and np.isclose(b.wealth[r], wealth) and np.isclose(b.adults_k[r], 9 * b.adults_k[d])
    assert np.allclose(sum(b.V0.values()), b.wealth)

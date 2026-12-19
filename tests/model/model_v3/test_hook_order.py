"""Brief 420c: the waterfall's lever hooks. They run in the stated order (waterfall.ORDER), each at its stated point of the year, and a lever that is off registers none."""
import numpy as np

from model_v3.core import waterfall as wf

ON = dict(cpl=dict(), own_A=True, d={}, lb=None, rsz=dict(base=1.0, floor=0.0, q=1.0), pdn=dict(q=0.1, how='held', rate=2.0, stock=80.0), fcap=dict(multiple=1.0, use='replace', size=dict(n=20.0, h=1, share=0.5, basis='full')))
ARR = dict(r=np.full((3, 4), 0.02), ref=np.ones((3, 4)), gdp=np.full((3, 4), 100.0))


def names(**kw):
    return [h.name for h in wf.year_hooks(**{**ON, **kw}, **ARR, T=3, P=4)]


def test_the_hooks_run_in_the_stated_order():
    assert names() == [n for n in wf.ORDER if n != 'fund_gap']                      # the size rule and the gap rule are two forms of one cap: one of them is on
    assert [h.at for h in wf.year_hooks(**ON, **ARR, T=3, P=4)] == ['open', 'open', 'open', 'release', 'release']


def test_a_lever_that_is_off_registers_no_hook_and_the_order_of_the_rest_stays():
    assert names(cpl=None, rsz=None, pdn=None, fcap=None) == []
    assert names(cpl=None, rsz=None, pdn=None, fcap=dict(multiple=2.0, use='replace')) == ['fund_cap']
    assert names(fcap=dict(multiple=1.0, use='replace', gap=dict(margin=0.0, p='r_minus_g', k=3, start=0, ahead=0)), cpl=None, rsz=None, pdn=None) == ['fund_gap', 'fund_cap']
    assert names(rsz=None) == ['couple', 'paydown', 'fund_size', 'fund_cap']
    assert names(cpl=None, fcap=None) == ['return_size', 'paydown']


def test_the_hooks_change_the_year_in_the_order_given():
    class Y:
        S, L, earned = 1.0, 1.0, 0.1
    y = Y()
    seen = []
    mk = lambda n: type('H', (), dict(name=n, at='open', __call__=lambda self, t, y: (seen.append(n), dict(earned=y.earned + 1.0))[1]))()
    wf.run_hooks([mk('a'), mk('b')], 'open', 0, y)
    assert seen == ['a', 'b'] and y.earned == 2.1
    wf.run_hooks([mk('c')], 'release', 0, y)
    assert seen == ['a', 'b']

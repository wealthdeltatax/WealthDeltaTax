"""Brief 420c: the waterfall's lever hooks. They run in the stated order (waterfall.ORDER), each at its stated point of the year, and a lever that is off registers none."""
from model_v3.core import waterfall as wf

ON = dict(cpl=dict(), own_A=True, d={}, lb=None, rsz=dict(base=1.0, floor=0.0, q=1.0), pdn=dict(q=0.1, how='held', rate=2.0, stock=80.0), fcap=dict(multiple=2.0, use='replace'))


def names(**kw):
    return [h.name for h in wf.year_hooks(**{**ON, **kw}, r=None, gdp=None, T=3, P=1)]


def test_the_hooks_run_in_the_stated_order():
    assert names() == list(wf.ORDER)
    assert [h.at for h in wf.year_hooks(**ON, r=None, gdp=None, T=3, P=1)] == ['open', 'open', 'open', 'release']


def test_a_lever_that_is_off_registers_no_hook_and_the_order_of_the_rest_stays():
    assert names(cpl=None, rsz=None, pdn=None, fcap=None) == []
    assert names(rsz=None) == ['couple', 'paydown', 'fund_cap']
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

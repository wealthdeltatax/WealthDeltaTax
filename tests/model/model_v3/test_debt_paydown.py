"""Brief 410c: the lever debt_paydown_share. Off changes nothing; on, the opening reserves retire debt and the interest saved is cash; `moved` takes the retired share out of the earning reserves, `held` does not."""
from dataclasses import replace

import numpy as np
import pytest

from model_v3.core import waterfall as wf
from model_v3.runner import fund_switches as fs, runner as R
from test_effects import GD, P2, SPEC
from test_runner import ctx, lv, out, tier1  # noqa: F401  (the fixtures)

col = lambda v: np.array(v, float)[:, None]
ON = lambda q=0.25, how='moved', i=2.0, b=85.0: wf.paydown_setting(dict(debt_paydown_share=q, debt_paydown_fund=how, debt_real_rate_pct=i, debt_stock_gdp_pct=b))


def run(pay=None, gdp=100.0, T=3):
    cfg = dict(cap=False, **({'paydown': pay} if pay else {}))
    return wf.waterfall_fund(col([3.0] * T), col([1.0] * T), col([0.05] * T), gdp=col([gdp] * T), cfg=cfg, S0=2.0, L0=2.0)


def test_off_is_none_without_reading_the_constants_and_bad_values_are_refused():
    assert wf.paydown_setting({}) is None and wf.paydown_setting(dict(debt_paydown_share=0, debt_paydown_fund='nonsense')) is None
    for bad in (dict(q=0.6), dict(q=-0.1), dict(q=True), dict(how='spent'), dict(i=-1.0), dict(b=0.0)):
        with pytest.raises(ValueError, match='debt_paydown'):
            ON(**bad)


def test_the_cash_and_the_return_of_the_first_year():
    off, moved, held = run(), run(ON()), run(ON(how='held'))
    assert 'interest_saved' not in off
    assert np.isclose(moved['debt_retired'][0, 0], 1.0) and np.isclose(moved['interest_saved'][0, 0], 0.02)     # a quarter of the opening 4, at 2%
    assert np.isclose(held['stock'][0, 0] - off['stock'][0, 0], 0.02)                                          # held: today plus the interest
    assert np.isclose(moved['stock'][0, 0] - off['stock'][0, 0], 0.02 - 0.05 * 1.0)                            # moved: less the return on the retired pound
    assert (moved['stock'] < off['stock']).all() and (held['stock'] > off['stock']).all()                      # the return is above the debt rate


def test_the_debt_stock_caps_the_amount_retired():
    r = run(ON(q=0.5), gdp=1.0)
    assert np.allclose(r['debt_retired'], 0.85)


def test_off_is_today_byte_for_byte_and_on_needs_the_waterfall(ctx):               # noqa: F811
    g = np.full((100, 6), 0.05)
    c = replace(ctx, fund=fs.setting('waterfall', P2, {'I-D8s': 0}))
    base, off, on = (R.core_run(replace(c, paydown=x), c.centre, SPEC, g, GD, full=True).r['fund'] for x in (c.paydown, wf.paydown_setting(dict(debt_paydown_share=0)), ON()))
    assert c.paydown is None and set(base) == set(off) and 'interest_saved' in on
    assert all(np.asarray(base[k]).tobytes() == np.asarray(off[k]).tobytes() for k in ('S', 'L', 'stock', 'rr', 'unpaid', 'D', 'unmet'))
    assert not np.allclose(base['stock'], on['stock'])
    with pytest.raises(R.RunnerError, match='debt_paydown_share'):
        R.core_run(replace(ctx, paydown=ON()), ctx.centre, SPEC, np.zeros((100, 6)), GD)

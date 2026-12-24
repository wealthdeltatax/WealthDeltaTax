"""351c: two checks fixed by a test before the headline run. (1) The `safe` return is a gross market return: `mix_return` deducts nothing and the running cost `o` is charged once, in step 3, on the assets after the year's return.
(2) The fund's outflow identity with the cap off and an extra cut: closing stock = opening x (1 + return) + receipts - every outflow, the planned and the extra draw included."""
import json
from pathlib import Path

import numpy as np
import pytest

from model_v3.core import fund_design as fd
from model_v3.core import waterfall as wf
from model_v3.runner import fund_switches as fs
from test_waterfall import Hook


def col(v):
    return np.array(v, float)[:, None]


def test_the_safe_return_is_gross_and_the_running_cost_is_charged_once():
    r, safe, share, o = col([0.05, -0.10, 0.02]), col([0.01, 0.03, 0.00]), 0.5, 50.0
    assert np.allclose(fd.mix_return(r, safe, share), 0.5 * r + 0.5 * safe)                  # the mix deducts nothing
    z = np.zeros_like(r)
    f = wf.waterfall_fund(z, z, r, cfg=dict(o=o, cap=False), safe=safe, safe_share=share, A=z, S0=0.0, L0=100.0)   # no flows, targets 0: only return and cost move the stock
    stock, expect = f['stock'][:, 0], 100.0
    for t in range(3):
        expect *= (1.0 + 0.5 * r[t, 0] + 0.5 * safe[t, 0]) * (1.0 - o / 10000.0)               # gross return, then o once
        assert stock[t] == pytest.approx(expect)
        assert f['cost_paid'][t, 0] == pytest.approx(o / 10000.0 * expect / (1.0 - o / 10000.0))
    g = wf.waterfall_fund(z, z, r, cfg=dict(o=0.0, cap=False), safe=safe, safe_share=share, A=z, S0=0.0, L0=100.0)
    assert g['cost_paid'].sum() == 0 and g['stock'][-1, 0] == pytest.approx(100.0 * np.prod(1 + 0.5 * r[:, 0] + 0.5 * safe[:, 0]))


def test_the_outflow_identity_with_the_cap_off_and_an_extra_cut_needs_the_planned_and_the_extra_draw():
    T = 4
    rec, ref, r = col([10, 9, 8, 7]), col([1, 2, 1, 3]), col([0.03, -0.04, 0.05, 0.0])
    h = Hook(D=0.5, Delta=0.0, planned=2.0, extra=3.0)
    f = wf.waterfall_fund(rec, ref, r, cfg=dict(o=20.0, cap=False), hook=h, A=np.full((T, 1), 4.0), S0=12.0, L0=12.0)
    assert not f['cap_on'] and f['extra_used'].sum() > 0
    prev = 24.0
    for t in range(T):
        out = f['paidS'][t, 0] + f['paidL'][t, 0] + f['carried_paid'][t, 0] + f['cost_paid'][t, 0] + f['repl_paid'][t, 0] + f['release'][t, 0]
        planned_paid, extra = 2.0, f['extra_used'][t, 0]                                      # the hook's planned draw is feasible here: cash first, then L (`dL_plan` is the L part only)
        assert f['stock'][t, 0] == pytest.approx(prev * (1 + r[t, 0]) + rec[t, 0] - out - planned_paid - extra)
        assert f['stock'][t, 0] != pytest.approx(prev * (1 + r[t, 0]) + rec[t, 0] - out)      # without the two draws the books do not close
        prev = f['stock'][t, 0]


def test_b1_with_s_b_a_year_without_positive_net_receipts_is_still_live_and_other_runs_are_unchanged():
    z = np.zeros((1, 1))
    ref = np.full((1, 1), 1.0)
    on = wf.waterfall_fund(z, ref, z, cfg=dict(s_b=2.0), A=z, S0=10.0)                           # S target 2 x 1 = 2, A = 0: the fill is seen
    off = wf.waterfall_fund(z, ref, z, A=z, S0=10.0)                                             # no s_b: S* = s A = 0 and A = 0: not live, as before
    assert on['s_fill'][0] == 1 and off['s_fill'][0] == 0
    net, rf, r = col([1.0, 0.0]), col([1.0, 1.0]), col([0.0, 1.5])                               # A1: a year with net 0 has A = 0; S holds 1, grows to 2.5 and passes the target 2
    assert fd.capped_fund(net, r, dict(a='A1', s_b=2.0), refund=rf)['srr_fill'][0] == 2
    assert fd.capped_fund(net, r, dict(a='A1'), refund=rf)['srr_fill'][0] == 0


def test_b2_fund_cap_with_the_replace_use_and_no_hook_rebates_the_released_cap():
    z = np.zeros((1, 1))
    f = wf.waterfall_fund(z, z, z, cfg=dict(cap=False, fund_cap=dict(multiple=1.0, use='replace')), A=np.full((1, 1), 4.0), S0=12.0, L0=40.0)
    assert f['cap_cut'][0, 0] == 0.0 and f['rebate'][0, 0] == pytest.approx(28.0) and f['L'][0, 0] == pytest.approx(12.0)


def test_b3_a_misspelt_corporate_levy_is_a_value_error_not_a_key_error():
    from model_v3.core import levy as lv
    with pytest.raises(ValueError, match='corporate_levy'):
        lv.setting({'corporate_levy': 'gross'})


def test_b4_an_int_l_bound_set_directly_in_cfg_counts_as_its_float():
    z, gdp = np.zeros((2, 1)), np.ones((2, 1))
    run = lambda b: wf.waterfall_fund(z, z, z, gdp=gdp, cfg={} if b is None else dict(l_bound=b), A=np.full((2, 1), 4.0))['L_target']
    assert np.array_equal(run(2), run(2.0)) and run(2.0)[0, 0] == pytest.approx(2.0) and run(None)[0, 0] == pytest.approx(12.0)


def test_the_default_short_return_steps_aside_and_a_set_one_does_not_497c():
    lever = json.loads((Path(__file__).resolve().parents[3] / 'model/model_v3/levers.json').read_text())['short_reserve_return']
    d, chosen = fs.short_return({'short_reserve_return': lever}), fs.short_return({'short_reserve_return': lever}, user=True)
    assert lever == fs.SHORT_DEFAULT and d == {**chosen, 'default': True} and chosen == dict(rate=0.0146, floor=False)

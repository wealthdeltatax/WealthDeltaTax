"""351c: two checks fixed by a test before the headline run. (1) The `safe` return is a gross market return: `mix_return` deducts nothing and the running cost `o` is charged once, in step 3, on the assets after the year's return.
(2) The fund's outflow identity with the cap off and an extra cut: closing stock = opening x (1 + return) + receipts - every outflow, the planned and the extra draw included."""
import numpy as np
import pytest

from model_v3.core import fund_design as fd
from model_v3.core import waterfall as wf
from test_waterfall import Hook


def col(v):
    return np.array(v, float)[:, None]


def test_the_safe_return_is_gross_and_the_running_cost_is_charged_once():
    r, safe, share, o = col([0.05, -0.10, 0.02]), col([0.01, 0.03, 0.00]), 0.5, 50.0
    assert np.allclose(fd.mix_return(r, safe, share), 0.5 * r + 0.5 * safe)                  # the mix deducts nothing
    z = np.zeros_like(r)
    f = wf.waterfall_fund(z, z, r, cfg=dict(o=o), safe=safe, safe_share=share, A=z, S0=0.0, L0=100.0)   # no flows, targets 0: only return and cost move the stock
    stock, expect = f['stock'][:, 0], 100.0
    for t in range(3):
        expect *= (1.0 + 0.5 * r[t, 0] + 0.5 * safe[t, 0]) * (1.0 - o / 10000.0)               # gross return, then o once
        assert stock[t] == pytest.approx(expect)
        assert f['cost_paid'][t, 0] == pytest.approx(o / 10000.0 * expect / (1.0 - o / 10000.0))
    g = wf.waterfall_fund(z, z, r, cfg=dict(o=0.0), safe=safe, safe_share=share, A=z, S0=0.0, L0=100.0)
    assert g['cost_paid'].sum() == 0 and g['stock'][-1, 0] == pytest.approx(100.0 * np.prod(1 + 0.5 * r[:, 0] + 0.5 * safe[:, 0]))


def test_the_outflow_identity_with_the_cap_off_and_an_extra_cut_needs_the_planned_and_the_extra_draw():
    T = 4
    rec, ref, r = col([10, 9, 8, 7]), col([1, 2, 1, 3]), col([0.03, -0.04, 0.05, 0.0])
    h = Hook(D=0.5, Delta=0.0, planned=2.0, extra=3.0)
    f = wf.waterfall_fund(rec, ref, r, cfg=dict(o=20.0), hook=h, A=np.full((T, 1), 4.0), S0=12.0, L0=12.0)
    assert not f['cap_on'] and f['extra_used'].sum() > 0 and f['dL_plan'].sum() >= 0
    prev = 24.0
    for t in range(T):
        out = f['paidS'][t, 0] + f['paidL'][t, 0] + f['carried_paid'][t, 0] + f['cost_paid'][t, 0] + f['repl_paid'][t, 0] + f['release'][t, 0]
        planned_paid, extra = 2.0, f['extra_used'][t, 0]                                      # the hook's planned draw is feasible here: cash first, then L (`dL_plan` is the L part only)
        assert f['stock'][t, 0] == pytest.approx(prev * (1 + r[t, 0]) + rec[t, 0] - out - planned_paid - extra)
        assert f['stock'][t, 0] != pytest.approx(prev * (1 + r[t, 0]) + rec[t, 0] - out)      # without the two draws the books do not close
        prev = f['stock'][t, 0]

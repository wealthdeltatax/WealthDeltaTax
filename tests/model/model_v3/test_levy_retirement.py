"""Tests of `levy_phase: with_retirement` (brief 411c, model-specs/corporate-levy.md, Coupled to retirement): off takes nothing new, the coupled waterfall at a scale of 1 and of 0, the wiring through revenue and the refusals."""
import numpy as np
import pytest

from model_v3.core import levy as lv
from model_v3.core import revenue as rv
from model_v3.core import waterfall as wf

T, P = 30, 4
AXP = {'tau_0': [0.04], 'tau_m': [0.7, 0.9]}
TH = {'I-D7e': 84.1, 'I-D7g': 15.0, 'I-D7h': 2.0, 'I-D7i': 50.0, 'I-D7j': 41.2, 'I-D7a': 2.82}
CT, BR = 'corporation_tax', 'business_rates'
B = {CT: 3.0, BR: 1.0, 'x': 2.0}


def _lever(**kw):
    return {'corporate_levy': 'tranche', 'axes': AXP, 'levy_phase_lines': [CT, BR], **kw}


class Hook(wf.NoHook):
    def __init__(self, share):
        super().__init__(P)
        self.share = share

    def retired(self, names):
        return np.full(P, self.share)


def _flows():
    rng = np.random.default_rng(411)
    rec, ref = rng.uniform(5, 20, (T, P)), rng.uniform(0, 6, (T, P))
    return rec, ref, rng.normal(0.04, 0.1, (T, P)), rng.uniform(0, 4, (T, P))


@pytest.mark.parametrize('a', ['A1', 'A2'])
def test_C1_a_share_of_one_is_the_fixed_levy_and_of_zero_is_no_levy_bit_for_bit(a):
    rec, ref, r, levy = _flows()
    for share in (1.0, 0.0):
        cpl = dict(lines=(CT, BR), full=levy, levy=np.zeros((T, P)), scale=np.zeros((T, P)))
        got = wf.waterfall_fund(rec, ref, r, cfg={'a': a, 'couple': cpl}, hook=Hook(share))
        want = wf.waterfall_fund(rec + share * levy, ref, r, cfg={'a': a}, hook=wf.NoHook(P))
        for k in ('A', 'S', 'L', 'S_target', 'L_target', 'release', 'unpaid'):
            assert np.array_equal(got[k], want[k]), (share, k)
        assert np.array_equal(cpl['levy'], share * levy) and np.array_equal(rec, _flows()[0])          # the caller's receipts are not changed


def test_C2_setting_marks_the_lines_only_under_with_retirement():
    on, off = lv.setting(_lever(levy_phase='with_retirement')), lv.setting(_lever())
    assert on == {**off, 'couple': (CT, BR)}
    g, gg = np.full((T, P), 0.05), np.full((T, P), 0.015)
    a, b = lv.net(on, TH, g, gg), lv.net(off, TH, g, gg)
    assert a.pop('couple') == (CT, BR) and set(a) == set(b) and all(np.array_equal(a[k], b[k]) for k in b)
    with pytest.raises(ValueError, match='tranche'):
        lv.setting({'corporate_levy': 'constant', 'axes': AXP, 'levy_phase': 'with_retirement'})


def _run(levy, **kw):
    z, one = np.zeros((T, P)), np.ones((T, P))
    run = dict(tax=np.full((T, P), 100.0), refund=z, death_tax=z, heir=z, death_B=z, death_D=z, payers=z, entries=z, exits=z, fall_through=z, gdp_index=one, adults_k=one)
    return rv.revenue(run, 1000.0, levy, {CT: B[CT], BR: B[BR]}, z, 0.0, 0.0, waterfall={}, **kw)


def test_C3_revenue_scales_every_levy_line_by_the_share_retired_the_year_before():
    g, gg = np.random.default_rng(1).normal(0.05, 0.15, (T, P)), np.full((T, P), 0.015)
    lines = lv.net(lv.setting(_lever(levy_phase='with_retirement')), TH, g, gg)
    out = _run(lines, repl=dict(bases={'x': B['x']}, x=0.1, extra='E0', n_one=2))
    phi = out['repl']['phi']                                                            # (T, taxes, P), as the year leaves it; names: CT, BR, x
    want = np.vstack([np.zeros((1, P)), ((3.0 * phi[:, 0] + 1.0 * phi[:, 1]) / 4.0)[:-1]])
    assert np.allclose(out['levy_scale'], want, rtol=0, atol=1e-15) and (out['levy_scale'][0] == 0).all() and out['levy_scale'].max() > 0.9
    for got, key in ((out['M1b'], 'net'), (out['levy_gross'], 'gross'), (out['levy_credit'], 'credit')):
        assert np.array_equal(got, lines[key] * out['levy_scale']), key
    assert np.allclose(out['M1'], out['M1a'] + out['M1b'] + out['M1c'] - out['M1d'], atol=1e-12)


def test_C4_refused_without_the_rule_or_without_both_lines():
    lines = lv.net(lv.setting(_lever(levy_phase='with_retirement')), TH, np.zeros((T, P)), np.zeros((T, P)))
    with pytest.raises(ValueError, match='with_retirement'):
        _run(lines)

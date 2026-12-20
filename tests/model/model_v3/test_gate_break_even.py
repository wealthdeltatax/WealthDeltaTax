"""Brief 456c: the gate's break-even envelope (core/architecture.py) and the late cap from the nine (core/fund_gap.py, core/replacement.py `nine_done`). Off adds nothing; the envelope is T_k + p L / c, causal; with the runway's terms set to the break-even's it is the runway envelope;
the nine-done flag is the event `time(1.0)` finds; the late cap acts the year after, on those paths only."""
from types import SimpleNamespace

import numpy as np
import pytest
from model_v3 import numerics  # noqa: F401
from model_v3.core import architecture as ar, fund_gap as fg, replacement as rp, waterfall as wf

BE = dict(sustain_gate='on', gate_basis='break_even')
T, P = 12, 2
R, G, O = 0.05, 0.02, 20.0


def toy(be=dict(cover=1.0, k=3), keep=0.25, ret=0.0474, r=None, gdp=None):
    gdp = 1000.0 * (1 + G) ** np.arange(T)[:, None] * np.ones((T, P)) if gdp is None else gdp
    r = np.full((T, P), R) if r is None else r
    gate = dict(tol=1.0, keep=keep, years=5, completion=False, ret=ret, **({'be': be} if be else {}))
    return ar.Waterfall(dict(gate=gate), r, np.ones((T, P)), gdp, O), SimpleNamespace()


def test_setting_adds_the_break_even_key_only_when_it_is_on_and_refuses_bad_values():
    assert 'be' not in ar.setting(dict(sustain_gate='on'))['gate'] and 'be' not in ar.setting(dict(sustain_gate='on', gate_basis='runway', gate_cover=2, gate_k=9))['gate']
    assert ar.setting(BE)['gate']['be'] == dict(cover=1.0, k=3)
    assert ar.setting(dict(BE, gate_cover=1.33, gate_k=5, gate_note='x'))['gate']['be'] == dict(cover=1.33, k=5)
    assert ar.setting(dict(BE, gate_cover='off', gate_k='off'))['gate']['be'] == dict(cover=1.0, k=3)           # levers.json holds 'off' for a value not set
    for bad in (dict(BE, gate_basis='yes'), dict(BE, gate_cover=0), dict(BE, gate_cover=True), dict(BE, gate_k=0), dict(BE, gate_k=2.5)):
        with pytest.raises(ValueError, match='gate_basis'):
            ar.setting(bad)


def test_runway_records_no_second_envelope_and_break_even_records_two():
    w, h = toy(be=None)
    w.open_gate(0, h, np.ones(P), np.full(P, 50.0), np.ones(P), np.full(P, 40.0))
    assert 'gate_envelope_sl' not in w.rec
    w, h = toy()
    w.open_gate(0, h, np.ones(P), np.full(P, 50.0), np.ones(P), np.full(P, 40.0))
    assert w.rec['gate_envelope_sl'][0, 0] > w.rec['gate_envelope'][0, 0]                                           # S + L above L


def test_the_envelope_is_the_gross_flow_window_plus_the_causal_rate_times_L_over_the_cover():
    w, h = toy(be=dict(cover=1.25, k=2))
    gross = [np.full(P, 3.0), np.array([5.0, 7.0]), np.array([9.0, 1.0])]
    for t, g in enumerate(gross):
        w.open_gate(t, h, g - 1.0, np.full(P, 60.0), g, np.full(P, 40.0))
    p = R - G - O / 1e4                                                                                               # years 2 and 3 (the window of two): both have a growth
    assert np.allclose(w.rec['gate_envelope'][2], (gross[1] + gross[2]) / 2 + p * 40.0 / 1.25)
    assert np.allclose(w.rec['gate_envelope_sl'][2], (gross[1] + gross[2]) / 2 + p * 60.0 / 1.25)
    p0 = fg.RG_MIN                                                                                                    # year 1: no growth seen yet, the floor
    assert np.allclose(w.rec['gate_envelope'][0], 3.0 + p0 * 40.0 / 1.25)


def test_the_rate_uses_no_year_after_t():
    a, b = toy()[0], toy(r=np.where(np.arange(T)[:, None] > 4, 0.5, R) * np.ones((T, P)))[0]
    h = SimpleNamespace()
    for t in range(5):
        for w in (a, b):
            w.open_gate(t, h, np.ones(P), np.full(P, 50.0), np.ones(P), np.full(P, 40.0))
    assert np.array_equal(a.rec['gate_envelope'][:5], b.rec['gate_envelope'][:5])


def test_with_the_runways_terms_the_break_even_envelope_is_the_runway_envelope():
    """m 0, the cost out of `net` (net = gross), the stated return equal to the draws' own, the same five-year window, L = S + L, cover 1: E' = E."""
    run, h = toy(be=None, keep=0.0, ret=R)
    be, h2 = toy(be=dict(cover=1.0, k=5))
    rng = np.random.default_rng(456)
    for t in range(T):
        g, L = rng.uniform(0, 10, P), rng.uniform(30, 80, P)
        run.open_gate(t, h, g, L, g, L)
        be.open_gate(t, h2, g, L, g, L)
    assert np.allclose(run.rec['gate_envelope'][1:], be.rec['gate_envelope'][1:], rtol=0, atol=1e-12)


class Council(wf.NoHook):
    """A stand-in council whose nine are done in year `done` on path 0 and never on path 1."""
    def __init__(self, D, full, done):
        super().__init__(P)
        self.D, self.full, self.done, self.nine_done = np.full(P, float(D)), np.full(P, float(full)), done, np.zeros(P, bool)

    def demand(self, t):
        self.nine_done = np.array([t >= self.done, False])
        return self.D, np.zeros(P)

    def full_demand(self, t):
        return self.full


def late(start='nine', done=3, Tn=14):
    ones = np.ones((Tn, P))
    gdp = 1000.0 * (1 + G) ** np.arange(Tn)[:, None] * ones
    fcap = dict(multiple=1.0, use='rebate', gap=dict(margin=0.0, p='r_minus_g', k=1, start=start, ahead=0))
    return wf.waterfall_fund(ones * 15.0, ones * 5.0, ones * R, gdp=gdp, cfg=dict(cap=False, o=0.0, fund_cap=fcap), A=ones * 40.0, S0=50.0, L0=2000.0, hook=Council(5.0, 30.0, done))


def test_the_late_cap_acts_the_year_after_the_nine_and_only_on_those_paths():
    f = late()
    assert (f['rebate'][:4, 0] == 0).all() and f['rebate'][4:, 0].sum() > 0 and f['rebate'][:, 1].sum() == 0              # done in year 4 (t = 3): the cap acts from t = 4
    assert np.allclose(f['gap_D'][:, 0], 30.0)                                                                          # F* is taken at the completed plan, not at D
    assert late(done=99)['rebate'].sum() == 0                                                                           # never done: never capped


def test_nine_with_ahead_or_a_bad_start_is_refused():
    on = dict(fund_cap_gap='on', fund_cap_margin=0.25)
    assert fg.setting(dict(on, fund_cap_gap_from='nine')) == dict(margin=0.25, p='r_minus_g', k=3, start='nine', ahead=0)
    for bad in (dict(fund_cap_gap_from='nine', fund_cap_gap_ahead=2), dict(fund_cap_gap_from='ten'), dict(fund_cap_gap_from=-1)):
        with pytest.raises(ValueError, match='fund_cap'):
            fg.setting(dict(on, **bad))


def test_nine_done_is_the_year_time_finds():
    class Track(rp.Replacement):
        def after(self, t, *a):
            out = super().after(t, *a)
            self.first = getattr(self, 'first', np.zeros(self.nine_done.shape, int))
            self.first = np.where((self.first == 0) & self.nine_done, t + 1, self.first)
            return out
    Tn = 80
    gdp = 1000.0 * np.cumprod(np.full((Tn, P), 1.015), axis=0)
    g = np.random.default_rng(456)
    hook = Track(dict(income_tax=9.0, nics=6.0, vat=7.0), gdp, dict(n_one=3, council=dict(levels=5, lag=1), x=0.5))
    wf.waterfall_fund(0.08 * gdp * g.uniform(0.8, 1.2, (Tn, P)), 0.01 * gdp * g.uniform(0, 1, (Tn, P)), g.normal(0.05, 0.1, (Tn, P)), gdp, dict(cap=False, n=3), hook)
    assert (hook.time(1.0) > 0).any() and np.array_equal(hook.first, hook.time(1.0))

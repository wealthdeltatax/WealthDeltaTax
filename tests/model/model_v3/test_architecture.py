"""Brief 431c: the refund and replacement architecture switches (core/architecture.py): off is today's run to the last bit; the ring-fence keeps L for refunds; the recovery rule repays a share with interest; the gate blocks a step
over the envelope and brings one back after years of shortfall."""
import numpy as np
import pytest
from model_v3 import numerics  # noqa: F401
from model_v3.core import architecture as ar, replacement as rp, waterfall as wf

T, P = 30, 4
GDP = 1000.0 * np.cumprod(np.full((T, P), 1.015), axis=0)


def draws():
    g = np.random.default_rng(431)
    return 0.05 * GDP * g.uniform(0.5, 1.5, (T, P)), 0.02 * GDP * g.uniform(0.0, 3.0, (T, P)), g.normal(0.045, 0.12, (T, P))


def run(arch=None, regime=None, rec=None, ref=None, r=None, council=True, cls=rp.Replacement):
    a, b, c = draws()
    rec, ref, r = (a if rec is None else rec), (b if ref is None else ref), (c if r is None else r)
    hook = cls(dict(income_tax=9.0, nics=6.0, vat=7.0), GDP, dict(n_one=3, **(dict(council=dict(levels=5, lag=1)) if council else {})))
    cfg = dict(cap=False, n=3, **({'arch': arch} if arch else {}), **({'regime': regime} if regime else {}))
    return wf.waterfall_fund(rec, ref, r, GDP, cfg, hook), hook


def test_setting_is_off_by_default_and_refuses_values_outside_the_options():
    assert ar.setting({}) is None and ar.setting({k: 'off' for k in ar.NAMES}) is None
    assert ar.setting(dict(sustain_gate='on'))['gate'] == pytest.approx(dict(tol=1.0, keep=0.25, years=5, completion=False, ret=0.0474))
    assert ar.setting(dict(ringfence='on'))['fence'] == dict(n=20.0, h=1)
    assert ar.setting(dict(repay_share=0, promise_regime='backstop'))['repay'] == dict(share=0.0, rate=0.0)
    for bad in (dict(ringfence='yes'), dict(sustain_gate='on', gate_tolerance=0), dict(sustain_gate='on', gate_commitment='all'), dict(ringfence='on', ringfence_confidence=1), dict(repay_share=0.5), dict(repay_share=2, promise_regime='backstop')):
        with pytest.raises(ValueError):
            ar.setting(bad)


def test_the_recovery_rule_at_todays_values_changes_nothing():
    bk = dict(mode='backstop', ceil=None)
    (a, _), (b, _) = run(regime=bk), run(dict(repay=dict(share=1.0, rate=0.0)), bk)
    assert set(a) == set(b)
    for k in ('S', 'L', 'unpaid', 'repl_paid', 'gov_debt', 'gov_repaid', 'D'):
        assert np.array_equal(a[k], b[k]), k


def test_no_repayment_keeps_every_draw_and_interest_compounds_it():
    bk, big = dict(mode='backstop', ceil=None), np.zeros((T, P))
    big[5] = 0.5 * GDP[5]
    f, _ = run(dict(repay=dict(share=0.0, rate=0.1)), bk, ref=big)
    assert f['gov_repaid'].sum() == 0 and np.allclose(f['gov_debt'][-1], f['gov_debt'][5] * 1.1 ** (T - 6))
    assert np.allclose(f['gov_interest'].sum(axis=0) + f['gov_draw'].sum(axis=0), f['gov_debt'][-1])


def test_the_ringfence_holds_L_for_refunds_and_off_records_nothing():
    off, _ = run()
    on, _ = run(dict(fence=dict(n=20.0, h=1)))
    assert 'ringfence' not in off and (on['ringfence'] > 0).any()
    K, took = on['ringfence'], on['dL_repl'] + on['dL_plan']
    assert ((took <= 0) | (on['L'] >= np.minimum(K, on['L']) - 1e-6)).all() and (on['ringfence_held'] > 0).any()
    big = np.zeros((T, P))
    big[-1] = 1e3 * GDP[-1]
    f, _ = run(dict(fence=dict(n=20.0, h=1)), ref=big)
    assert np.allclose(f['L'][-1], 0.0) and (f['unpaid'][-1] > 0).all()                    # a refund takes all of L, the ring-fenced part included


def test_the_gate_blocks_steps_over_the_envelope_and_brings_them_back():
    rec = np.full((T, P), 0.0)
    rec[:12] = 0.3 * GDP[:12]                                                              # rich years fill the reserves and open cuts, then nothing comes in
    ref, r = np.zeros((T, P)), np.zeros((T, P))
    gate = dict(tol=1.0, keep=0.25, years=3, completion=False, ret=0.0474)
    off, h0 = run(rec=rec, ref=ref, r=r, council=False)                                    # no council: only the gate can stop or reverse
    on, h1 = run(dict(gate=gate), rec=rec, ref=ref, r=r, council=False)
    assert h0.REINST.sum() == 0 and h1.REINST.sum() > 0 and on['gate_shut'].any() and on['gate_over'].max() >= 3
    assert ((h1.REINST > 0) <= (np.vstack([np.zeros(P, int), on['gate_over'][:-1]]) >= 3)).all()      # only after 3 years in a row over
    assert h0.PHI[-1].sum() > h1.PHI[-1].sum()
    assert (np.diff(h1.PHI, axis=0).max(axis=1)[on['gate_shut'][1:]] <= 1e-12).all()       # no cut in a shut year
    tight, h2 = run(dict(gate=dict(gate, completion=True)), rec=rec, ref=ref, r=r, council=False)
    assert h2.PHI.sum() <= h1.PHI.sum()


class StudyHook(rp.Replacement):
    """As the study drivers' hook: its own `demand`, which never calls the model's, and the two-argument `_reinstate` of their council wrapper."""

    def demand(self, t):
        base = self._base(t)
        if self.ctl is not None:
            self._reinstate(t, base)
        step = np.minimum(1.0 - self.phi, self.spec['x']) * self._open(self.phi)
        self.seen = (base, step)
        self.d, self.delta = (self.phi * base).sum(axis=0), (step * base).sum(axis=0)
        return self.d, self.delta


def test_the_gate_acts_on_a_hook_with_its_own_demand():
    rec, zero = np.full((T, P), 0.0), np.zeros((T, P))
    rec[:12] = 0.3 * GDP[:12]
    on, h = run(dict(gate=dict(tol=1.0, keep=0.25, years=3, completion=False, ret=0.0474)), rec=rec, ref=zero, r=zero, cls=StudyHook)
    assert on['gate_shut'].any() and on['gate_over'].max() >= 3 and h.REINST.sum() > 0
    assert (np.diff(h.PHI, axis=0).max(axis=1)[on['gate_shut'][1:]] <= 1e-12).all()

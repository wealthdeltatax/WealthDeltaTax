"""195c: `short_m1` (the walk cut to the short window, for the O1e roots) equals the short M1 of the full evaluation bit for bit; outside the line budget like test_support_paths."""
import json
from dataclasses import replace
from types import SimpleNamespace

import numpy as np
import pytest

from model_v3.runner import runner as R
from test_runner import ROOT, ctx as base, lv, out, tier1, SPEC  # noqa: F401

INP = json.loads((ROOT / 'results' / 'cell-baseline' / 'inputs_used.json').read_text())
LOW = dict(tau_0=0.04, tau_m=0.5, k_ln=0.5, ratio=1.0)


@pytest.fixture(scope='module')
def ctx(base):
    return replace(base, arm=dict(arm='household', inputs=INP, saving='median', fund_return='market'))


def eps(n=24, seed=3):
    return np.random.default_rng(seed).standard_normal((R.T, n))


@pytest.mark.parametrize('spec', [SPEC, LOW])
@pytest.mark.parametrize('mean', [0.0, 7.5, 15.0])
def test_identical_to_full(ctx, spec, mean):
    e = eps()
    full = R.make_ev(ctx, e, heads=True)(spec, {R.RET['mean']: mean})['M1']['short']
    cut = R.make_ev(ctx, e, m1=True)(spec, {R.RET['mean']: mean})['M1']['short']
    assert np.array_equal(full, cut, equal_nan=True)


def test_escalation_and_fallback(ctx, base, monkeypatch):
    e = eps(); th = {**ctx.centre, R.RET['mean']: 7.5}
    g = R.paths(e, th[R.RET['mean']], th[R.RET['sd']], th[R.RET['phi']]); gd = np.full(g.shape, ctx.gdp_g)
    full = R.evaluate(ctx, th, SPEC, g, gd, heads=True)['M1']['short']
    for steps in ((3,), (15, 40), (30, 60)):   # 3 forces the walk to T; the others escalate or not
        assert np.array_equal(full, R.short_m1(ctx, th, SPEC, g, gd, steps=steps), equal_nan=True)
    seen = []   # per-path GDP growth on: the full evaluation, whole (its random stream is drawn over all T years)
    monkeypatch.setattr(R, 'evaluate', lambda c, *a, **k: seen.append(k) or {'M1': {'short': 'full'}})
    assert R.short_m1(SimpleNamespace(arm={'arm': 'household', 'gdp_paths': 'indep'}), th, SPEC, g, gd) == 'full' and seen[0]['heads']
    seen.clear(); assert R.short_m1(base, th, SPEC, g, gd) == 'full' and len(seen) == 1   # the legacy arm too

"""429c: the driver's own tests. Run from the repo root: NPY_DISABLE_CPU_FEATURES=X86_V4 python -m pytest results/429c-welfare-fair/test_welfare_fair.py"""
import importlib.util, sys
import numpy as np
import pytest


@pytest.fixture(scope='module')
def run():
    spec = importlib.util.spec_from_file_location('fair', 'results/429c-welfare-fair/run.py')
    mod = importlib.util.module_from_spec(spec)
    sys.modules['fair'] = mod
    spec.loader.exec_module(mod)
    return mod


@pytest.fixture(scope='module')
def case(run):
    return run.Case(0.0314, 0.0048, 101, 2000)


def test_no_hazard_equals_the_earlier_solver_and_cew(run, case):
    for s in ('flat', 'cgt0', 'stock', 'cons'):
        kind, kw = run.ext.KIND[s]
        x = run.wfr.solve(case.R, kind, run.wfr.theta(case.R, case.rho), run.wfr.HI['cgt' if kind == 'cgt' else kind], **kw)
        e, _ = run.one(case, s, 0.0, 0.0)
        W = run.wfr.simulate(case.R, kind, x, **kw)[0]
        base = run.wfr.simulate(case.R, 'none', 0.0)[0]
        assert e['rate'] == pytest.approx(x, abs=1e-9)
        assert e['cew_bp'] == pytest.approx(1e4 * (run.wfr.ce(W, 2.0) / run.wfr.ce(base, 2.0) - 1), abs=1e-4)


def test_no_tax_costs_nothing_under_any_hazard(run, case):
    zero = np.zeros_like(case.R)
    for g in (1.0, 2.0, 4.0):
        assert run.ce_of(case.utility(zero, 0.05, g), g) == pytest.approx(run.ce_of(case.utility(zero, 0.0, g), g), rel=1e-12)


def test_the_hazard_integral_equals_a_loop_over_end_years(run, case):
    T = run.ext.run(case.R, 'flat', 0.2)[0]
    h, n = 0.03, case.R.shape[1]
    direct = 0.0
    for k in range(n + 1):                                          # k = the number of years the tax was paid
        W = np.ones(len(case.R))
        for t in range(n):
            W = W * case.R[:, t] - (T[:, t] if t < k else 0.0)
        direct = direct + ((1 - h) ** n if k == n else (1 - h) ** k * h) / W
    assert case.utility(T, h, 2.0) == pytest.approx(direct, rel=1e-12)


def test_the_expected_receipts_meet_the_target(run, case):
    h = 0.02
    x = case.solve('cons', 0.0, h)
    got = (run.ext.run(case.R, 'cons', x)[0].mean(axis=0) * run.survival(h) * 1.01 ** -np.arange(1, 31)).sum()
    assert got == pytest.approx(run.wfr.theta(case.R, case.rho), abs=1e-9)
    assert x > case.solve('cons', 0.0, 0.0)


def test_one_measure_adds_up_at_the_market_price(run, case):
    Q = case.paths(1.0)
    d = 1.01 ** -np.arange(1, 31)
    for s in ('flat', 'incCF', 'stock', 'cons'):
        T, W = run.ext.run(Q, s, {'flat': 0.2, 'incCF': 0.2, 'stock': 0.005, 'cons': 0.1}[s])
        assert (T.mean(axis=0) * d).sum() + W.mean() * d[-1] == pytest.approx(1.0, abs=0.01)

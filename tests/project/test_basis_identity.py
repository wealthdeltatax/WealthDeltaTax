"""427c item 6: the cost-basis identity (author, 2026-12-16; OA-20261216-03) and what the kernel does with a basis. Deterministic."""
import importlib.util
import pathlib
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'model'))
from model_v3.core import kernel as K  # noqa: E402


def load(name, rel):
    s = importlib.util.spec_from_file_location(name, ROOT / rel)
    m = importlib.util.module_from_spec(s)
    argv, sys.argv = sys.argv, ['x']                                           # the welfare scripts read their arguments at import
    try:
        s.loader.exec_module(m)
    finally:
        sys.argv = argv
    return m


bi = load('basis_identity', 'results/427c-pre-run-10/basis_identity.py')
ext = load('welfare_ext', 'results/281c-welfare-extension/ext.py')
PHIS = (0.0, 0.25, 0.5, 1.0)


@pytest.mark.parametrize('phi', PHIS)
def test_the_identity_reconciles_and_leaves_the_unsold_share_of_the_gain(phi):
    d = bi.step(60.0, 100.0, 0.2, phi)
    assert d['closing_basis'] == pytest.approx(d['closed_form'], abs=1e-12) == pytest.approx((1 - phi) * 60 + phi * 100 - d['T'], abs=1e-12)
    assert d['closing_basis'] == pytest.approx(60.0 - d['sold_basis'] + d['reinvested'], abs=1e-12)     # opening - basis sold + net proceeds reinvested
    assert d['gain_left'] == pytest.approx((1 - phi) * 40.0, abs=1e-12)                                 # the value after tax less the closing basis is the unsold share of the gain


def test_the_welfare_form_differs_by_the_unsold_share_of_the_tax_between_zero_and_one():
    for phi in PHIS:
        d = bi.step(60.0, 100.0, 0.2, phi)
        assert d['welfare_form'] - d['closed_form'] == pytest.approx((1 - phi) * d['T'], abs=1e-12)    # zero at phi 0 and 1: both forms agree there


def test_ext_uplift_is_the_welfare_form_and_taxes_less_between_zero_and_one():
    R = 1.0 + np.random.default_rng(1).normal(0.04, 0.12, (400, 30))
    for phi in (0.25, 0.5):
        a, b = bi.uplift_correct(R, 0.2, phi)[0].sum(1), ext.uplift(R, 0.2, phi)[0].sum(1)
        assert b.mean() < a.mean()
    for phi in (0.0, 1.0):
        assert np.allclose(bi.uplift_correct(R, 0.2, phi)[0], ext.uplift(R, 0.2, phi)[0], atol=1e-12)


FLAT = lambda x: np.full(np.shape(x), 0.1)


@pytest.mark.parametrize('route,mode,inc', [('A', 'sale', 0.0), ('B', 'sale', 0.0), ('C', 'sale', 0.0), ('B', 'lien', 0.0), ('B', 'income', 10.0)])
def test_kernel_rebases_the_whole_holding_to_its_value_after_the_tax(route, mode, inc):
    """phi = 1 by construction: the base after settlement is the declared value of the units kept (net of a deferred balance); income mode pays from outside the holding."""
    b = K.Book(1, {route: 100.0}, b_mode=mode, inc_allow=inc)
    fl = dict(K.step_year(b, FLAT, 1.0, 0.2, 0.0))['tax']
    T, Wg = fl.L[0], 120.0
    assert T == pytest.approx(2.0, abs=1e-12)                                 # 10% of a gain of 20
    base = b.R[route]['Wp'][0] - b.LBp[0] + b.penp[0]
    assert base == pytest.approx(Wg if mode == 'income' else Wg - T, abs=1e-9)


def test_lockin_switch_is_the_identity_at_phi_one():
    """support.lockin: switching realises the whole embedded gain (phi = 1): what is reinvested, and its new basis, is 1 - rate x emb."""
    from model_v3.core import support as sp
    rate, emb = 0.2, 0.4
    d = bi.step(1.0 - emb, 1.0, rate, 1.0)
    assert d['closing_basis'] == pytest.approx(1.0 - rate * emb, abs=1e-12) == pytest.approx(d['closing_value'], abs=1e-12)
    g = np.full((3, 1), 0.1)
    cost, locked = sp.lockin(g, np.full((3, 1), 0.2), rate, emb, 3, 2.0)
    assert np.isfinite(cost)

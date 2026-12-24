"""448c: the arithmetic of results/260c-nine-taxes/run_448c.py on synthetic inputs (no walk)."""
import importlib.util
import pathlib
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).parents[2]
sys.path.insert(0, str(ROOT / 'model'))
SPEC = importlib.util.spec_from_file_location('nine_run', ROOT / 'results' / '260c-nine-taxes' / 'run_448c.py')
M = importlib.util.module_from_spec(SPEC)
sys.modules['nine_run'] = M
SPEC.loader.exec_module(M)

rng = np.random.default_rng(3)
L, P, Y = 14, 12, 4
APH = rng.uniform(1.6, 2.2, L)
J = rng.uniform(0.1, 1.0, (10, L))
AD = J * APH[None, :]
AD = AD / AD.sum()
INC = np.zeros((9, 10))
for k in M.TAXES:
    INC[k] = rng.uniform(200, 9000, 10)
PHI = rng.uniform(0, 1, (Y, 9, P))
BILL = rng.uniform(0, 4000, (Y, L, P)) * np.geomspace(0.01, 10, L)[None, :, None]
E = APH * np.geomspace(2e3, 4e10, L) * rng.uniform(0.1, 0.6, L)
Q = J.sum(axis=0) / J.sum()


def test_case_a_equals_support_year_block():
    from model_v3.core import support as su
    inc9 = M.tax_incidence(INC, J, E, Q, M.CASES['A'])
    on = np.ones(9)
    mine = M.shares(np.einsum('ykp,kdl->ydlp', PHI * on[None, :, None], inc9), BILL, APH, AD)
    ref = su.year_block(su.relief(PHI, INC), BILL, APH, J, M.CUTS)
    assert np.abs(mine[:, 0] - ref['share']).max() < 1e-12
    assert np.abs(mine - np.moveaxis(ref['mat'], 0, 1)).max() < 1e-12


def test_legs_conserve_the_pool_and_leakage_loses_exactly_1_minus_f_of_k():
    w = J / J.sum()
    pool = float((w.sum(axis=1) * INC[M.CORP]).sum())
    for name, spec in M.CASES.items():
        got = float((w * M.corp_incidence(INC, J, E, Q, spec)).sum())
        want = pool if spec.get('kind') == 'fallback' else pool * (spec['L'] + spec['C'] + spec['K'] * spec['f'])
        assert got == pytest.approx(want, rel=1e-12), name
    assert M.CASES['B_f0.4']['f'] == 0.4
    assert pool * (1 - 0.4) * 1.0 == pytest.approx(pool - float((w * M.corp_incidence(INC, J, E, Q, M.CASES['B_f0.4'])).sum()), rel=1e-12)


def test_legs_sum_to_one():
    for name, s in M.CASES.items():
        if s.get('kind') != 'fallback':
            assert s['L'] + s['K'] + s['C'] == pytest.approx(1.0, abs=1e-9), name


def test_other_eight_taxes_are_unchanged_by_a_case():
    a, b = M.tax_incidence(INC, J, E, Q, M.CASES['A']), M.tax_incidence(INC, J, E, Q, M.CASES['B'])
    for k in range(9):
        if k != M.CORP:
            assert np.array_equal(a[k], b[k])


def test_shapley_sums_and_the_coalition_bits():
    inc9 = M.tax_incidence(INC, J, E, Q, M.CASES['A'])
    v = M.values(inc9, PHI, BILL, APH, AD, range(1 << M.N7)).mean(axis=-1)                # (128, Y, cuts)
    loo, sh, res = M.leave_one_out_and_shapley(v)
    assert np.abs(sh.sum(axis=0) - (v[M.FULL] - v[0])).max() < 1e-12
    assert np.abs(res - (v[M.FULL] - v[0] - loo.sum(axis=0))).max() < 1e-12
    allon = M.values(inc9, PHI, BILL, APH, AD, [M.FULL])[0]
    ref = M.shares(np.einsum('ykp,kdl->ydlp', PHI * np.array([1.0 if k in M.TAXES else 0.0 for k in range(9)])[None, :, None], inc9), BILL, APH, AD)
    assert np.abs(allon - ref).max() < 1e-12


def test_shapley_of_a_toy_game():
    v = np.zeros(1 << M.N7)
    for mk in range(1 << M.N7):
        v[mk] = 1.0 if (mk & 1) else 0.0                        # tax 0 is decisive, the others add nothing
    loo, sh, res = M.leave_one_out_and_shapley(v)
    assert sh[0] == pytest.approx(1.0) and np.abs(sh[1:]).max() < 1e-12
    assert loo[0] == pytest.approx(1.0) and res == pytest.approx(0.0)
    w = np.array([1.0 if bin(mk).count('1') >= 2 else 0.0 for mk in range(1 << M.N7)])       # symmetric: equal shares
    _, sh2, _ = M.leave_one_out_and_shapley(w)
    assert np.allclose(sh2, sh2[0]) and sh2.sum() == pytest.approx(1.0)


def test_iht_and_cgt_have_no_household_incidence_in_the_coalitions():
    assert set(M.TAXES).isdisjoint({M.IX['iht'], M.IX['cgt']}) and len(M.TAXES) == 7

"""445c: the arithmetic of results/445c-chambers/run.py on synthetic records (no walk)."""
import importlib.util
import pathlib
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).parents[2]
SPEC = importlib.util.spec_from_file_location('chambers_run', ROOT / 'results' / '445c-chambers' / 'run.py')
M = importlib.util.module_from_spec(SPEC)
sys.modules['chambers_run'] = M
SPEC.loader.exec_module(M)

rng = np.random.default_rng(1)
L, P = 14, 30
PW = np.array([0.1] * 9 + [0.09, 0.009993, 6e-6, 6e-7, 4e-7])
PW[10] = 1.0 - PW.sum() + PW[10]
APH = rng.uniform(1.6, 2.2, L)
SAV = np.linspace(8000, 70000, 10)
J = M.LH.joint_independent(PW)
WAD = M.weights(J, APH)
W = np.geomspace(2e3, 4e10, L)
CASH = 0.1 * W
B = rng.uniform(0, 1, (L, P)) * np.geomspace(1, 2e8, L)[:, None] * 1e-3
R = rng.uniform(0.0, 0.06, (L, P))
POS = M.positions(SAV, APH, B)
NONE = np.zeros(POS.shape, bool)


def test_tp_empty_pool_equals_434c_share_adults():
    ours = M.dr_measures(WAD, POS, NONE)['ben_share@0']
    ref = M.LH.block(WAD / APH[None, :], APH, SAV, B, np.ones(10), np.ones(10), full=False)['share_adults']
    assert ours == pytest.approx(ref, abs=1e-9)


def test_flat_full_acceptance_is_the_pool():
    flat = M.dr_serving(WAD, POS, NONE, 'flat', 1.0)['serving_ben@0']
    assert flat == pytest.approx(M.dr_measures(WAD, POS, NONE)['ben_share@0'], abs=1e-12)


def test_fs_bound_check_does_not_move_the_pool():
    base = M.dr_measures(WAD, POS, NONE)
    for f in M.FS_F:
        fs = M.fs_bound(WAD, POS, NONE, f)
        assert fs['ben_share@0'] == pytest.approx(base['ben_share@0'], abs=1e-12)
        assert fs['pool_size'] == pytest.approx(base['pool_size'] - f)


def test_only_net_payers_join_tp():
    join, _ = M.tp_join(POS, R, W, CASH, 50e3, 0.0, 0.0, 0.0, 'loose', 1, 30)
    assert not np.any(join & (POS >= 0))


def test_a_higher_floor_never_enlarges_tp_and_strict_is_inside_loose():
    sizes = []
    for floor in M.FLOORS:
        j, _ = M.tp_join(POS, R, W, CASH, floor, 0.0, 0.0, 0.01, 'loose', 1, 30)
        sizes.append((WAD[:, :, None] * j).sum())
    assert sizes == sorted(sizes, reverse=True)
    js, _ = M.tp_join(POS, R, W, CASH, 250e3, 0.02, 0.0, 0.01, 'strict', 1, 30)
    jl, _ = M.tp_join(POS, R, W, CASH, 250e3, 0.02, 0.0, 0.01, 'loose', 1, 30)
    assert not np.any(js & ~jl)


def test_understatement_is_irrelevant_at_b_zero_and_lowers_the_bond_otherwise():
    assert np.array_equal(M.bond_of(1e6, 0.0, 0.0, W), M.bond_of(1e6, 0.0, 0.5, W))
    assert np.all(M.bond_of(1e6, 0.1, 0.5, W) <= M.bond_of(1e6, 0.1, 0.0, W))


def test_acceptance_forms():
    s = np.array([0.0, 100.0, 5000.0])
    assert M.accept(s, 'step', 0.0).tolist() == [1, 1, 1]
    assert M.accept(s, 'step', 500.0).tolist() == [0, 0, 1]
    lg = M.accept(s, 'logistic', 500.0)
    assert np.all(np.diff(lg) > 0) and lg[1] < 0.5 < lg[2]
    assert M.accept(s, 'flat', 0.25).tolist() == [0.25] * 3

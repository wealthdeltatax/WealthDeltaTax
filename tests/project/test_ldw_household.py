"""434c: the arithmetic of results/434c-ldw-household/run.py (the joint weights, the block, the scale solver, the heir's cap). The walks of the arm are checked by `run.py --checks`, not here."""
import importlib.util
import pathlib
import sys

import numpy as np
import pytest

ROOT = pathlib.Path(__file__).parents[2]
SPEC = importlib.util.spec_from_file_location('ldw_household_run', ROOT / 'results' / '434c-ldw-household' / 'run.py')
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)

PW = np.array([0.1] * 9 + [0.09, 0.009993, 6e-6, 6e-7, 4e-7])          # shaped as the arm's lines: nine deciles, D10a, D10b and three tiny tiers
PW[10] = 1.0 - PW.sum() + PW[10]


def test_published_table_in_the_driver_is_the_committed_sheet():
    openpyxl = pytest.importorskip('openpyxl')
    wb = openpyxl.load_workbook(ROOT / 'data' / 'uk-wealth-tables' / '434c' / 'wgadhoc2022.xlsx', read_only=True, data_only=True)
    rows = list(wb['Table_1a'].iter_rows(min_row=7, max_row=11, min_col=2, max_col=6, values_only=True))
    assert np.array_equal(np.array(rows), 1000 * np.array(M.ONS_15140))


@pytest.mark.parametrize('rho', [0.3, 0.6, 0.9])
def test_copula_keeps_both_margins_and_links_the_tops(rho):
    J = M.joint_copula(PW, rho)
    assert J.min() >= 0
    assert J.sum(axis=0) == pytest.approx(PW, rel=1e-9)
    assert J.sum(axis=1) == pytest.approx([0.1] * 10, abs=1e-6)
    assert J[9, -5:].sum() > M.joint_independent(PW)[9, -5:].sum()


def test_copula_at_zero_is_independence_and_rises_with_rho():
    assert M.joint_copula(PW, 0.0) == pytest.approx(M.joint_independent(PW), abs=1e-9)
    top = [M.joint_copula(PW, r)[8:, 8:].sum() for r in (0.0, 0.3, 0.6, 0.9)]
    assert top == sorted(top)


def test_published_table_weights_keep_both_margins():
    J = M.joint_table(PW)
    assert J.min() >= 0
    assert J.sum(axis=0) == pytest.approx(PW, rel=1e-6)
    assert J.sum(axis=1) == pytest.approx([0.1] * 10, rel=1e-9)
    assert J[8:, 8:].sum() / J[8:].sum() > 0.4                            # ONS: about half of the top income quintile is in the top wealth quintile


def test_block_counts_the_households_whose_saving_exceeds_the_bill():
    # two lines, 70% and 30% of households, one adult each; deciles 1 to 5 save 8,000, deciles 6 to 10 save 12,000; the lines pay 10,000 and 20,000
    sav = np.array([8000.0] * 5 + [12000.0] * 5)
    r = M.block(M.joint_independent([0.7, 0.3]), np.ones(2), sav, np.array([[10000.0], [20000.0]]), np.full(10, 40000.0), np.full(10, 10000.0))
    assert r['share_hh'].item() == pytest.approx(0.35)
    assert r['gain_gbp'].item() == pytest.approx(2000.0)
    assert r['by_decile'].ravel().tolist() == pytest.approx([0.0] * 5 + [0.7] * 5)
    assert r['by_line_out'].ravel().tolist() == pytest.approx([0.5, 1.0])


def humped(s):
    return 20.0 * s * np.exp(1.0 - s) / 2.0                              # rises to 10 at s = 1, then falls


def test_solver_takes_the_smallest_scale_and_reports_an_unreachable_target():
    out, seen = M.solve(humped, (0.001, 5.0, 8.0, 15.0), np.geomspace(0.02, 50.0, 12))
    for tg in (5.0, 8.0):
        assert out[tg]['reached'] and out[tg]['scale'] < 1.0 and humped(out[tg]['scale']) == pytest.approx(tg, abs=0.05)
    assert out[0.001]['reached'] and out[0.001]['got'] == pytest.approx(0.001, abs=0.05)
    assert not out[15.0]['reached'] and out[15.0]['got'] == pytest.approx(10.0, abs=0.5)
    assert out[15.0]['got'] == max(seen.values())


def test_heir_cap_clamps_only_the_assessment_of_the_whole_estate(monkeypatch):
    sys.path.insert(0, str(ROOT / 'model'))
    from model_v3.core import kernel as K
    got = []
    monkeypatch.setattr(K, 'assess', lambda book, rate_fn, idx, Wn=None, Wp=None: got.append(float(rate_fn(1.0))))

    def death(book, rate_fn, idx):
        K.assess(book, rate_fn, idx, None, {'A': np.ones(2)})
        K.assess(book, rate_fn, idx, None, {'A': np.zeros(2)})
    monkeypatch.setattr(K, 'step_death', death)
    rate = lambda W: 5.0 * np.asarray(W, float)
    with M.heir_cap(1.0):
        K.step_death(None, rate, 1.0)
    with M.heir_cap(None):
        K.step_death(None, rate, 1.0)
    assert got == [5.0, 1.0, 5.0, 5.0]
    assert K.step_death is death


def test_the_jobs_are_the_sizes_the_definition_states():
    main = [j for j in M.jobs() if j['set'] == 'main']
    assert len(main) * len(M.TARGETS) == 2 * 108
    table = [j for j in M.jobs() if j['set'] == 'tau0_k']
    assert len(table) == 2 * 22                                           # 12 pairs less (0.04, 1), which the main grid holds, two logistic shapes

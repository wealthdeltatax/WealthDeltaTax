"""430c: the majority-block arithmetic of results/430c-ldw-majority/run.py (the weights, the block and the complement, the interpolation). The driver itself runs on Actions."""
import importlib.util
import pathlib

import numpy as np
import pytest

SPEC = importlib.util.spec_from_file_location('ldw_majority_run', pathlib.Path(__file__).parents[2] / 'results' / '430c-ldw-majority' / 'run.py')
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)

INC = np.full(10, 40_000.0)
BILL = np.full(10, 10_000.0)


def pos_of(sav, wdt):
    """(10, N, 1, 1) positions: the decile's saving less the line's WDT (T = 1, P = 1)."""
    return (np.asarray(sav, float)[:, None] - np.asarray(wdt, float)[None, :])[:, :, None, None]


def test_block_share_is_the_weighted_count_of_positive_positions():
    # two lines, 70% and 30% of households; deciles 1 to 5 save 8,000, deciles 6 to 10 save 12,000; line 0 pays 10,000, line 1 pays 20,000
    sav = [8000] * 5 + [12000] * 5
    r = M.blocks(np.array([0.7, 0.3]), pos_of(sav, [10000, 20000]), INC, BILL, None, np.array([1.0, 1.0]))
    # in the block: deciles 6 to 10 on line 0 only (12,000 > 10,000): 0.5 x 0.7 = 0.35
    assert r['share_hh'].item() == pytest.approx(0.35)
    assert r['share_adults'].item() == pytest.approx(0.35)
    assert r['by_decile'].ravel().tolist() == pytest.approx([0.0] * 5 + [0.7] * 5)       # the tenth's own block share
    assert r['by_line_out'].ravel().tolist() == pytest.approx([0.5, 1.0])                # line 0: half its households pay more; line 1: all
    assert r['gain_gbp'].item() == pytest.approx(2000.0)                              # members save 12,000 - 10,000
    assert r['pay_more_gbp'].item() == pytest.approx((0.35 * 2000 + 0.15 * 12000 + 0.15 * 8000) / 0.65)   # the complement's mean extra tax
    assert r['net_gbp_all'].item() == pytest.approx(0.7 * (0.5 * -2000 + 0.5 * 2000) + 0.3 * (0.5 * -12000 + 0.5 * -8000))


def test_adults_weight_the_lines_by_their_adults_and_sum_to_one():
    sav = [15000] * 10
    r = M.blocks(np.array([0.5, 0.5]), pos_of(sav, [10000, 20000]), INC, BILL, None, np.array([1.0, 3.0]))
    # line 0 is in the block for everyone, line 1 for no one; adults: line 0 holds 1 of 4 adults
    assert r['share_hh'].item() == pytest.approx(0.5)
    assert r['share_adults'].item() == pytest.approx(0.25)


def test_a_wdt_of_zero_puts_everyone_in_the_block_and_nobody_in_the_complement():
    r = M.blocks(np.array([0.4, 0.6]), pos_of([5000] * 10, [0, 0]), INC, BILL, None, np.array([2.0, 2.0]))
    assert r['share_hh'].item() == pytest.approx(1.0)
    assert np.isnan(r['pay_more_gbp'].item())
    assert r['gain_pct_tax'].item() == pytest.approx(50.0)                              # 5,000 of a 10,000 old bill


def test_interp_clamps_and_is_monotone_in_x():
    assert M.interp([3.0, 1.0, 2.0], [30.0, 10.0, 20.0], 1.5) == pytest.approx(15.0)
    assert M.interp([1.0, 2.0], [10.0, 20.0], 5.0) == pytest.approx(20.0)

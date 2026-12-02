"""Brief 234c: a path with no value (nan: nobody paid, so no burden exists) is left out of a p10_mean_p90 cell and counted, never reported as zero; a cell with no finite draw stays null and a final run refuses it."""
import numpy as np
import pytest

from model_v3 import run as RUN
from model_v3.out import assemble as A


def test_a_nan_draw_is_left_out_and_counted():
    v = np.arange(1.0, 1001.0)
    v[7] = np.nan
    s = A._stats('p10_mean_p90', v, 'x', True)                                                       # even in a final run
    kept = np.delete(v, 7)
    assert s['n_left_out'] == 1 and s['n_kept'] == 999
    assert s['mean'] == A._round(kept.mean()) and s['p10'] == A._round(np.percentile(kept, 10))


def test_a_cell_without_a_nan_is_as_before_and_has_no_count():
    s = A._stats('p10_mean_p90', np.arange(1.0, 11.0), 'x', True)
    assert set(s) == {'p10', 'mean', 'p90'}


def test_a_cell_with_no_finite_draw_stays_null_and_a_final_run_refuses():
    assert A._stats('p10_mean_p90', np.full(5, np.nan), 'x', False) == {'p10': None, 'mean': None, 'p90': None}
    with pytest.raises(A.AssembleError):
        A._stats('p10_mean_p90', np.full(5, np.nan), 'x', True)


def test_other_summaries_keep_the_old_rule():
    assert A._stats('point_and_range', np.array([1.0, np.nan, 3.0]), 'x', False) == {'point': None, 'lo': None, 'hi': None}


def test_the_range_across_points_carries_the_largest_count_and_fewest_kept():
    cell = lambda **k: {'schedule': 'S', 'horizon': 'h', 'by': {}, 'p10': 1.0, 'mean': 2.0, 'p90': 3.0, **k}
    docs = [{'O2': {'summary': 'p10_mean_p90', 'cells': [c]}} for c in (cell(), cell(n_left_out=1, n_kept=999), cell(n_left_out=2, n_kept=998))]
    out = RUN.scenario_range(docs)['O2']['cells'][0]
    assert out['n_left_out'] == 2 and out['n_kept'] == 998 and out['p10'] == 1.0


def test_the_report_line_names_the_outputs_that_left_a_path_out():
    outs = {'O2': {'cells': [{'n_left_out': 1}, {}]}, 'O3': {'cells': [{}]}}
    assert A.left_out(outs) == '; paths left out of cells: O2 1' and A.left_out({'O3': {'cells': [{}]}}) == ''


def test_a_band_cell_and_o8_keep_their_own_rule_and_an_overall_cell_keeps_the_count():
    cell = lambda band: {'by': {'wealth_band': band}, 'p10': 1.0, 'mean': 2.0, 'p90': 3.0, 'n_left_out': 1, 'n_kept': 999}
    outs = {'O2': {'cells': [cell('overall'), cell('D6_7')]}, 'O8': {'cells': [{'by': {}, 'p10': 1.0, 'mean': 2.0, 'p90': 3.0, 'n_left_out': 454, 'n_kept': 546}]}}
    RUN.mark_no_payer(outs)
    overall, band = outs['O2']['cells']
    assert overall['n_left_out'] == 1 and overall['mean'] == 2.0                                      # the filled cell
    assert band['mean'] == RUN.NO_PAYER and 'n_left_out' not in band                                  # a band with no payer on some path: as before 234c
    assert outs['O8']['cells'][0]['mean'] == RUN.TNM and 'n_kept' not in outs['O8']['cells'][0]       # the target was not met on some path: as before

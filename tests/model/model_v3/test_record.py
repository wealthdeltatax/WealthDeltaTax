"""480c: the recorder. The tier-1 case is worked by hand; the manifest names every exported column."""
import numpy as np
import pytest

import conftest  # noqa: F401  (the path and the numerics)
from model_v3.core import record as rc, waterfall as wf


def fund():
    """Two years, no receipts and no return, S 1 and L 10 at the start, s 6 and A 0 so nothing is restored. Year 1's refund of 3: S pays 1, L pays 2, nothing unpaid (tier 1). Year 2's of 100: S empty, L pays its 8, 92 unpaid (tier 2)."""
    ref = np.array([[3.0], [100.0]])
    return wf.waterfall_fund(np.zeros((2, 1)), ref, np.zeros((2, 1)), cfg=dict(cap=False), A=np.zeros((2, 1)), S0=1.0, L0=10.0)


def test_tier_one_is_the_long_reserve_paying_with_nothing_left_unpaid():
    f = fund()
    assert f['dL_refund'].ravel().tolist() == [2.0, 8.0] and f['unpaid'].ravel().tolist() == [0.0, 92.0]
    one, two = rc.tiers(f)
    assert one.ravel().tolist() == [True, False] and two.ravel().tolist() == [False, True]
    assert rc.tiers({**f, 'gov_draw': np.array([[1.0], [0.0]])})[0].ravel().tolist() == [False, False]     # under the backstop a government draw is tier 2


def run():
    f = fund()
    f['unmet'] = np.array([[0.05, 0.0], [3.0, 0.0]])
    for k in ('l_backstop_flag', 'refund_unpaid_flag'):
        f[k] = np.hstack([f[k], np.zeros((2, 1), bool)])
    r = dict(gdp=np.full((2, 2), 100.0), M1b=np.full((2, 2), 2.0), fund=f,
             repl=dict(started=np.ones((2, 2), bool), pace=np.array([[1.0, 0.0], [-0.5, 0.0]]), reinstated=np.array([[0.0, 0.0], [4.0, 0.0]]), T={('all', 1.0): np.array([2, 0])}))
    return rc.read(r)


def test_the_columns_series_and_cell_hold_what_the_manifest_names():
    cols, series, cell = run()
    assert list(cols) == list(rc.COLUMNS) and list(cell) == list(rc.CELL) and set(series) == {f'{n}_p{q}' for n in rc.SERIES for q in (10, 50, 90)}
    assert all(v.dtype == np.dtype(rc.COLUMNS[n][0]) and v.shape == (2,) for n, v in cols.items())
    assert cell['tier1_paths_pct'] == 50.0 and cell['tier2_paths_pct'] == 50.0 and cell['unfinished_paths_pct'] == 50.0
    assert [cell[f'shortfall_paths_pct_gt_{k}'] for k in rc.THRESHOLDS] == [50.0, 50.0, 50.0, 50.0, 50.0]
    assert cols['shortfall_years_gt_0p01'].tolist() == [2, 0] and cols['shortfall_years_gt_0p1'].tolist() == [1, 0] and cols['shortfall_peak_pct_gdp'].tolist() == [3.0, 0.0]
    assert cols['pace_changes'].tolist() == [1, 0] and cols['pace_mean_size'].tolist() == [1.5, 0.0] and cols['reinstate_changes'].tolist() == [1, 0] and cols['reinstate_mean_size'].tolist() == [4.0, 0.0]
    assert (series['rate_multiplier_p50'] == 1.0).all() and (series['threshold_multiple_p90'] == 1.0).all() and (series['levy_pct_gdp_p50'] == 2.0).all()


def test_changes_counts_sizes_and_reversals_only_in_live_years():
    level = np.array([[0.0], [1.0], [2.0], [2.0], [1.0], [3.0]])
    n, size, rev = rc.changes(level, np.ones((6, 1), bool))
    assert (n.item(), size.item(), rev.item()) == (4, 1.25, 2)
    assert rc.changes(level, np.zeros((6, 1), bool))[0].item() == 0


def test_a_run_without_the_waterfall_is_refused():
    with pytest.raises(ValueError):
        rc.read(dict(gdp=np.ones((2, 1))))

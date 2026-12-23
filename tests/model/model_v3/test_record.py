"""480c: the recorder. The tier-1 case is worked by hand; the manifest names every exported column."""
import numpy as np
import pytest

import conftest  # noqa: F401  (the path and the numerics)
from model_v3.core import council_policy as cpo
from model_v3.core import fund_gap as fg
from model_v3.core import record as rc, replacement as rp, waterfall as wf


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


def test_coverage_by_hand_on_two_paths():
    """100 years, GDP flat at 1000, running cost 0. Path 0 returns 5%: p 0.05. Path 1 returns 0: p is the floor 0.01. T 10, L 400, D 20: T + p L = 30 and 14, so path 0 is covered at 1.5 and path 1 is not, at 0.7.
    The completed-plan D is 40: neither, 0.75 and 0.35. Year 30 of path 1 has D 0: covered, and left out of the ratio."""
    T = 100
    both = lambda a, b: np.tile([a, b], (T, 1)).astype(float)
    D = both(20.0, 20.0)
    D[29, 1] = 0.0
    out = rc.coverage(dict(T_net=both(10, 10), rr=both(0.05, 0.0), o=0.0, L=both(400, 400), D=D, D_full=both(40, 40)), both(1000, 1000))
    assert (out['cover_paths_pct_y100'], out['cover_ratio_p50_y100'], out['cover_d_zero_pct_y100']) == (50.0, pytest.approx(1.1), 0.0)
    assert (out['cover_paths_pct_y30'], out['cover_ratio_p50_y30'], out['cover_d_zero_pct_y30']) == (100.0, pytest.approx(1.5), 50.0)
    assert (out['cover_full_paths_pct_y100'], out['cover_full_ratio_p50_y100']) == (0.0, pytest.approx(0.55))
    assert [out[f'cover_{n}_pct_gdp_p50_y100'] for n in ('t', 'pl')] == pytest.approx([1.0, 1.2]) and out['cover_d_pct_gdp_p50_y100'] == 2.0
    assert np.isnan(out['cover_paths_pct_y200']) and set(out) == {n for n in rc.CELL if n.startswith('cover_')}


def test_the_rate_reads_three_years_up_to_the_year_and_no_later_one():
    gdp = 1000.0 * np.cumprod([[1.0], [1.02], [1.02], [1.02], [1.02], [1.02]], axis=0)
    rr = np.array([[0.5], [0.05], [0.08], [0.11], [0.05], [0.9]])
    p = rc.rate(rr, gdp, 100.0).ravel()                                                        # 100 basis points of cost
    assert p[0] == rc.RG_MIN == fg.RG_MIN and p[1] == pytest.approx(0.02) and p[3] == pytest.approx((0.03 + 0.06 + 0.09) / 3 - 0.01)
    assert p[4] == pytest.approx((0.06 + 0.09 + 0.03) / 3 - 0.01)                              # year 6's return is not read


def test_t_is_receipts_less_refunds_less_the_top_up_of_s():
    """S 0 with a target of 6 (s 6 x A 1): of the year's 10 received less the 3 refunded from L, S takes its 6, so T is 1."""
    f = wf.waterfall_fund(np.array([[10.0]]), np.array([[3.0]]), np.zeros((1, 1)), cfg=dict(cap=False, s=6.0), A=np.ones((1, 1)), L0=10.0)
    assert f['S'].item() == 6.0 and f['T_net'].item() == pytest.approx(10.0 - 3.0 - 6.0)


def test_the_councils_release_is_counted_where_it_fires():
    T, P = 60, 4
    gdp = 1000.0 * np.cumprod(np.full((T, P), 1.015), axis=0)
    g = np.random.default_rng(481)
    spec = dict(n_one=3, x=0.05, council=dict(levels=5, r_low=10.0, r_high=30.0, lag=1), policy=cpo.setting(dict(council_policy=dict(), council_target=dict(m=1), fund_release=1.0)))
    hook = rp.Replacement(dict(a=9.0, b=6.0, c=7.0), gdp, spec)
    f = wf.waterfall_fund(0.08 * gdp * g.uniform(0.8, 1.2, (T, P)), 0.01 * gdp * g.uniform(0, 1, (T, P)), g.normal(0.05, 0.1, (T, P)), gdp, dict(cap=False, n=3), hook)
    assert (f['release_cut'] > 0).any() and (f['D_full'] > 0).all()
    cols, _, _ = rc.read(dict(gdp=gdp, M1b=np.zeros((T, P)), fund=f, repl=hook.result()))
    assert cols['release_changes'].tolist() == (f['release_cut'] > 0).sum(axis=0).tolist() and cols['release_changes'].max() > 0
    g = wf.waterfall_fund(np.array([[10.0]]), np.array([[3.0]]), np.zeros((1, 1)), cfg=dict(cap=False, s=15.0), A=np.ones((1, 1)), L0=10.0)
    assert g['dL_S'].item() == pytest.approx(5.0) and g['T_net'].item() == pytest.approx(10.0 - 3.0 - 10.0)        # 494c: L's 5 into S is not taken from T


def test_t_counts_a_refund_paid_from_s_once():
    """495c, S0 6, 10 received. Refund 3 paid from S and refilled: T 7. Target 10: the 4 beyond the refill is taken, T 3. After a 50% loss (S 3), refund 2: 5 go in, 3 beyond the refund, T 5."""
    one = lambda v: np.full((1, 1), float(v))
    for r, ref, s, want in ((0.0, 3, 6.0, 7.0), (0.0, 3, 10.0, 3.0), (-0.5, 2, 6.0, 5.0)):
        f = wf.waterfall_fund(one(10), one(ref), one(r), cfg=dict(cap=False, s=s), A=one(1), S0=6.0, L0=10.0)
        assert f['paidS'].item() == ref and f['T_net'].item() == pytest.approx(want)

"""442c: the arithmetic of results/442c-run11 (measures.py, export.py) on toy inputs: no walk, no model."""
import gzip
import csv
import importlib.util
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).parents[2] / 'results' / '442c-run11'
sys.path.insert(0, str(HERE))
import measures as M  # noqa: E402

_s = importlib.util.spec_from_file_location('run11_export', HERE / 'export.py')
EXP = importlib.util.module_from_spec(_s)
_s.loader.exec_module(EXP)


def test_fund_record_counts_and_multiples_exactly():
    T, P = 300, 4
    gdp = np.ones((T, P))
    stock = np.zeros((T, P))
    stock[99] = [0.5, 1.5, 3.0, 6.0]                      # 50, 150, 300, 600 % of GDP at year 100
    idn = np.zeros((T, P))
    idn[99] = [100.0, 100.0, 100.0, 0.0]                  # F* of 100% for the first three, zero for the fourth
    row, arr = M.fund_record(stock, gdp, idn)
    assert row['r3_gt_1xFstar_pct_y100'] == 75.0          # 150, 300 and (F* zero, fund positive) 600 are above 1 F*; 50 is not
    assert row['r3_gt_2xFstar_pct_y100'] == 50.0          # 300 and 600
    assert row['r3_gt_3xFstar_pct_y100'] == 25.0          # 300 is not above 3 F* (equal); 600 is (F* zero)
    assert row['r3_gt_100pctgdp_pct_y100'] == 75.0 and row['r3_gt_500pctgdp_pct_y100'] == 25.0
    assert row['r3_fstar_zero_pct_y100'] == 25.0
    assert abs(row['r3_mult_p50_y100'] - 1.5) < 1e-12     # multiples 0.5, 1.5, 3.0 over the paths with F* > 0
    assert arr['r3_fund'].shape == (6, P) and list(arr['r3_labels']) == ['30', '50', '100', '200', '300', 'peak']
    assert row['r3_peak_year_p50'] == 100.0


def test_wquantile_matches_numpy_on_equal_weights_and_respects_weights():
    v = np.arange(1.0, 101.0)
    got = M.wquantile(v, np.ones(100), (50,))[0]
    assert abs(got - 50.5) < 1e-9
    heavy = M.wquantile([0.0, 10.0], [1.0, 99.0], (50,))[0]
    assert heavy > 9.0
    assert all(np.isnan(M.wquantile([np.nan], [1.0])))


def test_burden_stats_gross_less_refund_is_net_and_life_leaves_the_death_out():
    rng = np.random.default_rng(3)
    T, N, P = 100, 5, 7
    net = rng.normal(0.5, 1.0, (T, N, P))
    death = np.where(rng.random((T, N, P)) < 0.05, rng.random((T, N, P)), 0.0)
    w0 = rng.uniform(50, 100, (T, N, P))
    st = M.burden_stats(net, death, w0, np.ones(N) * 10, np.ones((T, P)))
    d = st['gross_wealth_m1_30'] - st['refund_wealth_m1_30'] - st['net_wealth_m1_30']
    assert np.nanmax(np.abs(d)) < 1e-9
    assert np.nanmax(np.abs(st['life_wealth_m1_30'] - (st['net_wealth_m1_30'] - 100.0 * (death[:30] / w0[:30]).mean(axis=0)))) < 1e-9
    assert np.allclose(st['net_wealth_y10'], 100.0 * net[9] / w0[9])


def test_r1_rows_filter_and_labels_the_lines_not_payers():
    rng = np.random.default_rng(4)
    N, P = 6, 20
    stats = {'net_wealth_m1_30': rng.random((N, P))}
    kept = np.zeros(P, bool)
    kept[:5] = True
    rows = M.r1_rows(stats, np.ones(N), np.array(['', '', 'D10', 'D10', 'D10', 'D10']), kept, dict(sit='a'), line=np.array(list('abcdef')))
    by = {(r['group'], r['filter']): r for r in rows}
    assert by[('all', 'kept_paths')]['paths'] == 5 and by[('all', 'all_paths')]['paths'] == 20
    assert by[('D1-3', 'all_paths')]['lines'] == 2 and ('line c', 'kept_paths') in by
    assert by[('all', 'kept_paths')]['kept_share_pct'] == 25.0
    assert by[('all', 'all_paths')]['p10'] <= by[('all', 'all_paths')]['p50'] <= by[('all', 'all_paths')]['p99']


def test_pair_key_is_the_same_for_a_csv_row_and_a_native_row_and_digit_compare_finds_a_change():
    csv_row = dict(arm='C', sit='a', x='30.0', levy='N1', seed='20261118', a='0', n='1000', W='', R='', z='', gross='False', req='', rows='', coupled='', thr='', p2_f='', p2_year='', ctl_lag='1', fail_pct='0.1', seconds='70')
    native = dict(arm='C', sit='a', x=30.0, levy='N1', seed=20261118, a=0, n=1000, W=None, R=None, z=None, gross=False, req='', rows='', coupled=None, thr='', p2_f='', p2_year='', ctl_lag=1, fail_pct=0.1, seconds=3.0)
    assert M.pair_key(csv_row) == M.pair_key(native)
    same = M.digit_compare([native], [csv_row])
    assert same['pairs'] == 1 and same['max_rel'] == 0.0 and not same['differing_columns']
    moved = M.digit_compare([dict(native, fail_pct=0.1 + 1e-6)], [csv_row])
    assert moved['max_rel'] > 1e-9 and 'fail_pct' in moved['differing_columns']
    un = M.digit_compare([dict(native, seed=1)], [csv_row])
    assert un['pairs'] == 0 and un['new_unpaired'] == 1 and un['old_unpaired'] == 1


def test_identity_is_436cs_formula():
    D = np.array([[10.0, 20.0]])
    idn = M.identity(D, np.array([[2.0, 30.0]]), np.array([[3.0, 0.0]]), np.array([0.05]))
    assert np.allclose(idn, [[5.0 / 0.048, 0.0]])
    flo = M.identity(D, np.zeros((1, 2)), np.zeros((1, 2)), np.array([0.0]))
    assert np.allclose(flo, D / 0.01)                      # the floor of the denominator is RG_MIN


def test_export_has_flags_not_one_success_field_and_the_manifest_says_unknown_is_not_failed(tmp_path):
    p = tmp_path / 'rows.csv'
    with open(p, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['stage', 'arm', 'sit', 'x', 'levy', 'seed', 'a', 'n', 'paths', 'horizon', 'nph', 'fail_pct', 'fail100_pct', 'six_never_pct', 'nine_never_pct', 'unpaid_refund_paths_pct', 'r3_fund_gdp_p50_y100'])
        w.writeheader()
        w.writerow(dict(stage='base', arm='C', sit='a', x='30.0', levy='N1', seed='20261118', a='0', n='1000', paths='1000', horizon='300', nph='0', fail_pct='0.1', fail100_pct='0.1', six_never_pct='0', nine_never_pct='42.3', unpaid_refund_paths_pct='0', r3_fund_gdp_p50_y100='242'))
    out, cols = EXP.build([p])
    assert 'success' not in cols and 'breach_any_year_pct' in cols and 'run10_fail_pct' in cols and 'r3_fund_gdp_p50_y100' in cols
    assert out[0]['death_phases'] == 10 and out[0]['fund_return'] == 4.74
    m = EXP.manifest(out, cols, [], None)
    assert 'unknown, not failed' in m['statement'] and m['axes'] and 'r3_fund' in m['npz_keys']
    json.dumps(m, default=str)

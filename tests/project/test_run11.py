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


# ---------------------------------------------------------------- R5: the chart series
class _Hk:
    names = [f'tax{i}' for i in range(10)]

    def __init__(self, T, P):
        self.PHI = np.zeros((T, 10, P))
        self.PHI[:, :, :] = np.linspace(0, 1, T)[:, None, None]

    def phi_group(self, group=None):
        return self.PHI[:, :9, :].mean(axis=1)


def _toy(T=300, P=200, seed=1):
    rng = np.random.default_rng(seed)
    gdp = np.ones((T, P))
    f = dict(stock=rng.random((T, P)), S_short=rng.random((T, P)) * 0.3, L=rng.random((T, P)) * 0.7, due=rng.random((T, P)) * 0.01, paidS=rng.random((T, P)) * 0.001, paidL=rng.random((T, P)) * 0.001, unmet=rng.random((T, P)) * 0.0002)
    r = dict(M1a=np.full((T, P), 2.0), M1b=np.full((T, P), 1.0), M1d=np.full((T, P), 3.0), gdp=gdp)
    return r, f, _Hk(T, P), np.full((T, P), 50.0), gdp


def test_series_arrays_name_each_source_and_one_seed_pools_exactly():
    r, f, hk, idn, gdp = _toy()
    arrs, first = M.ser_arrays(r, f, hk, idn, gdp, bloc=np.full(gdp.shape, 0.25))
    assert np.allclose(arrs['fund'], 100.0 * f['stock']) and np.allclose(arrs['refund_reserve_S'], 100.0 * f['S_short']) and np.allclose(arrs['replacement_commitment_L'], 100.0 * f['L'])
    assert np.allclose(arrs['receipts'], 3.0) and np.allclose(arrs['breakeven_fund_Fstar'], 50.0) and np.allclose(arrs['block_share'], 25.0)
    assert np.allclose(arrs['refunds_paid_cumulative'][-1], arrs['refunds_paid'].sum(axis=0)) and np.allclose(arrs['treasury_draw'], 0.0)   # no gov_draw in this toy
    assert sum(k.startswith(M.TAX_QUANTITY) for k in arrs) == 9
    assert (first > 0).all() and first.max() <= 300                                                       # unmet up to 0.02 % of GDP: above the 0.01 tier in most years
    sk = M.sketch(arrs['fund'])
    assert sk.shape == (len(M.SER_YEARS), len(M.SER_LEVELS))
    exact = np.percentile(arrs['fund'][np.array(M.SER_YEARS) - 1], [10, 50, 90], axis=1).T
    assert np.allclose(M.pool_sketches([sk]), exact, atol=1e-4)                                             # one seed: exact (float32 rounding only)
    assert M.breach_curve(first)[-1] == 100.0 and (np.diff(M.breach_curve(first)) >= 0).all()


def test_pooling_three_seeds_stays_near_the_exact_pooled_percentile():
    sk, raw = [], []
    for s in (1, 2, 3):
        a = np.random.default_rng(s).normal(loc=s * 0.3, size=(300, 400))
        raw.append(a[np.array(M.SER_YEARS[:5]) - 1])
        sk.append(M.sketch(a, years=M.SER_YEARS[:5]))
    pooled = M.pool_sketches(sk)
    exact = np.percentile(np.concatenate(raw, axis=1), [10, 50, 90], axis=1).T
    assert np.abs(pooled - exact).max() < 0.10                                                              # seeds whose means differ by 0.3 sd (a stress): 0.1 sd is two standard errors of a P90 on 1,200 paths (0.05), so it is inside the sampling noise of the exact value


def test_build_series_pools_a_cells_seeds_and_skips_windows_cells(tmp_path):
    for s_i, seed in enumerate((20261118, 20261125)):
        d = tmp_path / f'part{s_i}'
        (d / 'frag').mkdir(parents=True)
        r, f, hk, idn, gdp = _toy(P=100, seed=seed % 7)
        arrs, first = M.ser_arrays(r, f, hk, idn, gdp)
        z = {f'ser_q_{k}': M.sketch(v) for k, v in arrs.items()}
        z.update(ser_breach=M.breach_curve(first), ser_years=np.array(M.SER_YEARS, np.int16), ser_n=np.array(100))
        np.savez_compressed(d / 'frag' / 'job00000.npz', **z)
        with open(d / 'rows.csv', 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=['job', 'stage', 'arm', 'sit', 'x', 'levy', 'seed', 'a', 'n', 'nph'])
            w.writeheader()
            w.writerow(dict(job=0, stage='base', arm='C', sit='a', x=30.0, levy='N1', seed=seed, a=0, n=1000, nph=0))
    rows, summ = EXP.build_series([tmp_path / 'part0' / 'rows.csv', tmp_path / 'part1' / 'rows.csv'])
    assert summ['cells'] == 1 and {r_['n_paths'] for r_ in rows} == {200}
    assert {r_['quantity'] for r_ in rows} >= {'fund', 'breach_cumulative', 'replaced_share_tax0'} and 'block_share' not in {r_['quantity'] for r_ in rows}
    assert all(r_['p10'] <= r_['p50'] + 1e-9 <= r_['p90'] + 2e-9 for r_ in rows if r_['quantity'] == 'fund')
    summ2 = EXP.write_series(tmp_path, [tmp_path / 'part0' / 'rows.csv'])
    mf = EXP.series_manifest(summ2, 'run-x')
    assert mf['schema_version'] == 1 and mf['source_status'] == 'provisional' and mf['sha256'] and 'breach_cumulative' in mf['quantities'] and list(mf['columns']) == EXP.SERIES_COLS
    assert len(list(csv.DictReader(gzip.open(tmp_path / 'series.csv.gz', 'rt')))) == summ2['rows']


def test_job_lists_build_with_the_fund_return_keyword():
    """The ph15 and ph10 lists pass the fund return as `R=` beside run 10's module: a clash of names once made both lists raise (found at the 442c re-dry; the dry builds its own jobs and never called them)."""
    import types
    src = (HERE / 'run.py').read_text().split("if A_.plan:")[0]
    ns = {'__name__': 'r11', '__file__': str(HERE / 'run.py')}
    old = sys.argv
    sys.argv = ['x', '--stage', 'ph15', '--plan']
    try:
        exec(compile(src, 'run.py', 'exec'), ns)
    finally:
        sys.argv = old
    R = types.SimpleNamespace(BASE_CTL=dict(lag=1), job=lambda arm, sit, x, seed, **kw: dict(arm=arm, sit=sit, x=float(x), seed=seed, n=1000, **kw))
    a, b = ns['lists_ph15'](R), ns['lists_ph10'](R)
    assert len(a) == 240 and len(b) == 120 and {j['nph'] for j in a} == {15} and {j['nph'] for j in b} == {10} and {j['R'] for j in b} == {3.5, 5.5}


def test_pair_key_keeps_every_seed_apart():
    """The first digit run paired seed 20261118 with 20261201's row: `:g` formatting gave both the key 2.02612e+07."""
    ks = {M.pair_key(dict(arm='C', sit='a', x='5.0', seed=s, n='1000')) for s in ('20261118', '20261125', '20261201')}
    assert len(ks) == 3
    assert M.pair_key(dict(arm='C', x='5', seed='20261118')) == M.pair_key(dict(arm='C', x='5.0', seed='20261118.0'))


def test_cumulative_burden_is_a_ratio_of_the_window_sums_and_keeps_refunds_and_zero_years():
    """472c: 100 x the window's sum of net (refunds negative, the death part in) over the window's mean start-of-year wealth; zero-wealth years stay in the mean; a zero-mean window is missing; every old statistic is unchanged."""
    rng = np.random.default_rng(7)
    T, N, P = 100, 3, 4
    net = rng.normal(0.5, 1.0, (T, N, P))
    death = np.where(rng.random((T, N, P)) < 0.05, 2.0, 0.0)
    w0 = rng.uniform(50, 100, (T, N, P))
    w0[:10, 0, :] = 0.0                                    # a line with no wealth in years 1 to 10: those years stay in the mean
    w0[:, 1, 0] = 0.0                                      # one line and path with no wealth at all: missing
    st = M.burden_stats(net, death, w0, np.ones(N) * 10, np.ones((T, P)))
    for lo, hi in ((1, 30), (31, 100)):
        got = st[f'net_cumulative_wealth_m{lo}_{hi}']
        s = slice(lo - 1, hi)
        with np.errstate(divide='ignore', invalid='ignore'):
            want = 100.0 * net[s].sum(axis=0) / w0[s].mean(axis=0)
        ok = w0[s].mean(axis=0) > 0
        assert np.allclose(got[ok], want[ok], rtol=1e-12) and np.isnan(got[~ok]).all() and (~ok).sum() == 1
        assert np.isnan(got[1, 0]) and np.isfinite(got[2, 0])
    assert np.isfinite(st['net_cumulative_wealth_m1_30'][0]).all()          # years 1 to 10 at zero wealth, the other 20 positive: finite, not missing
    assert M.CUMULATIVE == ('net_cumulative_wealth_m1_30', 'net_cumulative_wealth_m31_100')
    old = M.burden_stats(net, death, w0, np.ones(N) * 10, np.ones((T, P)))
    assert [k for k in st if k not in M.CUMULATIVE] == [k for k in old if k not in M.CUMULATIVE] and 'net_wealth_m1_30' in st


def test_r1_compare_pairs_every_stored_stat_and_sees_a_perturbation():
    base = dict(arm='C', sit='a', x='30.0', seed='20261118', ret='4.74', group='all', filter='all_paths', lines='140', paths='1000', kept_share_pct='80.0', p10='0.1', p25='0.2', p50='0.3', p75='0.4', p90='0.5', p99='0.9')
    old = [dict(base, stat='net_wealth_m1_30'), dict(base, stat='net_wealth_y10', p50='nan', p10='nan', p25='nan', p75='nan', p90='nan', p99='nan'), dict(base, stat='net_cumulative_wealth_m1_30', p50='4.0')]
    new = [dict(r) for r in old]
    ok = M.r1_compare(new, old)
    assert ok['pairs'] == 3 and ok['new_unpaired'] == 0 and ok['old_unpaired'] == 0 and ok['max_rel'] == 0 and not ok['differing_columns']
    bad = M.r1_compare([dict(new[0], p50='0.3000001')] + new[1:], old)
    assert bad['max_rel'] > 1e-9 and bad['differing_columns'] == {'p50': 1}
    assert M.r1_compare(new[1:], old)['old_unpaired'] == 1
    assert M.r1_compare(new + [dict(base, stat='cum_own_end_m1_30')], old)['new_unpaired'] == 1                                  # a statistic not stored is reported, not skipped


def test_denominator_stats_hand_numbers_the_split_the_lifetime_and_the_structural_check():
    """473c: two death blocks of two lines, 130 years. Block 0 dies in years 15, 45, 75, 105; block 1 in 30, 60, 90, 120. A death year pays 6: heir 3, assessment 2, settlement 1; every year pays 1 in life."""
    T, nb, L, P = 130, 2, 2, 2
    N = nb * L
    w0 = np.broadcast_to((100.0 * 1.02 ** np.arange(T))[:, None, None], (T, N, P)).copy()
    death, heir, assess = (np.zeros((T, N, P)) for _ in range(3))
    for b, ys in M.death_years(nb, T).items():
        for y in ys:
            death[y - 1, b * L:(b + 1) * L], heir[y - 1, b * L:(b + 1) * L], assess[y - 1, b * L:(b + 1) * L] = 6.0, 3.0, 2.0
    net = 1.0 + death
    assert M.death_years(nb, T)[0][:4] == [15, 45, 75, 105] and M.death_years(nb, T)[1][:4] == [30, 60, 90, 120]
    assert M.death_years_ok(death, nb) == 0
    bad = death.copy()
    bad[0, 0, 0] = 1.0
    assert M.death_years_ok(bad, nb) == 1
    d = M.denominator_stats(net, death, heir, assess, w0, nb)
    mean30 = w0[:30, 0, 0].mean()
    assert np.allclose(d['cum_all_start_m1_30'][0], 100.0 * 36.0 / 100.0)                       # block 0: 30 in life and one death year (6) over the start wealth 100
    assert np.allclose(d['cum_own_start_m1_30'][0], 33.0)                                        # the heir's 3 taken out
    assert np.allclose(d['cum_heir_mean_m1_30'][0], 100.0 * 3.0 / mean30)
    assert np.allclose(d['cum_life_mean_m1_30'][0], 100.0 * 30.0 / mean30)
    assert np.allclose(d['cum_settle_mean_m1_30'][0], 100.0 * 1.0 / mean30) and np.allclose(d['cum_assess_mean_m1_30'][0], 100.0 * 2.0 / mean30)
    assert np.allclose(d['cum_all_end_m1_30'][0], 100.0 * 36.0 / w0[30, 0, 0])
    assert np.allclose(d['cum_all_peak_m1_30'][0], 100.0 * 36.0 / w0[29, 0, 0])
    chg = w0[31, 0, 0] - w0[0, 0, 0] + 0.0                                                       # (checked below through the sum of the yearly change)
    cg = sum(w0[t + 1, 0, 0] - w0[t, 0, 0] + net[t, 0, 0] for t in range(30))
    assert np.allclose(d['cum_own_chg_m1_30'][0], 100.0 * 33.0 / cg)
    assert np.allclose(d['wealth_growth_pa_m1_30'][0], 2.0)
    assert np.allclose(d['wealth_end_start_m1_30'][0], 100.0 * 1.02 ** 30)
    assert np.allclose(d['net_wealth_y1'][0], 100.0 * net[0, 0, 0] / w0[0, 0, 0]) and 'net_wealth_y10' not in d
    assert np.allclose(d['net_chg_y5'][0], 100.0 * net[4, 0, 0] / (w0[5, 0, 0] - w0[4, 0, 0] + net[4, 0, 0]))
    own_life = 30.0 + 3.0                                                                         # a complete lifetime inside years 31 to 100: 30 years in life and the death year's settlement and assessment (the heir's 3 left out)
    assert np.allclose(d['life1_own_death_wealth_m31_100'][0], 100.0 * own_life / w0[74, 0, 0])   # block 0: deaths 45 and 75, years 46 to 75
    assert np.allclose(d['life1_own_peak_wealth_m31_100'][0], 100.0 * own_life / w0[74, 0, 0])    # wealth only rises, so the peak is the wealth at death
    assert np.allclose(d['life1_heir_start_m31_100'][0], 100.0 * 3.0 / w0[44, 0, 0])
    assert np.allclose(d['life1_wealth_end_start_m31_100'][0], 100.0 * w0[74, 0, 0] / w0[45, 0, 0])
    assert np.allclose(d['life1_own_death_wealth_m31_100'][L], 100.0 * own_life / w0[59, 0, 0])   # block 1: deaths 30 and 60, years 31 to 60
    assert np.isnan(d['life1_own_death_wealth_m1_30']).all()                                      # fewer than one complete lifetime in years 1 to 30: missing, for every line
    assert np.isnan(M._cr(np.array([1.0]), np.array([0.0]))[0]) and M.is_denominator_stat('cum_own_end_m1_30') and not M.is_denominator_stat('net_wealth_y30') and not M.is_denominator_stat('net_cumulative_wealth_m1_30')


def test_the_denominators_export_matches_its_manifest_and_adds_no_r1_statistic():
    """473c: the file is the one the manifest names (rows, bytes, sha256), its statistics are the manifest's, none is one of r1.csv.gz's, and the death part's final-period assessment is zero in every printed row of the named lines."""
    import hashlib
    man = json.load(open(HERE / 'export' / 'manifest.json'))['r1_denominators']
    raw = (HERE / 'export' / 'r1-denominators.csv.gz').read_bytes()
    assert len(raw) == man['bytes'] and hashlib.sha256(raw).hexdigest() == man['sha256']
    rows = list(csv.DictReader(gzip.open(HERE / 'export' / 'r1-denominators.csv.gz', 'rt')))
    r1 = {r['stat'] for r in csv.DictReader(gzip.open(HERE / 'export' / 'r1.csv.gz', 'rt'))}
    assert len(rows) == man['rows'] == 73440 and sorted({r['stat'] for r in rows}) == man['statistics'] and not ({r['stat'] for r in rows} & r1)
    assert all(M.is_denominator_stat(r['stat']) for r in rows)
    assert all(float(r['p50']) == 0.0 and float(r['p90']) == 0.0 for r in rows if r['stat'].startswith('cum_assess_mean') and r['filter'] == 'all_paths' and r['group'].startswith('line RL'))
    assert all(r['p50'] in ('nan', '') for r in rows if r['stat'].startswith('life1_') and r['stat'].endswith('_m1_30'))

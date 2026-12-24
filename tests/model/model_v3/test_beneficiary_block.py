"""Brief 443c S2: core/support.py's yearly block of the individual, its four time measures, the benefit size and the materiality cut, and the death-phase window of the yearly bill. Numpy only."""
import importlib.util
import pathlib

import numpy as np
import pytest

from model_v3.core import support as su

ROOT = pathlib.Path(__file__).parents[3]


def test_the_window_is_the_death_phase_spacing_and_follows_the_phase_count():
    assert [su.phase_window(n) for n in (6, 10, 15, 30)] == [5, 3, 2, 1] and su.phase_window(60) == 1 and su.phase_window(10, G=60) == 6


def test_smooth_is_identity_at_one_year_and_the_period_mean_on_a_phase_series():
    x = np.random.default_rng(1).normal(size=(12, 3, 2))
    assert np.array_equal(su.smooth(x, 1), x)
    s = np.tile([1.0, 1.0, 10.0], 8)[:, None]                                          # a death every third year: 1, 1, 10
    assert np.allclose(su.smooth(s, 3)[1:-1], 4.0)                                     # every interior year carries the period mean
    assert su.smooth(s, 3)[0, 0] == pytest.approx(1.0) and su.smooth(s, 3)[-1, 0] == pytest.approx(5.5)       # the end years average the two years that exist
    assert np.allclose(su.smooth(np.arange(6.0)[:, None], 2)[:, 0], [0.5, 1.5, 2.5, 3.5, 4.5, 5.0])      # an even window looks one year ahead; the end year averages what exists


def test_the_bill_series_drops_the_horizon_year_and_removes_the_death_calendar():
    cash = np.tile([1.0, 1.0, 10.0], 11)[:31, None, None].copy()                       # T + 1 = 31 years of cash; year 31 is the horizon settlement
    cash[-1] = 1e6
    b = su.bill_series(cash, n_phase=10)
    assert b.shape == (30, 1, 1) and np.allclose(b[1:-1], 4.0) and b.max() < 20
    assert su.bill_series(cash, n_phase=30).shape == (30, 1, 1) and np.array_equal(su.bill_series(cash, n_phase=30)[:, 0, 0], cash[:-1, 0, 0])


def test_time_measures_on_a_worked_path():
    b = np.array([0.2, 0.4, 0.5, 0.6, 0.3, 0.3, 0.55, 0.7, 0.8])[:, None]
    r = su.time_measures(b, lines=(0.5, 0.3, 0.4))
    h = r[0.5]
    assert h['first'][0] == 3 and h['stay'][0] == 7 and h['f_below'][0] == pytest.approx(4 / 9) and h['f_after'][0] == pytest.approx(2 / 6) and h['s_max'][0] == 2 and h['reached'][0]
    assert r[0.3]['first'][0] == 2 and r[0.3]['stay'][0] == 2 and r[0.3]['s_max'][0] == 0 and r[0.3]['f_below'][0] == pytest.approx(1 / 9)
    assert r[0.4]['first'][0] == 2 and r[0.4]['stay'][0] == 7 and r[0.4]['s_max'][0] == 2


def test_time_measures_never_reaching_last_year_only_and_falling_back():
    never, last, fall = (np.array(v)[:, None] for v in ([0.2] * 5, [0.1, 0.2, 0.3, 0.2, 0.5], [0.6, 0.7, 0.4, 0.4, 0.4]))
    n = su.time_measures(never)[0.5]
    assert n['first'][0] == 0 and n['stay'][0] == 0 and n['f_below'][0] == 1.0 and np.isnan(n['f_after'][0]) and np.isnan(n['s_max'][0]) and not n['reached'][0]
    la = su.time_measures(last)[0.5]
    assert la['first'][0] == 5 and la['stay'][0] == 5 and la['s_max'][0] == 0 and np.isnan(la['f_after'][0]) and la['f_below'][0] == pytest.approx(0.8)
    f = su.time_measures(fall)[0.5]
    assert f['first'][0] == 1 and f['stay'][0] == 0 and f['s_max'][0] == 3 and f['f_after'][0] == pytest.approx(3 / 4) and f['f_below'][0] == pytest.approx(0.6)
    two = su.time_measures(np.hstack([never, fall]))[0.5]                              # paths are independent columns
    assert two['first'].tolist() == [0, 1] and np.isnan(two['s_max'][0]) and two['s_max'][1] == 3


def naive(phi, inc, bill, aph, J, m):
    T, P, L = phi.shape[0], phi.shape[2], len(aph)
    share, hh, mat, gm = np.zeros((T, P)), np.zeros((T, P)), np.zeros((len(m), T, P)), np.full((T, P), np.nan)
    w, a = J / J.sum(), J * aph[None, :] / (J * aph[None, :]).sum()
    for t in range(T):
        for p in range(P):
            num = den = 0.0
            for d in range(10):
                for l in range(L):
                    pos = sum(phi[t, k, p] * inc[k, d] for k in range(inc.shape[0])) - aph[l] * bill[t, l, p]
                    g = pos / aph[l]
                    if pos > 0:
                        share[t, p] += a[d, l]
                        hh[t, p] += w[d, l]
                        num, den = num + a[d, l] * g, den + a[d, l]
                    for i, x in enumerate(m):
                        mat[i, t, p] += a[d, l] * (g > x)
            gm[t, p] = num / den if den > 0 else np.nan
    return share, hh, mat, gm


def test_year_block_equals_a_plain_loop_and_the_individual_differs_from_the_household_by_weights():
    rng = np.random.default_rng(443)
    T, P, K, L = 3, 4, 2, 3
    phi, inc = rng.random((T, K, P)), rng.random((K, 10)) * 1000
    bill, aph, J = rng.random((T, L, P)) * 600, np.array([1.0, 1.8, 3.0]), rng.random((10, L)) + 0.1
    m = (0.0, 100.0, 400.0)
    r = su.year_block(su.relief(phi, inc), bill, aph, J, m, chunk=3)
    s, h, mt, gm = naive(phi, inc, bill, aph, J, m)
    assert np.allclose(r['share'], s, atol=1e-13) and np.allclose(r['share_hh'], h, atol=1e-13) and np.allclose(r['mat'], mt, atol=1e-13) and np.allclose(r['gain_mean'], gm, equal_nan=True)
    assert np.allclose(r['mat'][0], r['share']) and (r['mat'][2] <= r['mat'][1] + 1e-15).all() and (r['mat'][1] <= r['mat'][0] + 1e-15).all()
    assert not np.allclose(r['share'], r['share_hh'])                                 # adults and households weigh the same cells differently
    q = r['gain_q']
    ok = ~np.isnan(q[0])
    assert (q[0][ok] <= q[1][ok] + 1e-12).all() and (q[1][ok] <= q[2][ok] + 1e-12).all() and (q[0][ok] > 0).all()


def test_no_relief_means_an_empty_block_and_nothing_to_measure():
    T, P, L = 4, 2, 2
    r = su.year_block(su.relief(np.zeros((T, 3, P)), np.ones((3, 10)) * 500), np.full((T, L, P), 100.0), np.array([1.0, 2.0]), np.ones((10, L)), (0.0, 50.0))
    assert (r['share'] == 0).all() and (r['mat'] == 0).all() and np.isnan(r['gain_mean']).all() and np.isnan(r['gain_q']).all()
    z = su.year_block(su.relief(np.zeros((T, 3, P)), np.ones((3, 10)) * 500), np.zeros((T, L, P)), np.array([1.0, 2.0]), np.ones((10, L)))   # zero bill, zero relief: position exactly 0, not in the block
    assert (z['share'] == 0).all()
    t = su.time_measures(r['share'])[0.5]
    assert (t['first'] == 0).all() and (t['f_below'] == 1.0).all() and np.isnan(t['s_max']).all()


def test_steady_state_equals_434cs_block_on_the_same_arrays():
    spec = importlib.util.spec_from_file_location('ldw_run', ROOT / 'results' / '434c-ldw-household' / 'run.py')
    M = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(M)
    rng = np.random.default_rng(434)
    L, P, K = 14, 6, 9
    aph, J = 1.0 + rng.random(L) * 2, rng.random((10, L))
    inc = rng.random((K, 10)) * 3000
    bill = rng.random((L, P)) * 40000
    sav = inc.sum(axis=0)                                                              # every tax retired in full: phi = 1
    old = M.block(J, aph, sav, bill, np.ones(10), np.ones(10), full=True)
    new = su.year_block(su.relief(np.ones((1, K, P)), inc), bill[None], aph, J, (0.0,))
    assert np.allclose(new['share'][0], old['share_adults'], atol=1e-13) and np.allclose(new['share_hh'][0], old['share_hh'], atol=1e-13)
    assert np.allclose(new['mat'][0, 0], new['share'][0])

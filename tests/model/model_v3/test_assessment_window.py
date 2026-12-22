"""Brief 446c: the lever `assessment_window` (core/window.py). Off is main byte for byte; a window of one is annual; on a flat-rate path the window's cash is the sum of the yearly payments (the equivalence unit) and `delta` equals `overlay`;
on a progressive path they differ; a synchronised mix is lumpier than a staggered one; the premium is the deferral plus the levy and no premium without a window; the parser needs the arms and the premium (no default)."""
from pathlib import Path

import numpy as np
import pytest

from model_v3.core import pack as pk
from model_v3.core import revenue as rv
from model_v3.core import window as wn
from model_v3.runner import arm as ab

from test_revenue import make_env, paths

ROOT = Path(__file__).parents[3]
T, P = 100, 3
KEYS = ('tax', 'refund', 'death_tax', 'heir', 'payers', 'assessed')


def spec(mix='n5', stagger='sync', base='overlay', d=0.0, f=0.0, select='even'):
    return wn.setting(dict(assessment_window=mix, window_stagger=stagger, window_base=base, window_deferral=d, window_levy=f, window_select=select))


def flat(x, *a, **k):
    return np.full(np.shape(x), 0.02)


@pytest.fixture(scope='module')
def env():
    return make_env(pk.load_pack(ROOT / 'data' / 'country-packs' / 'GBR'), pk.load_register(ROOT / 'data' / 'input-register' / 'inputs.json'))


def walk(env, window='absent', rate=None, batch=None):
    W = env['b'].wealth
    pos = {k: f * W for k, f in dict(property=0.4, net_financial=0.2, physical=0.1, pension=0.3).items()}
    st = dict(pos=pos, income=0.03 * W, sav=np.full(len(W), 0.02), acc=np.full(len(W), 0.01))
    hook = ab.HouseholdHook(st, dict(property=0.01, net_financial=0.02, physical=0.0, pension=0.03), 0.0, mu=0.047)
    g, gg = paths(env, P=P)
    kw = {} if window == 'absent' else dict(window=window)
    return rv.run_lines(env['b'], rate or env['rate'], g, gg, env['c'], lam_C=0.05, lam_D=0.05, hook=hook, batch=batch, n_phase=2, **kw)


@pytest.fixture(scope='module')
def annual(env):
    return walk(env)


def test_off_is_main_byte_for_byte(env, annual):
    off = walk(env, None)
    arrays = [k for k in annual if isinstance(annual[k], np.ndarray)]
    assert len(arrays) > 10 and all(np.array_equal(annual[k], off[k]) for k in arrays) and set(annual) == set(off) and not any(k.startswith('win_') for k in annual)
    assert all(np.array_equal(annual[k], walk(env, None, batch=True)[k]) for k in KEYS)


@pytest.mark.parametrize('base', wn.BASES)
def test_a_window_of_one_is_annual_in_both_walks(env, annual, base):
    for batch in (None, True):
        ref, run = walk(env, None, batch=batch), walk(env, spec('n1', base=base), batch=batch)
        assert all(np.array_equal(ref[k], run[k]) for k in KEYS)
        assert not run['win_due'].any() and not run['win_owed'].any() and not run['win_prem_in'].any()


def test_flat_rate_the_window_cash_is_the_sum_of_the_yearly_payments(env):
    ref = walk(env, None, rate=flat)
    for mix, stag in (('n5', 'sync'), ('even', 'stagger')):
        run = walk(env, spec(mix, stag), rate=flat)
        net = lambda r: (r['tax'] + r['refund']).sum(axis=0)
        left = (run['win_due'][-1] - run['win_owed'][-1])                    # the balances still open at the horizon
        assert np.allclose(net(run) + left, net(ref), rtol=1e-9, atol=1e-9), mix
        assert not np.allclose(run['tax'], ref['tax'])                        # and it is not the annual series: the cash moved
    one = walk(env, spec('n5', base='delta'), rate=flat)
    two = walk(env, spec('n5', base='overlay'), rate=flat)
    assert all(np.allclose(one[k], two[k], rtol=1e-9, atol=1e-9) for k in KEYS)    # flat: the net delta at one rate is the sum of the yearly L


def test_progressive_the_net_delta_changes_the_result(env):
    one, two = walk(env, spec('n5', base='delta')), walk(env, spec('n5', base='overlay'))
    assert abs((one['tax'] + one['refund']).sum() - (two['tax'] + two['refund']).sum()) > 1e-4 * abs((two['tax'] + two['refund']).sum())


def test_a_synchronised_mix_is_lumpier_than_a_staggered_one(env):
    s, g = walk(env, spec('even', 'sync')), walk(env, spec('even', 'stagger'))
    lumpy = lambda r: (r['tax'] + r['refund'])[10:60].std(axis=0).mean() / (r['tax'] + r['refund'])[10:60].mean(axis=0).mean()
    assert lumpy(s) > lumpy(g)


def test_the_premium_is_the_deferral_plus_the_levy(env):
    none = walk(env, spec('n5'))
    dfr, lev = walk(env, spec('n5', d=2.0)), walk(env, spec('n5', f=0.5))
    assert not none['win_prem_in'].any() and not none['win_prem_out'].any()
    assert dfr['win_prem_in'].sum() > 0 and lev['win_prem_in'].sum() > 0
    assert dfr['tax'].sum() > none['tax'].sum() and lev['tax'].sum() > none['tax'].sum()


def test_volatile_selection_deals_the_same_shares_to_other_lines(env):
    a, b = walk(env, spec('even')), walk(env, spec('even', select='volatile'))
    assert not np.allclose(a['tax'], b['tax'])


def test_the_parser_needs_the_arms_and_the_premium():
    ok = dict(assessment_window='n5', window_stagger='sync', window_base='overlay', window_deferral=1, window_levy=0.25)
    assert wn.setting({}) is None and wn.setting(dict(assessment_window='off')) is None and wn.setting(ok)['rd'] == 0.01
    for k, v in (('window_base', 'off'), ('window_stagger', 'off'), ('window_deferral', 'off'), ('window_levy', -1), ('assessment_window', 'n4'), ('window_select', 'x')):
        with pytest.raises(ValueError):
            wn.setting({**ok, k: v})


def test_a_death_does_not_wash_out_the_stagger(env):
    """After the first deaths a staggered mix still closes windows in every year (the cash is smooth), while the synchronised one closes in lumps: the late cash's spread over years differs."""
    late = lambda r: (r['tax'] + r['refund'])[60:100].mean(axis=1)
    sync, stag = walk(env, spec('n7', 'sync')), walk(env, spec('n7', 'stagger'))
    assert late(sync).std() / late(sync).mean() > 1.5 * late(stag).std() / late(stag).mean()
    assert not np.allclose(sync['win_owed'][99], stag['win_owed'][99])


def vector(shares, **k):
    return wn.setting({**dict(assessment_window='shares', window_shares=shares, window_base='overlay', window_deferral=0, window_levy=0), **k})


def named(mix, stagger):
    """483c: the share vector of a named mix."""
    return {f'{stagger}{n}': x for n, x in zip(wn.LENGTHS[1:], wn.MIXES[mix][1:]) if x}


@pytest.mark.parametrize('stagger', wn.STAGGERS)
@pytest.mark.parametrize('mix', list(wn.MIXES))
def test_a_vector_equal_to_a_named_mix_deals_the_same_lines(mix, stagger):
    one, two = spec(mix, stagger), vector(named(mix, stagger))
    assert one['axes'] == pytest.approx(two['axes'])
    for L in (14, 140, 10000):
        assert all(np.array_equal(a, b) for a, b in zip(wn.deal(L, one['shares']), wn.deal(L, two['shares'])))


@pytest.mark.parametrize('mix,stagger,select', [('n2', 'sync', 'even'), ('short', 'stagger', 'even'), ('even', 'stagger', 'even'), ('long', 'sync', 'even'), ('long', 'stagger', 'even'), ('even', 'stagger', 'volatile')])
def test_a_vector_equal_to_a_named_mix_reproduces_its_cash(env, mix, stagger, select):
    one = walk(env, spec(mix, stagger, base='delta', d=2.0, f=0.5, select=select))
    two = walk(env, vector(named(mix, stagger), window_base='delta', window_deferral=2.0, window_levy=0.5, window_select=select))
    assert all(np.array_equal(one[k], two[k]) for k in (*KEYS, 'win_prem_in', 'win_prem_out', 'win_due', 'win_owed'))


def test_no_shares_is_annual(env, annual):
    run = walk(env, vector({}))
    assert all(np.array_equal(annual[k], run[k]) for k in KEYS) and not run['win_due'].any() and not run['win_owed'].any()


def test_the_axes_and_a_split_of_sync_and_stagger():
    s = vector(dict(sync5=0.3, stagger5=0.3, stagger7=0.2))
    assert s['axes'] == pytest.approx(dict(mean=0.2 + 3.0 + 1.4, sync=0.3, stagger=0.5))
    n, stg, off = wn.deal(14, s['shares'])
    assert np.array_equal(n, wn.deal(14, vector(dict(sync5=0.6, sync7=0.2))['shares'])[0]) and stg.any() and not off[~stg].any() and (off < n).all()


def test_the_vector_parser():
    ok = dict(assessment_window='shares', window_shares=dict(sync2=0.5), window_base='overlay', window_deferral=0, window_levy=0)
    assert wn.setting(ok)['shares'][0] == 0.5
    for bad in (dict(window_stagger='sync'), dict(window_shares='off'), dict(window_shares=dict(sync4=0.1)), dict(window_shares=dict(sync2=-0.1)), dict(window_shares=dict(sync2=0.6, stagger7=0.6)), dict(assessment_window='n5', window_stagger='sync'),
                dict(assessment_window='off')):
        with pytest.raises(ValueError):
            wn.setting({**ok, **bad})

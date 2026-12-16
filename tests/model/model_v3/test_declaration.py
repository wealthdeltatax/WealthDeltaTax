"""Brief 428c: the lever `declaration` (core/declare.py). The walk with declaration types as blocks: one honest type is the run without the lever, a mix is the weighted sum of the uniform runs, and a ratio moves only what is self-declared."""
from pathlib import Path

import numpy as np
import pytest

from model_v3.core import declare as dc
from model_v3.core import pack as pk
from model_v3.core import revenue as rv
from model_v3.runner import arm as ab

from test_revenue import make_env, paths

ROOT = Path(__file__).parents[3]
T, P = 100, 3
KEYS = ('tax', 'refund', 'death_tax', 'heir', 'payers')


def setting(alpha, share=None, **kw):
    return dc.setting({'declaration': dict(alpha=alpha, **({} if share is None else {'share': share}), **kw)})


@pytest.fixture(scope='module')
def env():
    return make_env(pk.load_pack(ROOT / 'data' / 'country-packs' / 'GBR'), pk.load_register(ROOT / 'data' / 'input-register' / 'inputs.json'))


def walk(env, declare, batch=None):
    """revenue.run_lines on the household hook over synthetic class balances, T years, two death phases."""
    W = env['b'].wealth
    pos = {k: f * W for k, f in dict(property=0.4, net_financial=0.2, physical=0.1, pension=0.3).items()}
    st = dict(pos=pos, income=0.03 * W, sav=np.full(len(W), 0.02), acc=np.full(len(W), 0.01))
    hook = ab.HouseholdHook(st, dict(property=0.01, net_financial=0.02, physical=0.0, pension=0.03), 0.0, mu=0.047)
    g, gg = paths(env, P=P)
    return rv.run_lines(env['b'], env['rate'], g, gg, env['c'], lam_C=0.05, lam_D=0.05, hook=hook, batch=batch, declare=declare, n_phase=2)


def same(a, b):
    return all(np.allclose(a[k], b[k], rtol=1e-9, atol=1e-9) for k in KEYS)


def test_off_is_none_and_bad_settings_are_refused():
    assert dc.setting({}) is None and dc.setting({'declaration': 'off'}) is None
    for bad in ({'alpha': 0}, {'alpha': [1, 2]}, {'alpha': 1, 'open': 'x'}, {'alpha': 1, 'extra': 1}):
        with pytest.raises(ValueError):
            dc.setting({'declaration': bad})
    with pytest.raises(ValueError):
        dc.blocks(setting([1, 2], [0.5, 0.4]), 6, 3)


def test_blocks_are_types_by_phases_and_weights_sum_to_the_base():
    d = setting([1.0, 0.5], [0.75, 0.25], open='honest')
    a0, a, share = dc.blocks(d, 3, 2)
    assert a0.tolist() == [1] * 6 and a.tolist() == [1, 1, 1, .5, .5, .5] and share.shape == (6, 2)
    assert np.allclose(dc.weights(d, np.array([0.6, 0.4]), 3).sum(axis=0), [0.6, 0.4])


@pytest.mark.parametrize('batch', [False, True])
def test_one_honest_type_is_the_run_without_the_lever_and_a_mix_is_the_weighted_sum(env, batch):
    off, one, low = walk(env, None, batch), walk(env, setting(1.0), batch), walk(env, setting(0.5), batch)
    assert same(off, one) and 'type_wealth' not in off and set(one['type_wealth']) == {30, 60, 100}
    mix = walk(env, setting([1.0, 0.5], [0.75, 0.25]), batch)
    assert all(np.allclose(mix[k], 0.75 * one[k] + 0.25 * low[k], rtol=1e-9, atol=1e-9) for k in KEYS)
    assert np.allclose(mix['type_wealth'][100][1], low['type_wealth'][100][0]) and not same(one, low)


def test_shares_by_line_sum_the_same_way_and_the_two_walks_agree(env):
    L = len(env['b'].wealth)
    sh = np.linspace(0.0, 1.0, L)
    mix = setting([1.0, 1.25], [list(1 - sh), list(sh)], open='honest')
    mix['share'] = [1 - sh, sh]
    a, b = walk(env, mix, False), walk(env, mix, True)
    assert same(a, b) and np.allclose(a['type_wealth'][30], b['type_wealth'][30])


def test_the_lever_needs_the_household_arm(env):
    g, gg = paths(env, P=1)
    with pytest.raises(ValueError):
        rv.run_lines(env['b'], env['rate'], g, gg, env['c'], declare=setting(0.9))


@pytest.mark.parametrize('batch', [False, True])
def test_the_first_death_is_recorded_and_persist_first_is_honest_after_it(env, batch):
    one, low = walk(env, setting(1.0), batch), walk(env, setting(0.5), batch)
    once = walk(env, setting(0.5, persist='first'), batch)
    assert np.isfinite(low['death_wealth']).all() and np.allclose(once['death_wealth'], low['death_wealth']) and np.allclose(once['death_paid'], low['death_paid'])
    assert not same(once, low) and all(np.allclose(once[k][:15], low[k][:15]) for k in KEYS)     # first death in year 15 (two phases)
    with pytest.raises(ValueError):
        setting(1.0, persist='some')

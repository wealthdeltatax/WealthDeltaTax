"""Brief 298c: core/threshold.py and the descending threshold in the revenue walks. Fixed is today's model bit for bit; a line enters in the year the threshold passes its wealth."""
import json

import numpy as np
import pytest

from model_v3.core import base as bs
from model_v3.core import revenue as rv
from model_v3.core import schedule as sc
from model_v3.core import threshold as th
from test_revenue import ROOT, env, full, paths  # noqa: F401  (the fixture)

DESC = dict(path='descending', w_start=20.0, years=20, shape='log_linear')


def one_line(w0, w_min=1.0):
    """One line of wealth w0 (£m) on Route C, weight 1, a thousand adults, no consumption: a hand case for the entry year."""
    a = np.array([1000.0])
    b = bs.Base(labels=('x',), band=('',), households_k=a, adults_k=a, weights=np.ones(1), wealth_bn=np.ones(1), V0={'C': np.array([w0])}, wealth=np.array([w0]), income=np.full(1, np.nan),
                liquid=np.full(1, np.nan), w_min=w_min, wealth_to_gdp=1.0, income_deciles={})
    return b, sc.rate_function(1.0, 0.04, 0.9, w_min, 'logistic_ln')


def test_the_lever_default_is_fixed_and_the_phase_is_one():
    lv = json.loads((ROOT / 'model' / 'model_v3' / 'levers.json').read_text())
    assert lv['threshold_path']['path'] == 'fixed' and th.setting(lv) is None
    assert (th.phase(7) == 1.0).all() and (th.phase(7, {'path': 'fixed', 'w_start': 9, 'years': 3}) == 1.0).all()


@pytest.mark.parametrize('shape', list(th.EXPONENT))
def test_the_phase_falls_from_w_start_to_one_and_stays(shape):
    p = th.phase(40, dict(DESC, shape=shape, w_start=67.0))
    assert p[0] == pytest.approx(67.0) and (p[20:] == 1.0).all() and (np.diff(p) <= 1e-12).all()
    assert th.phase(40, dict(DESC, w_start=67.0))[10] == pytest.approx(np.sqrt(67.0))      # log-linear: half way down at half the years


def test_a_bad_setting_is_refused():
    for s in (dict(DESC, shape='steep'), dict(DESC, w_start=0.5), dict(DESC, years=0), dict(DESC, path='rising')):
        with pytest.raises(ValueError):
            th.phase(5, s)


def test_a_line_enters_in_the_year_the_threshold_passes_its_wealth_and_pays_no_retroactive_tax():
    b, rate = one_line(2.0)
    T, g = 30, np.full((30, 1), 0.05)
    ph, W0 = th.phase(T, DESC), 2.0 * 1.05 ** np.arange(30)
    t0 = int(np.argmax(W0 >= b.w_min * ph))                                    # 0-based: the first year the line is at or above the threshold
    assert t0 > 0 and (W0[:t0] < ph[:t0]).all() and (t0 + 1) % 30 != 5 and (t0 + 1) % 5 != 0       # (not a death year of any phase: the first deaths are at 5, 10, ...)
    run = rv.run_lines(b, rate, g, np.zeros((T, 1)), 0.0, index='none', threshold_path=DESC)
    assert (run['payers'][:t0] == 0).all() and (run['tax'][:t0] == 0).all() and (run['tax_entrants'][:t0] == 0).all()   # nothing before the year it enters
    assert run['entries'][t0, 0] > 0 and run['payers'][t0, 0] > 0
    W1 = W0[t0] * 1.05
    want = float(rate(np.array([W1 / ph[t0]]))[0]) * (W1 - W0[t0]) * 1000.0     # the rate at the new wealth on this year's change alone, in billions
    assert run['tax'][t0, 0] == pytest.approx(want, rel=1e-6) and run['tax_entrants'][t0, 0] == pytest.approx(want, rel=1e-6)
    assert run['tax'][t0, 0] < float(rate(np.array([W1 / ph[t0]]))[0]) * (W1 - 2.0) * 1000.0    # a tax on the gain since the start would be larger: none is charged


def test_a_degenerate_path_equals_fixed_and_a_fixed_setting_adds_nothing(env):  # noqa: F811
    g, gg = paths(env, 6)
    base, _ = full(env, g, gg)
    for s in (None, {'path': 'fixed'}):
        run = rv.run_lines(env['b'], env['rate'], g, gg, env['c'], threshold_path=s)
        assert set(run) == set(base) and all(np.array_equal(run[k], base[k]) for k in base if k != 'ledger')
    deg = rv.run_lines(env['b'], env['rate'], g, gg, env['c'], threshold_path=dict(DESC, w_start=1.0, years=1))
    assert all(np.array_equal(deg[k], base[k]) for k in base if k != 'ledger') and 'tax_entrants' in deg


def test_i1_the_assessed_tax_identity_holds_on_the_descending_path_and_payers_rise(env):  # noqa: F811
    g, gg = paths(env, 12)
    run = rv.run_lines(env['b'], env['rate'], g, gg, env['c'], threshold_path=dict(DESC, w_start=40.0))
    i = rv.identity(run, g, env['c'])
    assert (i['assessed'] < 1e-9).all() and (run['tax_entrants'] >= 0).all() and (run['tax_entrants'] <= run['tax'] + 1e-9).all()
    assert (run['payers'][:, 0] > 0).any() and (run['payers'][19:].mean() > run['payers'][:3].mean())
    assert (run['entries'] >= 0).all() and run['entries'].sum() > 0

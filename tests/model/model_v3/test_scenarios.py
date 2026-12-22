"""480c: resampled history, the named stresses and the fund-return shift. Off is today's run; each lever's arithmetic is pinned on a small case."""
import json

import numpy as np
import pytest

from conftest import REPO
from model_v3.core import returns as rt, scenarios as scn, waterfall as wf
from model_v3.core import pack as pk
from model_v3.core import revenue as rv

LEVERS = json.loads((REPO / 'model' / 'model_v3' / 'levers.json').read_text())
PACK = pk.load_pack(next(d for d in sorted((REPO / 'data' / 'country-packs').iterdir()) if (d / 'manifest.json').is_file()))


def history():
    years, r = rt.real_series(PACK)
    return years, r / 100.0, rv.gdp_growth(PACK, years)


def on(**kw):
    s = scn.setting({**LEVERS, **kw})
    years, r, gdp = history()
    return {**s, 'years': years, 'r': r, 'gdp': gdp}                                   # what `paths` adds from the history before using the setting


def draws(T=60, P=4, seed=5):
    return rt.ar1_paths(np.random.default_rng(seed), 4.74, 8.22, 0.3, T, P)


def test_the_levers_are_off_by_default_and_off_reads_nothing():
    assert LEVERS['path_resampling'] == LEVERS['stress_scenario'] == LEVERS['fund_return_shift'] == 'off'
    assert scn.setting(LEVERS) is None and scn.shift_setting(LEVERS) is None
    g, gdp = draws(), np.full((60, 4), 0.0157)
    out = scn.paths(None, lambda: pytest.fail('history read with the levers off'), g, gdp)
    assert out[0] is g and out[1] is gdp and scn.hook(None, list) is list and scn.expand(LEVERS, 4.74) is LEVERS


def test_resampling_takes_both_series_from_one_year_and_never_the_gap():
    s = on(path_resampling=3)
    g = draws(400, 6)
    i = scn.block_index(s['years'], g, 3.0)
    r, gdp = scn.paths(s, history, g, np.zeros_like(g))
    assert (r == s['r'][i]).all() and (gdp == s['gdp'][i]).all() and not set(s['years'][i].ravel()) & set(range(1940, 1947))
    step = np.diff(s['years'][i], axis=0)
    assert (step == 1).mean() > 0.5                                                  # blocks of mean length 3 run on two years in three
    assert not ((s['years'][i][:-1] == 1939) & (s['years'][i][1:] == 1947)).all(axis=0).any()


def test_a_paths_draw_does_not_depend_on_the_chunk_or_the_horizon():
    s = on(path_resampling=10)
    g = draws(80, 6)
    whole = scn.block_index(s['years'], g, 10.0)
    assert (scn.block_index(s['years'], g[:, 2:5], 10.0) == whole[:, 2:5]).all() and (scn.block_index(s['years'], g[:30], 10.0) == whole[:30]).all()


def test_a_replay_puts_the_years_at_the_named_start():
    s = on(stress_scenario='X1-1929-y5')
    g = draws()
    r, gdp = scn.paths(s, history, g, np.full(g.shape, 0.0157))
    at = np.flatnonzero((s['years'] >= 1929) & (s['years'] <= 1933))
    assert (r[4:9] == s['r'][at][:, None]).all() and (gdp[4:9] == s['gdp'][at][:, None]).all()
    assert (r[:4] == g[:4]).all() and (r[9:] == g[9:]).all() and (gdp[9:] == 0.0157).all()
    assert (scn.paths(on(stress_scenario='X1-2007-y100'), history, g, np.zeros_like(g))[0] == g).all()      # past the horizon: cut


def test_x2_is_the_worst_twenty_consecutive_years_and_x3_the_stall():
    s = on(stress_scenario='X2-y1')
    i = scn.low_window(s['years'], s['r'], s['gdp'])
    total = s['r'] + s['gdp']
    assert s['years'][i + 19] - s['years'][i] == 19
    assert all(total[i:i + 20].mean() <= total[j:j + 20].mean() for j in range(len(total) - 19) if s['years'][j + 19] - s['years'][j] == 19)
    g = draws(70, 3)
    r = scn.paths(on(stress_scenario='X3'), history, g, np.zeros_like(g))[0]
    assert (r[19:59] == 0.005).all() and (r[:19] == g[:19]).all() and (r[59:] == g[59:]).all()


def test_x3_holds_the_class_gains_in_its_years_only():
    class Hook:
        household = True

        def pre(self, book, t, g):
            return self._gn(g)

        def _gn(self, g):
            return {'property': 0.02}
    h = scn.hook(on(stress_scenario='X3'), Hook)()
    assert [float(h.pre(None, t, 0.0)['property']) for t in (19, 20, 59, 60)] == [0.02, 0.005, 0.005, 0.02]


def test_x4_and_x5_set_what_they_compose_and_refuse_a_clash():
    x4 = scn.expand({**LEVERS, 'stress_scenario': 'X4-1929-y5'}, 4.74)
    assert (x4['assessment_window'], x4['window_stagger'], x4['window_base']) == ('n2', 'sync', 'overlay') and x4['fund_return_shift'] == 'off'
    x5 = scn.expand({**LEVERS, 'stress_scenario': 'X5-y5', 'council_control': {'levels': 5}}, 4.74)
    assert x5['assessment_window'] == 'long' and x5['fund_return_shift'] == 3.5 - 4.74 and x5['council_control'] == {'levels': 5, 'lag': 3}
    for bad in (dict(stress_scenario='X5-y5'), dict(stress_scenario='X4-1929-y5', assessment_window='n5'), dict(stress_scenario='X5-y5', council_control={'lag': 1})):
        with pytest.raises(ValueError):
            scn.expand({**LEVERS, **bad}, 4.74)


@pytest.mark.parametrize('lever', [dict(path_resampling=0.5), dict(path_resampling=True), dict(stress_scenario='X6'), dict(stress_scenario='X1-1929-y0')])
def test_values_outside_the_options_are_refused(lever):
    with pytest.raises(ValueError):
        on(**lever)


def test_the_fund_return_shift_moves_the_funds_return_and_zero_is_off():
    rec, ref, r = np.zeros((3, 2)), np.zeros((3, 2)), np.full((3, 2), 0.05)
    run = lambda cfg: wf.waterfall_fund(rec, ref, r, cfg=dict(cap=False, **cfg), A=np.zeros((3, 2)), S0=0.0, L0=100.0)['L']
    base = run({})
    assert (base[0] == 105.0).all() and (run(dict(return_shift=0.0)) == base).all()
    assert np.allclose(run(dict(return_shift=scn.shift_setting(dict(fund_return_shift=-5)))), 100.0)

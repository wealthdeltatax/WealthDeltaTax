"""Tests of the horizon option (brief 295c): the lever is read and refused as it should be; the model's years are the rows of the paths; a longer run gives the first years of a shorter one."""
import json
from pathlib import Path

import numpy as np
import pytest

from model_v3.core import pack as pk, returns as rt, revenue as rv
from model_v3.runner import runner as R
from test_revenue import make_env   # noqa: E402

ROOT = Path(__file__).parents[3]


def test_H1_the_lever_defaults_to_100_and_takes_whole_years_to_300():
    assert R.horizon({}) == 100 == R.horizon(json.loads((ROOT / 'model' / 'model_v3' / 'levers.json').read_text())) and R.horizon({'horizon_years': 300}) == 300
    for bad in (99, 301, 150.0, '200', True, None):
        with pytest.raises(R.RunnerError):
            R.horizon({'horizon_years': bad})


def test_H2_a_longer_run_equals_the_shorter_one_in_its_first_99_years():
    env = make_env(pk.load_pack(ROOT / 'data' / 'country-packs' / 'GBR'), pk.load_register(ROOT / 'data' / 'input-register' / 'inputs.json'))
    g = rt.ar1_paths(np.random.default_rng(3), 4.742, 8.219, 0.303, 160, 6)
    out = {}
    for n in (100, 160):
        gg = np.full((n, 6), 0.015)
        run = rv.run_lines(env['b'], env['rate'], g[:n], gg, env['c'])
        out[n] = (run, rv.revenue(run, env['gdp0'], env['levy'], env['rec'], g[:n], env['exp'], env['c']))
    assert np.array_equal(rt.ar1_paths(np.random.default_rng(3), 4.742, 8.219, 0.303, 100, 6), g[:100])      # the generator's first 100 rows do not depend on the length
    assert out[160][1]['M1'].shape == (160, 6)
    for k in ('M1', 'M1a', 'M1b', 'M1d', 'gdp'):              # year 100 is left out: a death falling in a run's last year is not taxed (the walk's `t < T`), so it differs from year 100 of a longer run
        assert np.array_equal(out[100][1][k][:99], out[160][1][k][:99]), k
    assert np.array_equal(out[100][1]['fund']['S'][:99], out[160][1]['fund']['S'][:99])

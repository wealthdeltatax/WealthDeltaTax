"""428c S3: the arms of results/428c-declaration-thorough/population.py and the lever value each one sends. No model run."""
import importlib.util
from pathlib import Path

import numpy as np

_s = importlib.util.spec_from_file_location('population428', Path(__file__).resolve().parents[2] / 'results/428c-declaration-thorough/population.py')
P = importlib.util.module_from_spec(_s)
_s.loader.exec_module(P)
LABELS = ['D1', 'D6', 'RL1']


def test_arms_are_named_apart_and_the_node_check_runs_once():
    first, other = P.arms(0, False), P.arms(1, False)
    assert len({a['arm'] for a in first}) == len(first) == len(other) + 1
    assert [a['kind'] for a in first].count('spread15') == 1


def test_shares_sum_to_one_on_every_line_and_the_misdeclarer_is_last():
    for arm in P.arms(0, False):
        d = P.declaration(arm, LABELS)
        total = sum(np.broadcast_to(np.asarray(s, float), (len(LABELS),)) for s in d['share'])
        assert np.allclose(total, 1.0) and min(d['alpha']) > 0
        if arm['kind'] in ('share', 'band'):
            assert d['alpha'][-1] == arm['alpha']


def test_a_band_misdeclares_on_its_own_lines_only():
    arm = next(a for a in P.arms(0, False) if a['kind'] == 'band' and a['who'] == 'rich')
    assert P.declaration(arm, LABELS)['share'][-1] == [0.0, 0.0, 1.0]


def test_s4_variants_are_named_once_and_cover_the_brief():
    s = importlib.util.spec_from_file_location('sensitivity428', Path(__file__).resolve().parents[2] / 'results/428c-declaration-thorough/sensitivity.py')
    S = importlib.util.module_from_spec(s)
    s.loader.exec_module(S)
    assert len(set(S.VARIANTS)) == len(S.VARIANTS) and S.VARIANTS[0] == 'base'
    assert {'weaker', 'stronger', 'self8', 'self25', 'index_asset', 'index_none', 'verify_off', 'death_verify'} <= set(S.VARIANTS)
    assert {sit for sit, _ in S.PARTS} == {'a', 'b'}

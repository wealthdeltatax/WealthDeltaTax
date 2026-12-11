"""Brief 362c: the ledger's per-row meta fields of a run (N10, N12, N13) in point.json, and the N12 counters of the household hook."""
import json

import numpy as np
import pytest

from model_v3.out import final_run as fr
from model_v3.runner import arm

META = dict(run='t', brief='362c', commit='abc', seeds=1)
POINT = [dict(lever='x', value=1, kind='judgement', source='test')]


def test_a_default_run_reads_one_one_zero_and_the_stated_income_scale():
    m = fr.ledger_meta(np.ones(5), np.ones(5), (0.0, 400.0, 0.0, 0.0, 0.0), 1.0)
    assert m['N10'] == dict(wealth_scale_mean=1.0, wealth_scale_min=1.0, wealth_scale_max=1.0, payer_factor_mean=1.0, payer_factor_min=1.0, payer_factor_max=1.0)
    assert m['N12'] == dict(share_of_line_years=0.0, mean_abs_rescale=0.0, opening_share_of_line_years=0.0, opening_mean_abs_rescale=0.0) and m['N13'] == dict(income_scale=1.0)


def test_a_sampled_run_reports_the_spread_and_the_rescale_share():
    m = fr.ledger_meta([0.8, 1.0, 1.3], [0.98, 1.0, 0.94], (5.0, 100.0, 0.5, 20.0, 5.0), 1.2)
    assert m['N10']['wealth_scale_min'] == 0.8 and m['N10']['wealth_scale_max'] == 1.3 and np.isclose(m['N10']['wealth_scale_mean'], 1.0333333333333334) and m['N10']['payer_factor_min'] == 0.94
    assert m['N12'] == dict(share_of_line_years=0.05, mean_abs_rescale=0.1, opening_share_of_line_years=0.2, opening_mean_abs_rescale=0.25) and m['N13']['income_scale'] == 1.2


def test_point_json_carries_the_fields_and_is_unchanged_without_them(tmp_path):
    a = fr.write_point(tmp_path / 'a', META, POINT)
    b = fr.write_point(tmp_path / 'b', dict(META, ledger=None), POINT)
    assert a.read_bytes() == b.read_bytes() and 'ledger' not in json.loads(a.read_text())['meta']
    led = fr.ledger_meta(np.ones(3), np.ones(3), (0.0, 10.0, 0.0, 0.0, 0.0), 1.0)
    c = json.loads(fr.write_point(tmp_path / 'c', dict(META, ledger=led), POINT).read_text())
    assert c['meta']['ledger'] == led and {k: v for k, v in c['meta'].items() if k != 'ledger'} == json.loads(a.read_text())['meta']


def test_a_ledger_field_that_is_not_a_finite_number_is_refused(tmp_path):
    for bad in (float('nan'), float('inf'), 'x', True):
        with pytest.raises(fr.FinalRunError, match='ledger'):
            fr.write_point(tmp_path, dict(META, ledger=dict(N13=dict(income_scale=bad))), POINT)


def test_the_hook_counts_only_rescales_that_fire():
    h = arm.HouseholdHook.__new__(arm.HouseholdHook)
    h.rs = [0.0] * 5
    h._rs(np.array([1.0, 1.0 + 1e-12, 1.5, 0.5]), 0, 2)
    h._rs(np.array([2.0]), 3, 4)
    assert h.rs == [2.0, 0.0, 1.0, 1.0, 1.0]

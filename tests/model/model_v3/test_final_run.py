"""334c final-run writer (out/final_run.py), stage 1: point.json, fan.csv and levers.csv, written and read back against the contract."""
import csv, json, sys
from pathlib import Path

import numpy as np
import pytest

REPO = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(REPO / 'model'))
from model_v3.out import final_run as fr

META = dict(run='dry1', brief='334c', commit='abc1234', seeds=3)
POINT = [dict(lever='tau_m', value=0.9, kind='policy', source='choice'), dict(lever='e', value=1.0, kind='effect', source='assumed')]
FILES = ('point.json', 'fan.csv', 'levers.csv')

def fan_arrays(T=30, P=50, seed=1):
    rng = np.random.default_rng(seed)
    return {s: {k: rng.normal(i, 1.0, (T, P)) for i, k in enumerate(fr.FAN_METRICS)} for s in fr.SITUATIONS}

def rows(path):
    with open(path, newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

@pytest.fixture
def out(tmp_path):
    fr.write_point(tmp_path, META, POINT)
    fr.write_fan(tmp_path, META, fan_arrays())
    fr.write_levers(tmp_path, META, fr.register_rows((REPO / 'model-specs/lever-register.md').read_text(encoding='utf-8')))
    return tmp_path

def test_the_three_files_read_back_with_every_contract_column(out):
    d = fr.read(out, FILES)
    assert set(d) == set(FILES) and set(fr.COLUMNS['fan.csv']) <= set(d['fan.csv'][0]) and set(fr.COLUMNS['levers.csv']) <= set(d['levers.csv'][0])
    assert d['point.json']['meta']['run'] == 'dry1' and len(d['point.json']['coordinates']) == 2

def test_fan_has_a_row_per_situation_metric_and_year_and_p10_le_p50_le_p90(out):
    r = rows(out / 'fan.csv')
    assert len(r) == len(fr.SITUATIONS) * len(fr.FAN_METRICS) * 30
    assert {x['year'] for x in r} == {str(t) for t in range(1, 31)} and {x['metric'] for x in r} == set(fr.FAN_METRICS)
    assert all(float(x['p10']) <= float(x['p50']) <= float(x['p90']) for x in r) and all('not a confidence interval' in x['label'] for x in r)

def test_fan_quantiles_equal_numpy_percentile_of_the_paths(tmp_path):
    a = fan_arrays(); fr.write_fan(tmp_path, META, a)
    x = next(r for r in rows(tmp_path / 'fan.csv') if (r['situation'], r['metric'], r['year']) == ('b', 'fund_pct_gdp', '7'))
    assert [float(x[k]) for k in ('p10', 'p50', 'p90')] == [float(format(v, '.12g')) for v in np.percentile(a['b']['fund_pct_gdp'][6], (10, 50, 90))]

def test_quantiles_skip_non_finite_paths_and_a_year_with_none_is_nan():
    a = np.array([[1.0, 2.0, np.nan, 3.0], [np.nan] * 4])
    q = fr.quantiles(a)
    assert np.allclose(q[0], np.percentile([1.0, 2.0, 3.0], (10, 50, 90))) and np.isnan(q[1]).all()
    with pytest.raises(fr.FinalRunError):
        fr.quantiles(np.zeros(5))

def test_a_non_finite_cell_is_empty_in_a_dry_run_and_an_error_in_a_final_run(tmp_path):
    a = fan_arrays(); a['a']['bloc'][4] = np.nan
    fr.write_fan(tmp_path, META, a)
    assert next(r for r in rows(tmp_path / 'fan.csv') if (r['situation'], r['metric'], r['year']) == ('a', 'bloc', '5'))['p50'] == ''
    with pytest.raises(fr.FinalRunError, match='non-finite'):
        fr.write_fan(tmp_path, META, a, final=True)

def test_a_final_run_pools_three_seeds_and_every_run_field_is_needed(tmp_path):
    with pytest.raises(fr.FinalRunError, match='three seeds'):
        fr.write_point(tmp_path, {**META, 'seeds': 2}, POINT, final=True)
    with pytest.raises(fr.FinalRunError, match='commit'):
        fr.write_levers(tmp_path, {k: v for k, v in META.items() if k != 'commit'}, [dict(lever='x')])

def test_fan_refuses_an_unknown_situation_or_a_missing_metric(tmp_path):
    a = fan_arrays(); del a['a']['maj50']
    with pytest.raises(fr.FinalRunError, match='maj50'):
        fr.write_fan(tmp_path, META, a)
    with pytest.raises(fr.FinalRunError):
        fr.write_fan(tmp_path, META, {'c': fan_arrays()['a']})

def test_point_refuses_a_bad_kind_a_missing_source_and_an_empty_list(tmp_path):
    for bad in (dict(POINT[0], kind='wish'), dict(POINT[0], source=' '), {k: v for k, v in POINT[0].items() if k != 'kind'}):
        with pytest.raises(fr.FinalRunError):
            fr.write_point(tmp_path, META, [bad])
    with pytest.raises(fr.FinalRunError):
        fr.write_point(tmp_path, META, [])

def test_register_rows_read_the_real_register_in_its_three_kinds():
    r = fr.register_rows((REPO / 'model-specs/lever-register.md').read_text(encoding='utf-8'))
    kinds = {x['kind'] for x in r}; names = {x['lever'] for x in r}
    assert kinds == {'environment', 'policy', 'effect'} and {'Rate ceiling `tau_m`', 'E1 output level, %', 'S1d debt-service inflow, % of GDP'} <= names
    assert all(x['default'] and x['range'] and x['lever'] for x in r) and all(x['default'] == '0' for x in r if x['kind'] == 'effect') and len(r) >= 30

def test_reader_fails_on_a_missing_file_an_empty_file_and_a_missing_column(out):
    (out / 'levers.csv').write_text('', encoding='utf-8')
    with pytest.raises(fr.FinalRunError, match='missing or empty'):
        fr.read(out, FILES)
    (out / 'levers.csv').write_text('run,brief,commit,lever\nr,b,c,x\n', encoding='utf-8')
    with pytest.raises(fr.FinalRunError, match='columns missing'):
        fr.read(out, FILES)
    (out / 'levers.csv').unlink()
    with pytest.raises(fr.FinalRunError, match='missing or empty'):
        fr.read(out, FILES)

def test_reader_fails_on_a_header_only_file_and_a_row_without_a_commit(out):
    head = ','.join(fr.COLUMNS['fan.csv'])
    (out / 'fan.csv').write_text(head + '\n', encoding='utf-8')
    with pytest.raises(fr.FinalRunError, match='no rows'):
        fr.read(out, FILES)
    (out / 'fan.csv').write_text(head + '\nr,b,,a,1,bloc,0,0,0,l\n', encoding='utf-8')
    with pytest.raises(fr.FinalRunError, match='run, brief or commit'):
        fr.read(out, FILES)

def test_the_same_input_gives_the_same_bytes(tmp_path):
    for d in ('x', 'y'):
        fr.write_point(tmp_path / d, META, POINT); fr.write_fan(tmp_path / d, META, fan_arrays())
    assert all((tmp_path / 'x' / f).read_bytes() == (tmp_path / 'y' / f).read_bytes() for f in ('point.json', 'fan.csv'))

# stage 2: ribbons.csv and cube.csv, both signs and the labels
EFFECTS = ('E1', 'T1')

def cell(lever, value, seed=2, T=30, P=40, situation='a'):
    rng = np.random.default_rng(seed)
    times = lambda: np.where(rng.random(P) < 0.3, np.nan, rng.integers(5, 60, P).astype(float))
    return dict(situation=situation, lever=lever, value=value, series={k: rng.normal(0, 1, (T, P)) for k in fr.FAN_METRICS}, times=dict(six=times(), nine=times()))

def skipped(lever, value):
    return dict(situation='a', lever=lever, value=value, skipped='needs 333c, signed effects')

def test_ribbons_write_both_signs_with_the_label_and_the_years_the_run_reaches(tmp_path):
    fr.write_ribbons(tmp_path, META, [cell('E1', -5), cell('E1', 5), cell('T1', 0.5), skipped('T1', -0.5)], EFFECTS)
    r = fr.read(tmp_path, ('ribbons.csv',))['ribbons.csv']
    assert {x['sign'] for x in r if x['lever'] == 'E1'} == {'-', '+'} and {x['label'] for x in r if x['metric'] == 'bloc'} == {fr.RIBBON_LABEL}
    assert {x['year'] for x in r if x['metric'] == 'bloc' and x['lever'] == 'E1'} == {'25'}   # 30 years: 50, 100 and 300 are beyond the run
    assert {x['metric'] for x in r if x['lever'] == 'E1'} == set(fr.FAN_METRICS) | {'six_median_time', 'six_never_share', 'nine_median_time', 'nine_never_share'}
    s = [x for x in r if x['metric'] == 'skipped']
    assert len(s) == 1 and s[0]['lever'] == 'T1' and s[0]['sign'] == '-' and '333c' in s[0]['label'] and s[0]['p50'] == ''

def test_ribbons_refuse_an_effect_lever_on_one_side_only(tmp_path):
    with pytest.raises(fr.FinalRunError, match='E1'):
        fr.write_ribbons(tmp_path, META, [cell('E1', 5)], ('E1',))
    with pytest.raises(fr.FinalRunError, match='T1'):
        fr.write_ribbons(tmp_path, META, [cell('E1', -5), cell('E1', 5)], EFFECTS)

def test_time_stats_and_signs():
    lo, mid, hi, never = fr.time_stats([10.0, 20.0, 30.0, np.nan])
    assert (mid, never) == (20.0, 0.25) and lo < mid < hi and np.isnan(fr.time_stats([np.nan, np.nan])[1]) and fr.time_stats([np.nan])[3] == 1.0
    assert [fr.sign_of(v) for v in (-1, 0, 2.5, 'tranche', None)] == ['-', '0', '+', '', '']

def test_ribbon_numbers_equal_a_direct_percentile(tmp_path):
    c = cell('E1', 5); fr.write_ribbons(tmp_path, META, [c])
    x = next(r for r in rows(tmp_path / 'ribbons.csv') if (r['metric'], r['year']) == ('fund_pct_gdp', '25'))
    assert [float(x[k]) for k in ('p10', 'p50', 'p90')] == [float(format(v, '.12g')) for v in np.percentile(c['series']['fund_pct_gdp'][24], (10, 50, 90))]
    t = next(r for r in rows(tmp_path / 'ribbons.csv') if r['metric'] == 'six_never_share')
    assert float(t['p50']) == pytest.approx(float(np.isnan(c['times']['six']).mean()))

def test_cube_writes_the_grid_and_the_reader_checks_its_columns(tmp_path):
    g = [dict(situation=s, x=x, end_threshold=e, gap=gp, six_median_time=40.0, nine_never_share=0.1, promise_severity=0.02, fund_failure=0.0) for s in 'ab' for x in (10, 25) for e in (1.0, 10.0) for gp in (0.0, 'b+B1')]
    fr.write_cube(tmp_path, META, g)
    r = fr.read(tmp_path, ('cube.csv',))['cube.csv']
    assert len(r) == 16 and {x['gap'] for x in r} == {'0.0', 'b+B1'} and all(set(fr.CUBE_VALUES) <= set(x) and x['label'] == fr.RIBBON_LABEL for x in r)
    with pytest.raises(fr.FinalRunError):
        fr.write_cube(tmp_path, META, [])
    with pytest.raises(fr.FinalRunError, match='situation'):
        fr.write_cube(tmp_path, META, [dict(g[0], situation='c')])
    with pytest.raises(fr.FinalRunError, match='non-finite'):
        fr.write_cube(tmp_path, META, [dict(g[0], fund_failure=np.nan)], final=True)

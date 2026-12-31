"""464c: the 3D explorer. Every point equals a table row; swapping axes changes only the projection; the same input gives the same bytes;
the lever and outcome lists follow the export (run 12 loads with no code change). The JS core runs in node (skipped where node is absent)."""
import csv, gzip, importlib.util, json, shutil, subprocess, sys
from pathlib import Path
import pytest

ROOT = Path(__file__).resolve().parents[3]
D464 = ROOT / 'results' / '464c-3d-explorer'
EXPORT = ROOT / 'results' / '442c-run11' / 'export'
spec = importlib.util.spec_from_file_location('explorer464', D464 / 'explorer.py'); ex = importlib.util.module_from_spec(spec); spec.loader.exec_module(ex)
node = pytest.mark.skipif(shutil.which('node') is None, reason='node not installed')


@pytest.fixture(scope='module')
def data(): return ex.build_data(EXPORT)


@pytest.fixture(scope='module')
def core(data, tmp_path_factory):
    p = tmp_path_factory.mktemp('d') / 'data.json'; p.write_text(json.dumps(data))
    return json.loads(subprocess.run(['node', str(D464 / 'check_core.js'), str(p)], check=True, capture_output=True, text=True).stdout)


def test_same_input_same_bytes():
    assert ex.render(EXPORT) == ex.render(EXPORT)


def test_cells_equal_export_rows(data):
    """Each drawn cell's seeds and values are the export's rows, read independently here."""
    with gzip.open(EXPORT / 'cells.csv.gz', 'rt', newline='') as fh: rows = list(csv.DictReader(fh))
    for c in data['cells']:
        arm = c['arm']; lv = c['lv']
        rs = [r for r in rows if (bool(r['window_arm']) if arm == ex.WINDOWS else (r['arm'] == arm and not r['window_arm']))
              and r['sit'] == lv['sit'] and float(r['pace_x']) == lv['pace_x'] and float(r['fund_return']) == lv['fund_return'] and r['levy'] == lv['levy']
              and float(r['death_phases']) == lv['death_phases'] and (arm != ex.WINDOWS or r['window_arm'] == lv['window_arm'])]
        assert sorted(r['seed'] for r in rs) == c['seeds'], c['id']
        rs.sort(key=lambda r: r['seed'])
        for col, vals in c['o'].items(): assert vals == [float(r[col]) for r in rs], (c['id'], col)


def test_drawn_and_not_drawn_are_stated(data):
    drawn = {a['name'] for a in data['arms']}; nd = {n['arm'] for n in data['notDrawn']}
    assert 'C' in drawn and ex.WINDOWS in drawn and not drawn & nd
    assert {'G', 'W'} <= nd and all(n['reason'] for n in data['notDrawn'])
    assert len({c['id'] for c in data['cells']}) == len(data['cells'])


def test_lists_follow_the_export(data, tmp_path):
    """Run 12's extra lever and outcome column appear with no code change."""
    m = json.loads((EXPORT / 'manifest.json').read_text())
    m['axes'].append({'name': 'council_lag', 'label': 'council lag', 'unit': 'years', 'kind': 'ordered'}); m['columns'] = m['columns'] + ['council_lag', 'new_outcome']
    with gzip.open(EXPORT / 'cells.csv.gz', 'rt', newline='') as fh: rd = csv.DictReader(fh); rows = [r for r in rd if r['arm'] == 'C' and not r['window_arm']]; hdr = rd.fieldnames + ['council_lag', 'new_outcome']
    for i, r in enumerate(rows): r['council_lag'] = str(1 + (i // 3) % 2); r['new_outcome'] = str(i % 7)
    (tmp_path / 'manifest.json').write_text(json.dumps(m))
    with gzip.open(tmp_path / 'cells.csv.gz', 'wt', newline='') as fh: w = csv.DictWriter(fh, hdr); w.writeheader(); w.writerows(rows)
    d = ex.build_data(tmp_path)
    assert 'council_lag' in [l['name'] for l in d['levers']] and 'new_outcome' in [o['name'] for o in d['outcomes']]
    assert 'council_lag' not in [l['name'] for l in data['levers']] and 'new_outcome' not in [o['name'] for o in data['outcomes']]


@node
def test_every_point_is_a_table_row(core):
    for arm, c in core.items():
        assert c['n'] > 0 and c['ids'] == c['tableIds'] and c['pointVsTable'], arm


@node
def test_point_values_equal_the_export_means(data, core):
    cells = {c['id']: c for c in data['cells']}
    for arm, c in core.items():
        for cid, raw in zip(c['ids'], c['rawBefore']):
            o = cells[cid]['o']['breach_any_year_pct']; z = raw[2]
            assert z == pytest.approx(sum(o) / len(o), rel=1e-12), cid


@node
def test_swap_changes_only_the_projection(core):
    for arm, c in core.items():
        assert c['swapIds'] == c['ids']
        assert [[r[2], r[1], r[0]] for r in c['rawBefore']] == c['swapRaw'] and c['swapPosOk'], arm
        sx, sz, x, z = c['swapAxes']; assert (sx, sz) == (z, x)


@node
def test_axes_fill_the_unit_cube_and_filters_only_offer_present_values(core):
    for arm, c in core.items():
        assert all(0 <= v <= 1 for v in list(c['axisLo'].values()) + list(c['axisHi'].values()))
        assert 0 < c['filtered'] < c['filterAll'] and c['remaining'] >= 1


E508 = ROOT / 'results' / '508c-new-design' / 'export'


def test_508c_cells_equal_export_rows_under_both_rules():
    d = ex.build_data(E508); m = json.loads((E508 / 'manifest.json').read_text())
    with gzip.open(E508 / 'cells.csv.gz', 'rt', newline='') as fh: rows = list(csv.DictReader(fh))
    values = m['merge_arms']['values']; names = [l['name'] for l in d['levers']]
    num = {l['name'] for l in d['levers'] if l['kind'] == 'ordered'}
    by = {}
    for r in rows:
        r['rule'] = values[r['arm']]
        by.setdefault(tuple(float(r[n]) if n in num else r[n] for n in names if n != 'window_arm'), []).append(r)
    assert len(d['cells']) == len(by) and sum(len(c['seeds']) for c in d['cells']) == len(rows) and not d['notDrawn']
    for c in d['cells']:
        rs = sorted(by[tuple(c['lv'][n] for n in names if n != 'window_arm')], key=lambda r: r['seed'])
        assert [r['seed'] for r in rs] == c['seeds']
        for col, vals in c['o'].items(): assert vals == [float(r[col]) for r in rs], (c['id'], col)
    assert {c['lv']['rule'] for c in d['cells']} == set(values.values())


def test_508c_marks_and_labels():
    o = {x['name']: x for x in ex.build_data(E508)['outcomes']}
    assert o['tier1_paths_pct']['label'].endswith('[lower is better]') and o['tier1_paths_pct']['mark'] == 'before lien fix'
    assert o['combined_funding_met_pct_w1_20']['mark'] == '' and o['fund_pct_gdp_p50_y100']['mark'] == 'before lien fix'


def test_the_committed_page_is_the_one_the_builder_makes():
    assert ex.render([EXPORT, E508]) == (D464 / 'explorer.html').read_text()

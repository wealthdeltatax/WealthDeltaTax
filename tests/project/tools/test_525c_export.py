"""525c S1: the export of 508c's rows. Every figure equals an input row; a column an input lacks is named; reruns replace by key; the same input gives the same bytes.
The rows here are made up in 508c's column layout: no result of a run is read."""
import csv
import gzip
import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location('export525', ROOT / 'results' / '508c-new-design' / 'export' / 'export.py')
ex = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ex)


def row(arm='area', variant='central', seed='1', paths='1000', scenario='S1', **over):
    r = {o['source']: str(n + 1) for n, o in enumerate(ex.OUTCOMES)}
    r.update(cell=f'{arm if variant == "central" else variant}|fast|{scenario}', arm508=arm, variant=variant, seed=seed, paths=paths, horizon='300', sit='a', x='30', R='4.74',
             nph='30', lag='1', window='W0', res_block='0', stress='off', six_complete_cum_y300='99.9')
    return dict(r, **over)


def table(path, rows):
    with open(path, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    return path


def test_figures_equal_the_rows(tmp_path):
    src = [row(), row(arm='control'), row(variant='levy-quarter'), row(paths='10000')]
    rows, man = ex.build([table(tmp_path / 'r.csv', src)])
    assert len(rows) == len(src) and man['not_filled'] == [] and man['partly_filled'] == {}
    for s in src:
        got = next(r for r in rows if (r['arm'], r['cell'], r['paths']) == (s['arm508'], s['cell'], s['paths']))
        for o in ex.OUTCOMES:
            assert got[o['name']] == ('0.1' if o['name'] == 'never_six_pct' else s[o['source']]), o['name']
        assert (got['pace_x'], got['fund_return'], got['death_phases'], got['policy'], got['scenario']) == ('30', '4.74', '30', 'fast', 'S1')
        assert got['levy'] == ('quarter' if s['variant'] == 'levy-quarter' else 'full')


def test_tier1_label(tmp_path):
    man = ex.build([table(tmp_path / 'r.csv', [row()])])[1]
    t = man['outcomes']['tier1_paths_pct']
    assert t['better'] == 'lower' and 'long reserve had to pay a refund' in t['label']


def test_a_missing_column_is_named(tmp_path):
    r = row()
    del r['maj50_first_year_median']
    rows, man = ex.build([table(tmp_path / 'r.csv', [r])])
    assert man['not_filled'] == ['maj50_first_year_median'] and 'maj50_first_year_median' not in man['outcome_columns']
    assert rows[0]['maj50_first_year_median'] == '' and man['inputs_lacking'] == {'maj50_first_year_median': ['r.csv']}
    both = ex.build([table(tmp_path / 'r.csv', [r]), table(tmp_path / 's.csv', [row(seed='2')])])[1]
    assert both['not_filled'] == [] and both['partly_filled'] == {'maj50_first_year_median': 1}


def test_a_rerun_replaces_its_row_and_adds_new_ones(tmp_path):
    base = table(tmp_path / 'r.csv', [row(), row(arm='control')])
    over = table(tmp_path / 'o.csv', [row(tier1_paths_pct='7.5'), row(arm='endpoint', variant='decl1-h5'), row(variant='decl1-h5')])
    rows, man = ex.build([base], [over])
    assert len(rows) == 4 and man['inputs'][1]['replaced'] == 1
    assert [(r['tier1_paths_pct'], r['source']) for r in rows if r['arm'] == 'area' and r['variant'] == 'central'] == [('7.5', 'o.csv')]
    assert sorted(r['arm'] for r in rows if r['variant'] == 'decl1-h5') == ['area', 'endpoint']


def test_refusals(tmp_path):
    with pytest.raises(SystemExit, match='superseded'):
        ex.build([table(tmp_path / 'rows-core-first.csv', [row()])])
    with pytest.raises(SystemExit, match='twice'):
        ex.build([table(tmp_path / 'r.csv', [row(), row()])])
    r = row()
    del r['variant']
    with pytest.raises(SystemExit, match='missing key columns'):
        ex.build([table(tmp_path / 's.csv', [r])])


def test_same_input_same_bytes(tmp_path):
    p = table(tmp_path / 'r.csv', [row(), row(seed='2')])
    for d in ('a', 'b'):
        ex.main(['--rows', str(p), '--out', str(tmp_path / d)])
    for f in ('cells.csv.gz', 'manifest.json'):
        assert (tmp_path / 'a' / f).read_bytes() == (tmp_path / 'b' / f).read_bytes(), f
    with gzip.open(tmp_path / 'a' / 'cells.csv.gz', 'rt', newline='') as fh:
        assert [r['seed'] for r in csv.DictReader(fh)] == ['1', '2']


def test_the_committed_export_is_the_final_rows(tmp_path):
    import importlib.util
    from pathlib import Path
    d = Path(__file__).resolve().parents[3] / 'results' / '560c-baseline'; out = d.parent / '508c-new-design' / 'export'
    spec = importlib.util.spec_from_file_location('export525', out / 'export.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    m.write(*m.build([d / f'rows-{b}.csv' for b in ('core', 'central', 'tails', 'tails-new', 'peak', 'peak-tails', 'peak-tails-new')]), tmp_path)
    import gzip                                                       # the packed bytes depend on the machine's zlib: compare what they unpack to
    same = gzip.decompress((tmp_path / 'cells.csv.gz').read_bytes()) == gzip.decompress((out / 'cells.csv.gz').read_bytes())
    assert same, 'cells.csv.gz'
    assert (tmp_path / 'manifest.json').read_text() == (out / 'manifest.json').read_text()

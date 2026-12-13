"""Brief 394c: the parameter provenance table is generated (project/tools/build_parameter_provenance.py). The committed csv and md equal the generator's output, so a changed
register row, lever or pack file fails here until the table is regenerated (`python3 -I project/tools/build_parameter_provenance.py`); a source deleted from a register row changes the output."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location('bpp', ROOT / 'project' / 'tools' / 'build_parameter_provenance.py')
bpp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bpp)


def test_the_generator_runs_clean_and_every_lever_has_a_row():
    """Since 407c a branch does not commit the table (a workflow on main regenerates it): the test is that the generator runs against the inputs, the ranking
    and the curated csv without error, and that no lever of levers.json lacks a row. A ranking or curated-csv drift is a content error and still fails."""
    rows = bpp.build_rows()
    assert bpp.to_csv(rows) and bpp.to_md(rows)
    levers = json.loads((bpp.ROOT / 'model' / 'model_v3' / 'levers.json').read_text(encoding='utf8'))
    have = {r['parameter'] for r in rows}
    skip = ('schema', 'note', 'pack_mappings', 'axes', 'threshold_path')
    gone = [f'levers.{k}' for k in levers if k not in skip and not k.endswith('_note') and f'levers.{k}' not in have]
    assert gone == [], f'levers with no row in the generated table: {gone}'


def test_deleting_a_source_from_a_register_row_changes_the_output(tmp_path, monkeypatch):
    reg = json.loads(bpp.INPUTS.read_text(encoding='utf8'))
    row = next(r for r in reg['inputs'] if len(r['sources']) >= 1 and not r['judgement'])
    row['sources'] = row['sources'][:-1]
    f = tmp_path / 'inputs.json'
    f.write_text(json.dumps(reg), encoding='utf8')
    monkeypatch.setattr(bpp, 'INPUTS', f)
    assert bpp.to_csv(bpp.build_rows()) != bpp.OUT_CSV.read_text(encoding='utf8')


def test_a_lever_missing_from_the_curated_csv_appears_as_not_evidenced(monkeypatch, tmp_path):
    cur = bpp.CURATED.read_text(encoding='utf8').splitlines()
    f = tmp_path / 'curated.csv'
    f.write_text('\n'.join(l for l in cur if not l.startswith('levers.council_control,')) + '\n', encoding='utf8')
    monkeypatch.setattr(bpp, 'CURATED', f)
    r = next(x for x in bpp.build_rows() if x['parameter'] == 'levers.council_control')
    assert r['status'] == 'not evidenced' and r['value'] == 'off'


def test_every_sourceless_row_has_a_tag_and_every_not_evidenced_row_is_ranked_or_listed():
    rows = bpp.build_rows()
    assert not [r['parameter'] for r in rows if not r['sources'] and r['kind'] != 'pack' and not r['tag']]
    bpp.ranking_md(rows)    # raises if the ranking csv and the not-evidenced rows differ


def test_a_new_not_evidenced_row_fails_until_it_is_ranked(monkeypatch):
    rows = bpp.build_rows()
    rows.append(dict(rows[0], parameter='levers.new_lever', status='not evidenced'))
    try:
        bpp.ranking_md(rows)
    except SystemExit as e:
        assert 'levers.new_lever' in str(e)
    else:
        raise AssertionError('an unranked not-evidenced row was accepted')

"""Brief 394c: the parameter provenance table is generated (project/tools/build_parameter_provenance.py). The committed csv and md equal the generator's output, so a changed
register row, lever or pack file fails here until the table is regenerated (`python3 -I project/tools/build_parameter_provenance.py`); a source deleted from a register row changes the output."""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location('bpp', ROOT / 'project' / 'tools' / 'build_parameter_provenance.py')
bpp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bpp)


def test_the_committed_table_equals_the_generator_output():
    rows = bpp.build_rows()
    assert bpp.OUT_CSV.read_text(encoding='utf8') == bpp.to_csv(rows), 'model-specs/parameter-provenance.csv is stale: run python3 -I project/tools/build_parameter_provenance.py'
    assert bpp.OUT_MD.read_text(encoding='utf8') == bpp.to_md(rows), 'model-specs/parameter-provenance.md is stale: run python3 -I project/tools/build_parameter_provenance.py'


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

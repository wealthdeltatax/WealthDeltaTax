"""Brief 407c: the lists that many branches add to hold one item to a line, sorted, so two added rows land in different places and merge without a conflict.
A failure here means a new row was appended instead of put at its sorted place. Text checks only: no model import."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
read = lambda p: (ROOT / p).read_text(encoding='utf-8')
RUNNER, CONTEXT, LEVERS = 'model/model_v3/runner/runner.py', 'model/model_v3/runner/context.py', 'model/model_v3/levers.json'


def test_the_runner_imports_one_module_a_line_sorted():
    for path in (RUNNER, CONTEXT):
        lines = re.findall(r'^from (model_v3\.core|model_v3\.runner) import (.+)$', read(path), re.M)
        assert [n for _, n in lines if ',' in n] == [], 'one module to an import line'
        keys = [(pkg, n.split()[0]) for pkg, n in lines]
        assert keys == sorted(keys), path


def test_the_context_has_one_setting_a_row_sorted():
    fields = read(CONTEXT).split('class Ctx:')[1].split('\n\n\ndef ')[0]                     # 531c: `Ctx` is in context.py; a lever is its one field line
    optional = [l for l in fields.split('\n') if ' = ' in l.split('#')[0]]
    assert [l for l in optional if ';' in l.split('#')[0]] == [], 'one field to a line'
    names = [l.split(':')[0].strip() for l in optional]
    assert names == sorted(names)
    levers = [l for l in optional if 'lever(' in l]
    bad = [l for l in levers if not re.match(r"    \w+: \w+ = lever\([\w']+, [\w.]+\)", l)]
    assert levers and bad == [], f'one `field: type = lever(default, module.reader)` to a line: {bad}'


def test_each_lever_starts_its_own_line_in_name_order_with_its_note_beside_it():
    text = read(LEVERS)
    body = text.split(',\n  "pack_mappings"')[0]
    keys = re.findall(r'^  "([^"]+)":', body, re.M)
    assert keys + ['pack_mappings'] == list(json.loads(text)), 'each top-level key starts its own line'
    assert keys[:2] == ['schema', 'note']
    levers = [k for k in keys[2:] if not k.endswith('_note')]
    assert levers == sorted(levers), 'a new lever goes at its place by name, not at the end'
    for i, k in enumerate(keys):
        if i > 1 and k.endswith('_note'):    # after its lever, or after the last lever of its family
            base = k[:-5]
            assert keys[i - 1] == base if base in levers else keys[i - 1].startswith(base + '_'), k


def test_the_budget_rows_are_sorted_and_no_total_is_stated():
    doc = read('model-specs/architecture.md')
    rows = doc.split('```budgets\n')[1].split('```')[0].strip().split('\n')[1:]
    names = [re.match(r'(.*?)\s+\d+\s+\d+$', r).group(1) for r in rows]
    assert names == sorted(names)
    assert '**Total**' not in doc


def test_the_curated_provenance_rows_are_sorted_by_parameter():
    keys = [l.split(',')[0] for l in read('model-specs/parameter-provenance-curated.csv').strip().split('\n')[1:]]
    assert keys == sorted(keys)


def test_the_layer_table_holds_one_module_a_line_sorted():
    block = read('tests/model/model_v3/conftest.py').split('\nLAYER = {')[1].split('\n}\n')[0].split('\n')[1:]
    rows = [re.fullmatch(r"    '([\w/]+)': [\d.]+,", r) for r in block]
    assert all(rows), 'one module to a line'
    names = [m.group(1) for m in rows]
    assert names == sorted(names)


def test_the_lever_register_tables_are_sorted_by_lever_name():
    sections = [s for s in read('model-specs/lever-register.md').split('\n## ') if s[:3] in ('1. ', '2. ', '3. ')]
    assert len(sections) == 3
    for s in sections:
        rows = [l for l in s.split('\n') if l.startswith('|')][2:]
        names = [r.split('|')[1].replace('`', '').strip().lower() for r in rows]
        assert names == sorted(names), 'a new row goes at its place by name, not at the end'


def test_each_lever_smoke_entry_is_its_own_file_named_for_its_brief():
    assert not (ROOT / 'model/model_v3/lever_smoke.json').exists(), 'the list is the folder lever_smoke/ (407c)'
    files = sorted((ROOT / 'model/model_v3/lever_smoke').iterdir())
    entries = [json.loads(p.read_text(encoding='utf-8')) for p in files]
    assert files and all(p.suffix == '.json' and set(e) == {'brief', 'name', 'args'} and p.name.startswith(e['brief'] + '-') for p, e in zip(files, entries))
    assert len({e['name'] for e in entries}) == len(entries), 'two entries have one name'


def test_the_unranked_rows_of_the_ranking_are_sorted():
    rows = [l for l in read('model-specs/parameter-provenance-ranking.csv').split('\n')[1:] if l]
    block, blocks = [], []
    for l in rows:
        if l.split(',')[1] == 'unranked':
            block.append(l.split(',')[0])
        elif block:
            blocks.append(block); block = []
    blocks.append(block)
    assert all(b == sorted(b) for b in blocks), 'a new unranked row goes at its sorted place in its block'


def test_the_waterfall_settings_are_one_to_a_line_sorted_by_key():
    text = read('model/model_v3/runner/fund_switches.py')
    body = text.split('    w = {\n')[1].split('\n    }\n')[0].split('\n')
    keys = [re.search(r"\{?'(\w+)'", l.split('#')[0]).group(1) for l in body if "'" in l.split('#')[0]]
    assert keys == sorted(keys), 'one setting a line, sorted by key'

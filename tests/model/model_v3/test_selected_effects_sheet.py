"""342c: the selected-effects sheet checker."""
import importlib.util
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location('cse', ROOT / 'project/tools/check_selected_effects.py')
cse = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cse)
SHEET = ROOT / 'model-specs/selected-effects-point.md'
LEVERS = ROOT / 'model/model_v3/levers.json'


def _sheet(tmp_path, edits, rulings=None):
    t = SHEET.read_text(encoding='utf-8')
    for key, cells in edits.items():
        line = next(ln for ln in t.splitlines() if f'| {key} |' in ln)
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        c[4], c[5], c[6], c[7] = cells
        t = t.replace(line, '| ' + ' | '.join(c) + ' |')
    if rulings:
        t = t.replace('| (none yet) | | | |', rulings)
    p = tmp_path / 's.md'
    p.write_text(t, encoding='utf-8')
    return p


def test_blank_sheet_is_the_reference():
    problems, out = cse.run(SHEET, LEVERS)
    assert problems == [] and out['effects'] == {}


def test_nonzero_needs_text(tmp_path):
    p = _sheet(tmp_path, {'effect_level_pct': ('2', '', '', '')})
    problems, _ = cse.run(p, LEVERS)
    assert len(problems) == 3


def test_overlap_needs_a_ruling(tmp_path):
    full = lambda v: (v, 'm', 'n', 'low')
    edits = {'effect_productivity_pct': full('2'), 'effect_efficiency_pct': full('1')}
    problems, _ = cse.run(_sheet(tmp_path, edits), LEVERS)
    assert any('E3 and E4' in p for p in problems)
    problems, out = cse.run(_sheet(tmp_path, edits, '| E3 and E4 | split: one gain, 3 in all | author | 2026-12-12 |'), LEVERS)
    assert problems == [] and out['effects'] == {'effect_productivity_pct': 2.0, 'effect_efficiency_pct': 1.0}


def test_out_of_range(tmp_path):
    problems, _ = cse.run(_sheet(tmp_path, {'effect_shock_absorb': ('5', 'm', 'n', 'low')}), LEVERS)
    assert any('outside' in p for p in problems)

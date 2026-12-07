"""Brief 302c: `run.py --lever name=value` overrides a top-level key of levers.json for one run only, and says so in the output."""
import json
import subprocess
import sys
from pathlib import Path

import pytest

from model_v3 import overrides as ov

ROOT = Path(__file__).resolve().parents[3]
LEVERS = ROOT / 'model/model_v3/levers.json'
CALL = "import sys; sys.path.insert(0, 'model'); from model_v3 import run; run.main(sys.argv[1:])"


def go(out, *args):
    return subprocess.run([sys.executable, '-I', '-c', CALL, '--size', 'rough', '--paths', '2', '--out', str(out), *args], cwd=ROOT, capture_output=True, text=True)


def test_an_unknown_key_exits_naming_it(tmp_path):
    r = go(tmp_path / 'o', '--lever', 'not_a_lever=1')
    assert r.returncode != 0 and 'not_a_lever' in r.stderr and not (tmp_path / 'o/outputs.json').exists()


def test_the_parse_values_and_refusals():
    base = json.loads(LEVERS.read_text(encoding='utf-8'))
    lv, over = ov.load(LEVERS, ['corporate_levy=tranche', 'horizon_years=150'])
    assert over == {'corporate_levy': 'tranche', 'horizon_years': 150} and lv['horizon_years'] == 150 and lv['axes'] == base['axes']
    assert ov.load(LEVERS, None) == (base, {}) and ov.load(LEVERS, []) == (base, {})
    assert ov.load(LEVERS, ['axes={"tau_0": [0.05]}'])[1] == {'axes': {'tau_0': [0.05]}}
    for bad, word in ((['horizon_years'], 'NAME=VALUE'), (['horizon_years=1', 'horizon_years=2'], 'twice')):
        with pytest.raises(SystemExit, match=word):
            ov.load(LEVERS, bad)


def test_a_known_key_shows_in_run_overrides_and_nowhere_else_changes(tmp_path):
    base = json.loads(LEVERS.read_text(encoding='utf-8'))   # overriding a key by its own value: only run.overrides may differ
    a, b = go(tmp_path / 'a'), go(tmp_path / 'b', '--lever', f"corporate_levy={base['corporate_levy']}", '--lever', f"horizon_years={base['horizon_years']}")
    assert a.returncode == 0 and b.returncode == 0, (a.stderr[-400:], b.stderr[-400:])
    x, y = (json.loads((tmp_path / d / 'outputs.json').read_text(encoding='utf-8')) for d in 'ab')
    assert 'overrides' not in x['run'] and y['run'].pop('overrides') == {'corporate_levy': base['corporate_levy'], 'horizon_years': base['horizon_years']}
    assert x == y

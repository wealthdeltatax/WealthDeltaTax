"""292c guards: (a) no tracked file under results/181c-final-run/ is empty (friction 212c: run 2's validation.md was 0 bytes); (b) project/decisions.md keeps every `##` heading listed in decisions_headings.txt (friction 188g: 551 lines cut to 14 passed every check).
The guru appends a line to the list when adding a heading to decisions.md. Both rules are functions of a root or a text, so a fixture can break them."""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LIST = Path(__file__).with_name('decisions_headings.txt')


def empty_tracked(root, files):
    return [f for f in files if f.startswith('results/181c-final-run/') and (Path(root) / f).is_file() and (Path(root) / f).stat().st_size == 0]


def missing_headings(text, listed):
    have = {ln.rstrip() for ln in text.splitlines() if ln.startswith('## ')}
    return [h for h in listed if h not in have]


def listed():
    return [ln.rstrip('\n') for ln in LIST.read_text(encoding='utf-8').splitlines() if ln.startswith('## ')]


def test_no_tracked_file_under_final_run_is_empty():
    files = subprocess.run(['git', 'ls-files', 'results/181c-final-run'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split()
    assert files, 'git ls-files listed nothing'
    assert empty_tracked(ROOT, files) == []


def test_the_empty_file_rule_fails_on_an_empty_file(tmp_path):
    (tmp_path / 'results/181c-final-run/r').mkdir(parents=True)
    (tmp_path / 'results/181c-final-run/r/validation.md').write_text('')
    (tmp_path / 'results/181c-final-run/r/run-record.md').write_text('x')
    files = ['results/181c-final-run/r/validation.md', 'results/181c-final-run/r/run-record.md']
    assert empty_tracked(tmp_path, files) == ['results/181c-final-run/r/validation.md']


def test_decisions_keeps_every_listed_heading():
    assert len(listed()) >= 3   # entries to 2026-12-23 were archived 2026-12-26
    assert missing_headings((ROOT / 'project/decisions.md').read_text(encoding='utf-8'), listed()) == []


def test_the_heading_rule_fails_on_a_cut_file():
    cut = '\n'.join(['# Decisions', *listed()[:14]])
    assert missing_headings(cut, listed()) == listed()[14:]

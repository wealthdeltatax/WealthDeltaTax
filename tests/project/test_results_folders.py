"""Brief 451c: every folder of results/ starts with the number of the brief that made it, so the listing sorts by brief."""
import re
from pathlib import Path

RESULTS = Path(__file__).resolve().parents[2] / 'results'
ALLOWED = {'INDEX.md', 'findings-digest.md', '__pycache__', 'cell-baseline', 'kernel-wiring', 'returns'}   # the last three have no brief number
NAMED = re.compile(r'\d{3}[crwg]-.')


def test_every_results_folder_starts_with_its_brief_number():
    bad = sorted(p.name for p in RESULTS.iterdir() if p.name not in ALLOWED and not NAMED.match(p.name))
    assert not bad, f'name these results/<NNNc>-<name>: {bad}'

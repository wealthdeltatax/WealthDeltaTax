"""Brief 407c S3: the progress block and the change reports live in project/progress/, not in the brief (the brief is the guru's, the progress file the agent's: no two owners in one file)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def test_no_open_brief_holds_a_progress_block_or_a_change_report():
    bad = [p.name for p in sorted((ROOT / 'project' / 'briefs' / 'open').glob('*.md'))
           if any(l.startswith(('<!-- progress:', '## Change report')) for l in p.read_text(encoding='utf-8').splitlines())]
    assert not bad, f'move to project/progress/<NNN><lane>.md: {bad}'

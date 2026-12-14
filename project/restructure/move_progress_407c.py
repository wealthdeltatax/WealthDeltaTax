"""One-off (brief 407c S3): move each open brief's "Implementation notes" (progress block and change reports) to project/progress/<NNN><lane>.md.
The brief keeps a one-line pointer. `done/` is not touched. Run from anywhere: python -I project/restructure/move_progress_407c.py"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HEADING = '## Implementation notes\n'

(ROOT / 'project' / 'progress').mkdir(exist_ok=True)
for brief in sorted((ROOT / 'project' / 'briefs' / 'open').glob('*.md')):
    text = brief.read_text(encoding='utf-8')
    head, sep, notes = text.partition(HEADING)
    if not sep or '<!-- progress:start -->' not in notes:
        continue
    bid = brief.name.split('-')[0]
    other = [h for h in re.findall(r'^## (.+)$', notes, re.M) if not h.startswith('Change report')]
    assert not other, f'{brief.name}: sections after Implementation notes that are not change reports: {other}'
    out = ROOT / 'project' / 'progress' / f'{bid}.md'
    assert not out.exists(), out
    out.write_text(f'# {bid} progress\n\n' + notes.strip('\n') + '\n', encoding='utf-8')
    brief.write_text(head + HEADING + f"Progress and change reports: `project/progress/{bid}.md` (the agent's file, 407c).\n", encoding='utf-8')
    print(bid)

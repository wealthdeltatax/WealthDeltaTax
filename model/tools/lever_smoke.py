"""The lever smoke list (302c): one file an entry under model/model_v3/lever_smoke/, `<brief>-<slug>.json`, so two briefs that add a lever add two files and merge clean (407c S2b).
`load()` returns the entries in file-name order; each is {"brief", "name", "args"} with `args` the `run.py` arguments. Read by the lever smoke step of `standard-checks`."""
import json
from pathlib import Path

FOLDER = Path(__file__).resolve().parents[1] / 'model_v3' / 'lever_smoke'


def load(folder=FOLDER):
    return [json.loads(p.read_text(encoding='utf-8')) for p in sorted(Path(folder).glob('*.json'))]

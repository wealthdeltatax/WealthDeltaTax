"""The lever smoke list (302c): one file an entry under model/model_v3/lever_smoke/, `<brief>-<slug>.json`, so two briefs that add a lever add two files and merge clean (407c S2b).
`load()` returns the entries in file-name order; each is {"brief", "name", "args"} with `args` the `run.py` arguments. Read by the lever smoke step of `standard-checks`, which on a pull
request runs `select()` of what changed since the last full pass (407c S4 d)."""
import json
from pathlib import Path

FOLDER = Path(__file__).resolve().parents[1] / 'model_v3' / 'lever_smoke'


def load(folder=FOLDER):
    return [json.loads(p.read_text(encoding='utf-8')) for p in sorted(Path(folder).glob('*.json'))]


LEVERS, SMOKE = 'model/model_v3/levers.json', 'model/model_v3/lever_smoke/'


def named(entry):
    """The lever keys an entry's `--lever key=value` arguments name (`key.sub=value` names `key`)."""
    return {b.split('=')[0].split('.')[0] for a, b in zip(entry['args'], entry['args'][1:]) if a == '--lever'}


def select(paths, old, new, needs_all, folder=FOLDER):
    """The entries to run for a change. paths: the changed files; old, new: levers.json before and after, parsed; needs_all(path): True for a path that can change any run.
    Every entry runs if such a path changed, if `pack_mappings` changed, or if a lever changed that no entry names; else the entries whose own file or lever changed."""
    entries = [(SMOKE + p.name, json.loads(p.read_text(encoding='utf-8'))) for p in sorted(Path(folder).glob('*.json'))]
    keys = {k for k in {*old, *new} if k not in ('schema', 'note') and not k.endswith('_note') and old.get(k) != new.get(k)}
    if any(needs_all(p) for p in paths) or keys - set().union(*(named(e) for _, e in entries)):
        return [e for _, e in entries]
    return [e for f, e in entries if f in paths or named(e) & keys]


def needs_all(path, results_read):
    """True for a changed path that can alter any run: the model and data outside levers.json and the smoke folder, the output manifest, the workflow, a loaded results file."""
    if path == LEVERS or path.startswith(SMOKE):
        return False
    return path.startswith(('model/', 'data/')) or path in ('model-specs/outputs.yml', '.github/workflows/model-checks.yml', 'requirements.txt') or results_read(path)

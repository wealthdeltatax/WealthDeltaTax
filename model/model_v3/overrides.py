"""302c: the lever file's top-level keys overridden on the command line for one run (`run.py --lever name=value`, repeatable).
`load` reads the lever file and applies the overrides: a value goes through `json.loads` (a bare word stays a string), a key that is not in the file is refused with its name (the run exits with that message), and a key given twice is refused.
The overrides are returned beside the levers and written to the output file under `run.overrides`; without any, nothing is written and the file is as before. Imports the standard library only."""
import json


def load(path, items):
    """(levers, overrides) from the lever file at `path` and the `NAME=VALUE` strings `items` (None or empty: the file as it is, no overrides)."""
    levers, over = json.loads(open(path, encoding='utf-8').read()), {}
    for s in items or []:
        name, eq, raw = s.partition('=')
        if not eq or not name:
            raise SystemExit(f'--lever expects NAME=VALUE, found {s!r}')
        if name not in levers:
            raise SystemExit(f'--lever {name}: not a key of levers.json (keys: {", ".join(k for k in levers if not k.endswith("_note"))})')
        if name in over:
            raise SystemExit(f'--lever {name}: given twice')
        try:
            over[name] = json.loads(raw)
        except ValueError:
            over[name] = raw
    return {**levers, **over}, over

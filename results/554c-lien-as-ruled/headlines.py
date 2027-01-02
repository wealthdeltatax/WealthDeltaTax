"""554c default switch: every `kind: headline` output of two outputs.json files, before and after, as a markdown table. Rows that did not move are counted, not listed.
  python -I results/554c-lien-as-ruled/headlines.py before/outputs.json after/outputs.json"""
import json
import re
import sys
from pathlib import Path

MANIFEST = Path(__file__).parents[2] / 'model-specs' / 'outputs.yml'


def name(v, i):
    """A cell is named by what picks it out; two cells may not share a name."""
    if not isinstance(v, dict):
        return str(i)
    got = [f'{k} {v[k]}' for k in ('id', 'name', 'line', 'schedule', 'horizon') if k in v]
    got += [f'{k} {x}' for k, x in sorted(v.get('by', {}).items())]
    return ', '.join(got) or str(i)


def leaves(x, at=()):
    if isinstance(x, dict):
        for k in x:
            yield from leaves(x[k], at + (str(k),))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from leaves(v, at + (name(v, i),))
    elif isinstance(x, (int, float)) and not isinstance(x, bool):
        yield at, float(x)


def main(before, after):
    ids = [m for line in MANIFEST.read_text(encoding='utf-8').splitlines() if 'kind: headline}' in line for m in re.findall(r'\{id: (\w+),', line)]
    a, b = (json.loads(Path(p).read_text())['outputs'] for p in (before, after))
    print('| output | cell | before | after |\n|---|---|---|---|')
    same = 0
    for i in ids:
        p, q = list(leaves(a.get(i, {}))), list(leaves(b.get(i, {})))
        x, y = dict(p), dict(q)
        assert len(x) == len(p) and len(y) == len(q), f'{i}: two values share a name'
        for k in sorted(set(x) | set(y)):
            if x.get(k) == y.get(k) or (k in x and k in y and abs(x[k] - y[k]) < 1e-9):   # rounding noise about zero
                same += 1
            else:
                print(f'| {i} | {" ".join(k)} | {x.get(k, "-")} | {y.get(k, "-")} |')
    print(f'\n{same} headline values did not move.')


if __name__ == '__main__':
    main(*sys.argv[1:3])

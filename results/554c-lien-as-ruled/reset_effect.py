"""554c: the reset-timing effect apart from 559c's fault (bills under annual timing never collected), which pull request 371 fixes (`fix371.patch`, its kernel.py change).

  python -I results/554c-lien-as-ruled/reset_effect.py DIR    DIR holds <variant>__<main|fix371>.json, each written by attribution.py; prints the headline tops and every cell
"""
import json
import sys
from pathlib import Path

NAMED = [('O1 S_high long', 'net revenue'), ('O2d S_high long', 'burden with death'), ('O3 S_high single', 'lifetime rate')]
got = {p.stem: json.loads(p.read_text()) for p in sorted(Path(sys.argv[1]).rglob('*.json'))}
fmt = lambda x: f'{x:.2f}' if isinstance(x, (int, float)) else str(x)
print('| variant | code | ' + ' | '.join(n for _, n in NAMED) + ' | points missing |\n|---|---|' + '---|' * (len(NAMED) + 1))
for stem, j in got.items():
    name, code = stem.split('__')
    print(f'| {name} | {code} | ' + ' | '.join(fmt(j['cells'][k][1]) if 'cells' in j else 'error' for k, _ in NAMED) + f" | {'; '.join(x.split(':')[0] for x in j.get('failed', [])) or 'none'} |")
print('\n| cell (p10 / p90) | ' + ' | '.join(got) + ' |\n|---|' + '---|' * len(got))
for k in next(j for j in got.values() if 'cells' in j)['cells']:
    print(f'| {k} | ' + ' | '.join(' / '.join(map(fmt, j['cells'][k])) if 'cells' in j else 'error' for j in got.values()) + ' |')

"""541c: whole against split at small sizes, cell by cell: every column of rows.csv and series.csv but the cost ones.
  python -I results/541c-path-slices/check.py TREE OUT [--only NAME,...] [--parts 5,7] [--horizon 120]"""
import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import common as K

P, W0 = K.POLICY, 'W0-a-r4.74-l1'
CELLS = dict(K.SEED_CELLS, **{n: f'{n}|{P}|{W0}' for n in ('endpoint', 'control', 'decl2-h20', 'levy-coupled', 'levy-quarter', 'd-annual')})
COST = {'seconds', 'block_seconds', 'peak_rss_gb'}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tree')
    ap.add_argument('out')
    ap.add_argument('--only', default=','.join(CELLS))
    ap.add_argument('--parts', default='5,7')
    ap.add_argument('--horizon', default='120')
    a = ap.parse_args()
    failed = 0
    for n in a.only.split(','):
        dirs, note = [], ''
        for parts in (str(sum(int(v) for v in a.parts.split(','))), a.parts):
            d = Path(a.out) / f'{n}-{parts}'
            r = subprocess.run([sys.executable, '-I', str(HERE / 'split.py'), a.tree, str(d), '--cell', CELLS[n], '--parts', parts, '--horizon', a.horizon], capture_output=True, text=True)
            if r.returncode:
                note = f'{parts} raised: ' + ' | '.join((r.stdout + r.stderr).strip().splitlines()[-4:])[-600:]
                break
            dirs.append(d)
        if not note:
            for f in ('rows', 'series'):
                x, y = (list(csv.DictReader(open(d / f'{f}.csv'))) for d in dirs)
                cols = sorted({k for p, q in zip(x, y) for k in p if p[k] != q.get(k)} - COST)
                if len(x) != len(y) or x[0].keys() != y[0].keys() or cols:
                    note += f'{f}: {len(cols)} columns differ {cols[:6]}; '
            j = json.load(open(dirs[1] / 'split.json'))
            flagged = ['.'.join(at) for at, _ in j['differs']] + ['missing ' + '.'.join(m) for m in j['missing']]
            note = note or f'identical ({j["joined_arrays"]} arrays joined)'
            note += f'; places flagged {len(flagged)} {flagged[:5]}' if flagged else ''
        failed += not note.startswith('identical')
        print(f'{n}: {note}', flush=True)
    sys.exit(bool(failed))


if __name__ == '__main__':
    main()

"""560c: join the jobs' rows and series into one file a block. FOLDER holds one folder a job, <block>-<group>/, decoded from the job's log (project/tools/decode_read.py).
  python -I results/560c-baseline/collect.py FOLDER"""
import csv
import gzip
import io
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
jobs = {}
for d in sorted(Path(sys.argv[1]).iterdir()):
    jobs.setdefault(d.name.rsplit('-', 1)[0], []).append(d)
for block, dirs in jobs.items():
    metas = [json.loads((d / 'meta.json').read_text()) for d in dirs]
    assert sorted(m['group'] for m in metas) == list(range(metas[0]['groups'])), f'{block}: a group is missing'
    assert not any(m['failed'] or m['untyped_columns'] or m['smoke'] for m in metas), block
    for name, keys in (('rows', ('cell', 'seed')), ('series', ('cell', 'seed', 'year'))):
        rows = [r for d in dirs for r in csv.DictReader(open(d / f'{name}.csv', newline=''))]
        rows.sort(key=lambda r: tuple(int(r[k]) if k != 'cell' else r[k] for k in keys))
        assert len({tuple(r[k] for k in keys) for r in rows}) == len(rows), f'{block}: a row twice'
        cols = list(dict.fromkeys(k for r in rows for k in r))
        out = io.StringIO()
        w = csv.DictWriter(out, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
        data = out.getvalue().encode()
        if name == 'rows':
            (HERE / f'rows-{block}.csv').write_bytes(data)
        else:
            (HERE / f'series-{block}.csv.gz').write_bytes(gzip.compress(data, mtime=0))
    print(block, len(dirs), 'jobs')

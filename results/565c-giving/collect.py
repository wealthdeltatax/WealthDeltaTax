"""565c: join the jobs' rows into rows.csv.gz, keeping the columns tables.py reads. FOLDER holds one folder a job, decoded from its log (project/tools/decode_read.py).
  python -I results/565c-giving/collect.py FOLDER"""
import csv
import gzip
import io
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
KEEP = re.compile(r'^(cell|seed|paths|horizon|form|tag|rule565|threshold_start_m|life_.*|(receipts|refunds)(_pct_gdp)?_y\d+_\d+|(gift|gift_refund|heir_tax|gift_tax|estate_tax|heir)_pct_gdp_y\d+_\d+|tier[12]_paths_pct|'
                  r'shortfall_paths_pct_gt_0p5|management_failure_paths_pct|unfinished_paths_pct|retired_year_p50|fund_pct_gdp_p50_y100)$')


def main():
    dirs = sorted(p.parent for p in Path(sys.argv[1]).rglob('meta.json'))
    metas = [json.loads((d / 'meta.json').read_text()) for d in dirs]
    assert sorted(m['group'] for m in metas) == list(range(metas[0]['groups'])), 'a group is missing or twice'
    assert not any(m['failed'] or m['untyped_columns'] or m['smoke'] for m in metas)
    rows = [r for d in dirs for r in csv.DictReader(open(d / 'rows.csv', newline=''))]
    rows.sort(key=lambda r: (r['cell'], int(r['seed'])))
    assert len({(r['cell'], r['seed']) for r in rows}) == len(rows), 'a row twice'
    cols = [k for k in dict.fromkeys(k for r in rows for k in r) if KEEP.match(k)]
    out = io.StringIO()
    w = csv.DictWriter(out, fieldnames=cols, extrasaction='ignore')
    w.writeheader()
    w.writerows(rows)
    (HERE / 'rows.csv.gz').write_bytes(gzip.compress(out.getvalue().encode(), mtime=0))
    print(len(dirs), 'jobs', len(rows), 'rows', len(cols), 'columns')


if __name__ == '__main__':
    main()

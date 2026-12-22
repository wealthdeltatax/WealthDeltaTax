"""484c: read a finished matrix run from its logs, one job at a time (friction 299c, 319c: a multi-job log prints files of one name once per job), and concatenate the job files (the merge step only concatenates).
  python -I results/484c-pilot/fetch.py RUN_ID OUTDIR     -> OUTDIR/<job name>/ (the decoded files), OUTDIR/rows.csv, OUTDIR/series.csv, OUTDIR/manifest.json, OUTDIR/jobs.json"""
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

run, out = sys.argv[1], Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
jobs = json.loads(subprocess.run(['gh', 'run', 'view', run, '--json', 'jobs'], capture_output=True, text=True, check=True).stdout)['jobs']
merged, summary = {'rows.csv': [], 'series.csv': []}, []
for j in sorted(jobs, key=lambda j: j['name']):
    name = re.sub(r'[^A-Za-z0-9]+', '-', j['name']).strip('-')
    summary.append(dict(name=j['name'], id=j['databaseId'], conclusion=j['conclusion'], started=j['startedAt'], completed=j['completedAt']))
    if j['conclusion'] == 'skipped':
        continue
    log = out / f'{name}.log'
    log.write_text(subprocess.run(['gh', 'run', 'view', '--job', str(j['databaseId']), '--log'], capture_output=True, text=True, check=True).stdout)
    d = subprocess.run([sys.executable, '-I', 'project/tools/decode_read.py', str(log), str(out / name)], capture_output=True, text=True)
    print(j['name'], j['conclusion'], d.returncode, d.stdout.strip().splitlines()[-1:] )
    if d.returncode:
        print(d.stdout[-1500:], d.stderr[-1500:])
    log.unlink()
    for f in merged:
        p = out / name / f
        if p.exists():
            merged[f] += list(csv.DictReader(open(p)))
    m = out / name / 'manifest.json'
    if m.exists():
        (out / 'manifest.json').write_text(m.read_text())
for f, rows in merged.items():
    if rows:
        cols = list(dict.fromkeys(k for r in rows for k in r))
        with open(out / f, 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=cols)
            w.writeheader()
            w.writerows(rows)
(out / 'jobs.json').write_text(json.dumps(summary, indent=1))
print({f: len(r) for f, r in merged.items()})

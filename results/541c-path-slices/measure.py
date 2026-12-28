"""541c S2: one cell whole and split on one runner: identity, seconds and the machine's peak memory. Not to be started before 508c's full rerun is done (brief 541c).
`--ref` is the commit whose model and 508c driver are measured (508c's full rerun: main after 540c and the fix); it is required, so nothing runs on an old commit by default.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/541c-path-slices/measure.py --ref SHA --job N --out out [--paths 1000] [--horizon 300]"""
import argparse
import csv
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import check as C
import merge as M

CELLS = ('W0-a-r4.74-l1', 'endpoint', 'control', 'W4-a-r3.5-l3', 'X1-1929-y30-a', 'X5-y30-a', 'decl2-h20', 'levy-coupled', 'levy-quarter', 'd-annual')
WORKERS = ('W0-a-r4.74-l1', 'control')                  # these two also run the resource arms: two at once, whole and in two slices each
COST = {'seconds', 'block_seconds', 'peak_rss_gb'}


def held():
    """GB in use on the machine (total less available)."""
    m = dict(line.split(':') for line in open('/proc/meminfo'))
    return (int(m['MemTotal'].split()[0]) - int(m['MemAvailable'].split()[0])) / 1048576


def run(tree, out, cell, slices, horizon, copies):
    """`copies` processes of the cell at once, each in `slices` path lists. Wall seconds, peak memory of the machine above its start, each split.json."""
    start, peak, done = held(), [0.0], threading.Event()

    def watch():
        while not done.wait(0.5):
            peak[0] = max(peak[0], held() - start)
    w = threading.Thread(target=watch)
    w.start()
    t0 = time.time()
    dirs = [out / f'{len(slices)}x{copies}-{i}' for i in range(copies)]
    procs = [subprocess.Popen([sys.executable, '-I', str(HERE / 'split.py'), str(tree), str(d), '--cell', C.CELLS[cell], '--parts', ','.join(map(str, slices)), '--horizon', str(horizon)]) for d in dirs]
    codes = [p.wait() for p in procs]
    wall = time.time() - t0
    done.set()
    w.join()
    res = dict(slices=len(slices), at_once=copies, wall=round(wall, 1), peak_gb=round(peak[0], 2), exit=codes, cells_per_runner_hour=round(3600 * copies / wall, 2))
    if not any(codes):
        res['splits'] = [{k: v for k, v in json.load(open(d / 'split.json')).items() if k in ('setup', 'reads', 'walk0', 'all_walked', 'joined', 'wall', 'differs', 'missing')} for d in dirs]
    return res, dirs


def differing(a, b):
    out = {}
    for f in ('rows', 'series'):
        x, y = (list(csv.DictReader(open(d / f'{f}.csv'))) for d in (a, b))
        assert x and len(x) == len(y) and x[0].keys() == y[0].keys(), f
        out[f] = sorted({k for p, q in zip(x, y) for k in p if p[k] != q[k]} - COST)
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--ref', required=True)
    ap.add_argument('--job', type=int, required=True, choices=range(len(CELLS)))
    ap.add_argument('--out', default='out')
    ap.add_argument('--paths', type=int, default=1000)
    ap.add_argument('--horizon', type=int, default=300)
    a = ap.parse_args()
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    tree = Path(tempfile.mkdtemp()) / 'tree'
    subprocess.run(['git', 'worktree', 'add', '--detach', str(tree), a.ref], cwd=ROOT, check=True, capture_output=True)
    cell = CELLS[a.job]
    arms = [(1, 1), (4, 1), (2, 1)] + ([(1, 2), (2, 2)] if cell in WORKERS else [])
    res, base, bad = dict(cell=cell, ref=a.ref, paths=a.paths, horizon=a.horizon, cores=os.cpu_count(), arms=[]), None, False
    for k, copies in arms:                                       # the whole run first: the others are compared with it
        r, dirs = run(tree, out, cell, M.parts(a.paths, k), a.horizon, copies)
        if base is None:
            assert not any(r['exit']), 'the whole run failed'
            base = dirs[0]
        elif not any(r['exit']):
            r['differing'] = [differing(base, d) for d in dirs]
            bad |= any(any(v.values()) for v in r['differing'])
        res['arms'].append(r)
        json.dump(res, open(out / 'result.json', 'w'), indent=1)          # an arm that dies of memory is a finding, not a lost job
        print('ARM', json.dumps(r), flush=True)
    sys.exit(bad)

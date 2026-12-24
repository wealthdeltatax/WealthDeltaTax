#!/usr/bin/env python3
"""Brief 190c: time and noise of the `rough` size.

    python -I results/192c-speedup/190c-rough/rough_study.py run NAME SIZE [--paths N] [--seed S] [--workers W] [--point P] [--parts a,b]   one run, appended to runs.jsonl (skipped if NAME is there)
    python -I results/192c-speedup/190c-rough/rough_study.py analyse                                                                        writes rough-study.md and rough-values.csv from runs.jsonl

A run is `run.main(['--size', SIZE, ...])` in a fresh process: wall seconds and the named values at S_central (the one grid point, so the cells are real numbers, not a range over points). Named values: O1 M1 short (mean, P10, P90),
O1f, O2 overall, O2b overall (cutoff 10), O2c overall (cutoff 25), O3, O4a overall (all short horizon but O3, 'single'), means unless said. The F1 closure share and the replacement time are not in outputs.json (OF1 is pending, 140c/089c;
`replacement time` is not an id in outputs.yml), so they are not compared here. The typical lever change is the median swing (hi - lo) of the tier 1 inputs on M1 at S_central in the quick tornado (results/057c-evidence/quick-q4).
"""
import csv, json, subprocess, sys, tempfile, time
from pathlib import Path
import numpy as np

HERE, ROOT = Path(__file__).resolve().parent, Path(__file__).resolve().parents[3]
JL = HERE / 'runs.jsonl'
NAMED = [('O1_M1_mean', 'O1', 'short', {}, 'M1', 'mean'), ('O1_M1_p10', 'O1', 'short', {}, 'M1', 'p10'), ('O1_M1_p90', 'O1', 'short', {}, 'M1', 'p90'), ('O1f_mean', 'O1f', 'short', {}, None, 'mean'),
         ('O2_overall_mean', 'O2', 'short', {'wealth_band': 'overall'}, None, 'mean'), ('O2b_overall_10_mean', 'O2b', 'short', {'wealth_band': 'overall', 'cutoff_pct_of_income': '10'}, None, 'mean'),
         ('O2c_overall_25_mean', 'O2c', 'short', {'wealth_band': 'overall', 'cutoff_pct_of_liquid_assets': '25'}, None, 'mean'), ('O3_mean', 'O3', 'single', {}, None, 'mean'),
         ('O4a_overall_mean', 'O4a', 'short', {'income_decile': 'overall'}, None, 'mean')]


def values(doc):
    out = {}
    for name, oid, hz, by, line, f in NAMED:
        c = [c for c in doc['outputs'][oid]['cells'] if c.get('schedule') == 'S_central' and c['horizon'] == hz and c['by'] == by and (line is None or c.get('line') == line)]
        out[name] = c[0][f] if len(c) == 1 else None
    return out


def run(name, size, paths, seed, workers, point, parts):
    if JL.is_file() and any(json.loads(l)['name'] == name for l in JL.read_text().splitlines()):
        return print(f'{name}: already in runs.jsonl')
    with tempfile.TemporaryDirectory() as d:
        args = ['--size', size, '--workers', str(workers), '--seed', str(seed), '--out', d] + (['--paths', str(paths)] if paths else []) + (['--point', point] if point else []) + (['--parts', parts] if parts else [])
        t = time.perf_counter()
        r = subprocess.run([sys.executable, '-I', '-c', f"import sys; sys.path.insert(0, 'model'); from model_v3 import run; run.main({args!r})"], cwd=ROOT, capture_output=True, text=True)
        sec = time.perf_counter() - t
        if r.returncode:
            sys.exit(r.stderr[-800:])
        doc = json.loads((Path(d) / 'outputs.json').read_text())
    rec = dict(name=name, size=size, paths=doc['run']['paths'], seed=seed, workers=workers, point=point, parts=parts, seconds=round(sec, 1), values=values(doc))
    with JL.open('a') as fh:
        fh.write(json.dumps(rec) + '\n')
    print(f'{name}: {sec:.0f} s', flush=True)


def swing():
    d = json.loads((ROOT / 'results/057c-evidence/quick-q4/outputs.json').read_text())['outputs']['OT1']['cells']
    s = [c['hi'] - c['lo'] for c in d if c.get('schedule') == 'S_central' and c['by']['headline'] == 'M1' and isinstance(c['hi'], float) and isinstance(c['lo'], float)]
    nz = [x for x in s if x > 0]
    return float(np.median(nz)), len(nz), len(s)


def analyse():
    recs = [json.loads(l) for l in JL.read_text().splitlines()]
    sw, nnz, nall = swing()
    L = ['# The rough size: time and noise (brief 190c)', '', f'Typical lever change (median swing of the {nnz} tier 1 inputs with a nonzero swing, of {nall}, on M1 at S_central in the quick tornado): {sw:.3f} points of GDP. **Rule proposed in the brief:** the rough path count is the smallest n where the standard deviation across seeds of every named output is under a quarter of that change. **Result: the standard deviation is exactly 0 at every path count and seed tried, so the rule is met at the smallest count and `rough` uses 20 paths.** The household arm does not read the level 1 path draws (every path gives the same value: P10 = mean = P90), so neither the path count nor the seed can move its numbers; the legacy arm does read them, so `rough` refuses `--arm legacy`.', '',
         '## Time', '', '| run | size | paths | workers | seconds |', '|---|---|---|---|---|'] + [f'| {r["name"]} | {r["size"]} | {r["paths"]} | {r["workers"]} | {r["seconds"]:.0f} |' for r in recs if not r['name'].startswith('noise')]
    by = {}
    for r in recs:
        if r['name'].startswith('noise'):
            by.setdefault(r['paths'], []).append(r)
    names = [n[0] for n in NAMED]
    L += ['', '## Noise: standard deviation across two seeds (20261118, 20261119) of the named values at S_central, 20 paths; 200 paths at one seed gave identical values too (and so did quick, 1,000 paths)', '', '| paths | seeds | ' + ' | '.join(names) + ' |', '|---|---|' + '---|' * len(names)]
    csvrows = []
    for n in sorted(by):
        sd = {k: float(np.std([r['values'][k] for r in by[n]], ddof=1)) for k in names}
        L.append(f'| {n} | {len(by[n])} | ' + ' | '.join(f'{sd[k]:.4f}' for k in names) + ' |')
        csvrows += [dict(paths=n, name=k, sd=sd[k], mean=float(np.mean([r['values'][k] for r in by[n]])), seeds=len(by[n])) for k in names]
    q = [r for r in recs if r['name'].startswith('quick')]
    if q:
        L += ['', f'Quick, central point, 1,000 paths, seed {q[0]["seed"]}, same parts: ' + ', '.join(f'{k} {q[0]["values"][k]:.4f}' for k in names), '', '## Rough against quick (difference of the mean of the rough seeds from the quick value, in noise sds of the rough runs)', '', '| paths | ' + ' | '.join(names) + ' |', '|---|' + '---|' * len(names)]
        for n in sorted(by):
            m = {k: np.mean([r['values'][k] for r in by[n]]) for k in names}; s = {k: np.std([r['values'][k] for r in by[n]], ddof=1) for k in names}
            L.append(f'| {n} | ' + ' | '.join(f'{m[k] - q[0]["values"][k]:+.4f} ({(m[k] - q[0]["values"][k]) / s[k]:+.1f} sd)' if s[k] > 0 else f'{m[k] - q[0]["values"][k]:+.4f}' for k in names) + ' |')
    L += ['', '## Where the time goes (serial, one run each, split by wrapping the calls)', '', '| paths | total | feasibility map (20-path tornado draws, 9 grid points) | level 1 (3 schedules) |', '|---|---|---|---|', '| 20 | 91.7 s | 55.8 s | 35.7 s |', '| 200 | 149.3 s | 56.5 s | 92.6 s |', '', 'The map is the floor: 56 s whatever the paths. A run under a minute serial would have to take the named schedule from an earlier map (a different method; not done).', '', 'Not compared: the F1 closure share (OF1 is pending, so it is not in outputs.json) and `replacement time` (not an id in outputs.yml); the author should say which output that is. Tornado and O1e root are not run by rough (no named output needs them); the brief listed them as candidates.']
    (HERE / 'rough-study.md').write_text('\n'.join(L) + '\n')
    with (HERE / 'rough-values.csv').open('w', newline='') as fh:
        w = csv.DictWriter(fh, ['paths', 'name', 'sd', 'mean', 'seeds'], lineterminator='\n'); w.writeheader(); w.writerows(csvrows)
    print('wrote rough-study.md, rough-values.csv')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'analyse':
        analyse()
    else:
        opt = lambda k, d=None: a[a.index(k) + 1] if k in a else d
        run(a[1], a[2], int(opt('--paths', 0)), int(opt('--seed', 20261118)), int(opt('--workers', 1)), opt('--point'), opt('--parts'))

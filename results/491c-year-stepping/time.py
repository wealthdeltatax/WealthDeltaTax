"""491c S2: what the lockstep walk (core/revenue.py `run_lines` with `drive`) costs on 484c's pace cell at 1,000 paths: time and peak memory, against today's phase loop. ANALYSIS ONLY.
A pace cell has no walk-side level, so the model never takes the lockstep walk on it: this driver forces it, with no level set, and checks that every row and series value is as without it.
  python -I results/491c-year-stepping/time.py --workers N --out out      (--workers is not used: one job at a time, so that times and peaks are its own)"""
import argparse
import json
import resource
import subprocess
import sys
from pathlib import Path

ORDER = ('lockstep', 'phase', 'lockstep', 'phase')
COST = ('seconds', 'block_seconds', 'peak_rss_gb')


def one(mode, out, paths):
    sys.path.insert(0, 'results/484c-pilot')
    import engine as E
    import run as PILOT
    E.setup(out, paths, 0)
    from model_v3.core import revenue, scenarios
    seen = dict(make=None, lockstep_walks=0)
    hook, lines = scenarios.hook, revenue.run_lines

    def keep(s, make):                                                              # the runner's hook factory: the lockstep walk needs one hook a phase
        seen['make'] = hook(s, make)
        return seen['make']

    def forced(base, rate, g, *a, **k):
        if mode == 'lockstep' and k.get('drive') is None:
            seen['lockstep_walks'] += 1
            k.update(make=seen['make'], drive=lambda run, advance: [advance(t, None, None) for t in range(len(g))])
        return lines(base, rate, g, *a, **k)
    scenarios.hook, revenue.run_lines = keep, forced
    job = E.jobs_of([c for c in PILOT.cells() if c['cell'] == 'pace'])[0]
    _, row, series, err = E.work((0, job))
    if err:
        sys.exit(err)
    assert (seen['lockstep_walks'] > 0) == (mode == 'lockstep'), seen
    got = dict(mode=mode, paths=row['paths'], lockstep_walks=seen['lockstep_walks'], seconds=row['seconds'], block_seconds=row['block_seconds'],
               peak_gb=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1048576, 2), row={k: v for k, v in row.items() if k not in COST}, series=series)
    (Path(out) / 'got.json').write_text(json.dumps(got, sort_keys=True))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--mode', default='')
    ap.add_argument('--paths', type=int, default=0, help='override the paths (smoke only)')
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--out', default='out')
    a = ap.parse_args()
    if a.mode:
        return one(a.mode, a.out, a.paths)
    out, runs = Path(a.out), []
    for i, mode in enumerate(ORDER):
        d = out / f'{i}-{mode}'
        d.mkdir(parents=True, exist_ok=True)
        subprocess.run([sys.executable, '-I', __file__, '--mode', mode, '--paths', str(a.paths), '--out', str(d)], check=True)
        r = json.loads((d / 'got.json').read_text())
        runs.append(r)
        print(f'{mode}: {r["seconds"]} s (block shares {r["block_seconds"]} s), peak {r["peak_gb"]} GB, {r["paths"]} paths', flush=True)
    same = all(json.dumps([r['row'], r['series']], sort_keys=True) == json.dumps([runs[0]['row'], runs[0]['series']], sort_keys=True) for r in runs)
    best = {m: (min(r['seconds'] - r['block_seconds'] for r in runs if r['mode'] == m), max(r['peak_gb'] for r in runs if r['mode'] == m)) for m in set(ORDER)}
    ratio = best['lockstep'][0] / best['phase'][0]
    lines = ['| walk | s without block shares, best of 2 | peak GB |', '|---|---|---|'] + [f'| {m} | {best[m][0]:.1f} | {best[m][1]:.2f} |' for m in ('phase', 'lockstep')]
    lines += ['', f'Lockstep over phase loop: time {ratio:.3f} (stop above about 1.40), peak {best["lockstep"][1] - best["phase"][1]:+.2f} GB. Rows and series equal in all runs: {same}.']
    (out / 'tables.md').write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines), flush=True)
    if not same:
        sys.exit('the lockstep walk gave other numbers')


if __name__ == '__main__':
    main()

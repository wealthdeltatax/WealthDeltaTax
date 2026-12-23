"""491c S3: `council_stepping` on against the passes, on 484c's council cells at 1,000 paths: every row, series value and array of the run, and each cell's time and peak memory. ANALYSIS ONLY.
The engine does not set `ctx.step`, so this driver sets it where the walk-side loop starts. One cell and mode a process, one at a time, so that times and peaks are its own. Arrays are compared on the paths the passes settle.
  python -I results/491c-year-stepping/equal.py --workers N --out out      (--workers is not used; --only, --paths: smoke)"""
import argparse
import dataclasses
import json
import os
import resource
import subprocess
import sys
import tempfile
from pathlib import Path

COST = ('seconds', 'block_seconds', 'peak_rss_gb', 'passes')
# cell of this study: (cell of 484c's pilot it starts from, what changes)
CELLS = {
    'pace': ('pace', {}),
    'rate': ('rate', {}),
    'ladder': ('cal-agent', {}),                                   # the threshold alone: the ladder, no calendar (`years` None, set below)
    'calendar': ('cal-agent', {}),
    'both': ('cal-agent', dict(rate=True)),
    'priority': ('481-priority', {}),
    'fast-T1': ('fast-T1', {}),
    'light-T2': ('light50-T2', {}),
}


def flat(x, at, out):
    """Every array and plain value of a run, by name; anything else (a callable, a hook) is left out."""
    import numpy as np
    if dataclasses.is_dataclass(x):
        x = vars(x)
    if isinstance(x, dict):
        for k, v in x.items():
            flat(v, f'{at}.{k}', out)
    elif isinstance(x, (list, tuple)):
        for i, v in enumerate(x):
            flat(v, f'{at}.{i}', out)
    elif isinstance(x, (np.ndarray, np.generic, bool, int, float, str)) or x is None:
        a = np.asarray('None' if x is None else x)
        if a.dtype != object:
            out[at] = a


def probe(np):
    """Diagnosis: what the fund loop is given and what the replacement rule decides each year; the last call of each year wins (the last pass)."""
    from model_v3.core import replacement as rpm, waterfall as wf
    dbg = dict(year={}, once={})
    demand, fund = rpm.Replacement.demand, wf.waterfall_fund

    def put(k, t, v):
        dbg['year'].setdefault(k, {})[t] = np.array(v, copy=True)

    def watched(self, t):
        d, delta = demand(self, t)
        for k, v in dict(D=d, Delta=delta, phi=self.phi, top=self.top, base=self.seen[0], step=self.seen[1], f=getattr(self.ctl, 'f', 0)).items():
            put(k, t, v)
        return d, delta

    def given(rec, ref, r, gdp=None, cfg=None, *a, **k):
        cfg = dict(cfg or {})
        dbg['once']['cfg_keys'] = ','.join(sorted(str(x) for x in cfg if x != 'feed'))
        feed, last = cfg.get('feed'), {}
        if feed:
            def watched_feed(t, rec_, ref_):
                feed(t, rec_, ref_)
                put('rec', t, rec_[t]), put('ref', t, ref_[t])
            cfg['feed'] = watched_feed
        else:
            for t in range(len(rec)):
                put('rec', t, rec[t]), put('ref', t, np.maximum(ref[t], 0.0))
        dbg['once']['r'] = np.array(r, copy=True)
        out = fund(rec, ref, r, gdp, cfg, *a, **k)
        dbg['once']['lA'] = np.array(out['L_target'], copy=True)
        return out
    rpm.Replacement.demand, wf.waterfall_fund = watched, given
    wf.TRACE = dbg['trace'] = {}
    return dbg


def one(name, mode, out, arrays, paths):
    sys.path.insert(0, 'results/484c-pilot')
    import engine as E
    import run as PILOT
    E.setup(out, paths, 0)
    import numpy as np
    from model_v3.runner import runner
    controlled, levers = runner._controlled, E.design_levers

    def stepped(ctx, *a, **k):
        return controlled(dataclasses.replace(ctx, step=True) if mode == 'stepped' else ctx, *a, **k)

    def with_ladder(c):
        lv = levers(c)
        if name == 'ladder':
            lv['threshold_path']['years'] = None
        return lv
    runner._controlled, E.design_levers = stepped, with_ladder
    if mode == 'lockstep':                                         # diagnosis: the passes, each walked in lockstep (no level stepped)
        from model_v3.core import revenue, scenarios
        seen, hook, lines = {}, scenarios.hook, revenue.run_lines

        def keep(s, make):
            seen['make'] = hook(s, make)
            return seen['make']

        def forced(base, rate, g, *a, **k):
            k.update(make=seen['make'], drive=lambda run, advance: [advance(t, None, None) for t in range(len(g))])
            return lines(base, rate, g, *a, **k)
        scenarios.hook, revenue.run_lines = keep, forced
    dbg = probe(np) if os.environ.get('PROBE') else None
    base, change = CELLS[name]
    job = E.jobs_of([dict(next(c for c in PILOT.cells() if c['cell'] == base), **change)])[0]
    _, row, series, err = E.work((0, job))
    if err:
        sys.exit(err)
    peak = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1048576, 2)
    raw = E.ENV['got']['raw']
    thr = dict(raw.thr or {})
    how, passes = thr.pop('stepping', None), thr.pop('passes', 1)
    got = {}
    flat({k: v for k, v in vars(raw).items() if k != 'thr'}, 'raw', got)
    flat(thr, 'thr', got)
    if dbg is not None:
        flat({k: np.stack([v[t] for t in sorted(v)]) for k, v in dbg['year'].items()}, 'dbg', got)
        flat(dbg['once'], 'dbg', got)
        flat({k: np.stack([v[t] for t in sorted(v)]) for k, v in dbg['trace'].items()}, 'loop', got)
    np.savez(Path(arrays) / f'{name}-{mode}.npz', **got)
    info = dict(cell=name, mode=mode, paths=row['paths'], seconds=row['seconds'], block_seconds=row['block_seconds'], peak_gb=peak, passes=passes, stepping=how,
                unsettled=int(row['unsettled_paths']), row={k: v for k, v in row.items() if k not in COST}, series=series)
    (Path(out) / 'got.json').write_text(json.dumps(info, sort_keys=True))


def first_year(x, y, T):
    """(first year, 1-based, that differs on the axis of length T or 0 where none has it; paths that differ)."""
    import numpy as np
    d = x != y
    if x.dtype.kind in 'fc':
        d &= ~(np.isnan(x) & np.isnan(y))
    t = next((i for i, n in enumerate(d.shape) if n == T), None)
    year = 0 if t is None else int(np.argmax(d.any(axis=tuple(i for i in range(d.ndim) if i != t)))) + 1
    return year, int(d.any(axis=tuple(range(d.ndim - 1))).sum()) if d.ndim else 1


def diagnose(a):
    """One cell three ways: the passes against the lockstep walk under passes, and against the stepped run; each differing array by the first year it differs."""
    import numpy as np
    out = Path(a.out)
    text = []
    with tempfile.TemporaryDirectory() as arrays:
        for mode in ('passes', 'lockstep', 'stepped'):
            d = out / f'{a.diagnose}-{mode}'
            d.mkdir(parents=True, exist_ok=True)
            subprocess.run([sys.executable, '-I', __file__, '--cell', a.diagnose, '--mode', mode, '--arrays', arrays, '--paths', str(a.paths), '--out', str(d)], check=True)
        base = np.load(Path(arrays) / f'{a.diagnose}-passes.npz')
        for mode in ('lockstep', 'stepped'):
            other = np.load(Path(arrays) / f'{a.diagnose}-{mode}.npz')
            diffs = []
            for k in sorted(set(base.files) & set(other.files)):
                x, y = base[k], other[k]
                if x.shape != y.shape or x.dtype != y.dtype:
                    diffs.append((-1, k, f'{x.dtype}{x.shape} against {y.dtype}{y.shape}'))
                elif not np.array_equal(x, y, equal_nan=x.dtype.kind in 'fc'):
                    year, paths = first_year(x, y, 300)
                    here = '' if year < 1 else f', paths at that year {first_year(np.take(x, [year - 1], axis=x.shape.index(300)), np.take(y, [year - 1], axis=y.shape.index(300)), 1)[1]}'
                    diffs.append((year, k, f'first year {year}, paths {paths}{here}, shape {x.shape}'))
            only = sorted(set(base.files) ^ set(other.files))
            text += [f'passes against {mode}: {len(diffs)} arrays differ; in one run only: {only}; loop arrays compared: {sorted(k for k in base.files if k.startswith(("loop.", "dbg.")))}'] + [f'- {k}: {t}' for _, k, t in sorted((d for d in diffs if d[0] != 0), key=lambda d: (d[0], d[1].startswith('raw'), d[1]))] + ['']
    (out / 'tables.md').write_text('\n'.join(text) + '\n')
    print('\n'.join(text), flush=True)


def compare(name, arrays):
    """(arrays compared, level arrays among them, differences as text) of the two runs of a cell."""
    import numpy as np
    a, b = (np.load(Path(arrays) / f'{name}-{m}.npz') for m in ('passes', 'stepped'))
    diff = [f'{k}: in one run only' for k in sorted(set(a.files) ^ set(b.files))]
    open_ = a['thr.unsettled'] if 'thr.unsettled' in a.files else None
    both = sorted(set(a.files) & set(b.files))
    for k in both:
        x, y = a[k], b[k]
        if x.shape != y.shape or x.dtype != y.dtype:
            diff.append(f'{k}: {x.dtype}{x.shape} against {y.dtype}{y.shape}')
            continue
        if open_ is not None and open_.any() and open_.size in x.shape:
            axis = max(i for i, n in enumerate(x.shape) if n == open_.size)
            x, y = (np.compress(~open_, v, axis=axis) for v in (x, y))
        num = x.dtype.kind in 'fc'
        if not np.array_equal(x, y, equal_nan=num):
            n = int(((x != y) & ~(np.isnan(x) & np.isnan(y))).sum()) if num else int((x != y).sum())
            size = f', largest {float(np.nanmax(np.abs(x - y))):.3g}' if num else ''
            diff.append(f'{k}: {n} values differ{size}')
    levels = [k for k in both if k.startswith('thr.') or 'level' in k or 'levy' in k]
    return len(both), len(levels), diff


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--cell', default='')
    ap.add_argument('--mode', default='')
    ap.add_argument('--arrays', default='')
    ap.add_argument('--only', default='')
    ap.add_argument('--diagnose', default='')
    ap.add_argument('--probe', action='store_true')
    ap.add_argument('--paths', type=int, default=0)
    ap.add_argument('--workers', type=int, default=1)
    ap.add_argument('--out', default='out')
    a = ap.parse_args()
    if a.cell:
        return one(a.cell, a.mode, a.out, a.arrays, a.paths)
    if a.probe:
        os.environ['PROBE'] = '1'
    if a.diagnose:
        return diagnose(a)
    out, bad, done = Path(a.out), [], {}
    head = ['| cell | passes | s passes | s stepped | stepped over pace | peak GB passes | peak GB stepped | unsettled paths | arrays (of them levels) | differences |', '|---|---|---|---|---|---|---|---|---|---|']
    lines, detail = [], []
    with tempfile.TemporaryDirectory() as arrays:
        for name in (a.only.split(',') if a.only else CELLS):
            got = {}
            for mode in (('passes',) if name == 'pace' else ('stepped', 'passes')):
                d = out / f'{name}-{mode}'
                d.mkdir(parents=True, exist_ok=True)
                r = subprocess.run([sys.executable, '-I', __file__, '--cell', name, '--mode', mode, '--arrays', arrays, '--paths', str(a.paths), '--out', str(d)])
                if r.returncode:
                    bad.append(f'{name} {mode}: the run failed')
                    continue
                got[mode] = json.loads((d / 'got.json').read_text())
                g = got[mode]
                print(f'{name} {mode}: {g["seconds"]} s (block shares {g["block_seconds"]} s), passes {g["passes"]}, peak {g["peak_gb"]} GB, unsettled {g["unsettled"]}, {g["stepping"]}', flush=True)
            done[name] = got
            pace = done.get('pace', {}).get('passes')
            if name == 'pace' or len(got) < 2:
                continue
            p, s = got['passes'], got['stepped']
            n, lv, diff = compare(name, arrays)
            if s['stepping'] != 'stepped':
                diff.append(f'the run was not stepped: {s["stepping"]}')
            if json.dumps([p['row'], p['series']], sort_keys=True) != json.dumps([s['row'], s['series']], sort_keys=True):
                keys = sorted(k for k in set(p['row']) | set(s['row']) if json.dumps(p['row'].get(k)) != json.dumps(s['row'].get(k)))
                diff.append(f'rows or series differ (row keys: {keys})')
            ratio = f'{s["seconds"] / pace["seconds"]:.2f}' if pace else '-'
            for f in Path(arrays).glob(f'{name}-*.npz'):
                f.unlink()
            lines.append(f'| {name} | {p["passes"]} | {p["seconds"]} | {s["seconds"]} | {ratio} | {p["peak_gb"]} | {s["peak_gb"]} | {p["unsettled"]} | {n} ({lv}) | {len(diff)} |')
            detail += [f'- {name}: {d}' for d in diff]
            bad += [f'{name}: {len(diff)} differences'] if diff else []
            (out / 'tables.md').write_text('\n'.join(head + lines + [''] + detail) + '\n')
    pace = done.get('pace', {}).get('passes')
    foot = [f'Pace-only cell: {pace["seconds"]} s (block shares {pace["block_seconds"]} s), peak {pace["peak_gb"]} GB.' if pace else 'Pace-only cell: not run.', f'Failures: {bad or "none"}.']
    (out / 'tables.md').write_text('\n'.join(head + lines + [''] + foot + detail[:200]) + '\n')
    print((out / 'tables.md').read_text(), flush=True)
    if bad:
        sys.exit(1)


if __name__ == '__main__':
    main()

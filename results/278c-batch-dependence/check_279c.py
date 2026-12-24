"""279c: by-hand checks of the per-path gate in `HouseholdHook.settle` (now in the model). Run from the repo root:
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/278c-batch-dependence/check_279c.py STAGE --out DIR      # STAGE: tripwire, batches, calls, moved, full, percentiles
tripwire: the move tripwire's four household cases against its baseline (a fresh process: run it first). batches: 200 against 2 x 100, each path alone and each path twice, with and without the 268c council.
calls: every `settle` call run both as at the base commit and as now (a call with a lien on every path, or none, must give the same bytes). moved: how far the fix moves a fixed batch, against the base commit's `settle`.
full: every array of a run and of the 268c driver's `collect` at float64 (`collect` stores float32), 200 against 2 x 100, each path alone and eight paths as two copies.
percentiles: how far the fix moves the P10, P50 and P90 by decade of one fixed batch of 1,000 paths."""
import sys, json, ast, copy, argparse, importlib.util, subprocess

BASE = 'dd46c4a'                                                        # main before 279c
ap = argparse.ArgumentParser()
ap.add_argument('stage', choices=('tripwire', 'batches', 'calls', 'moved', 'full', 'percentiles'))
ap.add_argument('--out', required=True)
ARGS = ap.parse_args()
sys.path.insert(0, 'model')
sys.argv = ['x', 'checks']


def load(name, path):
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    return m


def save(r):
    json.dump(r, open(f'{ARGS.out}/check_{ARGS.stage}.json', 'w'), indent=1)
    print(json.dumps(r, indent=1))


if ARGS.stage == 'tripwire':
    tw = load('tw', 'project/restructure/move_tripwire.py')
    want, got = json.loads(tw.BASELINE.read_text())['checks']['evaluation'], tw.c_evaluation()
    save(dict(differs_from_baseline=[f'{c}.{k}' for c, v in want.items() if isinstance(v, dict) for k in v if got[c][k] != v[k]], cases=[c for c, v in want.items() if isinstance(v, dict)]))
    sys.exit()

m = load('run268', 'results/268c-council-scenario/run.py')
import numpy as np
from model_v3.runner import arm

NOW, L = arm.HouseholdHook.settle, 14
src = subprocess.run(['git', 'show', f'{BASE}:model/model_v3/runner/arm.py'], capture_output=True, text=True, check=True).stdout
cls = next(n for n in ast.parse(src).body if isinstance(n, ast.ClassDef) and n.name == 'HouseholdHook')
fn = next(n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == 'settle')
ns = dict(arm.__dict__)
exec(compile(ast.Module(body=[fn], type_ignores=[]), 'base-settle', 'exec'), ns)
OLD = ns['settle']
RULES = {'council, x 15': (m.COUNCIL, 15), 'parallel, x 5': ({}, 5)}


def go(cols, council, x, n_draw=200):
    """One run on the listed columns of the draw (a slice or a list)."""
    ctx, th, gr, gd = m.context(20261118, n_draw)
    m.set_sit('a', ctx)
    raw = m.ct.core(ctx, {**th, 'I-D7a': m.LEVY}, gr[:, cols], gd[:, cols], x, council=dict(council), adv=None)
    c = m.collect(raw, m.ct.HOOK[0], None)
    return {**c, 'receipts': np.asarray(raw.r['M1a']), 'refunds': np.asarray(raw.run['refund']), 'L': np.asarray(raw.r['fund']['L']), 'D': np.asarray(raw.r['fund']['D']), 'M1d': np.asarray(raw.r['M1d'])}


def differing(whole, parts):
    """{field: paths with any differing byte} between a batch and the same paths joined from `parts`."""
    out = {}
    for k, v in whole.items():
        j = np.concatenate([p[k] for p in parts], axis=-1)
        same = (v == j) | (np.isnan(v) & np.isnan(j)) if v.dtype.kind == 'f' else v == j
        n = int((~same.reshape(-1, same.shape[-1])).any(axis=0).sum())
        if n:
            out[k] = n
    return out


def moved(a, b):
    out = {}
    for k in ('receipts', 'refunds', 'L', 'M2', 'M2b'):
        rel = np.abs(a[k] - b[k]) / np.maximum(np.maximum(np.abs(a[k]), np.abs(b[k])), 1e-12)
        rel = np.where(np.isnan(rel), 0.0, rel)
        last = rel[-1]
        out[k] = dict(paths=int(rel.shape[-1]), share_over_0p1pct_last_row=float((last > 1e-3).mean()), share_over_0p1pct_any_row=float((rel > 1e-3).any(axis=0).mean()), largest_rel_diff_last_row=float(last.max()))
    out['outcome_fields_differing'] = [k for k in ('political_failure', 'fund_failure', 'years_six', 'years_nine') if not np.array_equal(a[k], b[k], equal_nan=True)]
    return out


if ARGS.stage == 'batches':
    res = {}
    for name, rule in RULES.items():
        w = go(slice(0, 200), *rule)
        res[name] = {'200 against 2 x 100': differing(w, [go(slice(0, 100), *rule), go(slice(100, 200), *rule)]),
                     '200 against each path alone': differing(w, [go([p], *rule) for p in range(200)])}
        twice = [go([p, p], *rule) for p in range(200)]
        res[name]['200 against each path as a batch of two copies'] = differing(w, [{k: v[..., :1] for k, v in t.items()} for t in twice])
        one = [go([p], *rule) for p in range(200)]
        res[name]['largest relative difference of yearly L, path alone'] = float(max(np.max(np.abs(o['L'][:, 0] - w['L'][:, p]) / np.maximum(np.abs(w['L'][:, p]), 1.0)) for p, o in enumerate(one)))
    save(res)

if ARGS.stage == 'calls':
    res = {}
    for name, rule in RULES.items():
        for label, cols in (('200 paths', slice(0, 200)), ('path 59 alone', [59])):
            tally = {}

            def both(self, book):
                n_lines = len(self.st['income'])
                has = (np.broadcast_to(self.PL, book.n) != 0).reshape(-1, n_lines).any(axis=1)
                kind = 'no lien' if not has.any() else 'lien on every path' if has.all() else 'lien on some paths'
                h2, b2 = copy.deepcopy((self, book))
                NOW(self, book)
                OLD(h2, b2)
                arrays = [(f'book.{r}.{k}', x[k], b2.R[r][k]) for r, x in book.R.items() for k in x] + [('book.pen', book.pen, b2.pen), ('book.penp', book.penp, b2.penp)]
                arrays += [(f'hook.{k}', getattr(self, k), getattr(h2, k)) for k in ('PL', 'PK', 'wo', 'set_c', 'set_p')] + [(f'hook.q.{k}', v, h2.q[k]) for k, v in self.q.items()]
                t = tally.setdefault(kind, dict(calls=0, calls_with_any_differing_byte=0))
                t['calls'] += 1
                t['calls_with_any_differing_byte'] += int(any(np.asarray(a).tobytes() != np.asarray(b).tobytes() for _, a, b in arrays))
            arm.HouseholdHook.settle = both
            go(cols, *rule)
            arm.HouseholdHook.settle = NOW
            res[f'{name}, {label}'] = tally
    save(res)

if ARGS.stage == 'moved':
    res = {}
    for name, rule in RULES.items():
        for label, cols, n_draw in (('200 of a 200-path draw', slice(0, 200), 200), ('first 1,000 of the 10,000-path draw (268c chunk 0)', slice(0, 1000), 10000)):
            now = go(cols, *rule, n_draw=n_draw)
            arm.HouseholdHook.settle = OLD
            old = go(cols, *rule, n_draw=n_draw)
            arm.HouseholdHook.settle = NOW
            res[f'{name}, {label}'] = moved(old, now)
    w = lambda: go(slice(40, 80), m.COUNCIL, 15)
    for label, f in (('now', NOW), ('base', OLD)):
        arm.HouseholdHook.settle = f
        res[f'paths 40 to 79 against 2 x 20, {label} settle'] = differing(w(), [go(slice(40, 60), m.COUNCIL, 15), go(slice(60, 80), m.COUNCIL, 15)])
    seen = np.zeros(40, bool)

    def watch(self, book):
        has = (np.broadcast_to(self.PL, book.n) != 0).reshape(-1, 40, L).any(axis=2)
        seen[:] |= (~has[has.any(axis=1)]).any(axis=0)
        NOW(self, book)
    arm.HouseholdHook.settle = watch
    full = w()
    res['paths 40 to 79 that sit in a settle call without a lien while another path has one'] = [int(p) + 40 for p in np.where(seen)[0]]
    arm.HouseholdHook.settle = OLD
    old_full = w()
    res['paths 40 to 79 that the base settle changes when run alone against in the batch'] = [p for p in range(40, 80) if not np.array_equal(go([p], m.COUNCIL, 15)['receipts'][:, 0], old_full['receipts'][:, p - 40])]
    save(res)

if ARGS.stage == 'full':
    class Wide:                                                        # numpy with float32 read as float64, so `collect` does not round
        def __getattr__(self, k):
            return np.float64 if k == 'float32' else getattr(np, k)

    def flat(cols):
        ctx, th, gr, gd = m.context(20261118, 200)
        m.set_sit('a', ctx)
        raw = m.ct.core(ctx, {**th, 'I-D7a': m.LEVY}, gr[:, cols], gd[:, cols], 15, council=dict(m.COUNCIL), adv=None)
        m.np = Wide()
        c = m.collect(raw, m.ct.HOOK[0], None)
        m.np = np
        out, P = {}, gr[:, cols].shape[1]

        def walk(o, name):
            if isinstance(o, dict):
                for k, v in o.items():
                    walk(v, f'{name}.{k}')
            elif isinstance(o, np.ndarray) and o.ndim and o.shape[-1] == P and o.dtype.kind in 'fib':
                out[name] = o
        for name, o in (('r', raw.r), ('run', raw.run), ('fl', raw.fl), ('collect', c)):
            walk(o, name)
        return out

    def eq(a, b):
        return np.array_equal(a, b, equal_nan=a.dtype.kind == 'f')
    w = flat(slice(0, 200))
    a, b = flat(slice(0, 100)), flat(slice(100, 200))
    alone, two = {}, {}
    for p in range(200):
        one = flat([p])
        for k in w:
            x, y = w[k][..., p], one[k][..., 0]
            if not eq(x, y):
                n, big = alone.get(k, (0, 0.0))
                alone[k] = (n + 1, max(big, float(np.nanmax(np.abs(x.astype(float) - y) / np.maximum(np.abs(x.astype(float)), 1.0)))))
    for p in (0, 40, 47, 59, 66, 79, 123, 199):
        t = flat([p, p])
        for k in w:
            if not eq(w[k][..., p], t[k][..., 0]):
                two[k] = two.get(k, 0) + 1
    save({'arrays compared': len(w), '200 against 2 x 100, arrays that differ': [k for k in w if not eq(w[k], np.concatenate([a[k], b[k]], axis=-1))],
          'path alone: array -> [paths that differ, largest relative difference]': alone, 'eight paths as two copies, arrays that differ': two})

if ARGS.stage == 'percentiles':
    kw = dict(n_draw=10000)
    now = go(slice(0, 1000), m.COUNCIL, 15, **kw)
    arm.HouseholdHook.settle = OLD
    old = go(slice(0, 1000), m.COUNCIL, 15, **kw)
    res = {}
    for k in ('receipts_pct_gdp', 'replaced_x_income_tax', 'L_pct_gdp', 'L_over_Lstar', 'D_pct_gdp', 'M2', 'M2b', 'median_payer', 'M4c_y100_p50', 'revenue_pct_wealth'):
        a, b = (np.nanpercentile(np.asarray(v[k], float), (10, 50, 90), axis=-1) for v in (old, now))
        d = np.abs(b - a)
        rel = d / np.maximum(np.abs(a), 1e-12)
        i = np.unravel_index(np.nanargmax(d), d.shape) if d.ndim > 1 else (int(np.nanargmax(d)),)
        res[k] = {'largest absolute change of a P10/P50/P90': float(d[i]), 'that value before': float(a[i]), 'largest relative change of a P10/P50/P90': float(np.nanmax(np.where(np.abs(a) > 1e-6, rel, 0.0)))}
    save(res)

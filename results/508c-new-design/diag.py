"""508c diagnosis (not a study run, nothing here is a result): rerun one cell-seed at 1,000 paths on the model as it is and, if it fails, print the failing line's figures. diag_cells.txt (cell seed): every cell that has failed I1, one declaration cell a rule,
and one central cell a rule (with control and d-annual beside them) for unpaid_D, which every run prints.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/508c-new-design/diag.py --job N --out out      (--paths: smoke)"""
import collections
import csv
import json
import runpy
import sys
from pathlib import Path

here = Path(__file__).parent
job = int(sys.argv[sys.argv.index('--job') + 1])
out = Path(sys.argv[sys.argv.index('--out') + 1])
out.mkdir(parents=True, exist_ok=True)
cell, seed = (here / 'diag_cells.txt').read_text().split('\n')[job].rsplit(' ', 1)
paths = int(sys.argv[sys.argv.index('--paths') + 1]) if '--paths' in sys.argv else 1000
sys.argv = ['x']
g = runpy.run_path(str(here / 'run.py'), run_name='diag')
E = g['E']
E.setup(str(out), paths if paths != 1000 else 0, 0)
import numpy as np
from model_v3.core import household as hh
from model_v3.runner import arm, booking

SEEN = []


def at(x, i):
    x = np.asarray(x)
    return float(x) if x.ndim == 0 else float(x[i])


def step(cell, pos, flows, rets, defl, convention, *a, _o=hh.household_step, **k):
    try:
        return _o(cell, pos, flows, rets, defl, convention, *a, **k)
    except ValueError:
        gain, f = rets['g'], {n: np.asarray(v, float) for n, v in flows.items()}
        CG = sum(np.asarray(gain.get(n, 0.0)) * pos[n] for n in pos if n != 'debt') + 0.0 * pos['debt']
        S = f['Y_L'] - f['C']
        q1 = {n: pos[n] * (1.0 + np.asarray(gain.get(n, 0.0))) for n in pos if n != 'debt'}
        q1['pension'] = q1['pension'] + f.get('pen_in', 0.0)
        q1[k.get('sink', 'net_financial')] = q1[k.get('sink', 'net_financial')] + S - f.get('pen_in', 0.0)
        dnw = sum(q1.values()) - pos['debt'] - (sum(pos[n] for n in q1) - pos['debt'])
        gap = dnw - (S + CG)
        rel = np.abs(gap) / np.maximum(1.0, np.abs(dnw))
        i = int(np.nanargmax(rel))
        SEEN.append(dict(check='account', line=i, lines_over=int((rel > 1e-8).sum()), gap=at(gap, i), dnw=at(dnw, i), S=at(S, i), CG=at(CG, i), opening={n: at(v, i) for n, v in pos.items()}))
        raise


HIST = collections.deque(maxlen=60)


def snap(tag, h):
    b = h.book
    z = np.zeros(b.n)
    HIST.append((tag, int(b.t), b.n, {k: np.array(z + v) for k, v in dict(fam=b.family_true(), N=h._n(h.q) - (h.PL - h.PK), PL=h.PL, PK=h.PK, pen=b.pen, U=b.U, price=b.price, big=getattr(h, 'big', 0.0), nf=h.q['net_financial'], LB=b.LB).items()}))


def history(h, i):
    for tag, year, n, d in HIST:
        if n == h.book.n and year >= h.book.t - 2:
            print('HIST', tag, year, ' '.join(f"{k}={v[i]:.12g}" for k, v in d.items()), flush=True)


def check(h, book, _o=booking.check):
    try:
        return _o(h, book)
    except ValueError:
        fg, tol, pg, ptol, N, want = booking.gaps(h, book)
        bad = (fg > tol) | (np.zeros_like(fg) + pg > ptol)
        i = int(np.argmax(np.where(bad, np.maximum(fg / tol, (np.zeros_like(fg) + pg) / np.maximum(ptol, 1e-300)), 0.0)))
        snap('ERR', h)
        history(h, i)
        SEEN.append(dict(check='I1', year=int(book.t), line=i, lines_over=int(bad.sum()), fg=at(fg, i), tol=at(tol, i), pg=at(pg, i), ptol=at(ptol, i), N=at(N, i), fam=at(book.family_true(), i), big=at(h.big, i),
                         PL=at(h.PL, i), PK=at(h.PK, i), capped=at(h.capped, i), pen=at(book.pen, i), want=at(want, i), U=at(book.U, i), price=at(book.price, i), q={n: at(v, i) for n, v in h.q.items()},
                         routes={r: dict(f=at(x['f'], i), V=at(x['V'], i)) for r, x in book.R.items()}))
        raise


hh.household_step, arm.HouseholdHook._check = step, check
FIRST = []


def watch(name):
    o = getattr(arm.HouseholdHook, name)

    def run(self, *a, **k):
        live = getattr(self, 'book', None) is not None and hasattr(self, 'PL') and hasattr(self, 'q')
        if live:
            snap('IN ' + name, self)
        before = None if FIRST or not hasattr(self, 'q') else {n: np.array(v, float) for n, v in self.q.items()}
        out = o(self, *a, **k)
        if live:
            snap('OUT ' + name, self)
        if not FIRST:
            q = out if name == '_pay' else out[0] if name == '_year' else self.q
            v = np.asarray(q['net_financial'], float)
            if np.nanmin(v) < -1e6:
                i = int(np.nanargmin(v))
                arg = a[0] if name == '_pay' else (before or {})
                rec = dict(op=name, year=int(self.book.t), line=i, after={n: at(x, i) for n, x in q.items()}, before=None if before is None else {n: at(x, i) for n, x in before.items()},
                           given={n: at(x, i) for n, x in arg.items()} if isinstance(arg, dict) else None, T=at(a[1], i) if name == '_pay' else None, val=at(a[1], i) if name == 'redeem' else None,
                           inc=at(a[1], i) if name == '_year' and np.ndim(a[1]) else None, sav=at(a[2], i) if name == '_year' and np.ndim(a[2]) == 1 else None,
                           scale=None if getattr(self, 'scale', None) is None else [at(x, i) for x in self.scale], PL=at(self.PL, i), PK=at(self.PK, i), U=at(self.book.U, i), price=at(self.book.price, i), fam=at(self.book.family_true(), i))
                FIRST.append(rec)
                print('FIRST', json.dumps(rec), flush=True)
        return out
    setattr(arm.HouseholdHook, name, run)


for name in ('_year', '_pay', 'redeem', 'settle', 'reconcile', 'pre', 'post', '_unit_lien', '_restart'):
    watch(name)
c = dict(next(c for c in g['core_cells']() + g['central_cells']() if c['cell'] == cell), seed=int(seed), n=paths)
_, row, _, err = E.work((0, c))
def same(row):
    """The columns that differ from the first core run's row of this cell-seed, if it has one (its cap-free model: the control arm only should be identical)."""
    old = next((r for r in csv.DictReader(open(here / 'rows-core-first.csv')) if (r['cell'], r['seed']) == (cell, seed)), None)
    if row is None or old is None:
        return None
    diff = []
    for k in old:
        if k in ('seconds', 'block_seconds', 'peak_rss_gb') or k not in row:
            continue
        try:
            a, b = float(row[k]), float(old[k])
            if abs(a - b) > 1e-9 * max(abs(a), abs(b)) and not (a != a and b != b):
                diff.append([k, a, b])
        except (TypeError, ValueError):
            if str(row[k]) != old[k]:
                diff.append([k, str(row[k]), old[k]])
    return [len(diff), diff[:6]]


result = dict(cell=cell, seed=seed, completed=row is not None, floor_written_off_bn_p50=row.get('floor_written_off_bn_p50') if row else None, same_as_first=same(row), seen=SEEN[:3], first=FIRST, unpaid_D={k: row[k] for k in row if k.startswith('unpaid_D')} if row else None, error=None if row else err.strip()[-600:])
(out / 'diag.json').write_text(json.dumps(result))
print('DIAG', json.dumps(result), flush=True)
print('ROW', json.dumps(row, default=float), flush=True)

"""508c S3.2 diagnosis (not a study run, nothing here is a result): rerun one cell that failed I1 in core run 52176463481 at 1,000 paths, with the check recording each trip and going on (diag_cells.txt: cell seed).
For each trip: who called, the worst lines, and the gap against one float spacing of the largest amount the line's classes held or moved that year (`big`).
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/508c-new-design/diag.py --job N --out out"""
import json
import runpy
import sys
from pathlib import Path

import numpy as np

here = Path(__file__).parent
job = int(sys.argv[sys.argv.index('--job') + 1])
out = Path(sys.argv[sys.argv.index('--out') + 1])
out.mkdir(parents=True, exist_ok=True)
cell, seed = (here / 'diag_cells.txt').read_text().split('\n')[job].rsplit(' ', 1)
sys.argv = ['x', '--block', 'core']
g = runpy.run_path(str(here / 'run.py'), run_name='diag')
E = g['E']
E.setup(str(out), 0, 0)
from model_v3.runner import arm

TRIPS, COUNT, BIG = [], {}, {}


def big(self, q, extra=0.0):
    """Running largest amount this year, line by line: the classes, the lien's parts and the payment."""
    size = sum(np.abs(v) for v in q.values()) + np.abs(self.PL) + np.abs(self.PK) + np.abs(extra)
    key = (id(self), int(self.book.t), size.shape)
    BIG[key] = np.maximum(BIG.get(key, 0.0), size)
    return BIG[key]


def pay(self, q, T, _o=arm.HouseholdHook._pay):
    big(self, q, T)
    q1 = _o(self, q, T)
    big(self, q1)
    return q1


def check(self, book, _o=arm.HouseholdHook._check):
    try:
        return _o(self, book)
    except ValueError:
        caller = sys._getframe(1).f_code.co_name
        COUNT[caller] = COUNT.get(caller, 0) + 1
        if len(TRIPS) >= 12:
            return
        size = big(self, self.q)
        N = self._n(self.q) - (self.PL - self.PK)
        fam = book.family_true()
        mag = sum(np.abs(x['f'] * x['V']) for x in book.R.values()) + 0.0 * fam
        fg = np.abs(fam - N)
        pg = np.abs(book.pen - (self.q['pension'] - (self.PK - self.PG)))
        for part, x, tol in (('family', fg, np.maximum(np.maximum(1e-7, 1e-12 * mag), 1e-9 * np.maximum(np.abs(N), sum(np.abs(v) for v in self.q.values())))),
                             ('pension', pg, np.maximum(np.maximum(1e-12, 1e-12 * np.abs(self.PK)), 1e-9 * np.abs(self.q['pension'])))):
            bad = np.flatnonzero(x > tol)
            if not bad.size:
                continue
            i = int(bad[np.argmax(x[bad] / np.broadcast_to(tol, x.shape)[bad])])
            f = lambda v: float(np.broadcast_to(v, x.shape)[i])
            TRIPS.append(dict(year=int(book.t), caller=caller, part=part, lines=int(bad.size), line=i, gap=f(x), tol=f(tol), ulps_of_big=f(x / np.spacing(np.maximum(size, 1e-300))), big=f(size),
                              family=f(fam), N=f(N), mag=f(mag), PL=f(self.PL), PK=f(self.PK), pen=f(book.pen), pension=f(self.q['pension']), U=f(book.U), price=f(book.price)))


arm.HouseholdHook._pay, arm.HouseholdHook._check = pay, check
c = dict(next(c for c in g['core_cells']() if c['cell'] == cell), seed=int(seed), n=1000)
_, row, _, err = E.work((0, c))
result = dict(cell=cell, seed=seed, completed=row is not None, count=COUNT, trips=TRIPS, error=None if row else err.strip()[-600:])
(out / 'diag.json').write_text(json.dumps(result))
print('DIAG', json.dumps(result), flush=True)

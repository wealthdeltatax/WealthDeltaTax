"""508c S3.2 diagnosis (not a study run, nothing here is a result): rerun one cell that failed I1 in core run 52176463481 at 1,000 paths, with a fix on trial (in this script only) (diag_cells.txt: cell seed).
Reports the lines restated and how far off they were.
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

BIG = {}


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


DONE = dict(lines=0, ulps=0.0, family_rel=0.0, pension_gap=0.0)


def check(self, book, _o=arm.HouseholdHook._check):
    """The fix on trial, here only: a line the check would refuse, off by no more than 1024 float spacings of the largest amount it held or moved this year, is restated to the identity (route units to the class total; the kernel's pension to the balance net of the lien). No other line is touched."""
    try:
        return _o(self, book)
    except ValueError:
        size = np.maximum(big(self, self.q), 1e-300)
        room = 1024.0 * np.spacing(size)
        N = self._n(self.q) - (self.PL - self.PK)
        fam = book.family_true()
        mag = sum(np.abs(x['f'] * x['V']) for x in book.R.values()) + 0.0 * fam
        fg = np.abs(fam - N)
        a = (fg > np.maximum(np.maximum(1e-7, 1e-12 * mag), 1e-9 * np.maximum(np.abs(N), sum(np.abs(v) for v in self.q.values())))) & (fg <= room) & (fam > 0) & (N > 0)
        want = self.q['pension'] - (self.PK - self.PG)
        pg = np.abs(book.pen - want)
        b = (pg > np.maximum(np.maximum(1e-12, 1e-12 * np.abs(self.PK)), 1e-9 * np.abs(self.q['pension']))) & (pg <= room)
        if a.any():
            self._scale(book, np.where(a, N / np.where(a, fam, 1.0), 1.0))
            DONE['lines'] += int(a.sum())
            DONE['ulps'] = max(DONE['ulps'], float((fg / np.spacing(size))[a].max()))
            DONE['family_rel'] = max(DONE['family_rel'], float((fg[a] / N[a]).max()))
        if b.any():
            book.pen, book.penp = np.where(b, want, book.pen), book.penp + np.where(b, want - book.pen, 0.0)
            DONE['lines'] += int(b.sum())
            DONE['pension_gap'] = max(DONE['pension_gap'], float(pg[b].max()))
        return _o(self, book)


arm.HouseholdHook._pay, arm.HouseholdHook._check = pay, check
c = dict(next(c for c in g['core_cells']() if c['cell'] == cell), seed=int(seed), n=1000)
_, row, _, err = E.work((0, c))
result = dict(cell=cell, seed=seed, completed=row is not None, restated=DONE, error=None if row else err.strip()[-600:])
(out / 'diag.json').write_text(json.dumps(result))
print('DIAG', json.dumps(result), flush=True)

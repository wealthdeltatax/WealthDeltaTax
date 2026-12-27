"""508c diagnosis (not a study run): one new-area cell with the model's own check at 1,000 paths, seed 20261118; when the I1 check fails, print the year, the caller and the worst lines.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/508c-new-design/diag.py --job N --out out"""
import json
import runpy
import sys
from pathlib import Path

import numpy as np

# job: (name, cell, relax). relax: a family gap within 8 ulps of the pension lien is counted, not raised (in this script only; the model is not changed)
JOBS = [('bills0', 'bills0', False)]
job = int(sys.argv[sys.argv.index('--job') + 1])
out = Path(sys.argv[sys.argv.index('--out') + 1])
out.mkdir(parents=True, exist_ok=True)
name, cell, relax = JOBS[job]
SEEN = dict(trips=0, worst_gap=0.0, worst_gap_over_ulp_lien=0.0, first_year=None)
sys.argv = ['x', '--block', 'central']
g = runpy.run_path(str(Path(__file__).parent / 'run.py'), run_name='diag')
E = g['E']
E.setup(str(out), 0, 0)
from model_v3.runner import arm


def check(self, book, _orig=arm.HouseholdHook._check):
    try:
        return _orig(self, book)
    except ValueError:
        if relax:
            N = self._n(self.q) - (self.PL - self.PK)
            gap = np.abs(book.family_true() - N)
            ulp = np.spacing(np.abs(self.PL))
            pgap = np.abs(book.pen - (self.q['pension'] - (self.PK - self.PG)))
            bad = gap > np.maximum(1e-7, 1e-9 * np.abs(N))
            if np.all(gap[bad] <= 8 * ulp[bad]) and np.all(pgap <= np.maximum(np.maximum(1e-12, 1e-12 * np.abs(self.PK)), 1e-9 * np.abs(self.q['pension']))):
                SEEN['trips'] += 1
                SEEN['first_year'] = SEEN['first_year'] or int(book.t)
                if bad.any():
                    SEEN['worst_gap'] = max(SEEN['worst_gap'], float(gap[bad].max()))
                    SEEN['worst_gap_over_ulp_lien'] = max(SEEN['worst_gap_over_ulp_lien'], float((gap[bad] / ulp[bad]).max()))
                return
        N = self._n(self.q) - (0.0 if self.c is not None else self.PL - self.PK)
        fam = book.family_true()
        gap = np.abs(fam - N)
        pgap = np.abs(book.pen - (self.q['pension'] - (self.PK - self.PG))) if self.c is None else 0.0 * gap
        print('I1 year', book.t, 'caller', sys._getframe(1).f_code.co_name, 'lines', len(gap), flush=True)
        for label, x in (('family', gap), ('pension', pgap)):
            for i in np.argsort(-np.nan_to_num(x, nan=np.inf))[:3]:
                vals = dict(gap=x[i], family=fam[i], classes=N[i] if np.ndim(N) else N, pen=book.pen[i], pension=self.q['pension'][i], PL=self.PL[i], PK=self.PK[i], PG=self.PG[i], U=book.U[i], price=book.price[i], LD=book.LD[i], LB=book.LB[i])
                units = {r: (float(v['f'][i]), float(v['V'][i])) for r, v in book.R.items()}
                print(label, 'line', int(i), {k: float(v) for k, v in vals.items()}, units, flush=True)
        raise


arm.HouseholdHook._check = check
# hypothesis: `pre` sets book.lien_room from PL and only then writes off the lien of a dead line, so a unit refund later in the year pays a lien that is gone. Capped after `pre`, in this script only.
STALE = dict(times=0, most=0.0)


def pre(self, book, t, g, _orig=arm.HouseholdHook.pre):
    out = _orig(self, book, t, g)
    if book.lien_refunds and book.refund_units:
        left = np.maximum(self.PL, 0.0)
        over = book.lien_room - left
        if np.any(over > 1e-9):
            STALE['times'] += 1
            STALE['most'] = max(STALE['most'], float(over.max()))
        book.lien_room = np.minimum(book.lien_room, left)
    return out


arm.HouseholdHook.pre = pre
c = next(c for c in g['central_cells']() if c['one'] == cell and c['arm508'] == 'area')
c = dict(c, seed=20261118, n=1000)
_, row, _, err = E.work((0, c))
result = dict(job=name, ok=row is not None, **SEEN, stale=STALE, seconds=row and row['seconds'], rss=row and row['peak_rss_gb'], error=(err or '').strip().splitlines()[-1:] and err.strip()[-600:])
(out / 'diag.json').write_text(json.dumps(result))
print('DIAG', json.dumps(result), flush=True)

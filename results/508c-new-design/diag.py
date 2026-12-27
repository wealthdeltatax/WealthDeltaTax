"""508c diagnosis (not a study run): the new-area central cell at 1,000 paths, seed 20261118, whole or with one lever changed; when the I1 check fails, print the year, the caller and the worst lines.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/508c-new-design/diag.py --job N --out out"""
import json
import runpy
import sys
from pathlib import Path

import numpy as np

JOBS = {'full': {}, 'cap-received': dict(refund_cap_shares='received'), 'floor-off': dict(settlement_floor='off'), 'estate-off': dict(estate_refund='off'), 'lienref-off': dict(lien_refunds='off'),
        'bills0': dict(unit_holders=dict(bill_share=0.0, vesting_years=5, redeem_share=0.5, crash_share=0.5, crash_return_pct=-10)), 'waiver-none': dict(death_waiver='none'), 'd-annual': dict(route_d_timing='annual')}
job = int(sys.argv[sys.argv.index('--job') + 1])
out = Path(sys.argv[sys.argv.index('--out') + 1])
out.mkdir(parents=True, exist_ok=True)
name, change = list(JOBS.items())[job]
sys.argv = ['x', '--block', 'time']
g = runpy.run_path(str(Path(__file__).parent / 'run.py'), run_name='diag')
E = g['E']
E.setup(str(out), 0, 0)
from model_v3.runner import arm


def check(self, book, _orig=arm.HouseholdHook._check):
    try:
        return _orig(self, book)
    except ValueError:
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
c = next(c for c in g['time_cells']() if c['one'] == 'central' and c['arm508'] == 'area')
c = dict(c, new={**c['new'], **change}, seed=20261118, n=1000)
_, row, _, err = E.work((0, c))
result = dict(job=name, ok=row is not None, error=(err or '').strip().splitlines()[-1:] and err.strip()[-600:])
(out / 'diag.json').write_text(json.dumps(result))
print('DIAG', json.dumps(result), flush=True)

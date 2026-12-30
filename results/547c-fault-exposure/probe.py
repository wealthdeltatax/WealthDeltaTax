"""547c: does the unbounded price rescaling of `redeem` act in a study's own cell, on the study's own code? Counts, not results.
  git worktree add --detach TREE 0b870b8      (the head of 507c's run 51913216655)
  NPY_DISABLE_CPU_FEATURES=X86_V4 WDT_PHASE_BATCH=0 python -I results/547c-fault-exposure/probe.py TREE OUT 'redeem-part-v0|W0-a-r4.74-l1' --paths 100
It wraps `HouseholdHook.redeem` and records, over the lines redeeming into a positive family value, the factor (family + cash) / family its prices are multiplied by."""
import json
import runpy
import sys
from pathlib import Path

tree, out, cell = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3]
paths = int(sys.argv[sys.argv.index('--paths') + 1])
out.mkdir(parents=True, exist_ok=True)
sys.argv = ['x']
g = runpy.run_path(str(tree / 'results' / '507c-fund-units' / 'run.py'), run_name='probe')
E = g['E']
E.setup(str(out), 0, 0)
import numpy as np
from model_v3.runner import arm

SEEN = dict(calls=0, lines=0, over_1e3=0, over_1e6=0, over_1e9=0, max_factor=0.0)


def redeem(self, book, val, _o=arm.HouseholdHook.redeem):
    fam = np.asarray(book.family_true(), float)
    v = np.broadcast_to(np.asarray(val, float), fam.shape)
    m = (fam > 0) & (v > 0)
    if m.any():
        f = (fam[m] + v[m]) / fam[m]
        SEEN.update(calls=SEEN['calls'] + 1, lines=SEEN['lines'] + int(m.sum()), max_factor=max(SEEN['max_factor'], float(f.max())),
                    **{k: SEEN[k] + int((f > x).sum()) for k, x in (('over_1e3', 1e3), ('over_1e6', 1e6), ('over_1e9', 1e9))})
    return _o(self, book, val)


arm.HouseholdHook.redeem = redeem
c = next(c for c in g['cells']() if c['cell'] == cell)
_, row, _, err = E.work((0, dict(c, seed=c['seeds'][0], n=paths)))
print('PROBE', json.dumps(dict(cell=cell, paths=paths, completed=row is not None, **SEEN, error=None if row else err.strip()[-300:])))

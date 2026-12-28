"""541c: `python -I results/541c-path-slices/test_merge.py`: the join gives np.concatenate's bytes, and `parts` names the path axis."""
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import merge as M

assert M.parts(1000, 4) == [248, 249, 251, 252] and M.parts(1000, 2) == [499, 501] and M.parts(1000, 1) == [1000] and M.parts(12, 2) == [5, 7]
rng = np.random.default_rng(541)
sizes = [3, 5, 4]
pieces = []
for p in sizes:
    a = rng.random((6, 4, p))
    a[rng.random((6, 4)) < 0.6] = 0.0                                                 # most (year, line) rows empty, as a death record
    a[0, 0] = -0.0
    pieces.append(dict(death=a, lines=rng.random(14 * p), t_p=rng.random((6, p)), same=np.arange(7)))
want = {k: np.concatenate([q[k] for q in pieces], axis=ax) for k, ax in (('death', 2), ('lines', 0), ('t_p', 1))}
with tempfile.TemporaryDirectory() as d:
    for i, q in enumerate(pieces[1:], 1):
        M.save(M.collect(q), Path(d) / str(i))
    others = [M.load(Path(d) / str(i)) for i in (1, 2)]
    x = dict(pieces[0])
    x['again'] = x['death']                                                          # one array in two places
    for o in others:
        o[('again',)] = o[('death',)]
    report = dict(differs=[], missing=[], joined=0)
    got = M.join(x, others, sizes, report)
assert all(got[k].tobytes() == v.tobytes() and got[k].shape == v.shape for k, v in want.items())
assert got['again'] is got['death'] and report == dict(differs=[], missing=[], joined=3), report
print('merge: ok')

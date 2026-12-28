"""508c diagnosis (not a study run, nothing here is a result): rerun one cell-seed that failed in core run 52377719972 at 1,000 paths on the model as it is, and print the failing line's figures (diag_cells.txt: cell seed).
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/508c-new-design/diag.py --job N --out out"""
import json
import runpy
import sys
from pathlib import Path

here = Path(__file__).parent
job = int(sys.argv[sys.argv.index('--job') + 1])
out = Path(sys.argv[sys.argv.index('--out') + 1])
out.mkdir(parents=True, exist_ok=True)
cell, seed = (here / 'diag_cells.txt').read_text().split('\n')[job].rsplit(' ', 1)
sys.argv = ['x', '--block', 'core']
g = runpy.run_path(str(here / 'run.py'), run_name='diag')
E = g['E']
E.setup(str(out), 0, 0)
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


def check(h, book, _o=booking.check):
    try:
        return _o(h, book)
    except ValueError:
        fg, tol, pg, ptol, N, want = booking.gaps(h, book)
        bad = (fg > tol) | (np.zeros_like(fg) + pg > ptol)
        i = int(np.argmax(np.where(bad, np.maximum(fg / tol, (np.zeros_like(fg) + pg) / np.maximum(ptol, 1e-300)), 0.0)))
        SEEN.append(dict(check='I1', year=int(book.t), line=i, lines_over=int(bad.sum()), fg=at(fg, i), tol=at(tol, i), pg=at(pg, i), ptol=at(ptol, i), N=at(N, i), fam=at(book.family_true(), i), big=at(h.big, i),
                         PL=at(h.PL, i), PK=at(h.PK, i), capped=at(h.capped, i), pen=at(book.pen, i), want=at(want, i), U=at(book.U, i), price=at(book.price, i), q={n: at(v, i) for n, v in h.q.items()},
                         routes={r: dict(f=at(x['f'], i), V=at(x['V'], i)) for r, x in book.R.items()}))
        raise


hh.household_step, arm.HouseholdHook._check = step, check
c = dict(next(c for c in g['core_cells']() if c['cell'] == cell), seed=int(seed), n=1000)
_, row, _, err = E.work((0, c))
result = dict(cell=cell, seed=seed, completed=row is not None, floor_written_off_bn_p50=row.get('floor_written_off_bn_p50') if row else None, seen=SEEN[:3], error=None if row else err.strip()[-600:])
(out / 'diag.json').write_text(json.dumps(result))
print('DIAG', json.dumps(result), flush=True)

import sys, time, runpy
sys.path[:0] = ['/tmp/w484/results/484c-pilot', 'model', '.']
import numpy as np, engine as E, run as RUN
only, P = sys.argv[1], int(sys.argv[2])
R = E.setup('/tmp/p491/m-'+only, P, 300)
from model_v3.core import revenue, threshold as ths
seen = []
f = revenue.run_lines
def g(base, rate, gh, gdp, c, **k):
    s = k.get('threshold_path') or {}
    seen.append((np.asarray(ths.phase(300, s)), None if s.get('mu') is None else np.asarray(s['mu'])))
    return f(base, rate, gh, gdp, c, **k)
revenue.run_lines = g
c = [c for c in RUN.cells() if c['cell'] == only][0]
t = time.time(); i, row, ser, err = E.work((0, E.jobs_of([c])[0]))
if err: print(err); sys.exit(1)
full = lambda a: np.broadcast_to(a[:, None] if a.ndim == 1 else a, (300, P))
print(only, 'passes', row['passes'], 'unsettled', row['unsettled_paths'], 'secs', round(time.time()-t))
for n in range(1, len(seen)):
    (p0, m0), (p1, m1) = seen[n-1], seen[n]
    d = full(p0) != full(p1)
    d = d | (full(np.ones(300) if m0 is None else m0) != full(np.ones(300) if m1 is None else m1))
    mv = d.any(axis=0); first = np.where(mv, d.argmax(axis=0)+1, 0)[mv]
    print(f'  pass {n+1}: moved paths {mv.sum():4d}/{P}  first changed year min {first.min() if mv.any() else "-"} median {int(np.median(first)) if mv.any() else "-"}')

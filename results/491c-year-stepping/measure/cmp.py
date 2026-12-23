import sys, time, resource, hashlib
root=sys.argv[1]; only=sys.argv[2]; P=int(sys.argv[3])
sys.path[:0] = ['/tmp/w484/results/484c-pilot', root+'/model', root]
import os; os.chdir(root)
import numpy as np, engine as E, run as RUN
R = E.setup('/tmp/p491/c-'+str(P), P, 300)
from model_v3.core import revenue
assert revenue.__file__.startswith(root), revenue.__file__
T=[]; f=revenue.run_lines
def g(*a,**k):
    t=time.perf_counter(); r=f(*a,**k); T.append(time.perf_counter()-t)
    h=hashlib.sha256()
    def walk(x):
        if isinstance(x,dict):
            for kk in sorted(x,key=repr): h.update(repr(kk).encode()); walk(x[kk])
        else: h.update(np.ascontiguousarray(x).tobytes())
    walk(r); print('  walk outputs sha', h.hexdigest()[:16]); return r
revenue.run_lines=g
c=[c for c in RUN.cells() if c['cell']==only][0]
i,row,ser,err=E.work((0,E.jobs_of([dict(c,block=False)])[0]))
if err: print(err); sys.exit(1)
skip=('seconds','block_seconds','peak_rss_gb')
h=hashlib.sha256(repr(([(k,v) for k,v in sorted(row.items()) if k not in skip],ser)).encode()).hexdigest()[:16]
print(f'  {only} P={P} walk {sum(T):.1f}s peak {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1048576:.2f} GB rows sha {h}')

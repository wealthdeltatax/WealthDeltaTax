import cProfile, pstats, sys, time, resource
sys.path[:0] = ['/tmp/w484/results/484c-pilot', 'model', '.']
import engine as E, run as RUN
only, paths, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
R = E.setup(out, paths, 300)
from model_v3.core import revenue, waterfall, burden, record
from model_v3.runner import runner, arm
T = {}
def wrap(mod, name):
    f = getattr(mod, name)
    def g(*a, **k):
        t = time.perf_counter(); r = f(*a, **k); T.setdefault(name, []).append(time.perf_counter() - t); return r
    setattr(mod, name, g)
for m, n in ((revenue,'run_lines'), (waterfall,'waterfall_fund'), (revenue,'revenue'), (runner,'_core_pass'), (runner.bd,'incidence'), (arm,'build'), (record,'read'), (burden.Tap,'flows'), (runner.ab,'build')):
    wrap(m, n)
c = [c for c in RUN.cells() if c['cell'] == only][0]
job = E.jobs_of([c])[0]
pr = cProfile.Profile(); pr.enable(); t = time.perf_counter()
i, row, ser, err = E.work((0, job)); wall = time.perf_counter() - t; pr.disable()
if err: print(err); sys.exit(1)
print(f'CELL {only} paths {paths} wall {wall:.1f} passes {row["passes"]} unsettled {row["unsettled_paths"]} block_s {row["block_seconds"]} peakGB {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1048576:.2f}')
for k, v in T.items(): print(f'  {k:16s} n={len(v):3d} total {sum(v):7.1f}  each {sum(v)/len(v):6.2f}')
s = pstats.Stats(pr); s.sort_stats('tottime').print_stats(14)

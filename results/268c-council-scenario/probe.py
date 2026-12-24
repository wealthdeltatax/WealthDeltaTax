"""268c: success just below the step jumps of the pace (first 1,000 paths, council, scenario none). Run by hand from the repo root:
NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/268c-council-scenario/probe.py a 23.7 24.5 24.9 25 25.1   (and: b 49.4 49.9 50). Output: step-probe.txt."""
import sys, importlib.util

sys.path.insert(0, 'model')
sit, xs = sys.argv[1], [float(v) for v in sys.argv[2:]]
sys.argv = ['x', 'checks']
spec = importlib.util.spec_from_file_location('run268', 'results/268c-council-scenario/run.py')
m = importlib.util.module_from_spec(spec)
sys.modules['run268'] = m
spec.loader.exec_module(m)
cfg, div, levy = m.CASES['council']
for x in xs:
    raw, _ = m.core(sit, 0, m.N_SIDE, cfg, x / div, levy=levy)
    print('PROBE', sit, x, float((m.np.asarray(raw.r['fund']['political_n']) == 0).mean()), flush=True)

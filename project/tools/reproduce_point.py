#!/usr/bin/env python3
"""368c: reproduce one stored headline row from the repository alone.

    python -I project/tools/reproduce_point.py [--paths 200] [--seed 20261118] [--out DIR]

Runs one cell of the 359c pace map (situation a, 1.1% growth; reference pace x 10; N1 tranche levy 1% of GDP; the grounded setting: external line anchor, cohort line growth,
backstop promise regime, council rule, horizon 300 years, pace carry on) on a small number of paths, and compares its political failure, the six and nine median completion
years (counted in years from the start of replacement) and the two never shares with the stored row of results/268c-council-scenario/pace_map_tranche.csv. The tolerance is the
sampling error: three standard errors of the difference between this run (--paths paths) and the stored row (the mean of two seeds of 1,000 paths each). Exit 0 if every
measure is inside it, 1 if not. Writes reproduce_point.json (the row, the stored row, the tolerances, the environment) to --out.

It builds the cell as results/268c-council-scenario/pace_map_tranche.py does (the same import of the drivers and the same settings); only the number of paths differs. Needs numpy and pyyaml (the drivers import yaml);
a full-history clone is not needed. Run from anywhere: it changes to the repository root. The numerics path is fixed by NPY_DISABLE_CPU_FEATURES=X86_V4 (set here if unset;
169c, model/model_v3/numerics.py)."""
import os, sys, re, csv, json, math, time, platform, subprocess, argparse, importlib.util
from pathlib import Path

os.environ.setdefault('NPY_DISABLE_CPU_FEATURES', 'X86_V4')
ROOT = Path(__file__).resolve().parents[2]
os.chdir(ROOT)
sys.path.insert(0, 'model')

ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=200)
ap.add_argument('--seed', type=int, default=20261118)
ap.add_argument('--out', default='reproduce-out')
A = ap.parse_args()
SIT, X, NET, NET_PER_K = 'a', 10.0, 1.0, 6.09                                      # NET_PER_K as results/299c-phased-design/run.py (the mean unit gain of 293c)
STORED_PATHS, STORED_SEEDS = 1000, 2                                                # pace-map-tranche.md: the mean of seeds 20261118 and 20261125, 1,000 paths each
Z = 3.0


def stored_row():
    for r in csv.DictReader(open('results/268c-council-scenario/pace_map_tranche.csv')):
        if r['situation'] == SIT and float(r['N']) == NET and float(r['x']) == X:
            q = lambda k: tuple(float(v) for v in re.match(r'([\d.]+) \(([\d.]+)-([\d.]+)\)', r[k]).groups())
            return dict(six=q('six median (P10-P90)'), nine=q('nine median (P10-P90)'), six_never=float(r['six never %']) / 100, nine_never=float(r['nine never %']) / 100, political=float(r['political fail %']) / 100)
    sys.exit('reproduce_point: the stored row (a, N 1, x 10) is not in results/268c-council-scenario/pace_map_tranche.csv')


def tolerances(st, n):
    """Three standard errors of (this run minus the stored value). A share p: sqrt(p(1-p)(1/n + 1/(1000 x 2))). A median: the sd of the completion years is taken from the stored P10 to P90 span / 2.563, the standard error of a median is 1.2533 sd / sqrt(paths)."""
    m = 1.0 / STORED_PATHS / STORED_SEEDS
    share = lambda p: Z * math.sqrt(max(p * (1 - p), 1e-4) * (1 / n + m))
    med = lambda t: Z * 1.2533 * ((t[2] - t[1]) / 2.5631) * math.sqrt(1 / n + m)
    return dict(six_median=med(st['six']), nine_median=med(st['nine']), six_never=share(st['six_never']), nine_never=share(st['nine_never']), political=share(st['political']))


t0 = time.time()
st = stored_row()
tol = tolerances(st, A.paths)
_argv = sys.argv
sys.argv = ['x', '--stage', 'checks']                                               # the drivers parse their own arguments at import; their stages sit under __main__
_s = importlib.util.spec_from_file_location('lt', 'results/293c-corporate-levy-tranche/run.py')
lt = importlib.util.module_from_spec(_s)
sys.modules['lt'] = lt
_s.loader.exec_module(lt)
sys.argv = _argv
m = lt.m
m.ARGS.horizon, m.ARGS.anchor, m.ARGS.lines, m.ARGS.promise = 300, 'external', 'cohort', 'backstop'
m.N_ALL = m.N_SIDE = A.paths
spec = dict(levy='tranche', K=NET / NET_PER_K)
m.TRANCHE = dict(levy=lt.levy_cfg(spec), theta=lambda th: lt.theta_for(spec, th), net=NET, carry=True)
m.context(A.seed, m.N_ALL)
row = m.map_row(SIT, A.seed, X)

got = dict(six_median=row['years_six']['median'], nine_median=row['years_nine']['median'], six_never=row['never_six'], nine_never=row['never_nine'], political=row['political_failure'])
ref = dict(six_median=st['six'][0], nine_median=st['nine'][0], six_never=st['six_never'], nine_never=st['nine_never'], political=st['political'])
res = {}
for k in ref:
    g = got[k]
    res[k] = dict(got=g, stored=ref[k], tolerance=tol[k], difference=None if g is None or g != g else g - ref[k])
    res[k]['ok'] = res[k]['difference'] is not None and abs(res[k]['difference']) <= tol[k]
ok = all(v['ok'] for v in res.values())

try:
    commit = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip() or 'no git history (an archive)'
except OSError:
    commit = 'git not installed'
import numpy
env = dict(python=platform.python_version(), numpy=numpy.__version__, platform=platform.platform(), commit=commit, npy_disable_cpu_features=os.environ['NPY_DISABLE_CPU_FEATURES'], paths=A.paths, seed=A.seed, seconds=round(time.time() - t0, 1))
os.makedirs(A.out, exist_ok=True)
json.dump(dict(cell=dict(sit=SIT, x=X, net=NET, horizon=300), environment=env, result=res, all_inside_tolerance=ok, stored_source='results/268c-council-scenario/pace_map_tranche.csv'), open(f'{A.out}/reproduce_point.json', 'w'), indent=1, default=float)

pct = lambda k: k.endswith('never') or k == 'political'
print(f"reproduce_point: situation {SIT}, x {X:g}, N {NET:g}, {A.paths} paths, seed {A.seed}; {env}")
print(f"{'measure':<12} {'this run':>10} {'stored':>10} {'difference':>11} {'tolerance':>10}  inside")
for k, v in res.items():
    f = (lambda z: f'{100 * z:.1f}%') if pct(k) else (lambda z: f'{z:.1f}')
    print(f"{k:<12} {f(v['got']):>10} {f(v['stored']):>10} {(f(v['difference']) if v['difference'] is not None else 'n/a'):>11} {f(v['tolerance']):>10}  {'yes' if v['ok'] else 'NO'}")
print('reproduced: every measure is inside three standard errors' if ok else 'NOT reproduced: at least one measure is outside three standard errors (see the table)')
sys.exit(0 if ok else 1)

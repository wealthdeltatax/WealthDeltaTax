"""541c S1, the early check: the r and gdp worked out from the draws against what `council_policy.Policy.see` receives in a whole run, every year, bit for bit.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/541c-path-slices/early.py TREE OUT [--paths 12] [--horizon 120] [--only W0-a-r4.74-l1,...]"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import common as K

ap = argparse.ArgumentParser()
ap.add_argument('tree')
ap.add_argument('out')
ap.add_argument('--paths', type=int, default=12)
ap.add_argument('--horizon', type=int, default=120)
ap.add_argument('--only', default=','.join(K.SEED_CELLS))
a = ap.parse_args()
out = str(Path(a.out).resolve())
S = K.load(a.tree)
S.E.setup(out, a.paths, a.horizon)
from model_v3.core import council_policy as cp
from model_v3.runner import runner as rn
WORKED, SEEN = {}, []
core_pass, see = rn._core_pass, cp.Policy.see


def keep_pass(ctx, theta, spec, g, gdp_g, *x, **y):
    WORKED['r'], WORKED['gdp'] = K.from_draws(ctx, theta, g, gdp_g)
    return core_pass(ctx, theta, spec, g, gdp_g, *x, **y)


def check_see(self, t, S_, L, D, delta, full, A, St, net, r, gdp, o, failed):
    SEEN.append((t, all(v[:t + 1].shape == w[:t + 1].shape and v[:t + 1].tobytes() == w[:t + 1].tobytes() for v, w in ((r, WORKED['r']), (gdp, WORKED['gdp'])))))
    return see(self, t, S_, L, D, delta, full, A, St, net, r, gdp, o, failed)


rn._core_pass, cp.Policy.see = keep_pass, check_see
bad = 0
for name in a.only.split(','):
    SEEN.clear()
    _, row, _, err = S.E.work((0, K.job(S, K.SEED_CELLS[name])))
    if err:
        print(err)
    years, wrong = len({t for t, _ in SEEN}), [t for t, ok in SEEN if not ok]
    ok = not err and years == a.horizon and not wrong
    bad += not ok
    print(f'{name}: {years} years seen, {len(SEEN)} calls, {len(wrong)} differ -> {"same" if ok else "FAIL"}', flush=True)
sys.exit(bool(bad))

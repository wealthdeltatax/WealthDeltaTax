"""539c: what the council's target does by reading the other paths. ANALYSIS ONLY, no change under model/: the patch is in memory.
Target T2 divides by p, the mean over the last k years of r - g (less the running cost, floor RG_MIN), with r and g the medians over the paths of the run (core/council_policy.py `see`).
Cells: 488c's, the recommended policy on 37 scenarios x 3 seeds of 1,000 paths, loaded unchanged, three ways:
  now    as it is (the patch does nothing);
  own    r and g of the path's own years, the same window;
  fixed  one long-run figure for every path, year and scenario: the register's mean return (E.MEAN) less the run's central GDP growth (ctx.gdp_g).
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/539c-council-reads/run.py --groups 48 --group K --workers 1 --fresh --out out     (--plan: counts and hours; --paths, --horizon, --only: smoke)
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/539c-council-reads/run.py --check --out OUTDIR      (the small case, 8 paths, 100 years, about 2 minutes)"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).parent
CONF = HERE.parent / '488c-confirmation'
POLICY = 'fast-T2-band40-80'
WAYS = ('now', 'own', 'fixed')
spec = importlib.util.spec_from_file_location('c488', CONF / 'run.py')
C = importlib.util.module_from_spec(spec)
sys.modules['c488'] = C                                                             # --fresh sends C's work function to a new process by module name
spec.loader.exec_module(C)                                                          # sets the engine's setup, work and write_csv
E = C.E
SETUP, WORK = E.setup, E.work
WAY = dict(v='now')


def gap(way, self, t, r, gdp, o):
    """p of year t under `way`: (P,) for own, one number else. `recompute` is the model's own figure by this route (the check's test of the patch)."""
    import numpy as np
    from model_v3.core import council_policy as cpo
    if way == 'recompute':
        v = None if np.isnan(self.gap).all() else float(np.nanmean(self.gap))
    elif way == 'own':
        years = range(max(1, t - self.target['mean'] + 1), t + 1)                   # year 0 has no growth: the model's window drops it too
        v = None if not years else sum(r[s] - (gdp[s] / gdp[s - 1] - 1.0) for s in years) / len(years)
    else:
        v = E.MEAN / 100.0 - E.ENV['NOW']['ctx'].gdp_g
    return cpo.RG_MIN if v is None else np.maximum(v - o / 1e4, cpo.RG_MIN)


def patch():
    """After the model's `see`, set the year's T2 goal and funding level again with the way's p. `now` returns at once."""
    import numpy as np
    from model_v3.core import council_policy as cpo
    model_see = cpo.Policy.see

    def see(self, t, S, L, D, delta, full, A, St, net, r, gdp, o, failed):
        model_see(self, t, S, L, D, delta, full, A, St, net, r, gdp, o, failed)
        c = self.target
        if WAY['v'] == 'now' or not c or c['form'] != 'T2':
            return
        cover = np.maximum(10 * (D + delta), St if c['s'] is None else c['s'] * A)
        goal = np.maximum(c['k'] * np.maximum(full - sum(self.flow) / len(self.flow), 0.0) / gap(WAY['v'], self, t, r, gdp, o), cover)
        self.GOAL[t] = goal
        lo = max(0, t - c['mean'] + 1)
        mean = self.F[lo].copy()
        for row in self.F[lo + 1:t + 1]:
            mean = mean + row
        self.Z[t] = np.where(goal > cpo.TOL, mean / (t + 1 - lo) / np.where(goal > cpo.TOL, goal, 1.0), 1.0)
    cpo.Policy.see = see


def setup(*a, **k):
    R = SETUP(*a, **k)
    patch()
    return R


def work(item):
    WAY['v'] = item[1]['way']
    i, row, ser, err = WORK(item)
    if row is not None:
        row['way'] = WAY['v']
    return i, row, ser, err


E.setup, E.work = setup, work
E.KEYS['way'] = ('str', 'key', '-', "539c: how the council's p is read: now, own or fixed")


def cells():
    return [dict(c, cell=f'{w}|{c["cell"]}', way=w) for w in WAYS for c in C.cells() if c['cell'].split('|')[0] == POLICY]


def check(out):
    """The patch does nothing when it should; `recompute` equals `now`; and which ways let 4 + 4 paths stand for 8 (per-path columns that differ)."""
    import numpy as np
    setup(out, 0, 100)
    R, rec = E.ENV['R'], E.ENV['record']
    job, read, first, got = R.job, rec.read, [0], {}
    R.job = lambda *a, **k: dict(job(*a, **k), a=first[0])                          # run 10's job takes the first path

    def keep(*a, **k):
        o = read(*a, **k)
        got['cols'] = o[0]
        return o
    rec.read = keep
    have = {c['cell'].split('|', 1)[1]: c for c in cells() if c['way'] == 'now'}

    def per_path(name, way, a, n):
        first[0] = a
        _, _, _, err = work((0, dict(have[name], way=way, seed=E.SEEDS[0], n=n)))
        assert not err, err
        return {k: np.asarray(v) for k, v in got['cols'].items()}

    differ = lambda x, y: [k for k in x if not np.array_equal(x[k], y[k])]
    for scen in ('W0-a-r3.5-l3', 'res10-a-r4.74'):
        name = f'{POLICY}|{scen}'
        whole = {w: per_path(name, w, 0, 8) for w in WAYS}
        bad = differ(whole['now'], per_path(name, 'recompute', 0, 8))
        assert not bad, f'the patch with the model\'s own p differs from the model: {bad}'
        for w in WAYS:
            lo, hi = per_path(name, w, 0, 4), per_path(name, w, 4, 4)
            parts = differ(whole[w], {k: np.concatenate([lo[k], hi[k]]) for k in lo})
            print(f'{scen} {w}: {len(differ(whole["now"], whole[w]))} of {len(whole[w])} columns differ from now; 8 paths against 4 + 4: {len(parts)} differ {" ".join(parts)}', flush=True)
    print('recompute equals now: passed')


if __name__ == '__main__':
    C.M.selftest()
    if '--check' in sys.argv:
        check(sys.argv[sys.argv.index('--out') + 1])
    else:
        E.main('539c', cells(), E.args_parser().parse_args(), lambda j: 141.0)      # 488c: median seconds of a cell-seed

"""556c: how well the ten types do, on the household arm alone (550c's walk and schedule: no fund, no council), at equal total wealth. The types' shares are whole percent, so 100 equal households, each type repeated by its share,
are the types exactly. Beside them 550c's 10 even households and its 1,000 (the finer set).
    NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/556c-spread-retirement/finer.py --out out      (--smoke: one cell, 100 households)"""
import argparse
import csv
import importlib.util
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='out')
    ap.add_argument('--smoke', action='store_true')
    ap.add_argument('--market', type=int, default=10, help='market paths')
    ap.add_argument('--workers', type=int, default=1)
    a = ap.parse_args()
    F = load('s550', HERE.parent / '550c-spread' / 'run.py')
    V = load('s556', HERE / 'run.py')
    counts = np.rint(V.shares(10) * 100).astype(int)
    assert counts.sum() == 100
    types = lambda sd: np.repeat(V.deviations(sd, 10, F.GENS), counts, axis=1)
    sets = {'types10': types, 'even10': lambda sd: F.deviations('persistent', sd, 10), 'households1000': lambda sd: F.deviations('persistent', sd, 1000)}
    sds = (5.5,) if a.smoke else (3.0, 5.5, 7.0)
    if a.smoke:
        sets = {'types10': types}
    rows = []
    for rule in ('endpoint', 'area'):
        env = F.setup(rule)
        ctx, theta, b = env[:3]
        for back, mk in (('fixed', None), ('market', F.market_paths(ctx, theta, a.market))):
            target = F.representative(env, mk)
            def read(dev, tg):
                got = F.pair(env, dev, mk, tg)
                return {f'{k}_y{lo}_{hi}': float((b.adults_k * got[lo, hi][k]).sum()) for lo, hi in F.WINDOWS for k in ('net', 'lost_refunds')}
            rep = read(F.deviations('zero', 0, 1), None)
            for sd in sds:
                for name, dev in sets.items():
                    got = read(dev(sd), target)
                    rows.append(dict(rule=rule, backdrop=back, sd=sd, set=name, **{k: round(v, 3) for k, v in got.items()}, **{k + '_over_rep': round(got[k] / rep[k], 4) for k in got if k.startswith('net_')}))
                    print(rows[-1], flush=True)
            if a.smoke:
                return
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / 'finer.csv', 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


if __name__ == '__main__':
    main()

"""478c S2b: S2's measure (measure.py, loaded, its functions unchanged) with three seeds of 1,000 paths, the Route C and D verification rate as a labelled arm, a pace where the council acts (x 30) and the burden pair.
  python -I results/478c-tolerant-zone-repinned/s2b.py [--paths 1000] [--chunk 100] [--seeds 0,1,2] [--workers 4] [--parts 1 --part 0] [--smoke] [--out measure-s2b.csv]
A cell's paths run in chunks of --chunk (memory) and the per-path records are joined before any statistic, so a chunked cell is the unchunked cell. Rows: one per cell and seed, and one per cell pooled over the seeds (seed = pooled).
--verify is the yearly verification of Route C and the corrective auction of Route D together, in percent (I-D14a, I-D14b; the register's is 5): both lambdas are replaced, the honest run of a cell at the same rate.
Burden pair (473c's `denominator_stats`, imported): net WDT paid in a window (death part and heir's tax in, refunds negative) over the window's mean start-of-year wealth (`bw`), and over the change in net worth before the tax (`bi`, the income-tax equivalent; missing where not positive). Cumulative over the window, not a yearly rate. ANALYSIS ONLY."""
import argparse
import csv
import importlib.util
import multiprocessing as mp
import sys
from pathlib import Path

HERE = Path('results/478c-tolerant-zone-repinned')
ap = argparse.ArgumentParser()
ap.add_argument('--paths', type=int, default=1000)
ap.add_argument('--chunk', type=int, default=100)
ap.add_argument('--seeds', default='0,1,2')
ap.add_argument('--workers', type=int, default=4)
ap.add_argument('--parts', type=int, default=1)
ap.add_argument('--part', type=int, default=0)
ap.add_argument('--smoke', action='store_true')
ap.add_argument('--out', default=str(HERE / 'measure-s2b.csv'))
A = ap.parse_args()


def load(name, path, argv=None):
    old = sys.argv
    sys.argv = argv or old
    s = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(s)
    sys.modules[name] = m
    s.loader.exec_module(m)
    sys.argv = old
    return m


M = load('m478', HERE / 'measure.py', ['x'])
P = load('m442', 'results/442c-run11/measures.py')
import numpy as np

RANGE, VERIFY = [0, 0], [None]
_run_cell, _env_of = M.H.run_cell, M.R.env_of
M.H.run_cell = lambda c, seed, a, b: _run_cell(c, seed, *RANGE)


def env_of(*a, **k):
    env = _env_of(*a, **k)
    if VERIFY[0] is not None:
        env.lam.update(lam_C=VERIFY[0] / 100, lam_D=VERIFY[0] / 100)
    return env


M.R.env_of = env_of
_records = M.records
WINDOWS = ((1, 30), (31, 100))


def records(raw, k=0):
    out, fl = _records(raw, k), raw.fl
    labels = [str(x) for x in raw.base.labels]
    n = len(fl['band'])
    st = P.denominator_stats(fl['net'], fl['death'], fl['heir'], fl['assess'], fl['w0'], n // len(labels))
    rn = P.burden_stats(fl['net'], fl['death'], fl['w0'], fl['income'], fl['idx'], years=())
    out['burden'] = {f'{s}_{lo}_{hi}': v for lo, hi in WINDOWS for s, v in (('bw', rn[f'net_cumulative_wealth_m{lo}_{hi}']), ('bi', st[f'cum_all_chg_m{lo}_{hi}']))}
    out['bwt'] = np.asarray(fl['wt'])
    out['brich'] = np.array([labels[i % len(labels)].startswith('RL') for i in range(n)])
    return out


M.records = records
PATH_AXIS = dict(net=1, paid=1, y30=1, R=1, assessed=1, gdp=1, stock=1, nine=0, borrow=0, unpaid=0)


def join(parts):
    """Records of several path blocks as one: the path axis joined, the line arrays taken once."""
    out = {k: (np.concatenate([p[k] for p in parts], axis=PATH_AXIS[k]) if k in PATH_AXIS else v) for k, v in parts[0].items() if k != 'burden'}
    if 'burden' in parts[0]:
        out['burden'] = {k: np.concatenate([p['burden'][k] for p in parts], axis=1) for k in parts[0]['burden']}
    return out


def current(sit):
    """measure.current on the paths of RANGE (the current system keeps only what summarise reads)."""
    return M.current(sit)


def burden(x):
    out = {}
    wt, rich = x['bwt'], x['brich']
    for group, lines in (('deciles', ~rich), ('rich', rich)):
        for k, v in x['burden'].items():
            a = v[lines]
            w = np.broadcast_to(wt[lines][:, None], a.shape)
            for q, val in zip((10, 50, 90), P.wquantile(a, w, (10, 50, 90))):
                out[f'{k}_{group}_p{q}'] = round(val, 6)
            out[f'{k}_{group}_missing'] = round(float((w * ~np.isfinite(a)).sum() / w.sum()), 6)
    return out


def chunks():
    return [[a, min(a + A.chunk, A.paths)] for a in range(0, A.paths, A.chunk)]


def on_seed(si, fn):
    M.SEED = M.R10.SEEDS[si]
    out = []
    for r in chunks():
        RANGE[:] = r
        out.append(fn())
    return join(out)


def job(j):
    (sit, mix, verify, x, council), cells = j
    VERIFY[0], M.ARGS.x, M.ARGS.council, M.ARGS.paths = verify, x, council, A.paths
    seeds = [int(s) for s in A.seeds.split(',')]
    cur, hon = {}, {}
    for s in seeds:
        cur[s] = on_seed(s, lambda: current(sit))
        hon[s] = on_seed(s, lambda: M.records(M.model(sit, mix, 1.0, 'honest', 'all')))
    pooled_cur, pooled_hon = join([cur[s] for s in seeds]), join([hon[s] for s in seeds])
    rows = []
    for st, alpha, opening, persist in cells:
        got = {s: hon[s] if alpha == 1.0 else on_seed(s, lambda: M.records(M.model(sit, mix, alpha, opening, persist))) for s in seeds}
        meta = dict(set=st, sit=sit, mix=mix, verify=verify, x=x, council=council, alpha=alpha, opening=opening, persist=persist, haircut=0.0)
        for s in seeds:
            rows.append(dict(meta, seed=M.R10.SEEDS[s], paths=A.paths, **M.summarise(got[s], hon[s], cur[s]), **burden(got[s])))
        pool = join([got[s] for s in seeds])
        rows.append(dict(meta, seed='pooled', paths=A.paths * len(seeds), **M.summarise(pool, pooled_hon, pooled_cur), **burden(pool)))
        print(sit, mix, st, verify, x, council, alpha, opening, persist, flush=True)
    return rows


# the alpha points of the verification and x 30 arms: S2's grid without points far from any bound S2 found
ARM = (0.1, 0.5, 0.8, 0.9, 0.95, 1.05, 1.1, 1.25, 2.0, 5.0)


def cells(st, alphas, persist='all'):
    out = [(st, a, o, persist) for o in ('alpha', 'honest') for a in alphas if a != 1.0]
    return out + ([(st, 1.0, 'alpha', 'all')] if persist == 'all' else [])


def jobs():
    keys = {}
    for sit in 'ab':
        for mix in ('business', 'register', 'full_self'):
            keys[(sit, mix, 5.0, 10.0, 'proactive')] = cells('grid', M.GRID)
        keys[(sit, 'business', 5.0, 10.0, 'proactive')] += cells('persist', (0.5, 0.8, 1.25, 2.0, 5.0), 'first')
        for mix in ('business', 'register'):
            for v in (0.0, 2.5, 10.0, 20.0):
                keys[(sit, mix, v, 10.0, 'proactive')] = cells('verify', ARM)
            keys[(sit, mix, 5.0, 30.0, 'proactive')] = cells('x30', ARM)
        keys[(sit, 'business', 5.0, 30.0, 'unreactive')] = cells('x30', ARM)
    if A.smoke:
        return [(('a', 'business', v, x, 'proactive'), [('smoke', 0.5, 'alpha', 'all'), ('smoke', 1.0, 'alpha', 'all')]) for v, x in ((5.0, 10.0), (0.0, 30.0))]
    return [(k, c[i:i + 8]) for k, c in keys.items() for i in range(0, len(c), 8)]


if __name__ == '__main__':
    todo = jobs()[A.part::A.parts]
    print('part', A.part, 'of', A.parts, 'jobs', len(todo), 'cells', sum(len(c) for _, c in todo), flush=True)
    out = Path(A.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with mp.get_context('fork').Pool(A.workers, maxtasksperchild=1) as pool, out.open('w', newline='') as fh:
        wr = None
        for rows in pool.imap_unordered(job, todo):
            for rec in rows:
                if wr is None:
                    wr = csv.DictWriter(fh, list(rec))
                    wr.writeheader()
                wr.writerow(rec)
            fh.flush()
    print('done')

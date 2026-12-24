"""489c: merge and tables. `--merge DIR` concatenates the 60 jobs' rows, series and manifests (the files each job printed, decoded by project/tools/decode_read.py into DIR/<job>/); it computes nothing. Then tables.md is written from rows.csv.
A breach count is paths, summed over the ten seeds. The bound is the exact one-sided 95% binomial upper limit (at k = 0 it is at most 3/N, design.md 3.4). ANALYSIS ONLY.
  python -I results/489c-tails/tables.py [--merge DIR]"""
import csv
import importlib.util
import math
import sys
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('t488', HERE.parent / '488c-confirmation' / 'tables.py')
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)
T.HERE = HERE                                                                       # its merge writes beside this file

COUNTS = [('tier 2 (the breach)', 'tier2_paths_pct'), ('tier 1', 'tier1_paths_pct'), ('short >0.5% GDP', 'shortfall_paths_pct_gt_0p5'), ('short >2% GDP', 'shortfall_paths_pct_gt_2'), ('unfinished at 300', 'unfinished_paths_pct')]
COST = ('seconds', 'block_seconds', 'peak_rss_gb')                                  # not results: left out of the comparison with 488c


def upper(k, n, a=0.05):
    """The p at which P(X <= k | n, p) = a: the exact one-sided upper limit."""
    if k >= n:
        return 1.0
    def cdf(p):
        lp, lq = math.log(p), math.log1p(-p)
        return sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * lp + (n - i) * lq) for i in range(k + 1))
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if cdf(mid) > a else (lo, mid)
    return hi


def count(rs, col):
    n = sum(int(r['paths']) for r in rs)
    k = sum(float(r[col]) / 100.0 * int(r['paths']) for r in rs)
    assert abs(k - round(k)) < 0.01, (col, k)                                       # a share of paths is a whole number of paths
    return round(k), n


def phrase(k, n):
    return f'{k} of {n:,} (at most {3 / n * 100:.3f}%)' if k == 0 else f'{k} of {n:,} (at most {upper(k, n) * 100:.3f}%)'


def reproduces(rows):
    """Cell-seeds also in 488c's rows.csv must be equal in every shared column but the costs. Returns (compared, differences)."""
    old = {(r['cell'], r['seed']): r for r in csv.DictReader(open(HERE.parent / '488c-confirmation' / 'rows.csv'))}
    n, bad = 0, []
    for r in rows:
        o = old.get((r['cell'], r['seed']))
        if o:
            n += 1
            bad += [(r['cell'], r['seed'], k, o[k], r[k]) for k in o if k in r and k not in COST and o[k] != r[k]]
    return n, bad


def main():
    rows = list(csv.DictReader(open(HERE / 'rows.csv')))
    by = {}
    for r in rows:
        by.setdefault(r['cell'].split('|')[1], []).append(r)
    assert len(by) == 6 and all(len({r['seed'] for r in v}) == 10 == len(v) for v in by.values()), {s: len(v) for s, v in by.items()}
    assert all(r['short_return'] == '1.46' and r['stepped'] not in ('', 'None') and r['unsettled_paths'] == '0' for r in rows), 'lever, stepping or unsettled check'
    n, bad = reproduces(rows)
    out = ['# 489c tables', '', 'Recommended policy (Fast with T2, runway band 40 to 80), five worst scenarios of 488c and X1-1929-y5-a, 10 seeds of 1,000 paths, short reserve 1.46% flat, stepped. "k of N (at most p%)": exact one-sided 95% upper limit. About this model\'s paths, not the world.', '']
    for title, pick in (('All ten seeds (10,000 paths)', lambda r: True), ('The seven new seeds only (7,000 paths; the three of 488c chose the scenarios)', lambda r: int(r['seed']) not in (20261118, 20261125, 20261201))):
        out += [f'## {title}', ''] + T.table(['scenario'] + [c[0] for c in COUNTS], [[s] + [phrase(*count([r for r in v if pick(r)], col)) for _, col in COUNTS] for s, v in by.items()])
    out += ['## Size of the shortfall and retirement, median over seeds (worst seed)', ''] + T.table(['scenario', 'peak short P99, % GDP', 'retired P50', 'retired P90'],
        [[s] + [f"{T.pool(v, c, 'median'):.2f} ({max(float(r[c]) for r in v):.2f})" for c in ('shortfall_peak_p99', 'retired_year_p50', 'retired_year_p90')] for s, v in by.items()])
    out += [f'Against 488c: {n} cell-seeds compared, {len(bad)} values differ.' + ''.join(f'\n- {d}' for d in bad[:20]), '']
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    assert upper(0, 1000) < 3 / 1000 and abs(upper(1, 1000) - 0.004735) < 1e-4
    if '--merge' in sys.argv:
        T.merge(sys.argv[sys.argv.index('--merge') + 1])
    main()

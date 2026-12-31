"""508c S3.5: every rerun core cell-seed against the first core run. Every column but the timing and memory ones must be identical, apart from what the fix moves; each difference is listed.
  python -I results/508c-new-design/compare.py"""
import csv
from pathlib import Path

HERE = Path(__file__).parent
SKIP = ('seconds', 'block_seconds', 'peak_rss_gb')


def read(name):
    return {(r['cell'], r['seed']): r for r in csv.DictReader(open(HERE / name))}


def compare(old, new):
    gone, added = sorted(set(old) - set(new)), sorted(set(new) - set(old))
    cols = lambda d: set(next(iter(d.values()))) - set(SKIP)
    both = cols(old) & cols(new)                                               # columns added since the first run are named, not compared
    diffs = [(c, s, k, old[c, s].get(k), new[c, s].get(k)) for c, s in sorted(set(old) & set(new)) for k in sorted(both) if old[c, s].get(k) != new[c, s].get(k)]
    return gone, added, diffs


if __name__ == '__main__':
    old, new = read('rows-core-first.csv'), read('rows-core.csv')
    gone, added, diffs = compare(old, new)
    print('columns in one run only:', ' '.join(sorted(set(next(iter(old.values()))) ^ set(next(iter(new.values()))))) or 'none')
    print(f'first run {len(old)} cell-seeds, rerun {len(new)}; in both {len(set(old) & set(new))}; only first {len(gone)}; only rerun {len(added)}; cell-seeds that differ {len({d[:2] for d in diffs})}; values that differ {len(diffs)}')
    for k in gone:
        print('only first:', *k)
    for k in added:
        print('only rerun:', *k)
    with open(HERE / 'compare.csv', 'w', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n')
        w.writerow(('cell', 'seed', 'column', 'first', 'rerun'))
        w.writerows(diffs)

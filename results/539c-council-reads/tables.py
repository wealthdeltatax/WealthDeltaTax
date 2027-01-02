"""539c: tables.md from the run's rows. ANALYSIS ONLY, standard library.
  python -I results/539c-council-reads/tables.py [DIR]      DIR holds rows.csv, or one folder a job with its rows.csv (decode_read.py's output); default: this folder's rows.csv.
`now` must equal 560c's rows (results/560c-baseline/rows-core.csv, rows-peak.csv) in every shared column but the machine's; every difference between ways is paired on cell and seed."""
import csv
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('t560', HERE.parent / '560c-baseline' / 'tables.py')
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)
WAYS, ARMS = ('now', 'own', 'fixed'), ('control', 'area', 'endpoint', 'peak')
COST = ('cell', 'seconds', 'block_seconds', 'peak_rss_gb')
COLS = T.COLS + [('six retired, median year', 'six_median', max, 1), ('receipts y1-30, % GDP', 'receipts_pct_gdp_y1_30', min, 3), ('combined funding met y21-50 %', 'combined_funding_met_pct_w21_50', min, 1),
                 ('p at floor, % path-years', 'p_floor_pct', max, 1)]


def read(folder):
    files = sorted(folder.glob('rows.csv')) or sorted(folder.glob('*/rows.csv'))
    rows = [r for f in files for r in csv.DictReader(open(f))]
    for r in rows:
        r['way'], r['tag'], _, r['scenario'] = r['cell'].split('|')          # never r['policy']: that is the engine's column
    return rows


def reproduction(rows):
    have = {(r['cell'], r['seed']): r for b in ('core', 'peak') for r in csv.DictReader(open(HERE.parent / '560c-baseline' / f'rows-{b}.csv'))}
    mine = [r for r in rows if r['way'] == 'now']
    bad, shared = {}, 0
    for r in mine:
        old = have[r['cell'].split('|', 1)[1], r['seed']]
        cols = [c for c in r if c in old and c not in COST]
        shared = len(cols)
        for c in cols:
            if r[c] != old[c]:
                bad[c] = bad.get(c, 0) + 1
    return [f'`now` against 560c: {len(mine)} cell-seeds, {shared} shared columns, {len(bad)} differ' + (': ' + ', '.join(f'{c} ({n})' for c, n in sorted(bad.items())) if bad else '') + '.']


def mean(v):
    v = [float(x) for x in v if x not in ('', 'nan')]
    return sum(v) / len(v) if v else float('nan')


def frontier(rows):
    """Per arm: the worst scenario of each way (mean over seeds), a / b."""
    out = []
    for arm in ARMS:
        body = []
        for title, col, worst, n in COLS:
            line = [title]
            for way in WAYS:
                cells = []
                for sit in 'ab':
                    v = {}
                    for r in rows:
                        if (r['way'], r['tag']) == (way, arm) and T.situation(r['scenario']) == sit and r.get(col) not in (None, '', 'nan'):
                            v.setdefault(r['scenario'], []).append(r[col])
                    cells.append(T.fmt(worst(map(mean, v.values())), n) if v else '-')
                line.append(' / '.join(cells))
            body.append(line)
        out += [f'### {arm}', ''] + T.table(['worst scenario, a / b', *WAYS], body)
    return out


def paired(rows):
    """way less now on the same arm, scenario and seed: mean, smallest and largest over the cell-seeds."""
    by = {(r['way'], r['tag'], r['scenario'], r['seed']): r for r in rows}
    body = []
    for arm in ARMS:
        for title, col, _, n in COLS:
            for way in WAYS[1:]:
                d = [float(r[col]) - float(by['now', arm, s, seed][col]) for (w, a, s, seed), r in by.items()
                     if (w, a) == (way, arm) and r.get(col) not in (None, '', 'nan') and by['now', arm, s, seed].get(col) not in (None, '', 'nan')]
                if d:
                    body.append([arm, title, way, str(len(d)), T.fmt(sum(d) / len(d), n + 1), T.fmt(min(d), n + 1), T.fmt(max(d), n + 1)])
    return T.table(['arm', 'column', 'way less now', 'cell-seeds', 'mean', 'smallest', 'largest'], body)


def main(folder):
    rows = read(folder)
    assert rows, f'no rows.csv under {folder}'
    assert len({(r['cell'], r['seed']) for r in rows}) == len(rows), 'a cell-seed twice'
    out = ['# 539c tables', '', f'{len(rows)} cell-seeds. Model results under named scenarios, not forecasts.', ''] + reproduction(rows)
    out += ['', '## Worst scenario by way', ''] + frontier(rows) + ['## Paired differences', ''] + paired(rows)
    (folder / 'tables.md').write_text('\n'.join(out) + '\n')


if __name__ == '__main__':
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE)

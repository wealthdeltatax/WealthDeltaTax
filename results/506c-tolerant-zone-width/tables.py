"""506c tables. `--merge DIR` joins the S2 jobs' zone.csv (decoded by project/tools/decode_read.py into DIR/<job>/) into zone.csv and, with `--s1 DIR`, S1's split.csv; it computes nothing. Then tables.md from zone.csv.
The edges are 478c's `zone_bound` on the rich lines' wealth against honest, taken unchanged. The largest gain is over every alpha on the grid, both openings.
  python -I results/506c-tolerant-zone-width/tables.py [--merge DIR] [--s1 DIR]"""
import csv
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('t478', HERE.parent / '478c-tolerant-zone-repinned' / 'tables_s3.py')
T = importlib.util.module_from_spec(spec)
spec.loader.exec_module(T)
COL, EPS = 'wealth_vs_honest_rich', (0.01, 0.02, 0.05)


def merge(flag, name):
    if flag in sys.argv:
        rows = [r for p in sorted(Path(sys.argv[sys.argv.index(flag) + 1]).glob(f'*/{name}.csv')) for r in T.read(p)]
        have = HERE / f'{name}.csv'
        if name == 'zone' and have.exists():                              # a second run adds cells: keep the ones it did not walk
            new = {(r['cell'], r['scenario']) for r in rows}
            rows = [r for r in T.read(have) if (r['cell'], r['scenario']) not in new] + rows
        T.write(have, rows, list(rows[0]))
        print(len(rows), name, 'rows')


def fmt(lo, hi):
    return f'{"< 0.1" if lo is None else f"{lo:.3f}"} to {"> 5" if hi is None else f"{hi:.3f}"}'


def check(rows):
    old = {(r['scenario'], float(r['alpha']), r['opening']): r for r in T.read(T.HERE / 'zone-s3.csv') if r['mix'] == 'business' and float(r['verify']) == 5.0}
    mine = [r for r in rows if r['cell'] == 'control']
    diff = [abs(float(r[COL]) - float(old[r['scenario'], float(r['alpha']), r['opening']][COL])) for r in mine]
    return f'Control against 478c S3: {len(diff)} rows, largest difference in the rich lines\' wealth ratio {max(diff):.6f}.'


def main():
    merge('--merge', 'zone')
    merge('--s1', 'split')
    rows = T.read(HERE / 'zone.csv')
    cells = list(dict.fromkeys(r['cell'] for r in rows))
    out = ['# 506c tables', '', check(rows), '', 'Model results under named scenarios, 200 paths, one seed. alpha is declared over true. Rich lines.', '']
    for sn in dict.fromkeys(r['scenario'] for r in rows):
        by = {c: [r for r in rows if r['cell'] == c and r['scenario'] == sn] for c in cells}
        for o, name in (('alpha', 'grandfathered'), ('honest', 'honest opening')):
            body = []
            for c, rs in by.items():
                if not rs:
                    continue
                pick = [r for r in rs if r['opening'] == o or float(r['alpha']) == 1.0]
                edges = {e: (T.zone_bound(pick, COL, e, -1), T.zone_bound(pick, COL, e, 1)) for e in EPS}
                lo, hi = edges[0.01]
                room = ' / '.join('n/a' if lo is None or hi is None else f'{(1 - lo) * w:,.2f} to {(hi - 1) * w:,.2f}' for w in (10, 100, 1000))
                best = max(pick, key=lambda r: float(r[COL]))
                near = [r for r in pick if float(r['alpha']) in (0.95, 1.0, 1.05)]
                body.append([c] + [fmt(*edges[e]) for e in EPS] + [room, f'{100 * (float(best[COL]) - 1):+.2f}% at {float(best["alpha"]):g}',
                             ' to '.join(f'{f(float(r["pv_safe_300"]) for r in near):.3f}' for f in (min, max)), f'{float(next(r for r in pick if float(r["alpha"]) == 1.0)["wdt_pct_gdp_1_30"]):.2f}',
                             f'{100 * max(float(r["excluded_share"]) for r in rs):.1f}', f'{max(int(r["unsettled_paths"]) for r in rs)}'])
            out += [f'## {sn}: {name}', ''] + T.table(['cell', 'edges ε 1%', 'ε 2%', 'ε 5%', 'room at ε 1%, £m below to above, on 10m / 100m / 1bn', 'largest gain', 'receipts PV 0.95-1.05 / honest', 'honest WDT % GDP y1-30', 'excluded %', 'unsettled'], body)
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    main()

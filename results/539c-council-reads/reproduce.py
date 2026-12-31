"""539c S1: does the `now` arm reproduce the stored rows? ANALYSIS ONLY. Runs `run.py`'s `now` cells of two scenarios at full size (3 seeds of 1,000 paths) and compares every shared column with 508c's control rows and 488c's.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/539c-council-reads/reproduce.py --workers 1 --fresh --out out      (6 cell-seeds, about 15 minutes; on Actions)"""
import csv
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('s539', HERE / 'run.py')
S = importlib.util.module_from_spec(spec)
sys.modules['s539'] = S
spec.loader.exec_module(S)
E = S.E
SCEN = ('W0-a-r3.5-l3', 'res10-a-r4.74')                                             # the two of `run.py --check`
COST = ('seconds', 'block_seconds', 'peak_rss_gb')                                   # the machine, not the model
STORED = {'508c control': (HERE.parent / '508c-new-design' / 'rows-core.csv', f'control|{S.POLICY}|'),
          '488c': (HERE.parent / '488c-confirmation' / 'rows.csv', f'{S.POLICY}|')}


def compare(mine, out):
    lines = ['# 539c: the `now` arm against the stored rows', '', '| stored | cell-seeds | shared columns | columns that differ | which (largest absolute difference) |', '|---|---|---|---|---|']
    for name, (path, prefix) in STORED.items():
        have = {(r['cell'], r['seed']): r for r in csv.DictReader(open(path))}
        pairs = [(r, have[prefix + r['cell'].split('|', 2)[2], r['seed']]) for r in mine]
        shared = [c for c in pairs[0][0] if c in pairs[0][1] and c not in ('cell', *COST)]
        bad = {}
        for a, b in pairs:
            for c in shared:
                if a[c] != b[c]:
                    try:
                        d = abs(float(a[c]) - float(b[c]))
                    except ValueError:
                        d = float('nan')
                    bad[c] = max(bad.get(c, 0.0), d)
        lines.append(f'| {name} | {len(pairs)} | {len(shared)} | {len(bad)} | {", ".join(f"{c} ({d:.3g})" for c, d in sorted(bad.items())) or "-"} |')
    text = '\n'.join(lines) + '\n'
    (out / 'compare.md').write_text(text)
    print(text, flush=True)


if __name__ == '__main__':
    S.C.M.selftest()
    a = E.args_parser().parse_args()
    cells = [c for c in S.cells() if c['way'] == 'now' and c['cell'].split('|')[2] in SCEN]
    assert len(cells) == len(SCEN)
    E.main('539c', cells, a, lambda j: 141.0)
    if not a.plan:
        compare(list(csv.DictReader(open(Path(a.out) / 'rows.csv'))), Path(a.out))

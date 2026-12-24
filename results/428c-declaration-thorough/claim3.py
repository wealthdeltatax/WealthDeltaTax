"""428c claim (iii), "no taxpayer gains on average by understating": every understating cell of measure.csv re-run and read LINE BY LINE (mean over death phases and paths), so no average over households hides a gainer.
  python -I results/428c-declaration-thorough/claim3.py      (from the repo root; NPY_DISABLE_CPU_FEATURES=X86_V4). Writes claim3.csv."""
import csv
import importlib.util
import multiprocessing as mp
import sys
from pathlib import Path

_s = importlib.util.spec_from_file_location('measure', 'results/428c-declaration-thorough/measure.py')
M = importlib.util.module_from_spec(_s)
sys.modules['measure'] = M
sys.argv = ['x']
_s.loader.exec_module(M)
import numpy as np


def group(job):
    sit, mix, cells = job
    raw = M.model(sit, mix, 1.0, 'honest', 'all')
    hon = M.records(raw)
    labels = [str(x) for x in np.asarray(raw.base.labels)[raw.base.wealth >= raw.base.w_min]]
    rows = []
    for alpha, opening in cells:
        x = M.records(M.model(sit, mix, alpha, opening, 'all'))
        r = (x['net'] / hon['net']).mean(axis=(0, 1))                                                  # one mean ratio a line
        ce = np.exp(np.log(np.maximum(x['net'], 1e-9) / np.maximum(hon['net'], 1e-9)).mean(axis=(0, 1)))
        i = int(r.argmax())
        rows.append(dict(sit=sit, mix=mix, alpha=alpha, opening=opening, lines=len(r), lines_gaining=int((r > 1).sum()), best_line=labels[i], best_ratio=round(float(r[i]), 7),
                         worst_ratio=round(float(r.min()), 7), best_geometric=round(float(ce.max()), 7)))
        print(sit, mix, alpha, opening, int((r > 1).sum()), flush=True)
    return rows


if __name__ == '__main__':
    todo = {}
    for r in csv.DictReader(open('results/428c-declaration-thorough/measure.csv')):
        if float(r['alpha']) < 1 and r['persist'] == 'all' and float(r['haircut']) == 0:
            todo.setdefault((r['sit'], r['mix']), []).append((float(r['alpha']), r['opening']))
    with mp.get_context('fork').Pool(2) as pool:
        rows = [x for g in pool.imap_unordered(group, [(s, m, c) for (s, m), c in todo.items()]) for x in g]
    with Path('results/428c-declaration-thorough/claim3.csv').open('w', newline='') as fh:
        wr = csv.DictWriter(fh, list(rows[0]))
        wr.writeheader()
        wr.writerows(sorted(rows, key=lambda x: (x['mix'], x['sit'], x['opening'], x['alpha'])))
    print('done')

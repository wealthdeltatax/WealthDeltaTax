"""489c: Run 5 of the council design, the tails (design.md 3.4 and 6.2 R5; brief 489c): the recommended policy (Fast with T2, council runway band 40 to 80; author 2026-12-24) on its five worst scenarios and X1-1929-y5-a (author 2026-12-24) at 10,000 paths. ANALYSIS ONLY.
10,000 paths are ten seeds of 1,000 (design.md 6.2 "15 x 10"): the three of 488c, so those jobs must give 488c's rows again (tables.py checks it), and seven new ones. One job of the matrix is one cell-seed.
The five are read from results/488c-confirmation/rows.csv by the author's order (project/decisions.md, "Worst" scenario): tier 2 share, then tier 1, then paths short by over 0.5% of GDP, pooled over 488c's seeds.
The engine, the policy cell, the 1.46% short reserve and the measures are 488c's driver, loaded and unchanged.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/489c-tails/run.py --groups 60 --group K --workers 1 --fresh --out out      (--plan: counts and hours; --paths, --horizon, --only: smoke)"""
import csv
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).parent
CONF = HERE.parent / '488c-confirmation'
POLICY = 'fast-T2-band40-80'
NEW_SEEDS = (20261208, 20261215, 20261222, 20261229, 20270105, 20270112, 20270119)
ADDED = 'X1-1929-y5-a'                                                              # author 2026-12-24: 488c's most paths short by over 0.5% of GDP, outside the five
ORDER = ('tier2_paths_pct', 'tier1_paths_pct', 'shortfall_paths_pct_gt_0p5')

spec = importlib.util.spec_from_file_location('c488', CONF / 'run.py')
C = importlib.util.module_from_spec(spec)
sys.modules['c488'] = C                                                             # --fresh sends C's work function to a new process by module name
spec.loader.exec_module(C)                                                          # sets the engine's setup, work and write_csv
E = C.E
SEEDS = E.SEEDS + NEW_SEEDS


def worst(n=5):
    """The n worst scenarios of the recommended policy in 488c's rows."""
    by = {}
    for r in csv.DictReader(open(CONF / 'rows.csv')):
        p, s = r['cell'].split('|')
        if p == POLICY:
            by.setdefault(s, []).append(r)
    assert len(by) == len(C.SCENARIOS)
    key = lambda s: tuple(sum(float(r[k]) for r in by[s]) / len(by[s]) for k in ORDER)
    return sorted(by, key=key, reverse=True)[:n]


def chosen():
    w = worst()
    assert ADDED not in w
    return w + [ADDED]


def cells():
    have = {c['cell']: c for c in C.cells()}
    return [dict(have[f'{POLICY}|{s}'], seeds=list(SEEDS)) for s in chosen()]


if __name__ == '__main__':
    C.M.selftest()
    assert len(set(SEEDS)) == 10
    print('489c scenarios, the five worst first, then the added one:', ' '.join(chosen()), flush=True)
    E.main('489c', cells(), E.args_parser().parse_args(), lambda j: 140.0)          # 488c: these cells took 108 to 153 s at 1,000 paths

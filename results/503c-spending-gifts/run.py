"""503c: spending, gifts and family splitting. S1 holds only the plan (the arms S2 would run; the levers do not exist yet, so nothing runs).
  python -I results/503c-spending-gifts/run.py --plan"""
import argparse
import itertools
import json

CENTRALS, RULES, SEEDS = ('W0-a-r4.74-l1', 'W0-b-r4.74-l1'), ('endpoint', 'area'), 3
SECONDS = 220                                                                       # a cell-seed, 496c's figure; 505c used 150


def arms():
    spend = ['control', 'spend-half-return', 'spend-all-return', 'spend-capital-2', 'spend-capital-5']     # capital: all the return plus 2 or 5% of wealth a year (proposed sizes)
    gifts = [f'gift-{n}-{how}-{to}' for n, how, to in itertools.product((1, 3, 9), ('once', 'yearly'), ('low', 'high'))]
    return spend + gifts


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--plan', action='store_true', required=True)
    ap.parse_args()
    jobs = len(arms()) * len(CENTRALS) * len(RULES) * SEEDS
    print(json.dumps(dict(brief='503c', arms=arms(), cell_seeds=jobs, runner_hours=round(jobs * SECONDS / 3600, 1)), indent=1))

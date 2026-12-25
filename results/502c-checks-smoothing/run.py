"""502c: check rates and smoothing. S1 holds only the plan (design.md); S2 adds the cases after 499c, so nothing runs.
  python -I results/502c-checks-smoothing/run.py --plan"""
import argparse
import itertools
import json

CHECK = (0, 1, 2.5, 5, 10, 20)                 # % a year that a check happens
CATCH = (0.5, 1.0)                             # chance a check catches the misstatement
COST = (0, 0.25, 0.5)                          # extra charge when caught, share of the tax short; 0 is the design (GOV.B G.6: fees at cost), the rest what-ifs
TRIGGER = (0.1, 0.25, 0.5)                     # Route D: the declared-to-auction gap below which no corrective auction fires (GOV.B G.2, unset)
JUMP = (1.6, 3, 10)                            # true value after / before, one year, from 5m
WINDOW = (1, 2, 3, 5, 7)
REVEAL = ('death', 'sale10', 'death-unchecked')            # what surely shows the value: death at year 30, a sale at year 10, neither (Route C as the runner has it)
SPREAD = (2, 3, 5, 7, 10)                      # years over which a self-declarer spreads the jump
STRATEGY = ('honest', *(f'spread{n}' for n in SPREAD), 'hold-until-shown', 'overstate-before-fall')
ROUTE = {'A': ('honest',), 'C': STRATEGY, 'D-annual': STRATEGY, 'D-reset': ('honest', *(f'reset-year{n}' for n in SPREAD), 'no-reset')}
RULE = ('endpoint', 'area', 'area-capfloor')    # the third needs 499c's lever


def cells():
    """One cell a route, strategy, rule, jump, window and reveal; check rate, catch and cost are applied afterwards to the check-year paths, so they cost no extra run."""
    out = []
    for route, strategies in ROUTE.items():
        windows = WINDOW if route != 'D-reset' else (1,)          # Route D is not windowed
        triggers = TRIGGER if route.startswith('D') else (None,)
        reveals = ('death', 'sale10') if route.startswith('D') else REVEAL      # Route D is always auctioned at death
        out += list(itertools.product((route,), strategies, RULE, JUMP, windows, reveals, triggers))
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--plan', action='store_true', required=True)
    ap.parse_args()
    n = len(cells())
    print(json.dumps(dict(brief='502c', cells=n, check_year_paths=31, kernel_lines=n * 31, weightings=len(CHECK) * len(CATCH) * len(COST), actions_run='only if the S2 run exceeds 2 minutes'), indent=1))

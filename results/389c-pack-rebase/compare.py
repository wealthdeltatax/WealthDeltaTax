"""389c S2: run 8 (old pack, 31.46% of GDP) against the rebased-pack run (30.958%), case by case, on the three failure axes.
A median shown as - is a case where fewer than half the paths finish (no median).
Usage: python -I results/389c-pack-rebase/compare.py OLD_HEADLINE_JSON NEW_HEADLINE_JSON > table.md   (reads two files, writes markdown)"""
import json, sys

old, new = (json.load(open(p)) for p in sys.argv[1:3])


def row(g):
    return dict(pol=100 * g['political_failure_share'], fund=100 * g['borrowing']['paths_with_draw'], peak=(g['borrowing']['peak_claim_pct_gdp'] or {}).get('median'),
                s6=g['six']['median'], s9=g['nine']['median'], n6=100 * g['six']['never'], n9=100 * g['nine']['never'])


print('| case | political fail % old / new | fund draw % old / new | peak claim median % GDP old / new | six median old / new | nine median old / new | nine never % old / new |')
print('|---|---|---|---|---|---|---|')
for k in old['grid']:
    if k not in new['grid']:
        continue
    o, n = row(old['grid'][k]), row(new['grid'][k])
    g_ = lambda v, d: '-' if v is None else f'{v:.{d}f}'
    f = lambda a, d=1: f'{g_(o[a], d)} / {g_(n[a], d)}'
    print(f"| {k} | {f('pol')} | {f('fund', 2)} | {f('peak', 2)} | {f('s6', 0)} | {f('s9', 0)} | {f('n9')} |")

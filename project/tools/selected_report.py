#!/usr/bin/env python3
"""342c S2: the change report of the bracket from the two selected_vs_grounded.csv files.
    python3 project/tools/selected_report.py UP.csv ADVERSE.csv > report.md"""
import csv
import sys

SIT = {'a': 'situation a', 'b': 'situation b'}


def load(p):
    return list(csv.DictReader(open(p, encoding='utf-8')))


def fmt(v, m):
    if v == '':
        return 'n/a'
    x = float(v)
    return f'{100 * x:.2f}%' if 'share' in m or 'payer' in m or 'bloc' in m else f'{x:.2f}'


def main(up, ad):
    U, A = load(up), load(ad)
    out = ["# 342c: the selected-effects bracket against the zero-effects point", '',
           "Two scenarios, each the author's judgement, not a forecast; illustrative (OA-20261211-04 Packages 1 and 2), not evidence-led. Upside: E3 +0.5, B1 +0.25, T1 +0.25, S1 +0.05; adverse: the exact mirror. Point x 10, levy N1, 10,000 paths, 300 years, same seed as run 8 (the zero-effects reference). Shares are of all paths; a breach is unmet replaced revenue above 0.01% of GDP; the 300-year horizon censors spells that start late.", '']
    moves = {}
    for s in ('a', 'b'):
        out += [f'## {SIT[s].capitalize()}', '', '| measure | zero effects | upside | change | adverse | change |', '|---|---|---|---|---|---|']
        ur = {r['measure']: r for r in U if r['situation'] == s}
        ar = {r['measure']: r for r in A if r['situation'] == s}
        for m, r in ur.items():
            q = ar.get(m, {})
            out.append(f"| {m} | {fmt(r['grounded'], m)} | {fmt(r['selected'], m)} | {fmt(r['difference'], m)} | {fmt(q.get('selected', ''), m)} | {fmt(q.get('difference', ''), m)} |")
            if 'share of all paths' in m and r['difference'] != '' and q.get('difference', '') != '':
                moves.setdefault(s, []).append((m, float(r['grounded']), float(r['selected']), float(q['selected'])))
        out.append('')
    out += ['## Does the failure map move?', '']
    for s, rows in moves.items():
        sev = [x for x in rows if x[0].startswith('severity') or x[0].startswith('persistence') or x[0].startswith('runway')]
        mx = max(sev, key=lambda x: max(abs(x[2] - x[1]), abs(x[3] - x[1])))
        top = max(max(abs(x[2] - x[1]), abs(x[3] - x[1])) for x in sev)
        out.append(f'- {SIT[s]}: the largest move of any tier share is {100 * top:.2f} points ({mx[0]}: {100 * mx[1]:.2f}% to {100 * mx[2]:.2f}% upside, {100 * mx[3]:.2f}% adverse).')
    out.append('')
    open('/dev/stdout', 'w').write('\n'.join(out))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])

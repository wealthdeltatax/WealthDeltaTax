"""362c, rerun by 366c: tables.md from sizes.json (run.py). Usage: python tables.py out"""
import sys, json
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
S = json.load(open(f'{OUT}/sizes.json'))
C = S['cells']
SIT = ('a', 'b')
NAME = {'a': '(a) 1.1% growth', 'b': '(b) 2.1% growth'}
VAR = [k.split('|')[1] for k in C if k.startswith('a|')]
f = lambda v, d=1: 'never' if v is None else f'{v:.{d}f}'
pc = lambda v: f'{100 * v:.1f}%'
L = [f"# 362c tables ({S['paths']} paths, seed {S['seed']}, {S['horizon']} years, commit {S['commit']})", '', 'Setting: the headline\'s grounded case (tranche levy N1, reference pace x 10, household arm, nine taxes). Each cell is the default run or the run with the row switched off; the differences are against the default of the same situation.', '']
def row(c):
    return [f(c['six']['median'], 0), pc(c['six']['never']), f(c['nine']['median'], 0), pc(c['nine']['never']), pc(c['political_failure_share']), pc(c['borrowing_paths']), pc(c['payer_share_y30'])]
H = ['six median year', 'six never', 'nine median year', 'nine never', 'political failure (diagnostic)', 'paths with borrowing', 'payer share y30']
for s in SIT:
    L += [f'## {NAME[s]}: levels', '', '| variant | ' + ' | '.join(H) + ' |', '|---|' + '---|' * len(H)]
    for v in VAR:
        L.append(f'| {v} | ' + ' | '.join(row(C[f'{s}|{v}'])) + ' |')
    L += ['', f'## {NAME[s]}: difference from the default (switched off minus default; percentage points for shares, years for years)', '', '| variant | ' + ' | '.join(H) + ' |', '|---|' + '---|' * len(H)]
    d0 = C[f'{s}|default']
    num = lambda c: [c['six']['median'], 100 * c['six']['never'], c['nine']['median'], 100 * c['nine']['never'], 100 * c['political_failure_share'], 100 * c['borrowing_paths'], 100 * c['payer_share_y30']]
    for v in VAR[1:]:
        a, b = num(C[f'{s}|{v}']), num(d0)
        L.append(f'| {v} | ' + ' | '.join('n/a' if x is None or y is None else f'{x - y:+.1f}' for x, y in zip(a, b)) + ' |')
    L.append('')
L += ['## 366c: the default against 359c (x 10, N 1; one seed of 1,000 paths against the mean of two seeds)', '', f"Reproduces: {S.get('repro_ok')}. Medians within 5 years, shares within 3 points (a) and 1.5 points (b).", '', '| situation | measure | this run | 359c | within |', '|---|---|---|---|---|']
for s in SIT:
    for k, v in S['repro'][s].items():
        L.append(f"| {NAME[s]} | {k} | {f(v['got'], 1)} | {v['ref']} | {('yes' if v['ok'] else 'NO') + ('' if v.get('gating', True) else ' (not gating)')} |")
L += ['', '## N12: route-unit rescale counters on the default run', '', '| situation | after a settlement: share of line-years | mean absolute rescale | at a phase opening: share of line-years | mean absolute rescale |', '|---|---|---|---|---|']
for s in SIT:
    n = C[f'{s}|default']['ledger']['N12']
    L.append(f"| {NAME[s]} | {100 * n['share_of_line_years']:.3f}% | {n['mean_abs_rescale']:.3g} | {100 * n['opening_share_of_line_years']:.3f}% | {n['opening_mean_abs_rescale']:.3g} |")
L += ['', '## The meta fields of the default run (point.json `meta.ledger`)', '', '```', json.dumps({s: C[f'{s}|default']['ledger'] for s in SIT}, indent=1), '```', '', '## N15 and N19 from the pack', '', '```', json.dumps(S['static'], indent=1), '```']
NO_AXES = "**Failure axes: no axes in this study.** It kept the per-path flags of failure (a political-failure or fund-failure year at 1e-9 of GDP), not each path's maximum gap, years in breach or lowest runway, so the three axes of 382c (severity, persistence, lowest runway from year 50) cannot be printed from its data; the headline run's pages carry them (`results/292c-headline/`). The failure columns below are numerical diagnostics, not material verdicts, and are never a fallback for the axes; \"never\" means not by the horizon."
L.insert(1, '')
L.insert(2, NO_AXES)
open(f'{OUT}/tables.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))

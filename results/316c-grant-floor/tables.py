"""316c: tables of the grant floor. Run from the repo root: python -I results/316c-grant-floor/tables.py DIR
Reads run.py's output in DIR (runs.jsonl, meta.json); writes tables.md. Counts are pooled over the seeds (paths of all seeds); a median is the mean of the seeds' medians; money is shares only."""
import sys, json
from collections import defaultdict

D = sys.argv[1]
M = json.load(open(f'{D}/meta.json'))
R = [json.loads(l) for l in open(f'{D}/runs.jsonl')]
G = defaultdict(list)
for r in R:
    G[r['sit'], r['levy'], r['rule']].append(r)
mean = lambda xs: None if not [x for x in xs if x is not None] else sum(x for x in xs if x is not None) / len([x for x in xs if x is not None])
fmt = lambda v, d=1: 'n/a' if v is None else f'{v:.{d}f}'
pct = lambda k, rs: 100 * sum(r[k] for r in rs) / sum(r['n'] for r in rs) if rs else float('nan')
dec = lambda y: None if y is None else int((y - 1) // 10 + 1)
rules = list(M['rules'])
lab = lambda ru: 'reference: no grant, claim all' if ru == 'ref' else f"floor {int(ru[1:].split('_')[0]) / 100:g}, Y {ru.split('Y')[1]}"
md = ['# 316c: the late claim and a floor on the government grant', '',
      f"Study run: brief 316c, commit `{M['commit']}`, 268c council, scenario none, fixed threshold, {M['paths']} paths a seed, seeds {M['seeds']}, {M['rows']} years, years run {sorted({r['years'] for r in R})}, promise floor off (313c: no c holds), opening reserve as 310c at the government-funded cost. "
      f"Rules: g 1 for Y years then the floor times the cost; `reference` is gov_cooperates false. A late claim is a claim in a year after {M['late_from_year'] - 1}. Counts pooled over seeds; medians are means of seed medians.", '',
      '## The lowest floor with no late claim', '', 'The smallest floor in {0, 0.1, 0.25, 0.5, 1} at which no path of any seed claims after year 30; "not reached in range" if none.', '',
      '| situation | levy | Y 10 | Y 20 |', '|---|---|---|---|']
for sit in ('a', 'b'):
    for lv in M['levies']:
        cells = []
        for y in (10, 20):
            ok = [f for f in (0, 10, 25, 50, 100) if G.get((sit, lv, f'f{f}_Y{y}')) and sum(r['late_claim_paths'] for r in G[sit, lv, f'f{f}_Y{y}']) == 0]
            cells.append('no data' if not any(G.get((sit, lv, f'f{f}_Y{y}')) for f in (0, 10, 25, 50, 100)) else 'not reached in range' if not ok else f'{ok[0] / 100:g}')
        md.append(f'| {sit} | {lv} | {cells[0]} | {cells[1]} |')
md += ['', '## Claim share, late claims, first claim decade and size, by rule', '',
       '| situation | levy | rule | paths with a claim % | paths with a late claim % | first claim decade (median) | years of claim (median) | peak claim / that year\'s take (median) |', '|---|---|---|---:|---:|---:|---:|---:|']
for (sit, lv, ru), rs in sorted(G.items(), key=lambda kv: (kv[0][0], list(M['levies']).index(kv[0][1]), rules.index(kv[0][2]))):
    md.append(f"| {sit} | {lv} | {lab(ru)} | {pct('claim_paths', rs):.1f} | {pct('late_claim_paths', rs):.1f} | {fmt(dec(mean([r['first_claim_year_median'] for r in rs])), 0)} | {fmt(mean([r['claim_years_median'] for r in rs]), 0)} | {fmt(mean([r['peak_claim_share_of_take_median'] for r in rs]), 3)} |")
md += ['', '## Support by decade (grant plus claim) and the cost against the take', '',
       'Support as a share of the running cost and of the net WDT take, the running cost as a share of the take (does the cost grow with the fund?), and paths with a claim in the decade (pooled). One row per decade; rules: reference, floor 0 and floor 0.5 at Y 20.', '']
for sit in ('a', 'b'):
    for lv in M['levies']:
        for ru in ('ref', 'f0_Y20', 'f50_Y20'):
            rs = G.get((sit, lv, ru))
            if not rs:
                continue
            md += [f'**{sit}, {lv}, {lab(ru)}**', '', '| years | support / cost % | support / take % | cost / take % | paths with a claim |', '|---|---:|---:|---:|---:|']
            for i, d in enumerate(rs[0]['decades']):
                v = lambda k: mean([r['decades'][i][k] for r in rs])
                md.append(f"| {d['years']} | {fmt(None if v('support_share_of_cost') is None else 100 * v('support_share_of_cost'))} | {fmt(None if v('support_share_of_take') is None else 100 * v('support_share_of_take'), 2)} | "
                          f"{fmt(None if v('cost_share_of_take') is None else 100 * v('cost_share_of_take'), 2)} | {sum(r['decades'][i]['paths_with_claim'] for r in rs)} |")
            md.append('')
md += ['## Checks', '', f"Largest gap of grant + claim + fund-paid against the cost over all {len(R)} jobs: {max(r['max_identity_gap'] for r in R):.3e}.", '',
       'Limits: the grant and the claim are recorded and not netted from M1; the cost rule stays basis points of assets, so the variant that scales the cost with take or GDP is not run (it needs a lever); refunds are 313c\'s.']
open(f'{D}/tables.md', 'w').write('\n'.join(md) + '\n')
print('\n'.join(md))

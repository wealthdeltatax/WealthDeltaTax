"""310c tables: the smallest opening reserve that holds the refund promise (no unpaid refund in years 1 to 30), per case and seed, and the severity of what is left. Reads runs.jsonl and meta.json from the run's out dir."""
import sys, json
from collections import defaultdict

d = sys.argv[1] if len(sys.argv) > 1 else 'out'
rows = [json.loads(l) for l in open(f'{d}/runs.jsonl')]
meta = json.load(open(f'{d}/meta.json'))
g = defaultdict(list)
for r in rows:
    g[(r['sit'], r['adv'], r['rule'], r['levy'], r['path'] or 'fixed')].append(r)
fmt = lambda v, k='median': '-' if v is None else f'{v[k]:.2f}'
out = [f"# 310c: the refund promise as a constraint\n\nrun commit {meta['commit']}, brief 310c, paths {meta['paths']} per seed, seeds {meta['seeds']}, grid {meta['grid']} % of year-1 GDP, years 1 to {meta['years']}.\n",
       "Smallest opening reserve (% of year-1 GDP) with no unpaid refund in years 1 to 30: per seed, and pooled (the largest of the seeds; `none` = no grid point holds in some seed).\n",
       '| sit | scenario | cost rule | levy | path | per seed | pooled | seed % of year-1 net take (median, at pooled) | residual at the last point tried: paths with a refund unpaid | cost unpaid paths | political paths |', '|---|---|---|---|---|---|---|---|---|---|---|']
sev = ['\n## Severity of the residual failures (failing paths only; median / max over those paths; last grid point tried, worst seed)\n', '| sit | scenario | cost rule | levy | path | seed % GDP | refund total % GDP | refund peak % GDP | refund peak share due % | refund run years | cost total % GDP | cost peak % GDP | cost run years |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
for k in sorted(g):
    rs = sorted(g[k], key=lambda r: r['seed'])
    per = [r['holds_at'] for r in rs]
    pooled = 'none' if any(p is None for p in per) else f'{max(per):g}'
    last = [r['points'][-1] for r in rs]
    worst = max(last, key=lambda p: (p['refund_fail_30'], p['cost_fail']))
    top = max((p for r in rs for p in r['points'] if p['pct'] == (max(per) if pooled != 'none' else rs[0]['points'][-1]['pct'])), key=lambda p: p['refund_fail_30'], default=worst)
    out.append(f"| {k[0]} | {k[1]} | {k[2]} | {k[3]} | {k[4]} | {', '.join('none' if p is None else f'{p:g}' for p in per)} | {pooled} | {fmt(top['seed_pct_take'])} | {sum(p['refund_fail_30'] for p in last)} of {sum(p['n'] for p in last)} | {sum(p['cost_fail'] for p in last)} | {sum(p['political'] for p in last)} |")
    s = worst['severity']
    sev.append(f"| {k[0]} | {k[1]} | {k[2]} | {k[3]} | {k[4]} | {worst['pct']:g} | " + ' | '.join(f"{fmt(s[n])} / {fmt(s[n], 'max')}" for n in ('refund_total', 'refund_peak', 'refund_share', 'refund_run', 'cost_total', 'cost_peak', 'cost_run')) + ' |')
open(f'{d}/tables.md', 'w').write('\n'.join(out + sev) + '\n')
print('\n'.join(out + sev))

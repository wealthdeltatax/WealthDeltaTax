"""286c stage-2 tables: reads cells2.jsonl and grid2.json of `run.py stage2` from OUT; writes OUT/cells2.csv (one row per cell, three seeds pooled) and OUT/tables2.md.
Run: python -I results/286c-effective-rate-frontier/tables2.py OUT
Pooled success is the mean over the seeds (equal paths each), Wilson 95% on the pooled paths; the per-seed successes are kept. Years are the mean of the per-seed medians (and of the per-seed 75th percentiles over all paths); a share is the mean of the per-seed shares."""
import sys, os, json
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
Z = 1.959963984540054
G = json.load(open(f'{OUT}/grid2.json')) if os.path.exists(f'{OUT}/grid2.json') else {}
R = [json.loads(l) for l in open(f'{OUT}/cells2.jsonl')]
ERR = [r for r in R if r.get('error')]
rows = {}
for r in R:
    if not r.get('error'):
        rows.setdefault((r['sit'], r['ratio'], r['levy'], r['p2'], r['target_M2'], r['x']), []).append(r)


def wilson(p, n):
    d = 1 + Z * Z / n
    c, h = (p + Z * Z / (2 * n)) / d, Z * np.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return c - h, c + h


def mean(rs, k):
    v = [r[k] for r in rs if r.get(k) is not None]
    return float(np.mean(v)) if v else None


F = ('success', 'fund_failure', 'nine_never', 'six_never', 'six_done_nine_never', 'years_six_median', 'years_nine_median', 'years_nine_p75_all', 'years_nine_p10', 'years_nine_p90', 'M2_short', 'M2b_short', 'M2_D8_9', 'M2_D10', 'median_payer_p50', 'levy_net_mean_pct_gdp', 'growth_pct')
OUTR = []
for k, rs in sorted(rows.items(), key=lambda kv: (kv[0][0], kv[0][1], kv[0][2], kv[0][3], kv[0][4], kv[0][5])):
    d = dict(sit=k[0], ratio=k[1], levy=k[2], p2=k[3], target_M2=k[4], x=k[5], lam=rs[0]['lam'], seeds=len(rs), paths=sum(r['n_paths'] for r in rs))
    for q in F:
        d[q] = mean(rs, q)
    d['success_by_seed'] = ' '.join(f"{r['success']:.3f}" for r in sorted(rs, key=lambda r: r['seed']))
    d['success_lo'], d['success_hi'] = wilson(d['success'], d['paths'])
    OUTR.append(d)
C = sorted({q for d in OUTR for q in d})
open(f'{OUT}/cells2.csv', 'w').write(','.join(C) + '\n' + '\n'.join(','.join('' if d.get(q) is None else str(d.get(q)) for q in C) for d in OUTR) + '\n')
f = lambda v, n=2: '' if v is None else f'{v:.{n}f}'
L = ['# 286c stage 2 (1,000 paths by three seeds, cells nearest the 75% line)', '', f"Run record: commit {G.get('commit', '?')}, seeds {G.get('seeds')}, {G.get('cells', len(R))} runs ({len(ERR)} with an error), wall {G.get('wall_s', '?')} s. Input: {G.get('stage1_input')}. Success pooled over the three seeds (Wilson 95%); years are means of per-seed medians.", '',
     '| sit | ratio | levy | phase two | M2 | x | success (95%) | by seed | fund fail | nine median yr | nine p75 all | nine never | six never | median payer | M2 D10 |', '|---|---:|---|---|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---:|']
for d in OUTR:
    L.append(f"| {d['sit']} | {d['ratio']} | {d['levy']} | {d['p2']} | {d['target_M2']} | {d['x']:g} | {f(d['success'], 3)} ({f(d['success_lo'], 3)}-{f(d['success_hi'], 3)}) | {d['success_by_seed']} | {f(d['fund_failure'], 3)} | {f(d['years_nine_median'], 1)} | {f(d['years_nine_p75_all'], 1)} | {f(d['nine_never'], 2)} | {f(d['six_never'], 2)} | {f(d['median_payer_p50'], 2)} | {f(d['M2_D10'], 2)} |")
if ERR:
    L += ['', '## Runs that raised an error', ''] + [f"- {r['sit']} {r['ratio']} {r['levy']} {r['p2']} M2 {r['target_M2']} x {r['x']:g} seed {r['seed']}: {r['error'][:100]}" for r in ERR[:40]]
open(f'{OUT}/tables2.md', 'w').write('\n'.join(L) + '\n')
print(f'tables2: {len(OUTR)} cells from {len(R)} runs, {len(ERR)} errors')

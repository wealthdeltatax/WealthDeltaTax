"""294c S4: the break probe on the arm's own check. Reads cells_probe.jsonl and grid_probe.json from OUT, writes OUT/tables4.md and OUT/probe4.csv.
Run: python -I results/294c-relaxed-cap/tables4.py OUT"""
import sys, json, csv
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out4'
rows = sorted((json.loads(l) for l in open(f'{OUT}/cells_probe.jsonl')), key=lambda r: (r['sit'], r['tag'], r['tau_m']))
G = json.load(open(f'{OUT}/grid_probe.json'))
f = lambda v: '' if v is None else f'{v:.3f}'
L = ['# 294c S4: the break probe on the arm as on main', '', f"Commit {G['commit']}, {G['cells']} cells, {G['paths'][1]} paths, x {G['x']}, {G['arm_check']}.", '',
     '| sit | shape | tau_m | ran | M2 | political failure | error |', '|---|---|---:|---|---:|---:|---|']
for r in rows:
    L.append(f"| {r['sit']} | {r['tag']} | {r['tau_m']:g} | {'no' if r.get('error') else 'yes'} | {f(r.get('M2_short'))} | {f(r.get('political_failure'))} | {str(r.get('error') or '')[:90]} |")
open(f'{OUT}/tables4.md', 'w').write('\n'.join(L) + '\n')
cols = sorted({c for r in rows for c in r if not isinstance(r[c], (list, dict))})
with open(f'{OUT}/probe4.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, cols, extrasaction='ignore')
    w.writeheader(); w.writerows(rows)
print('\n'.join(L))

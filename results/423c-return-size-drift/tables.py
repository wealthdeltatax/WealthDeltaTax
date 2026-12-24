"""423c: the bisect table from out/summary.json (run.py) to out/tables.md. Reads committed or downloaded output only; runs no model.
Usage:  python -I results/423c-return-size-drift/tables.py out"""
import sys, json, os

d = sys.argv[1] if len(sys.argv) > 1 else 'out'
rows = json.load(open(f'{d}/summary.json'))
order = []
for r in rows:
    if r['sha'] not in order:
        order.append(r['sha'])


def get(sha, v, sit):
    for r in rows:
        if r['sha'] == sha and r['variant'] == v and r['situation'] == sit:
            return r
    return None


def br(r):
    return None if r is None or r.get('returncode') else r['axes']['paths_with_breach']


def f1(x):
    return '-' if x is None else f'{100 * x:.1f}'


def flips(sha, prev, v='401', sit='a'):
    a, b = get(sha, v, sit), get(prev, v, sit) if prev else None
    if a is None or b is None or a.get('returncode') or b.get('returncode'):
        return '-'
    A, B = set(a['breach_paths']), set(b['breach_paths'])
    return f'+{len(A - B)} / -{len(B - A)}'


out = ['# 423c: the fixed-return cell by commit', '',
       'Unreactive council, x 10, levy N1, 300 years, seed 20261118. Breach is the share of paths in breach (382c rule). Variant 401 is 401c\'s `off` cell, 413 is 413c\'s. `flips` are the paths that entered / left the breach set against the previous row (401, situation a). Oldest first.', '',
       '| commit | date | subject | a breach % (401) | b breach % (401) | a breach % (413) | a fund P50 yr 100 (% GDP) | flips a |', '|---|---|---|---|---|---|---|---|']
prev = None
for sha in order:
    a = get(sha, '401', 'a')
    s = a['subject'] if a else next(r['subject'] for r in rows if r['sha'] == sha)
    dt = a['date'] if a else next(r['date'] for r in rows if r['sha'] == sha)
    fund = '-' if a is None or a.get('returncode') else f"{a['fund_pct_gdp']['100'][1]:,.0f}"
    out.append(f"| {sha[:8]} | {dt} | {s[:60].replace('|', '/')} | {f1(br(a))} | {f1(br(get(sha, '401', 'b')))} | {f1(br(get(sha, '413', 'a')))} | {fund} | {flips(sha, prev)} |")
    prev = sha
bad = [f"{r['sha'][:8]} {r['variant']} {r['situation']}" for r in rows if r.get('returncode')]
out += ['', '**Cells that failed:** ' + (', '.join(bad) if bad else 'none'), '']
skipped = sorted({(r['sha'][:8], p) for r in rows if not r.get('returncode') for p in r.get('patches_skipped', [])})
out += ['**Patches skipped (target absent in that tree):** ' + (', '.join(f'{s} {p}' for s, p in skipped) if skipped else 'none'), '']

# the first commit at which the 401 cell in a leaves the base value
base = order[0]
b0 = get(base, '401', 'a')
first = None
if b0 and not b0.get('returncode'):
    for sha in order[1:]:
        x = get(sha, '401', 'a')
        if x and not x.get('returncode') and x['breach_paths'] != b0['breach_paths']:
            first = sha
            break
out.append('## First commit where the breach set moves from the base row')
if first is None:
    out += ['', 'No commit in the list changes the breach set of the 401 cell in situation a (or the base cell failed).']
else:
    par = order[order.index(first) - 1]
    out += ['', f'First row whose breach set differs from {base[:8]}: **{first[:8]}** (parent in the list: {par[:8]}).', '']
    for sit in ('a', 'b'):
        rr = [get(x, '401', sit) for x in (base, par, first)]
        if any(r is None or r.get('returncode') for r in rr):
            continue
        out += [f'Situation {sit} (401), the three failure axes, shares of all paths (the severity and the persistence buckets each add up to the breach share):', '', f'| axis | bucket | {base[:8]} | {par[:8]} | {first[:8]} |', '|---|---|---|---|---|']
        out.append(f"| breach | paths with breach | {f1(rr[0]['axes']['paths_with_breach'])} | {f1(rr[1]['axes']['paths_with_breach'])} | {f1(rr[2]['axes']['paths_with_breach'])} |")
        for axn in ('severity', 'persistence', 'runway'):
            for k in rr[0]['axes'][axn]:
                out.append(f"| {axn} | {k} | " + ' | '.join(f1(r['axes'][axn][k]) for r in rr) + ' |')
        out.append('')
open(f'{d}/tables.md', 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))

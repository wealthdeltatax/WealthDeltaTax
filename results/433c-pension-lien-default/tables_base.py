"""433c S4: tables from `out/` (cells.csv, meta.json written by base.py). Usage: python -I results/433c-pension-lien-default/tables_base.py out   -> out/tables.md.
The base restated: breach, fund at year 100, receipts, the assessment and the lien ledger, years to six and nine, at the three lien settings (off: 421c's world; net: the default since 433c; gross: the assessment reads the gross pension), with the unreactive and the proactive council (base control, lag 1), situations a and b, x 10 and x 34, three seeds (mean over the seeds; the range of the breach share beside it)."""
import sys, csv, json
from pathlib import Path

import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else 'out')
R = list(csv.DictReader(open(OUT / 'cells.csv')))
M = json.load(open(OUT / 'meta.json'))
CELLS = [r for r in R if r['kind'] == 'cell']
NEUT = [r for r in R if r['kind'] == 'neutral']
LIEN = ('off', 'net', 'gross')
f = lambda r, k: float(r[k]) if r.get(k, '') != '' else float('nan')


def pick(sit, x, council, lien):
    return [r for r in CELLS if r['sit'] == sit and float(r['x']) == x and r['council'] == council and r['lien'] == lien]


def mean(rows, k):
    v = [f(r, k) for r in rows]
    return float(np.nanmean(v)) if v and not all(np.isnan(v)) else float('nan')


def n1(x, d=1):
    return 'n/a' if x != x else f'{x:,.{d}f}'


L = ['# 433c S4: the base restated with the pension-gain lien on by default', '',
     f'Run: {M["paths"]} paths, horizon {M["horizon"]}, seeds {M["seeds"]}, {M["cells"]} cells and {M["neutral"]} neutral units; smoke: {M["smoke"]}; wall {M["wall_s"]} s. Failed jobs: {len(M["failed"])}. Settings: **off** = `pension_gain_lien` off (421c\'s world), **net** = on, `lien_netting` net (the default since 433c), **gross** = on, `lien_netting` gross (the lien is collected, accrued and settled as under net, the assessment reads the gross pension).', '',
     f'**Early check (lien off must reproduce 423c and the neutral counts):** {"not applicable (smoke run)" if M["early_ok"] is None else "met" if M["early_ok"] else "NOT met"}. Got {M["early"]}; wanted {M["early_wanted"]}.', '']
cols = [('breach %', 'fail_pct', 1), ('fund y100 % GDP (p50)', 'L100_p50', 0), ('WDT receipts', 'wdt_bn', 1), ('assessed', 'assessed_bn', 1), ('collected', 'collected_bn', 1), ('lien y100 % GDP', 'lien_bal_y100_pct_gdp', 1), ('lien new', 'lien_new_bn', 1), ('lien written off', 'lien_wo_bn', 2),
        ('years to six (p50)', 'six_p50', 1), ('years to nine (p50)', 'nine_p50', 1)]
for council, cname in (('off', 'unreactive council'), ('base_lag1', 'proactive council (base control, lag 1)')):
    L += [f'## {cname}', '', 'Billions of pounds a year, mean over paths, years 91 to 100, mean over the three seeds; breach is the share of paths with unmet over 1% of GDP in some year (range of the seeds beside it).', '']
    for sit in ('a', 'b'):
        for x in (10.0, 34.0):
            rows = {l: pick(sit, x, council, l) for l in LIEN}
            if not all(rows.values()):
                continue
            L += [f'### situation {sit}, x {x:g}', '', '| setting | ' + ' | '.join(c[0] for c in cols) + ' | breach range |', '|---|' + '---|' * (len(cols) + 1)]
            val = {l: [mean(rows[l], c[1]) for c in cols] for l in LIEN}
            for l in LIEN:
                br = [f(r, 'fail_pct') for r in rows[l]]
                L.append(f'| {l} | ' + ' | '.join(n1(v, c[2]) for v, c in zip(val[l], cols)) + f' | {min(br):.1f} to {max(br):.1f} |')
            for a, b in (('net', 'off'), ('gross', 'net')):
                L.append(f'| {a} - {b} | ' + ' | '.join(n1(x1 - x0, c[2]) for x0, x1, c in zip(val[b], val[a], cols)) + ' | |')
            L.append('')
L += ['## The 423c cell and the neutral counts (what moves with the default)', '',
      'The 423c cell is the unreactive x 10 cell of seed 20261118 (breach share, % of 1,000 paths); the neutral counts are the horizon study\'s unit (1,000 paths, horizon 100, scenario none, the 268c pace): political failures and fund failures. Wanted at lien off: 15.1 and 0.5; 212 and 2 (a), 184 and 0 (b).', '',
      '| cell | off | net | gross |', '|---|---|---|---|']
for sit in ('a', 'b'):
    cell = {l: [r for r in CELLS if r['sit'] == sit and float(r['x']) == 10.0 and r['council'] == 'off' and r['lien'] == l and int(r['seed']) == M['seeds'][0]] for l in LIEN}
    if all(cell.values()):
        L.append(f'| 423c cell, situation {sit} (breach %) | ' + ' | '.join(n1(f(cell[l][0], 'fail_pct')) for l in LIEN) + ' |')
for sit in ('a', 'b'):
    nn = {l: [r for r in NEUT if r['sit'] == sit and r['lien'] == l] for l in LIEN}
    if all(nn.values()):
        L.append(f'| neutral counts, situation {sit} (political / fund failures) | ' + ' | '.join(f'{int(f(nn[l][0], "political_failures"))} / {int(f(nn[l][0], "fund_failures"))}' for l in LIEN) + ' |')
L += ['', '## Gross against net: how much more the gross reading collects, and whether the ordering survives', '',
      'Receipts and the assessment, gross less net, mean over the cells (billions a year, years 91 to 100); the ordering is checked on the proactive against the unreactive council (breach share lower or equal in how many cells; the largest gap in the median years to six).', '',
      '| setting | WDT receipts, gross - net (all cells) | assessed, gross - net | cells with proactive breach <= unreactive | cells | largest |six_p50 proactive - unreactive| (years) |', '|---|---|---|---|---|---|']
d_w, d_a = [], []
for sit in ('a', 'b'):
    for x in (10.0, 34.0):
        for c in ('off', 'base_lag1'):
            g, n = pick(sit, x, c, 'gross'), pick(sit, x, c, 'net')
            if g and n:
                d_w.append(mean(g, 'wdt_bn') - mean(n, 'wdt_bn'))
                d_a.append(mean(g, 'assessed_bn') - mean(n, 'assessed_bn'))
for l in LIEN:
    ok = tot = 0
    gap = 0.0
    for sit in ('a', 'b'):
        for x in (10.0, 34.0):
            u, p = pick(sit, x, 'off', l), pick(sit, x, 'base_lag1', l)
            if u and p:
                tot += 1
                ok += int(mean(p, 'fail_pct') <= mean(u, 'fail_pct') + 1e-9)
                gap = max(gap, abs(mean(p, 'six_p50') - mean(u, 'six_p50')))
    L.append(f'| {l} | {n1(float(np.nanmean(d_w)) if d_w else float("nan"), 1) if l == "gross" else ""} | {n1(float(np.nanmean(d_a)) if d_a else float("nan"), 1) if l == "gross" else ""} | {ok} | {tot} | {gap:.1f} |')
L += ['', 'No default change and no recommendation: `lien_netting` is a council decision (author, 2026-12-16); gross is an upper bound on receipts.', '']
(OUT / 'tables.md').write_text('\n'.join(L) + '\n')
print(f'wrote {OUT / "tables.md"}')

"""435c S2: tables from `out/` (cells.csv, meta.json written by run.py). Usage: python -I results/435c-carries-the-nine/tables.py out   -> out/tables.md.
Viability is stated two ways and never merged: V1, the model's own breach (any year: it includes late-horizon breaches in years 101 to 300; `fail100_pct` is the same by year 100) (the share of paths with unmet replacement above 0.01% of GDP in some year (`BREACH` = 0.01 in `results/364c-proactive-council/run.py`, percent of GDP), `fail_pct`) at or below 5%; V2, the combined-funding condition T + (r - g) L >= D in at least 95% of paths at the
year Y (100, 200, 300), and V3 the fund-free condition T >= D likewise. A boundary is the smallest value on the grid that meets it and holds on every larger grid value; 'none' when it is not met on the grid, 'all' when it is met at the first value.
Means over the seeds; the range of the seeds is in brackets where the table says so."""
import sys, csv, json
from pathlib import Path
import numpy as np

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else 'out')
R = list(csv.DictReader(open(OUT / 'cells.csv')))
M = json.load(open(OUT / 'meta.json'))
f = lambda r, k: float(r[k]) if r.get(k, '') != '' else float('nan')
G = [r for r in R if r['kind'] == 'g']
RR = [r for r in R if r['kind'] == 'r']
RN = [r for r in R if r['kind'] == 'rn']
YEARS = (100, 200, 300)
GR = (100 * 0.015704)
mean = lambda rows, k: float(np.nanmean([f(r, k) for r in rows])) if rows else float('nan')
rng = lambda rows, k: (float(np.nanmin([f(r, k) for r in rows])), float(np.nanmax([f(r, k) for r in rows]))) if rows else (float('nan'),) * 2
n1 = lambda x, d=1: 'n/a' if x != x else f'{x:,.{d}f}'
ws = sorted({f(r, 'W') for r in G})
rets = sorted({f(r, 'ret') for r in G})
DAG = ' †'
NOTE = '† W above 3 is outside the supported range (the `raise` mode can scale a class gain below -100% at W above about 4: ledger N35, shown for the record only). Trust the growth axis to W 3 only, with the label "wealth over GDP of the order of 10^3 at year 300"; above it only the year-100 reading holds, and nothing about whether growth raises or lowers the breach. The any-year breach includes late-horizon breaches in years 101 to 300.'
rl = lambda r: 'fund-free (r = g)' if abs(r - GR) < 1e-3 else f'{r:g}%'


def sel(rows, **kw):
    return [r for r in rows if all(abs(f(r, k) - v) < 1e-9 if isinstance(v, float) else r[k] == v for k, v in kw.items())]


def boundary(vals, ok):
    """Smallest value from which `ok` holds for every larger value of the grid."""
    pairs = [(v, o) for v, o in zip(vals, ok) if o == o]
    if not pairs:
        return 'n/a'
    best = None
    for v, o in reversed(pairs):
        if not o:
            break
        best = v
    return 'none' if best is None else ('all' if best == pairs[0][0] else f'{best:g}')


L = ['# 435c S2: what carries the nine, the reverse hypotheses', '',
     f'Run: {M["paths"]} paths, horizon {M["horizon"]}, seeds {M["seeds"]}, {M["cells"]} cells and {M["early_units"]} early units; coarse: {M["coarse"]}; smoke: {M["smoke"]}; wall {M["wall_s"]} s. Failed jobs: {len(M["failed"])}.', '',
     f'**Early check (the base cell and `raise` at the own anchor equal 433c S4):** {"not applicable (smoke run)" if M["early_ok"] is None else "met" if M["early_ok"] else "NOT met: " + str(M["early_bad"])}.', '',
     'T, D and L are percent of GDP, means over paths and seeds. V1: breach share at most 5%. V2: T + (r - g) L >= D in at least 95% of paths. V3: T >= D likewise. Boundaries are on the grid (see the header of tables.py).', '']
if G:
    L += ['## 1. Wealth growth over GDP (W, points a year, `raise`) x the fund return', '']
    for sit in ('a', 'b'):
        for x in sorted({f(r, 'x') for r in G}):
            L += [f'### Situation {sit}, pace x {x:g}', '', '| fund return | W | breach any year % (V1) | breach by y100 % | cond. y100 % (V2) | y200 | y300 | no-fund y100 % (V3) | T y100 | D y100 | L y100 | years to nine p50 |', '|---|---|---|---|---|---|---|---|---|---|---|---|']
            for ret in rets:
                for w in ws:
                    rows = sel(G, sit=sit, x=x, W=w, ret=ret)
                    if rows:
                        L.append(f'| {rl(ret)} | {w:g}{DAG if w > 3 else ""} | {n1(mean(rows, "fail_pct"))} | {n1(mean(rows, "fail100_pct"))} | {n1(mean(rows, "cond_y100_pct"), 0)} | {n1(mean(rows, "cond_y200_pct"), 0)} | {n1(mean(rows, "cond_y300_pct"), 0)} | {n1(mean(rows, "cond_nofund_y100_pct"), 0)} | {n1(mean(rows, "T_y100"))} | {n1(mean(rows, "D_y100"))} | {n1(mean(rows, "L_y100"), 0)} | {n1(mean(rows, "nine_p50"), 0)} |')
            L += [NOTE, '']
    L += ['## 2. Boundary growth W* (smallest W on the grid, points over GDP, from which the test holds)', '', '| situation | pace | fund return | V1 breach any year | V1 breach by y100 | V2 y100 | V2 y200 | V2 y300 | V3 y100 | V3 y300 |', '|---|---|---|---|---|---|---|---|---|---|']
    for sit in ('a', 'b'):
        for x in sorted({f(r, 'x') for r in G}):
            for ret in rets:
                rows = {w: sel(G, sit=sit, x=x, W=w, ret=ret) for w in ws}
                b = lambda k, t, inv=False: boundary(ws, [((mean(rows[w], k) <= t) if inv else (mean(rows[w], k) >= t)) if rows[w] else float('nan') for w in ws])
                L.append(f'| {sit} | {x:g} | {rl(ret)} | {b("fail_pct", 5.0, True)} | {b("fail100_pct", 5.0, True)} | {b("cond_y100_pct", 95.0)} | {b("cond_y200_pct", 95.0)} | {b("cond_y300_pct", 95.0)} | {b("cond_nofund_y100_pct", 95.0)} | {b("cond_nofund_y300_pct", 95.0)} |')
    L += ['', NOTE + ' A boundary W* above 3 is therefore a year-100 reading only.', '']
if RR:
    L += ['## 3. The required-tax cut R (410c channel, ramp 20 years, at the situation\'s own wealth growth and the fund mean 4.74%)', '']
    for sit in ('a', 'b'):
        L += [f'### Situation {sit}', '', '| pace | R % | breach any year % (V1) | breach by y100 % | D y100 | T y100 | no-fund y100 % (V3) | no-fund y300 % | cond. y100 % (V2) | years to six p50 | years to nine p50 |', '|---|---|---|---|---|---|---|---|---|---|---|']
        for x in sorted({f(r, 'x') for r in RR}):
            for Rv in sorted({f(r, 'R') for r in RR}):
                rows = sel(RR, sit=sit, x=x, R=Rv)
                if rows:
                    L.append(f'| {x:g} | {Rv:g} | {n1(mean(rows, "fail_pct"))} | {n1(mean(rows, "fail100_pct"))} | {n1(mean(rows, "D_y100"))} | {n1(mean(rows, "T_y100"))} | {n1(mean(rows, "cond_nofund_y100_pct"), 0)} | {n1(mean(rows, "cond_nofund_y300_pct"), 0)} | {n1(mean(rows, "cond_y100_pct"), 0)} | {n1(mean(rows, "six_p50"))} | {n1(mean(rows, "nine_p50"))} |')
        L.append('')
    L += ['### Boundary R* (smallest R on the grid, percent of D, from which the test holds)', '', '| situation | pace | V1 breach any year | V1 breach by y100 | V3 y100 | V3 y300 |', '|---|---|---|---|---|---|']
    for sit in ('a', 'b'):
        for x in sorted({f(r, 'x') for r in RR}):
            rv = sorted({f(r, 'R') for r in RR})
            rows = {v: sel(RR, sit=sit, x=x, R=v) for v in rv}
            b = lambda k, t, inv=False: boundary(rv, [((mean(rows[v], k) <= t) if inv else (mean(rows[v], k) >= t)) if rows[v] else float('nan') for v in rv])
            L.append(f'| {sit} | {x:g} | {b("fail_pct", 5.0, True)} | {b("fail100_pct", 5.0, True)} | {b("cond_nofund_y100_pct", 95.0)} | {b("cond_nofund_y300_pct", 95.0)} |')
    L.append('')
if RN:
    L += ['### Ramp length (R 25, x 34): N 10, 20, 30', '', '| situation | N | breach any year % | breach by y100 % | no-fund y100 % | D y100 |', '|---|---|---|---|---|---|']
    for sit in ('a', 'b'):
        for n in (10, 20, 30):
            rows = sel(RN, sit=sit, ramp=float(n)) if n != 20 else sel(RR, sit=sit, x=34.0, R=25.0)
            if rows:
                L.append(f'| {sit} | {n} | {n1(mean(rows, "fail_pct"))} | {n1(mean(rows, "fail100_pct"))} | {n1(mean(rows, "cond_nofund_y100_pct"), 0)} | {n1(mean(rows, "D_y100"))} |')
    L.append('')
(OUT / 'tables.md').write_text('\n'.join(L) + '\n', encoding='utf-8')
print(f'wrote {OUT / "tables.md"}')

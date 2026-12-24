"""415c: the tables of run 10 from the parts' rows.csv.   python -I results/415c-run10/tables.py OUT_MD DIR [DIR ...]   (each DIR has rows.csv; P2's folder may be among them)
A cell is one arm, situation, pace and setting; its numbers are the mean over its seeds of a row's value, with the range over the seeds beside the breach share. a and b are never pooled. Medians are medians of one seed's paths averaged over the seeds. A share is a share of paths."""
import csv, sys, math
from pathlib import Path
out, dirs = sys.argv[1], sys.argv[2:]
rows = []


def num(k, v):
    if k in ('arm', 'sit', 'levy', 'thr', 'req', 'rows'):
        return v
    if v in ('True', 'False'):
        return 1.0 if v == 'True' else 0.0
    try:
        return float(v)
    except ValueError:
        return v


for d in dirs:
    for r in csv.DictReader(open(Path(d) / 'rows.csv')):
        rows.append({k: num(k, v) for k, v in r.items() if v != '' or k in ('arm', 'sit', 'levy')})
SEEDS3 = {20261118.0, 20261125.0, 20261201.0}


def sel(arm, **kw):
    return [r for r in rows if r['arm'] == arm and all(r.get(k) == v for k, v in kw.items())]


def cell(rs, col):
    v = [r[col] for r in rs if col in r and r[col] == r[col]]
    return (sum(v) / len(v), min(v), max(v), len(v)) if v else (float('nan'),) * 3 + (0,)


def f(x, d=1):
    return '' if x != x else f'{x:.{d}f}'


def fr(c, d=1):
    m, lo, hi, n = c
    return 'n/a' if n == 0 else f'{m:.{d}f}' if n == 1 else f'{m:.{d}f} ({lo:.{d}f} to {hi:.{d}f})'


def table(head, body):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(c) for c in r) + ' |' for r in body]


L = ['# Run 10: tables (415c)', '', f'{len(rows)} rows from {len(dirs)} folders. Breach is the share of paths with a fund shortfall above the 364c threshold (`fail_pct`); six and nine are the median year (a path that never finishes counts as 301); never is the share of paths that never finish; the fund is the median multiple of GDP (and of the assumed asset base) at the year named. Seeds: the range in brackets.', '']
paces = sorted({r['x'] for r in rows if r['arm'] in ('U', 'C')})
for sit in 'ab':
    L += [f'## Pace axis, situation {sit}: unreactive (U) and the proactive council lag 1 (C)', '']
    body = []
    for x in paces:
        for arm in ('U', 'C'):
            rs = sel(arm, sit=sit, x=x)
            if rs:
                body.append([arm, f'{x:g}', fr(cell(rs, 'fail_pct')), f(cell(rs, 'six_p50')[0], 0), f(cell(rs, 'nine_p50')[0], 0), f(cell(rs, 'six_never_pct')[0]), f(cell(rs, 'nine_never_pct')[0]), f(cell(rs, 'fund_pct_gdp_p50_y100')[0], 0), f(cell(rs, 'fund_pct_gdp_p50_y200')[0], 0), f(cell(rs, 'fund_pct_gdp_p50_y300')[0], 0), f(cell(rs, 'fund_pct_base_p50_y100')[0]), f(cell(rs, 'six_kept_pct_y100')[0]), f(cell(rs, 'nine_kept_pct_y200')[0]), f(cell(rs, 'unpaid_refund_paths_pct')[0], 2), f(cell(rs, 'backstop_paths_pct')[0], 2)])
    L += table(['arm', 'x', 'breach %', 'six p50', 'nine p50', 'six never %', 'nine never %', 'fund % GDP y100', 'y200', 'y300', 'fund % base y100', 'six kept % y100', 'nine kept % y200', 'unpaid refund paths %', 'backstop paths %'], body) + ['']
for sit in 'ab':
    L += [f'## The grid cases (G, one seed, 10,000 paths pooled from ten chunks), situation {sit}', '']
    body = []
    for x in sorted({r['x'] for r in rows if r['arm'] == 'G'}):
        line = [f'{x:g}']
        for lev in ('N1', 'N2', 'N3', 'constant'):
            rs = sel('G', sit=sit, x=x, levy=lev)
            line.append(f(cell(rs, 'fail_pct')[0]) + f' ({len(rs)})' if rs else '')
        body.append(line)
    L += table(['x', 'breach % N1', 'N2', 'N3', 'constant'], body) + ['']
for arm, name, keys in (('L', 'lien gross against the default net (C), 433c', ()), ('T', 'threshold index asset against gdp_pc (C), 424c', ()), ('R', 'required-tax cut R (410c) against R 0 (C)', ('req',)), ('Z', 'size-dependent return z (413c) against the fixed return (C)', ('z',)), ('K', 'corporate coupling (411c): with_retirement against its fixed twin', ('coupled',))):
    L += [f'## {name}', '']
    body = []
    for sit in 'ab':
        for x in sorted({r['x'] for r in rows if r['arm'] == arm and r['sit'] == sit}):
            rs = sel(arm, sit=sit, x=x)
            settings = sorted({tuple(r.get(k, '') for k in keys) for r in rs})
            for st in settings:
                sub = [r for r in rs if tuple(r.get(k, '') for k in keys) == st]
                if arm == 'K':
                    ref = sel('K', sit=sit, x=x, coupled=0.0)
                    if st == (0.0,):
                        continue
                else:
                    ref = sel('C', sit=sit, x=x)
                for lab, c in (('breach %', 'fail_pct'), ('six p50', 'six_p50'), ('nine never %', 'nine_never_pct'), ('fund % GDP y100', 'fund_pct_gdp_p50_y100')):
                    pass
                d = lambda c: cell(sub, c)[0] - cell(ref, c)[0]
                body.append([sit, f'{x:g}', ','.join(str(s) for s in st) or 'gross' if arm != 'L' and arm != 'T' else '', fr(cell(sub, 'fail_pct')), f(cell(ref, 'fail_pct')[0]), f(d('fail_pct')), f(cell(sub, 'six_p50')[0], 0), f(d('six_p50'), 0), f(cell(sub, 'nine_never_pct')[0]), f(d('nine_never_pct')), f(cell(sub, 'fund_pct_gdp_p50_y100')[0], 0), f(100 * d('fund_pct_gdp_p50_y100') / cell(ref, 'fund_pct_gdp_p50_y100')[0] if cell(ref, 'fund_pct_gdp_p50_y100')[0] else float('nan'), 1)])
    L += table(['sit', 'x', 'setting', 'breach %', 'reference breach %', 'd breach (pp)', 'six p50', 'd six (y)', 'nine never %', 'd nine never (pp)', 'fund % GDP y100', 'd fund (%)'], body) + ['']
L += ['## Growth by fund return (W), proactive council: breach % by return (columns) and growth (rows)', '']
for sit in 'ab':
    for x in sorted({r['x'] for r in rows if r['arm'] == 'W' and r['sit'] == sit}):
        rets = sorted({r['R'] for r in rows if r['arm'] == 'W'})
        body = []
        for w in sorted({r['W'] for r in rows if r['arm'] == 'W' and r['sit'] == sit}):
            body.append([f'{w:g}'] + [f(cell(sel('W', sit=sit, x=x, W=w, R=rr), 'fail_pct')[0]) for rr in rets])
        L += [f'Situation {sit}, x {x:g}', ''] + table(['W (%) \\ R (%)'] + [f'{rr:g}' for rr in rets], body) + ['']
L += ['## Two-phase council (P1 coarse: 2 seeds, 500 paths; P2: 3 seeds, 1,000 paths)', '']
body = []
for arm in ('P1', 'P2'):
    keys = sorted({(r['sit'], r['x'], r['p2_f'], r['p2_year']) for r in rows if r['arm'] == arm})
    for k in keys:
        rs = sel(arm, sit=k[0], x=k[1], p2_f=k[2], p2_year=k[3])
        ref = sel('C', sit=k[0], x=k[1])
        body.append([arm, k[0], f'{k[1]:g}', f'{k[2]:g}', f'{k[3]:g}', fr(cell(rs, 'fail_pct')), f(cell(ref, 'fail_pct')[0]), f(cell(rs, 'six_p50')[0], 0), f(cell(ref, 'six_p50')[0], 0), f(cell(rs, 'nine_never_pct')[0]), f(cell(rs, 'fund_pct_gdp_p50_y100')[0], 0), f(cell(ref, 'fund_pct_gdp_p50_y100')[0], 0)])
L += table(['arm', 'sit', 'fast x', 'p2_f', 'switch year', 'breach %', 'C breach %', 'six p50', 'C six p50', 'nine never %', 'fund % GDP y100', 'C fund y100'], body) + ['']
L += ['## The combined-funding condition (arm C and U): share of paths with T + pF >= D, by window; T is the net flow less costs and backstop repayments (reserve additions not netted), p1 = r - g, p2 = r (window means)', '']
body = []
for arm in ('U', 'C'):
    for sit in 'ab':
        for x in (10.0, 30.0, 100.0):
            rs = sel(arm, sit=sit, x=x)
            if not rs:
                continue
            body.append([arm, sit, f'{x:g}'] + [f(cell(rs, f'cf_{p}_ok_pct_w{lo}_{hi}')[0], 0) for p in ('p1', 'p2') for lo, hi in ((1, 20), (21, 50), (51, 100), (101, 200), (201, 300))])
L += table(['arm', 'sit', 'x'] + [f'{p} w{lo}-{hi}' for p in ('p1', 'p2') for lo, hi in ((1, 20), (21, 50), (51, 100), (101, 200), (201, 300))], body) + ['']
body = []
for arm in ('U', 'C'):
    for sit in 'ab':
        for x in (10.0, 30.0, 100.0):
            rs = sel(arm, sit=sit, x=x)
            for lo, hi in ((21, 50), (101, 200)):
                if rs:
                    body.append([arm, sit, f'{x:g}', f'{lo}-{hi}'] + [f(cell(rs, f'cf_{k}_w{lo}_{hi}')[0]) for k in ('T0_pct_gdp_p50', 'T1_pct_gdp_p50', 'p1_pF_pct_gdp_p50', 'D_pct_gdp_p50', 'F_pct_gdp_p50', 'p1_breakeven_F_pct_gdp_p50')] + [f(cell(rs, f'cf_p1_fund_ge_breakeven_pct_w{lo}_{hi}')[0], 0)])
L += table(['arm', 'sit', 'x', 'window', 'T0 % GDP', 'T1 % GDP', 'p1 F % GDP', 'D % GDP', 'F % GDP', 'break-even F % GDP', 'paths with F >= break-even %'], body) + ['']
L += ['## Payer households share (the extract; one number a path), arms U and C', '']
body = []
for arm in ('U', 'C'):
    for sit in 'ab':
        for x in (10.0, 30.0, 100.0):
            rs = sel(arm, sit=sit, x=x)
            if rs and 'payers_d1_mean' in rs[0]:
                body.append([arm, sit, f'{x:g}', fr(cell(rs, 'payers_d1_mean'), 3)])
L += table(['arm', 'sit', 'x', 'payer households share'], body) + ['']
L += ['## Seed spread of the breach share, arm C (range over three seeds, points)', '']
body = []
for sit in 'ab':
    for x in paces:
        rs = sel('C', sit=sit, x=x)
        c = cell(rs, 'fail_pct')
        if rs:
            body.append([sit, f'{x:g}', f(c[0]), f(c[2] - c[1])])
L += table(['sit', 'x', 'mean breach %', 'seed range (pp)'], body) + ['']
Path(out).write_text('\n'.join(L), encoding='utf-8')
print(f'wrote {out}: {len(L)} lines')

"""295c tables: reads OUT/units.json and OUT/*.npz (written by results/295c-horizon/run.py), writes OUT/tables.md and OUT/summary.json. Usage: python -I results/295c-horizon/tables.py OUT"""
import sys, json
import numpy as np

OUT = sys.argv[1]
U = {u['name']: u for u in json.load(open(f'{OUT}/units.json'))}
Z = {}


def z(name):
    if name not in Z:
        Z[name] = dict(np.load(f'{OUT}/{name}.npz'))
    return Z[name]


def ok(name):
    return name in U and U[name]['status'] == 'ok'


YEARS = (100, 150, 200, 250, 300)
SC = ('none', 'A1', 'A2', 'A3', 'A4')
S = {'checks': {}}
L = [f'# 295c tables (run output in {OUT}; every figure carries brief 295c and the run id of the commit that wrote it)', '']
bad = [u for u in U.values() if u['status'] != 'ok']
if bad:
    L += ['## UNITS THAT FAILED', ''] + [f"- {u['name']}: {u['traceback'].strip().splitlines()[-1]}" for u in bad] + ['']
    S['failed'] = {u['name']: u['traceback'] for u in bad}

L += ['## 0. Where the 300-year runs stop (the household arm\'s I1 check; ladder units: 50 paths, situation a, scenario none)', '', '| unit | horizon | status | year | family-value failing lines | pension failing lines | abs diff / tolerance (family) | pension abs diff | largest pension |', '|---|---:|---|---:|---:|---:|---|---:|---:|']
for u in U.values():
    if u['name'].startswith(('ladder_', 'scale_300_50', 'study_a_300_none')):
        d = u.get('diag') or {}
        L.append(f"| {u['name']} | {u['horizon']} | {u['status']} | {d.get('year', '')} | {d.get('family_fail_lines', '')} | {d.get('pension_fail_lines', '')} | {d.get('abs_diff', '')} / {d.get('tol', '')} | {d.get('pen_abs_diff', '')} | {d.get('max_pension', '')} |")
L.append('')
L += ['## 1. Neutral check: horizon 100 through the option against 268c (first 1,000 paths, x_used, scenario none)', '', '| situation | x | political failures | stored | fund failures | stored | differences |', '|---|---:|---:|---:|---:|---:|---:|']
for sit in 'ab':
    u = U.get(f'neutral_{sit}')
    if u and u['status'] == 'ok':
        L.append(f"| {sit} | {u['x']} | {1000 - u['political_ok']} | {u['expected']['political_failures']} | {u['fund_failures']} | {u['expected']['fund_failures']} | {u['differences']} |")
        S['checks'][sit] = dict(differences=u['differences'])
L.append('')


def same(a, b):
    return bool(np.array_equal(a, b, equal_nan=True)), float(np.nanmax(np.abs(a - b))) if a.size else 0.0


L += ['## 2. The first 90 years of the 300-year run against the 100-year run (200 paths, scenario none, decade values at years 10 to 90)', '', '| situation | measure | equal | largest difference |', '|---|---|---|---:|']
for sit in 'ab':
    n1, n3 = f'study_{sit}_100_none', f'study_{sit}_300_none'
    if not (ok(n1) and ok(n3)):
        continue
    A, B = z(n1), z(n3)
    for k in ('L_pct_gdp', 'L_over_Lstar', 'replaced_six', 'replaced_nine', 'D_pct_gdp', 'receipts_pct_gdp'):
        e, d = same(A[k][:9], B[k][:9])
        L.append(f'| {sit} | {k} | {e} | {d:.3g} |')
        S['checks'].setdefault(f'equal_{sit}', {})[k] = e
    for k in ('calendar_year_six', 'calendar_year_nine'):
        a, b = A[k], B[k]
        early = np.isfinite(a) & (a <= 99)
        e = bool(np.array_equal(a[early], b[early]))
        extra = int((np.isfinite(b) & (b <= 99) & ~np.isfinite(a)).sum())
        L.append(f'| {sit} | {k}, paths done by year 99 in the 100-year run (n={int(early.sum())}) | {e} | extra finishers in the 300-year run by year 99: {extra} |')
        S['checks'].setdefault(f'equal_{sit}', {})[k] = e and extra == 0
L.append('')

L += ['## 3. Finished by calendar year, share of all 200 paths (the six taxes / the nine), and never within the horizon', '']
L += ['| situation | scenario | horizon | ' + ' | '.join(f'by {Y}' for Y in YEARS) + ' | never |', '|---|---|---:|' + '---:|' * (len(YEARS) + 1)]
for sit in 'ab':
    for adv in SC:
        for H in (100, 300):
            n = f'study_{sit}_{H}_{adv}'
            if not ok(n):
                continue
            A = z(n)
            cells = []
            for Y in YEARS:
                cells.append(f"{100 * np.mean(np.isfinite(A['calendar_year_six']) & (A['calendar_year_six'] <= Y)):.0f} / {100 * np.mean(np.isfinite(A['calendar_year_nine']) & (A['calendar_year_nine'] <= Y)):.0f}%" if Y <= H else '')
            nv = f"{100 * np.mean(~np.isfinite(A['calendar_year_six'])):.0f} / {100 * np.mean(~np.isfinite(A['calendar_year_nine'])):.0f}%"
            L.append(f'| {sit} | {adv} | {H} | ' + ' | '.join(cells) + f' | {nv} |')
            S.setdefault('finished', {})[n] = dict(six_never=float(np.mean(~np.isfinite(A['calendar_year_six']))), nine_never=float(np.mean(~np.isfinite(A['calendar_year_nine']))))
L.append('')

L += ['## 4. Political and fund failure over the horizon (share of 200 paths)', '', '| situation | scenario | 100 years: political | fund | 300 years: political | fund |', '|---|---|---:|---:|---:|---:|']
for sit in 'ab':
    for adv in SC:
        row = []
        for H in (100, 300):
            n = f'study_{sit}_{H}_{adv}'
            row += [f"{100 * float(z(n)['political_failure'].mean()):.1f}%", f"{100 * float(z(n)['fund_failure'].mean()):.1f}%"] if ok(n) else ['', '']
        L.append(f'| {sit} | {adv} | ' + ' | '.join(row) + ' |')
L.append('')

L += ['## 5. The state of the 300-year run at years 100 to 300 (scenario none; median and p10 to p90 over 200 paths)', '', '| situation | year | fund L, % of GDP | six replaced | nine replaced | M1a, % GDP | M1d, % GDP |', '|---|---:|---|---|---|---|---|']
q = lambda v: f'{np.nanmedian(v):.3g} ({np.nanpercentile(v, 10):.3g} to {np.nanpercentile(v, 90):.3g})'
for sit in 'ab':
    n = f'study_{sit}_300_none'
    if ok(n):
        A = z(n)
        for Y in YEARS:
            L.append(f"| {sit} | {Y} | {q(A[f'at{Y}_L_pct_gdp'])} | {q(A[f'at{Y}_replaced_six'])} | {q(A[f'at{Y}_replaced_nine'])} | {q(A[f'at{Y}_M1a'])} | {q(A[f'at{Y}_M1d'])} |")
L.append('')

L += ['## 6. What a run costs (one process per unit; seconds are run plus collect; memory is the process peak)', '', '| unit | horizon | paths | seconds | peak MB |', '|---|---:|---:|---:|---:|']
rows = sorted((u for u in U.values() if u['status'] == 'ok' and u['sit'] == 'a' and u['adv'] == 'none'), key=lambda u: (u['horizon'], u['n']))
for u in rows:
    L.append(f"| {u['name']} | {u['horizon']} | {u['n']} | {u['seconds']} | {u['maxrss_mb']} |")
S['cost'] = {}
for H in (100, 300):
    pts = [(u['n'], u['seconds'], u['maxrss_mb']) for u in rows if u['horizon'] == H]
    if len(pts) >= 2:
        n, s, mem = (np.array(c, float) for c in zip(*pts))
        ps, pm = np.polyfit(n, s, 1), np.polyfit(n, mem, 1)
        S['cost'][H] = dict(sec_per_path=float(ps[0]), sec_fixed=float(ps[1]), mb_per_path=float(pm[0]), mb_fixed=float(pm[1]), sec_10000=float(ps[0] * 1e4 + ps[1]), mb_10000=float(pm[0] * 1e4 + pm[1]))
L += ['', '| horizon | seconds per path | fixed seconds | MB per path | fixed MB | 10,000 paths: seconds, MB (straight-line fit) |', '|---:|---:|---:|---:|---:|---|']
for H, c in S['cost'].items():
    L.append(f"| {H} | {c['sec_per_path']:.4f} | {c['sec_fixed']:.1f} | {c['mb_per_path']:.3f} | {c['mb_fixed']:.0f} | {c['sec_10000']:.0f} s, {c['mb_10000']:.0f} MB |")
open(f'{OUT}/tables.md', 'w').write('\n'.join(L) + '\n')
json.dump(S, open(f'{OUT}/summary.json', 'w'), indent=1)
print('\n'.join(L))

"""277c tables: reads the npz files of run.py from OUT, writes OUT/tables.md, OUT/success.csv and OUT/solve.json. Run: python -I results/277c-phase-two-pace/tables.py OUT
Success = no political failure over the horizon. Intervals: Wilson 95% for a success share; paired 95% (normal, per-path differences on the same paths) for a difference between cases.
The solved n is the smallest n in the grid with success >= 75% at which every larger n in the grid is also at or above 75% (steps in n are whole years: no interpolation)."""
import sys, os, json, glob
import numpy as np

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
LINE, Z = 0.75, 1.959963984540054
CASES = ('asc-fast', 'asc-matched', 'par')
ADVS = ('none', 'A1', 'A2', 'A3', 'A4')
SITS = {'a': '1.1% growth, net financial and pension', 'b': '2.1% growth, all four classes'}
DEC = tuple(range(10, 101, 10))
REF268 = {'a': 4, 'b': 2}                                                # 268c's x 25 and x 50: the n of its step probe


def load():
    D = {}
    for f in sorted(glob.glob(f'{OUT}/*_n*.npz')):
        sit, case, n = os.path.basename(f)[:-4].split('_')
        z = np.load(f)
        D[sit, case, int(n[1:])] = {k: z[k] for k in z.files}
    return D


D = load()
NS = sorted({k[2] for k in D})
G = lambda sit, case, n, adv, k: np.asarray(D[sit, case, n][f'{adv}|{k}'], float)
ok = lambda sit, case, n, adv='none': 1.0 - G(sit, case, n, adv, 'political_failure')


def wilson(p, N):
    d = 1 + Z * Z / N
    c, h = (p + Z * Z / (2 * N)) / d, Z * np.sqrt(p * (1 - p) / N + Z * Z / (4 * N * N)) / d
    return c - h, c + h


def paired(a, b):
    """Mean of a - b over paths where both are finite, and its 95% interval; n of paths used."""
    m = np.isfinite(a) & np.isfinite(b)
    d = (a - b)[m]
    if d.size < 2:
        return np.nan, np.nan, np.nan, int(d.size)
    se = d.std(ddof=1) / np.sqrt(d.size)
    return d.mean(), d.mean() - Z * se, d.mean() + Z * se, int(d.size)


def q4(v):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    return [np.nan] * 4 if not v.size else [np.percentile(v, 10), np.median(v), v.mean(), np.percentile(v, 90)]


f1 = lambda v: '-' if not np.isfinite(v) else f'{v:.1f}'
f3 = lambda v: '-' if not np.isfinite(v) else f'{v:.3f}'
pct = lambda v: '-' if not np.isfinite(v) else f'{100 * v:.1f}'
iv = lambda lo, hi, f=pct: f'({f(lo)} to {f(hi)})'


def solve(sit, case):
    s = [ok(sit, case, n).mean() for n in NS]
    N = ok(sit, case, NS[0]).size
    above = [v >= LINE - 1e-12 for v in s]
    first = next((i for i in range(len(NS)) if all(above[i:])), None)
    nonmono = any(above[i] and not above[i + 1] for i in range(len(NS) - 1))
    if first is None:
        return dict(status='none in range', n=None, success=None, wilson=None, n_below=NS[-1], success_below=s[-1], wilson_below=list(wilson(s[-1], N)), nonmonotone=nonmono)
    r = dict(status='solved', n=NS[first], success=s[first], wilson=list(wilson(s[first], N)), nonmonotone=nonmono)
    if first > 0:
        r.update(n_below=NS[first - 1], success_below=s[first - 1], wilson_below=list(wilson(s[first - 1], N)))
    else:
        r.update(n_below=None, success_below=None, wilson_below=None, note='at the bottom of the grid')
    return r


L = ['# 277c tables: one-at-a-time retirement with phase two at the parallel pace', '',
     f'Source: the npz files in `{OUT}` (run.py), {len(NS)} values of n ({NS[0]} to {NS[-1]}), {ok("a", "par", NS[0]).size} paths (the first 1,000 of the 10,000 drawn at seed 20261118). '
     'n is the whole years per phase-one tax; x = 100 / n % for the one-at-a-time cases, x_par = 100 / (6 n) % for `par`; phase two at 0.1 x (`asc-fast`) or 0.1 x_par (`asc-matched`, `par`). '
     'Success: no political failure in 100 years. Percent unless named.', '']
grid = json.load(open(f'{OUT}/grid.json')) if os.path.exists(f'{OUT}/grid.json') else {}
early = json.load(open(f'{OUT}/early.json')) if os.path.exists(f'{OUT}/early.json') else {}
if early:
    L += ['## Early check (268c step-probe.txt)', '', '| situation | n | x | success | stored | reproduces |', '|---|---|---|---|---|---|']
    L += [f'| {s} | {early[s]["n"]} | {early[s]["x"]:g} | {early[s]["success"]:.3f} | {early[s]["stored"]:.3f} | {"yes" if early[s]["ok"] else "NO"} |' for s in SITS if s in early]
    L += ['']
if grid:
    L += [f'Run record: commit {grid.get("commit")}, wall {grid.get("wall_s")} s, phase-two m from the register {grid.get("phase_two_m_register")}.', '']

SOLVE, CSV = {}, ['situation,case,n,success,wilson_lo,wilson_hi,fund_failure']
for sit, lab in SITS.items():
    L += [f'## Situation {sit}: {lab}', '', '### Success by n, scenario none (Wilson 95%)', '', '| n | years for the six | ' + ' | '.join(CASES) + ' |', '|---|---|' + '---|' * len(CASES)]
    for n in NS:
        cells = []
        for c in CASES:
            v = ok(sit, c, n)
            lo, hi = wilson(v.mean(), v.size)
            cells.append(f'{pct(v.mean())} {iv(lo, hi)}')
            CSV.append(f'{sit},{c},{n},{v.mean():.4f},{lo:.4f},{hi:.4f},{G(sit, c, n, "none", "fund_failure").mean():.4f}')
        L.append(f'| {n} | {6 * n} | ' + ' | '.join(cells) + ' |')
    L += ['', '### The smallest n with success at or above 75% (scenario none)', '', '| case | n | success (Wilson 95%) | n below | success below (Wilson 95%) | note |', '|---|---|---|---|---|---|']
    for c in CASES:
        r = SOLVE[sit, c] = solve(sit, c)
        note = ('success falls under 75% again at a larger n; ' if r['nonmonotone'] else '') + r.get('note', '')
        a = f'{pct(r["success"])} {iv(*r["wilson"])}' if r['n'] else '-'
        b = f'{pct(r["success_below"])} {iv(*r["wilson_below"])}' if r.get('n_below') else '-'
        L.append(f'| {c} | {r["n"] or r["status"]} | {a} | {r.get("n_below") or "-"} | {b} | {note or "-"} |')
    L += ['']

    def decomp(n, title):
        out = [f'### {title}', '', '| scenario | measure | asc-fast - par (total) | asc-fast - asc-matched (phase-two pace) | asc-matched - par (order) | pace share of total |', '|---|---|---|---|---|---|']
        for adv in ADVS:
            for meas, get, fmt in (('success, points', lambda c: ok(sit, c, n, adv), pct), ('years to replace the six (paths that reach it)', lambda c: G(sit, c, n, adv, 'years_six'), f1),
                                   ('fund failure, points', lambda c: G(sit, c, n, adv, 'fund_failure'), pct)):
                v = {c: get(c) for c in CASES}
                tot, pace, order = paired(v['asc-fast'], v['par']), paired(v['asc-fast'], v['asc-matched']), paired(v['asc-matched'], v['par'])
                share = pace[0] / tot[0] if np.isfinite(tot[0]) and abs(tot[0]) > 1e-12 else np.nan
                cell = lambda p: f'{fmt(p[0])} {iv(p[1], p[2], fmt)}' + ('' if p[3] == v['par'].size else f' [{p[3]} paths]')
                out.append(f'| {adv} | {meas} | {cell(tot)} | {cell(pace)} | {cell(order)} | {"-" if not np.isfinite(share) else f"{100 * share:.0f}%"} |')
        return out + ['']

    L += decomp(REF268[sit], f'Paired decomposition at n {REF268[sit]} (268c: x {100 // REF268[sit]}, six in {6 * REF268[sit]} years), 95% paired intervals')
    for n in sorted({SOLVE[sit, c]['n'] for c in CASES if SOLVE[sit, c]['n']} - {REF268[sit]}):
        L += decomp(n, f'Paired decomposition at n {n} (a solved n), 95% paired intervals')

    def block(case, n):
        out = [f'### {case} at n {n}: p10 / median / mean / p90 over paths', '', '| scenario | success | fund failure | years six | never six | years nine | never nine | replaced nine y30 | y50 | y100 | D % GDP y30 | y50 | y100 |', '|---|' + '---|' * 12]
        for adv in ADVS:
            g = lambda k: G(sit, case, n, adv, k)
            ys, yn = g('years_six'), g('years_nine')
            fq = lambda v: ' / '.join(f1(z) for z in q4(v))
            fqp = lambda v: ' / '.join(pct(z) for z in q4(v))
            out.append(f'| {adv} | {pct(ok(sit, case, n, adv).mean())} | {pct(g("fund_failure").mean())} | {fq(ys)} | {pct(np.mean(~np.isfinite(ys)))} | {fq(yn)} | {pct(np.mean(~np.isfinite(yn)))} | '
                       f'{fqp(g("replaced_nine")[2])} | {fqp(g("replaced_nine")[4])} | {fqp(g("replaced_nine")[9])} | {fq(g("D_pct_gdp")[2])} | {fq(g("D_pct_gdp")[4])} | {fq(g("D_pct_gdp")[9])} |')
        out += ['', f'L over L* by decade, {case} at n {n} (p10 / median / mean / p90; scenario none and A1)', '', '| scenario | ' + ' | '.join(f'y{d}' for d in DEC) + ' |', '|---|' + '---|' * len(DEC)]
        for adv in ('none', 'A1'):
            r = G(sit, case, n, adv, 'L_over_Lstar')
            out.append(f'| {adv} | ' + ' | '.join(' / '.join(f'{z:.2f}' if np.isfinite(z) else '-' for z in q4(r[i])) for i in range(len(DEC))) + ' |')
        return out + ['']

    shown = sorted({(c, SOLVE[sit, c]['n']) for c in CASES if SOLVE[sit, c]['n']} | {(c, REF268[sit]) for c in CASES})
    L += [f'### Per-path measures at each case\'s solved n and at n {REF268[sit]}', '']
    for c, n in shown:
        L += block(c, n)

open(f'{OUT}/tables.md', 'w').write('\n'.join(L) + '\n')
open(f'{OUT}/success.csv', 'w').write('\n'.join(CSV) + '\n')
json.dump({f'{s}|{c}': v for (s, c), v in SOLVE.items()}, open(f'{OUT}/solve.json', 'w'), indent=1, default=float)
print('\n'.join(L[:80]))

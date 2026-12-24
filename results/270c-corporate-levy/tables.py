"""270c tables from `levy.py`'s output: python -I results/270c-corporate-levy/tables.py DIR [--out OUT]. Reads DIR/results.json and DIR/succ.npz; writes OUT/tables.md and OUT/cases.csv (OUT defaults to DIR).
Boundary x at the 75% line by linear interpolation of political success over x (as council_two.boundary): stage 1 (200 paths, six x) and stage 2 (1,000 paths, the three x nearest), the latter with a 95% interval from a paired path bootstrap (1,000 resamples, seed 270)."""
import sys, json, csv, argparse, os
import numpy as np
ap = argparse.ArgumentParser()
ap.add_argument('dir')
ap.add_argument('--out', default=None)
A = ap.parse_args()
OUT = A.out or A.dir
os.makedirs(OUT, exist_ok=True)
D = json.load(open(f'{A.dir}/results.json'))
S = np.load(f'{A.dir}/succ.npz')
R = D['results']
P1, P2 = D['paths_small'], D['paths_big']
GROWTH = {1: '1.1%', 2: '2.1%'}
FORM = {'a': 'constant', 'b': 'from corporation tax retirement', 'c': 'GDP^eps'}


def key(f, L, e, b, c, x, n):
    return f'{f}|L{L:g}|e{e:g}|b{b:g}/c{c}/x{x:g}/n{n}'


def interp(xs, ss, line=0.75):
    if ss[0] < line:
        return f'<{xs[0]:g}'
    for i in range(1, len(xs)):
        if ss[i] < line:
            return xs[i - 1] + (ss[i - 1] - line) / (ss[i - 1] - ss[i]) * (xs[i] - xs[i - 1])
    return f'>{xs[-1]:g}'


def fmt(v, nd=2):
    return v if isinstance(v, str) else f'{v:.{nd}f}'


def case_list():
    seen, out = set(), []
    for v in R.values():
        k = (v['form'], v['L'], v['eps'], v['b'])
        if k not in seen:
            seen.add(k)
            out.append(k)
    return out


def xs_for(f, L, e, b, c, n):
    return sorted({v['x'] for v in R.values() if (v['form'], v['L'], v['eps'], v['b'], v['code'], v['paths']) == (f, L, e, b, c, n)})


def boundary(f, L, e, b, c, n, ci=False):
    xs = xs_for(f, L, e, b, c, n)
    if len(xs) < 2:
        return None, None
    ss = [R[key(f, L, e, b, c, x, n)]['measures']['political_success'] for x in xs]
    pt = interp(xs, ss)
    if not ci or isinstance(pt, str):
        return pt, None
    M = np.array([S[key(f, L, e, b, c, x, n)] for x in xs], float)
    rng = np.random.default_rng(270)
    bs = []
    for _ in range(1000):
        i = rng.integers(0, M.shape[1], M.shape[1])
        v = interp(xs, list(M[:, i].mean(axis=1)))
        bs.append(np.nan if isinstance(v, str) else v)
    bs = np.array(bs)
    ok = np.isfinite(bs)
    return pt, (None if ok.mean() < 0.9 else (float(np.percentile(bs[ok], 2.5)), float(np.percentile(bs[ok], 97.5))))


def interp_root(xv, yv, target):
    """The first x at which the piecewise-linear y(x) crosses target (None if it does not within the sweep)."""
    for i in range(1, len(xv)):
        a, b = yv[i - 1], yv[i]
        if (a - target) * (b - target) <= 0 and a != b:
            return xv[i - 1] + (target - a) / (b - a) * (xv[i] - xv[i - 1])
    return None


def name(f, L, e, b):
    t = {'a': 'constant', 'b': 'phased with the retirement', 'c': f'GDP^{e:g}'}[f]
    return f'levy {L:g}% GDP ({L / 3.37:.2f} of corporation tax), {t}' + (f', borne {int(100 * b)}% by shareholders' if b else '')


lines, rows = [], []
w = lines.append
w('# 270c tables: the corporate levy as a lever\n')
w(f'Household arm, `median_mid`, 217c schedule, n 3, p 0.75, o 20 bp, E0, passive rule P0, scenario none, seed {D["seed"]}, corrected reinvestment of 255c (s {D["s_pct"]["1"]:.2f}% and {D["s_pct"]["2"]:.2f}%). Stage 1 {P1} paths at x {D["xs"]}; stage 2 {P2} paths at the three x nearest the boundary. Commit {D["commit"]}. NFW over GDP used for the incidence: {D["nfw_over_gdp"]:.3f}.\n')
w('## Checks\n')
for k, v in D['checks'].items():
    w(f'- {k}: {v}')
w('')
for c in (1, 2):
    w(f'## Growth {GROWTH[c]}: the cases\n')
    w('| case | boundary x, 200 paths | boundary x, 1,000 paths (95%) | success x 5, 200 paths (screening share) | fund failure x 5 | realised growth, x 5 (% a year) | six complete (share), x 5 | years to complete six, x 5: p10 / median / mean / p90 | corp tax retired year (median) | levy over gross receipts M1a + M1b, decade 10 / 30 / 60 (median) |')
    w('|---|--:|--:|--:|--:|--:|--:|---|--:|---|')
    for (f, L, e, b) in case_list():
        b1, _ = boundary(f, L, e, b, c, P1)
        b2, ci = boundary(f, L, e, b, c, P2, ci=True)
        k5 = key(f, L, e, b, c, 5, P1)
        if k5 not in R:
            continue
        m = R[k5]['measures']
        yrs = m['years_to_complete_six_summary']
        rt = m['retire_years_by_tax']['corporation_tax']['summary']
        sh = [m['receipts_decades'][str(t)]['levy_share_gross'][1] for t in (10, 30, 60)]
        w(f'| {name(f, L, e, b)} | {fmt(b1) if b1 is not None else ""} | {(fmt(b2) + (f" ({ci[0]:.2f} to {ci[1]:.2f})" if ci else "")) if b2 is not None else ""} | {100 * m["political_success"]:.1f}% | {100 * m["fund_failure_share"]:.1f}% | {m["growth_pct_a_year"]:.3f} | {m["six_complete_share"]:.3f} | '
          + ' / '.join('' if v is None else f'{v:.1f}' for v in yrs) + f' | {"" if rt[1] is None else f"{rt[1]:.0f}"} | ' + ' / '.join('' if v is None or v != v else f'{100 * v:.0f}%' for v in sh) + ' |')
        rows.append(dict(growth=GROWTH[c], form=f, L=L, eps=e, b=b, boundary_200=b1, boundary_1000=b2, ci_low=None if ci is None else ci[0], ci_high=None if ci is None else ci[1], success_x5=m['political_success'], fund_failure_x5=m['fund_failure_share'], realised_growth_pct=m['growth_pct_a_year'], six_complete_share_x5=m['six_complete_share'],
                         six_years_p10=yrs[0], six_years_median=yrs[1], six_years_mean=yrs[2], six_years_p90=yrs[3]))
    w('')
w('## Receipt lines by decade at the base point (levy 2.82, constant, b 0, x 5, 200 paths; median over paths, % of GDP)\n')
w('| growth | decade | M1a WDT | M1b levy | M1c fund | M1d retired | levy over M1a + M1b + M1c (median; above 100% when M1c is negative) | levy over M1a + M1b (median) |')
w('|---|--:|--:|--:|--:|--:|--:|--:|')
for c in (1, 2):
    k = key('a', 2.82, 1.0, 0.0, c, 5, P1)
    if k in R:
        for t in range(10, 101, 10):
            d = R[k]['measures']['receipts_decades'][str(t)]
            w(f'| {GROWTH[c]} | {t} | {d["M1a"][1]:.2f} | {d["M1b"][1]:.2f} | {d["M1c"][1]:.2f} | {d["M1d"][1]:.2f} | {100 * d["levy_share_of_receipts"][1]:.0f}% | {100 * d["levy_share_gross"][1]:.0f}% |')
w('')
w('## P14, L over L*, p10 / median / mean / p90 at the base point and the extremes (x 5, 200 paths)\n')
w('| case | growth | P14 unmet years (p10 / p50 / p90) | P14 unmet share | L over L*, decade 5: p10 / median / mean / p90 | L over L*, decade 10 |')
w('|---|---|---|---|---|---|')
for f, L, e, b in [('a', 0.0, 1.0, 0.0), ('a', 2.82, 1.0, 0.0), ('a', 3.37, 1.0, 0.0), ('a', 5.0, 1.0, 0.0)]:
    for c in (1, 2):
        k = key(f, L, e, b, c, 5, P1)
        if k in R:
            m = R[k]['measures']
            g = lambda v: ' / '.join('' if z is None or z != z else f'{z:.2f}' for z in v)
            w(f'| {name(f, L, e, b)} | {GROWTH[c]} | {g(m["P14_unmet_years"])} | {g(m["P14_unmet_share"])} | {g(m["L_over_Lstar_summary_decades"]["50"])} | {g(m["L_over_Lstar_summary_decades"]["100"])} |')
w('')
w('## Break-even statements (boundary x at 1,000 paths where the sweep has it, otherwise 200 paths; linear interpolation along the sweep)\n')


def bx(f, L, e, b, c):
    v, _ = boundary(f, L, e, b, c, P2)
    if v is None or isinstance(v, str):
        v, _ = boundary(f, L, e, b, c, P1)
    return v


ref = bx('a', 2.82, 1.0, 0.0, 2)
Ls = sorted({k[1] for k in case_list() if k[0] == 'a' and k[3] == 0})
w(f'1. **A levy equal to one point of extra wealth growth.** Boundary at 1.1% growth with the register levy 2.82: {fmt(bx("a", 2.82, 1.0, 0.0, 1))}; at 2.1% growth: {fmt(ref)}. Boundary at 1.1% growth along the levy sweep: ' + '; '.join(f'{L:g}: {fmt(bx("a", L, 1.0, 0.0, 1))}' for L in Ls) + '.')
vals = [(L, bx('a', L, 1.0, 0.0, 1)) for L in Ls]
fin = [(L, v) for L, v in vals if not isinstance(v, str)]
if not isinstance(ref, str) and len(fin) > 1:
    r = interp_root([L for L, _ in fin], [v for _, v in fin], ref)
    w(f'   Levy at which the 1.1% boundary equals the 2.1% boundary of the register levy: ' + (f'**{r:.2f}% of GDP ({r / 3.37:.2f} of corporation tax retired)**.' if r is not None else f'not reached within the sweep (levy up to {fin[-1][0]:g}% gives {fin[-1][1]:.2f} against {ref:.2f}).'))
w('')
w('2. **The six replaced at x 5 in about 19 years at 1.1% growth.** Median years to complete the six, share of paths that complete, by levy (x 5, 200 paths; the schedule alone takes 20 years from the fill year): ' + '; '.join(
    f'{L:g}: median {R[key("a", L, 1.0, 0.0, 1, 5, P1)]["measures"]["years_to_complete_six_summary"][1]:.0f}, mean {R[key("a", L, 1.0, 0.0, 1, 5, P1)]["measures"]["years_to_complete_six_summary"][2]:.1f}, complete {R[key("a", L, 1.0, 0.0, 1, 5, P1)]["measures"]["six_complete_share"]:.3f}' for L in Ls if key('a', L, 1.0, 0.0, 1, 5, P1) in R) + '. A path cannot complete faster than the schedule (20 years from the fill year at x 5), so "19 years" is read as the schedule time counted from the fill; the levy changes how many paths reach it, not how fast.')
w('')
bs = sorted({k[3] for k in case_list() if k[0] == 'a' and k[1] == 4.2})
w('3. **The incidence that cancels a higher levy.** Boundary at levy 4.2 by share borne by shareholders b, against the boundary of the register levy with b 0: ' + '; '.join(
    f'growth {GROWTH[c]}: reference {fmt(bx("a", 2.82, 1.0, 0.0, c))}, ' + ', '.join(f'b {bb:g}: {fmt(bx("a", 4.2, 1.0, bb, c))}' for bb in bs) + (lambda pts: (f' -> cancels at b = {interp_root([p[0] for p in pts], [p[1] for p in pts], bx("a", 2.82, 1.0, 0.0, c)):.2f}' if len(pts) > 1 and not isinstance(bx("a", 2.82, 1.0, 0.0, c), str) and interp_root([p[0] for p in pts], [p[1] for p in pts], bx("a", 2.82, 1.0, 0.0, c)) is not None else ' -> not reached within b 0 to 1'))(
        [(bb, bx('a', 4.2, 1.0, bb, c)) for bb in bs if not isinstance(bx('a', 4.2, 1.0, bb, c), str)]) for c in (1, 2)) + '.')
w('')
NO_AXES = "**Failure axes: no axes in this study.** It kept the per-path flags of failure (a political-failure or fund-failure year at 1e-9 of GDP), not each path's maximum gap, years in breach or lowest runway, so the three axes of 382c (severity, persistence, lowest runway from year 50) cannot be printed from its data; the headline run's pages carry them (`results/292c-headline/`). The failure columns below are numerical diagnostics, not material verdicts, and are never a fallback for the axes; \"never\" means not by the horizon. The success share at the 75% line is a screening share, not a verdict, and its size of shortfall is not kept (no axes)."
lines.insert(1, '')
lines.insert(2, NO_AXES)
open(f'{OUT}/tables.md', 'w').write('\n'.join(lines))
with open(f'{OUT}/cases.csv', 'w', newline='') as fh:
    if rows:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
print(f'tables: {len(rows)} case rows, {len(lines)} lines')

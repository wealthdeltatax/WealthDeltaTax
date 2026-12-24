"""293c tables. Run after the study on Actions:  python -I results/293c-corporate-levy-tranche/tables.py out
Reads checks.json, boundary.json, unit.json (stage 1; from `out`, or the copy in results/293c-corporate-levy-tranche/stage1/ when `out` has none) and, after stage 2, final.npz (from `out`, or the copy in stage2/). Stage 2 gives final.csv and, where it brackets the 75% line, the boundary x* that the pace of the regions then uses.
Writes tables.md and cases.csv: the five-way sweep (tau_f, ratio tau_h / tau_f, a, m, n) mapped to K = (1 - n)(a tau_f + (1 - a) tau_h) m, the only way they reach the council (run.py), with the levy and the drain of
each cell computed exactly from the unit profile (net = K U, gross = m tau_prov U), and the regions. Every section is built on its own: an error in one is printed in tables.md and does not stop the others."""
import sys, os, json, csv, itertools, traceback
import numpy as np

out = sys.argv[1] if len(sys.argv) > 1 else 'out'
HERE = 'results/293c-corporate-levy-tranche'
TAU0, TAU_M = 0.04, 0.9
DEC = tuple(range(10, 101, 10))
GOS = (20.4, 23.2)                                                  # gross operating surplus of all corporations, % of GDP: 2025 and the top of the 2015 to 2025 range (283r, ONS)
CT_RETIRED = 3.37                                                   # corporation tax the levy replaces, % of GDP (I-D7b)
CT_TODAY = 87.9 / 3044.6 * 100                                      # CT liabilities 2024-25 over 2025 nominal GDP, % of GDP (283r: HMRC, ONS); 19.3% of trading profits is a proxy, not an effective rate
TARGETS = (0.5, 1.0, 2.0, 3.0)                                      # net levy, % of GDP (100-year mean, calm paths)
BAND = 0.2                                                          # a cell is "in" a target's region when its net mean is within 20% of the target
GRID = dict(tau_f=(4, 8, 15, 30, 70), ratio=(1, 2, 4, 6), a=(0, 25, 50, 75, 100), m=(63.6, 84.1, 175.3), n=(30.0, 41.2, 46.3, 60.0))      # n 30 and 60 lie outside the ONS range (41.2 to 46.3): a stress
L, ROWS = [], []


def first(*names):
    for p in names:
        if os.path.exists(p):
            return p
    return None


def section(title, fn):
    try:
        fn()
    except Exception:
        L.extend([f'# {title}', '', 'This section failed:', '```', traceback.format_exc(), '```', ''])


def f2(v, d=2):
    return '-' if v is None or not np.isfinite(v) else f'{v:.{d}f}'


def pc(v, d=1):
    return '-' if v is None or not np.isfinite(v) else f'{100 * v:.{d}f}%'


CHK = first(f'{out}/checks.json', f'{HERE}/stage1/checks.json')
BND = first(f'{out}/boundary.json', f'{HERE}/stage1/boundary.json')
UNI = first(f'{out}/unit.json', f'{HERE}/stage1/unit.json')
checks = json.load(open(CHK)) if CHK else None
bnd = json.load(open(BND))['cases'] if BND else None
unit = json.load(open(UNI)) if UNI else None


FINP = first(f'{out}/final.npz', f'{HERE}/stage2/final.npz')
FIN = {}                                                            # (case, sit, x) -> {field: concatenated over the three seeds}
if FINP:
    z = np.load(FINP)
    for k in z.files:
        case, sit, x, seed, field = k.split('|')
        FIN.setdefault((case, sit, float(x)), {}).setdefault(field, []).append(z[k])
    FIN = {k: {f: np.concatenate(v) for f, v in d.items()} for k, d in FIN.items()}
FINX = {}                                                           # (case, sit) -> x* of the pooled 1,000-path-by-three-seeds success, linear between the x run; None where the 75% line is not bracketed


def wilson(k, n, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    c, h = (p + z * z / (2 * n)) / d, z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def final_cells():
    rows = []
    for (case, sit, x), d in sorted(FIN.items()):
        n = len(d['political_failure'])
        ok = int((d['political_failure'] == 0).sum())
        y6, y9 = d['years_six'], d['years_nine']
        fin9 = np.isfinite(y9)
        p75 = np.percentile(np.where(fin9, y9, np.inf), 75, method='higher')
        lo, hi = wilson(ok, n)
        rows.append(dict(case=case, label=bnd[f'{case}|{sit}']['label'] if bnd and f'{case}|{sit}' in bnd else case, sit=sit, x=x, paths=n, success=ok / n, success_lo=lo, success_hi=hi, fund_failure=float(d['fund_failure'].mean()),
                         six_never=float((~np.isfinite(y6)).mean()), nine_never=float((~fin9).mean()), years_six_median=float(np.median(y6[np.isfinite(y6)])) if np.isfinite(y6).any() else None,
                         years_nine_median=float(np.median(y9[fin9])) if fin9.any() else None, years_nine_p75_all=float(p75) if np.isfinite(p75) else None))
    return rows


def crossing(xs, ss, line=0.75):
    if ss[0] < line:
        return None, 'below_run'
    for i in range(1, len(xs)):
        if ss[i] < line:
            return xs[i - 1] + (ss[i - 1] - line) / (ss[i - 1] - ss[i]) * (xs[i] - xs[i - 1]), 'bracketed'
    return None, 'above_run'


def pace_curve():
    """Per situation: K and x* of the K cases that have a bracketed boundary, for linear interpolation in K. x* is the pooled 1,000-path three-seed one where stage 2 ran and brackets the line, else stage 1's (200 paths by five seeds)."""
    c = {}
    for sit in ('a', 'b'):
        pts = []
        for v in bnd.values():
            if v['sit'] != sit or v['K'] is None:
                continue
            xs = FINX.get((v['case'], sit))
            x = xs if xs is not None else v['x_star']
            if x is not None:
                pts.append((v['K'], x))
        c[sit] = sorted(pts)
    return c


def pace(K, curve):
    """x* at K by linear interpolation (None outside the grid of K that has a boundary)."""
    if not curve or K < curve[0][0] - 1e-12 or K > curve[-1][0] + 1e-12:
        return None
    return float(np.interp(K, [p[0] for p in curve], [p[1] for p in curve]))


# ---- stage 1 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def stage1():
    if not (checks and bnd and unit):
        return
    L.extend(['# 293c stage 1: checks', '', f'Neutral check: the `constant` case against 268c\'s stored first-1,000-path council figures at its x_used (seed 20261118, scenario none). Differences: **{checks["differences"]}**.', '',
              '| sit | x | political failures (this run / 268c) | fund failures (this run / 268c) |', '|---|---|---|---|'])
    for sit, v in checks['neutral'].items():
        L.append(f'| {sit} | {v["stored_268c"].get("x", "")} | {v["this_run"]["political_failures"]} / {v["stored_268c"]["political_failures"]} | {v["this_run"]["fund_failures"]} / {v["stored_268c"]["fund_failures"]} |')
    L.extend(['', 'Special cases (paths whose council outcome differs, of 1,000; the brief\'s early check: both must be 0):', '', '| sit | n 0, a 0, tau_h = tau_0 against `credited` at s_in 0 | n 1 against no levy |', '|---|---|---|'])
    for sit, v in checks['special'].items():
        L.append(f'| {sit} | {v["n0_vs_credited_s0_paths_differing"]} | {v["n1_vs_no_levy_paths_differing"]} |')
    L.extend(['', 'Equal K, different cells (K = 0.14 realised three ways; paths differing in political or fund failure of 1,000, the K reduction needs 0):', '', '| sit | cell 1 vs 2 | cell 1 vs 3 | political failures (cell 1) |', '|---|---|---|---|'])
    for sit, v in checks['equal_K'].items():
        L.append(f'| {sit} | {v["paths_differing_1_vs_2"]} | {v["paths_differing_1_vs_3"]} | {v["political_failures"]} |')
    L.extend(['', 'Rows of the three cells: ' + '; '.join(f'{k}: ' + ', '.join(f'{r} {v:g}' for r, v in rows.items()) for k, rows in checks['rows'].items() if k.startswith('eqK')), '',
              'Scaling (200 paths): `levy.lines` net equals K U and gross equals m tau_prov U: ' + '; '.join(f'{s["case"]} {s["net_equals_K_U"]} / {s["gross_equals_m_tau_prov_U"]}' for s in checks['scaling']), ''])
    Ub = unit['calm']['hundred_year']
    L.extend(['# 293c stage 1: the levy per unit of K (U, percent of GDP per unit of K, calm paths)', '',
              f'3,000 paths (seeds {unit["seeds"]}). 100-year mean of U across paths: p10 {Ub[0]:.2f}, median {Ub[1]:.2f}, mean {Ub[2]:.2f}, p90 {Ub[3]:.2f}; share of path-years with a gain: {pc(unit["calm"]["share_of_path_years_with_gain"])}. '
              f'So a net levy of 1% of GDP needs K = {1 / Ub[2]:.3f}; today\'s 2.82% constant is K = {2.82 / Ub[2]:.3f} on a calm mean path (and has no loss years).', '',
              '| decade | calm: p10 / median / mean / p90 | A1 mean | A2 mean | A3 mean | A4 mean |', '|---|---|---|---|---|---|'])
    for i, d in enumerate(DEC):
        L.append(f'| year {d} | ' + ' / '.join(f2(v) for v in unit['calm']['by_decade'][i]) + ' | ' + ' | '.join(f2(unit[a]['by_decade'][i][2]) for a in ('A1', 'A2', 'A3', 'A4')) + ' |')
    L.append('')
    Ubar = Ub[2]
    L.extend([f'# 293c stage 1: the 75% boundary by K (seeds {[s for s in checks and unit["seeds"]]}... five seeds of 200 paths pooled; scenario none)', '',
              'x is 268c\'s pace (one tax at a time, x% of that tax\'s original receipts a year). `net` is K x the calm mean U (100-year, % of GDP).', '',
              '| case | K | net, % of GDP | status a | x* a | nearest x a | status b | x* b | nearest x b |', '|---|---|---|---|---|---|---|---|---|'])
    for case in dict.fromkeys(v['case'] for v in bnd.values()):
        a, b = bnd[f'{case}|a'], bnd[f'{case}|b']
        K = a['K']
        L.append(f'| {a["label"]} | {f2(K) if K is not None else "-"} | {f2(K * Ubar) if K is not None else "2.82 (constant)"} | {a["status"]} | {f2(a["x_star"])} | {", ".join(str(x) for x in a["nearest_x"])} | {b["status"]} | {f2(b["x_star"])} | {", ".join(str(x) for x in b["nearest_x"])} |')
    L.append('')
    for case in dict.fromkeys(v['case'] for v in bnd.values()):
        for sit in ('a', 'b'):
            v = bnd[f'{case}|{sit}']
            L.append(f'- {v["label"]}, situation {sit}: ' + '; '.join(f'x {p["x"]:g}: {100 * p["success"]:.1f}% ({100 * p["success_lo_hi"][0]:.1f} to {100 * p["success_lo_hi"][1]:.1f}), fund failure {100 * p["fund_failure"]:.1f}%' for p in v['curve']))
    L.append('')


# ---- the five-way sweep ------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def cells():
    curve = pace_curve()
    Ub = unit['calm']['hundred_year']
    out_rows = []
    for tf, ratio, a, mc, n in itertools.product(GRID['tau_f'], GRID['ratio'], GRID['a'], GRID['m'], GRID['n']):
        th = tf / 100 * ratio
        if th > TAU_M + 1e-12:
            continue                                                # tau_h above tau_m: the model refuses it
        f, rbar = 1 - n / 100, tf / 100 * (a / 100 + (1 - a / 100) * ratio)
        K, prov = f * rbar * mc / 100, n / 100 * TAU0 + f * rbar
        net_dec = [K * q[2] for q in unit['calm']['by_decade']]
        gross_dec = [mc / 100 * prov * q[2] for q in unit['calm']['by_decade']]
        net, gross = K * Ub[2], mc / 100 * prov * Ub[2]
        row = dict(tau_f=tf, ratio=ratio, tau_h=100 * th, a=a, m=mc, n=n, K=K, tau_prov=prov, net_mean=net, net_p10=K * Ub[0], net_p90=K * Ub[3], gross_mean=gross, credit_mean=gross - net,
                   gross_share_of_profit_base_2025=gross / GOS[0], gross_share_of_profit_base_2015_25_top=gross / GOS[1], gross_over_ct_retired=gross / CT_RETIRED, gross_over_ct_today=gross / CT_TODAY,
                   tau_h_at_tau_m=int(th >= TAU_M - 1e-9), n_outside_ons=int(not 41.2 - 1e-9 <= n <= 46.3 + 1e-9), pace_a=pace(K, curve['a']), pace_b=pace(K, curve['b']))
        row.update({f'net_dec{d}': v for d, v in zip(DEC, net_dec)})
        row.update({f'gross_dec{d}': v for d, v in zip(DEC, gross_dec)})
        out_rows.append(row)
    return out_rows


def sweep():
    if not (bnd and unit):
        return
    rows = cells()
    ROWS.extend(rows)
    Ubar = unit['calm']['hundred_year'][2]
    L.extend([f'# 293c: the five-way sweep ({len(rows)} feasible cells of {np.prod([len(v) for v in GRID.values()])}; tau_h <= tau_m = 0.9)', '',
              f'Grid: tau_f {GRID["tau_f"]} %, ratio tau_h / tau_f {GRID["ratio"]}, a {GRID["a"]} %, m {GRID["m"]} % of GDP, n {GRID["n"]} % (30 and 60 lie outside the ONS range 41.2 to 46.3: a stress). Every cell is in `cases.csv`: levy and drain exact (net = K U, gross = m tau_prov U on the unit profile), pace by interpolation in K from the stage 1 boundary.',
              f'What companies pay today: {CT_TODAY:.2f}% of GDP (CT liabilities 2024-25, £87.9bn over 2025 GDP; 19.3% of trading profits, a liabilities-to-trading-profits proxy, not an effective rate; 283r). The corporation tax the levy replaces: {CT_RETIRED}% of GDP (I-D7b). Profit base: gross operating surplus {GOS[0]}% of GDP (2015 to 2025 top {GOS[1]}%).', ''])
    L.extend(['## Regions by net levy (calm paths, 100-year mean)', '',
              f'A cell is in the region of target x when its net mean is within {int(BAND * 100)}% of x. K* is the K that gives x exactly ({1}/U-bar = K; U-bar {Ubar:.2f}). Pace is x* by interpolation of the stage 1 boundary at K*. "Within 1x / 2x" is the gross drain against today\'s business taxes ({CT_TODAY:.2f}% of GDP).', '',
              '| net target, % of GDP | K* | pace x* a / b | cells in the region | tau_f range | tau_h range | a range | m range | n range | gross, % of GDP: min / median / max | cells with gross within 1x / 2x of today\'s taxes | smallest gross multiple of today\'s taxes |', '|---|---|---|---|---|---|---|---|---|---|---|---|'])
    curve = pace_curve()
    for x in TARGETS:
        sel = [r for r in rows if abs(r['net_mean'] - x) <= BAND * x]
        Ks = x / Ubar
        if not sel:
            L.append(f'| {x} | {Ks:.3f} | {f2(pace(Ks, curve["a"]), 1)} / {f2(pace(Ks, curve["b"]), 1)} | 0 | | | | | | | | |')
            continue
        rg = lambda k: f'{min(r[k] for r in sel):g} to {max(r[k] for r in sel):g}'
        g = sorted(r['gross_mean'] for r in sel)
        w1, w2 = sum(r['gross_over_ct_today'] <= 1 for r in sel), sum(r['gross_over_ct_today'] <= 2 for r in sel)
        L.append(f'| {x} | {Ks:.3f} | {f2(pace(Ks, curve["a"]), 1)} / {f2(pace(Ks, curve["b"]), 1)} | {len(sel)} | {rg("tau_f")} | {rg("tau_h")} | {rg("a")} | {rg("m")} | {rg("n")} | {g[0]:.2f} / {g[len(g) // 2]:.2f} / {g[-1]:.2f} | {w1} / {w2} of {len(sel)} | {g[0] / CT_TODAY:.2f}x |')
    L.append('')
    L.extend(['## Net levy and drain by K (the quantities that set the pace)', '', '| K | net, % of GDP (p10 to p90 over paths) | pace a | pace b |', '|---|---|---|---|'])
    for K in (0.02, 0.04, 0.07, 0.10, 0.14, 0.18, 0.23, 0.28, 0.34, 0.40, 0.50, 0.60, 0.70, 0.80, 0.90):
        L.append(f'| {K:.2f} | {K * Ubar:.2f} ({K * unit["calm"]["hundred_year"][0]:.2f} to {K * unit["calm"]["hundred_year"][3]:.2f}) | {f2(pace(K, curve["a"]), 1)} | {f2(pace(K, curve["b"]), 1)} |')
    L.append('')
    L.extend(['## Where the drain is smallest at each net target (best cell per target)', '', '| net target | tau_f | tau_h | a | m | n | net | gross | gross over today\'s taxes | tau_prov |', '|---|---|---|---|---|---|---|---|---|---|'])
    for x in TARGETS:
        sel = [r for r in rows if abs(r['net_mean'] - x) <= BAND * x]
        if sel:
            r = min(sel, key=lambda r: r['gross_mean'])
            L.append(f'| {x} | {r["tau_f"]:g}% | {r["tau_h"]:g}% | {r["a"]:g}% | {r["m"]:g}% | {r["n"]:g}% | {r["net_mean"]:.2f} | {r["gross_mean"]:.2f} | {r["gross_over_ct_today"]:.2f}x | {r["tau_prov"]:.3f} |')
    L.append('')


FROWS = []


def stage2():
    if not FIN:
        return
    rows = final_cells()
    FROWS.extend(rows)
    L.extend(['# 293c stage 2: the 1,000-path cells nearest each boundary (three seeds pooled, 3,000 paths per cell)', '',
              'Success = no political failure; Wilson 95% on the pooled paths. Years from the schedule start; nine median is among the paths that finish within 100 years, "never" the share that does not. x* is the 75% crossing between the x run (linear), where bracketed.', '',
              '| case | sit | x | success at the 75% line, a screening share (95%) | fund failure (diagnostic) | six never | nine never | six median yr | nine median yr | nine p75, all paths |', '|---|---|---:|---|---:|---:|---:|---:|---:|---:|'])
    for r in rows:
        L.append(f"| {r['label']} | {r['sit']} | {r['x']:g} | {pc(r['success'])} ({pc(r['success_lo'])} to {pc(r['success_hi'])}) | {pc(r['fund_failure'])} | {pc(r['six_never'])} | {pc(r['nine_never'])} | {f2(r['years_six_median'], 0)} | {f2(r['years_nine_median'], 0)} | {f2(r['years_nine_p75_all'], 0)} |")
    L.extend(['', '## The 75% boundary at 1,000 paths by three seeds', '', '| case | K | x* a (stage 1) | x* a (stage 2) | x* b (stage 1) | x* b (stage 2) | status a / b |', '|---|---|---|---|---|---|---|'])
    for case in dict.fromkeys(v['case'] for v in bnd.values()):
        cells_ = {}
        for sit in ('a', 'b'):
            pts = sorted((r['x'], r['success']) for r in rows if r['case'] == case and r['sit'] == sit)
            if pts:
                xs, st = crossing([p[0] for p in pts], [p[1] for p in pts])
                cells_[sit] = (xs, st)
                if xs is not None:
                    FINX[(case, sit)] = xs
        a, b = bnd[f'{case}|a'], bnd[f'{case}|b']
        ga, gb = cells_.get('a', (None, '-')), cells_.get('b', (None, '-'))
        L.append(f"| {a['label']} | {f2(a['K']) if a['K'] is not None else '-'} | {f2(a['x_star'])} | {f2(ga[0])} | {f2(b['x_star'])} | {f2(gb[0])} | {ga[1]} / {gb[1]} |")
    L.append('')


section('stage 1', stage1)
section('stage 2', stage2)
section('sweep', sweep)
NO_AXES = "**Failure axes: no axes in this study.** It kept the per-path flags of failure (a political-failure or fund-failure year at 1e-9 of GDP), not each path's maximum gap, years in breach or lowest runway, so the three axes of 382c (severity, persistence, lowest runway from year 50) cannot be printed from its data; the headline run's pages carry them (`results/292c-headline/`). The failure columns below are numerical diagnostics, not material verdicts, and are never a fallback for the axes; \"never\" means not by the horizon. The success share at the 75% line is a screening share, not a verdict, and its size of shortfall is not kept (no axes)."
L.insert(1, '')
L.insert(2, NO_AXES)
open(f'{out}/tables.md', 'w').write('\n'.join(L) + '\n')
if FROWS:
    with open(f'{out}/final.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(FROWS[0]))
        w.writeheader()
        w.writerows(FROWS)
if ROWS:
    keys = list(dict.fromkeys(k for r in ROWS for k in r))
    with open(f'{out}/cases.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(ROWS)
print('\n'.join(L))

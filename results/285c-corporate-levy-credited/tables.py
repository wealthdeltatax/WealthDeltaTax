"""285c tables. Run after the study on Actions:  python -I results/285c-corporate-levy-credited/tables.py out
Stage 1 (boundary): boundary.json and checks.json -> the boundary tables. Stage 2 (final): final.npz -> the per-case report, the verdict table, the drain tables, summary.json and cases.csv.
Every section is built on its own: an error in one is printed in tables.md and does not stop the others. Figures name this study run, the brief (285c) and the commit through the job summary."""
import sys, os, json, csv, traceback, collections
import numpy as np

out = sys.argv[1] if len(sys.argv) > 1 else 'out'
HERE = 'results/285c-corporate-levy-credited'
LINE = 0.75
GOS = (20.4, 23.2)                                                  # gross operating surplus of all corporations, % of GDP: 2025 and the top of the 2015 to 2025 range (283r, ONS)
CT_RETIRED = 3.37                                                   # corporation tax the levy replaces, % of GDP (I-D7b)
CT_TODAY = 87.9 / 3044.6 * 100                                      # CT liabilities 2024-25 over 2025 nominal GDP, % of GDP (283r: HMRC and ONS); 87.9 is 19.3% of trading profits, a proxy, not an effective rate
DEC = tuple(range(10, 101, 10))
L = []
ROWS = []


def wilson(k, n, z=1.959964):
    if n == 0:
        return (float('nan'), float('nan'))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (float(c - h), float(c + h))


def q4(v):
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    if not len(v):
        return [float('nan')] * 4
    return [float(np.percentile(v, 10)), float(np.percentile(v, 50)), float(v.mean()), float(np.percentile(v, 90))]


def pc(v, d=1):
    return '-' if v is None or not np.isfinite(v) else f'{100 * v:.{d}f}%'


def f2(v, d=2):
    return '-' if v is None or not np.isfinite(v) else f'{v:.{d}f}'


def section(title, fn):
    try:
        fn()
    except Exception:
        L.extend([f'# {title}', '', 'This section failed:', '```', traceback.format_exc(), '```', ''])


def crossing(xs, succ):
    if succ[0] < LINE:
        return f'below {xs[0]:g}'
    for i in range(1, len(xs)):
        if succ[i] < LINE:
            return f'{xs[i - 1] + (succ[i - 1] - LINE) / (succ[i - 1] - succ[i]) * (xs[i] - xs[i - 1]):.2f}'
    return f'above {xs[-1]:g}'


# ---- stage 1 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def stage1():
    for name in ('checks', 'boundary'):
        if not os.path.exists(f'{out}/{name}.json'):
            return
    c = json.load(open(f'{out}/checks.json'))
    L.extend(['# 285c stage 1: neutral check and wiring', '', f'Neutral check against 268c\'s stored first-1,000-path council figures at its x_used (seed 20261118, scenario none). Differences: **{c["differences"]}**.', '',
              '| sit | x | political failures (this run / 268c) | fund failures (this run / 268c) | differences |', '|---|---|---|---|---|'])
    for sit, v in c['neutral'].items():
        L.append(f'| {sit} | {v["this_run"]["x"]} | {v["this_run"]["political_failures"]} / {v["stored_268c"]["political_failures"]} | {v["this_run"]["fund_failures"]} / {v["stored_268c"]["fund_failures"]} | {v["differences"]} |')
    b = json.load(open(f'{out}/boundary.json'))
    L.extend(['', f'# 285c stage 1: the 75% boundary of each case (seeds {b["seeds"]}, {b["paths_per_seed"]} paths each, pooled; scenario none)', ''])
    for sit in ('a', 'b'):
        L.extend([f'## Situation {sit}', '', '| case | status | x* | nearest x |', '|---|---|---|---|'])
        for v in b['cases'].values():
            if v['sit'] == sit:
                L.append(f'| {v["label"]} | {v["status"]} | {f2(v["x_star"])} | {", ".join(str(x) for x in v["nearest_x"])} |')
        L.append('')


# ---- stage 2 -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def load():
    z = np.load(f'{out}/final.npz')
    parts = collections.defaultdict(lambda: collections.defaultdict(list))
    for k in z.files:
        head, field = k.rsplit('|', 1)
        group, case, sit, x, adv, sh, seed = head.split('|')
        parts[(group, case, sit, x, adv, sh)][field].append(z[k])
    return {k: {f: np.concatenate(v, axis=-1) for f, v in d.items()} for k, d in parts.items()}


def stats(r):
    """Headline figures of one pooled cell."""
    pf, ff = r['political_failure'] > 0, r['fund_failure'] > 0
    n = len(pf)
    k = int((~pf).sum())
    lo, hi = wilson(k, n)
    d = dict(paths=n, success=k / n, success_lo=lo, success_hi=hi, fund_failure=float(ff.mean()))
    for nm in ('six', 'nine'):
        y = r[f'years_{nm}']
        d[f'years_{nm}'] = q4(y)
        d[f'never_{nm}'] = float(np.isnan(y).mean())
    for key, num in (('net', 'M1b'), ('gross', 'gross')):
        d[f'{key}_pct_gdp_100yr_mean'] = float(r[num].mean())
    return d


def share(r, which):
    """Per-path decade means: the net levy over (M1a + net) or the gross levy over (M1a + gross); nan where the denominator is nil. Shape (10, P)."""
    m1a, num = r['M1a'], r['M1b'] if which == 'net' else r['gross']
    den = m1a + num
    return np.where(den > 1e-9, num / np.where(den > 1e-9, den, 1.0), np.nan)


def final():
    if not os.path.exists(f'{out}/final.npz'):
        return
    R = load()
    S = {k: stats(r) for k, r in R.items()}
    b1 = json.load(open(f'{HERE}/stage1/boundary.json'))['cases']
    label = {v['case']: v['label'] for v in b1.values()}
    meta = json.load(open(f'{out}/final.json'))
    L.extend([f'# 285c stage 2: {meta["runs"]} runs of {meta["paths"]} paths by seeds {meta["seeds"]} ({meta["planned"] - meta["runs"]} planned runs not made), {meta["minutes"]} min', '',
              'Pooled over the three seeds: 3,000 paths per cell, Wilson 95% intervals. Success is political success (no unmet committed replacement in any year); the 75% line is a screening line. Years are counted from the schedule start; "never" is the share of paths that do not complete within 100 years. Ranges are low and high values of 283r (OA-20261205-07), not P10 and P90.', ''])
    for (g, case, sit, x, adv, sh), d in sorted(S.items()):
        ROWS.append(dict(group=g, case=case, sit=sit, x=x, scenario=adv, levy_shocked=sh, **{k: (json.dumps(v) if isinstance(v, list) else v) for k, v in d.items()}))
    json.dump({'|'.join(k): v for k, v in S.items()}, open(f'{out}/summary.json', 'w'))

    # 1. per case: success at the three x nearest the boundary
    L.extend(['## 1. Each case at the three x nearest its boundary (scenario none)', '', 'The boundary x is the linear crossing of the 75% line over the three x (3,000 paths each); x* of stage 1 (five seeds of 200 paths) is beside it.', ''])
    for sit in ('a', 'b'):
        L.extend([f'### Situation {sit}', '', '| case | x* (stage 1) | boundary x (stage 2) | x | success at the 75% line, a screening share (95% interval) | fund failure (diagnostic) | six: years p10 / median / mean / p90; never | nine: median; never |', '|---|---|---|---|---|---|---|---|'])
        for case in label:
            cells = sorted(((float(k[3]), k) for k in S if k[0] == 'near' and k[1] == case and k[2] == sit))
            if not cells:
                continue
            bx = crossing([c[0] for c in cells], [S[c[1]]['success'] for c in cells])
            first = True
            for xv, k in cells:
                d = S[k]
                y6 = d['years_six']
                L.append(f'| {label[case] if first else ""} | {f2(b1[f"{case}|{sit}"]["x_star"]) if first else ""} | {bx if first else ""} | {xv:g} | {pc(d["success"])} ({pc(d["success_lo"])} to {pc(d["success_hi"])}) | {pc(d["fund_failure"])} | '
                         f'{" / ".join(f2(v, 1) for v in y6)}; {pc(d["never_six"], 0)} | {f2(d["years_nine"][1], 1)}; {pc(d["never_nine"], 0)} |')
                first = False
        L.append('')

    # 2. levy share of receipts by decade, per case at its middle x
    L.extend(['## 2. The levy\'s share of receipts by decade', '', 'Per path, decade means: net = M1b / (M1a + M1b), the part the fund receives; gross = gross levy / (M1a + gross levy), what the companies hand over against the WDT receipts. Cells give p10 / median / mean / p90 over 3,000 paths, at the middle of the three x nearest the boundary.', ''])
    for sit in ('a', 'b'):
        for case in ('constant', 'central', 'corner_low', 'corner_high'):
            cells = sorted(((float(k[3]), k) for k in S if k[0] == 'near' and k[1] == case and k[2] == sit))
            if not cells:
                continue
            xv, k = cells[len(cells) // 2]
            r = R[k]
            L.extend([f'**{label[case]}, situation {sit}, x {xv:g}**', '', '| decade ending | net share | gross share |', '|---|---|---|'])
            sn, sg = share(r, 'net'), share(r, 'gross')
            for i, dd in enumerate(DEC):
                L.append(f'| year {dd} | {" / ".join(pc(v) for v in q4(sn[i]))} | {" / ".join(pc(v) for v in q4(sg[i]))} |')
            L.append('')
    for (g, case, sit, x, adv, sh), r in sorted(R.items()):
        if g != 'near':
            continue
        sn, sg = share(r, 'net'), share(r, 'gross')
        for i, dd in enumerate(DEC):
            ROWS.append(dict(group='share_by_decade', case=case, sit=sit, x=x, scenario=adv, levy_shocked=sh, decade=dd, net_share_p10_med_mean_p90=json.dumps(q4(sn[i])), gross_share_p10_med_mean_p90=json.dumps(q4(sg[i]))))

    # 3. verdict table
    L.extend(['## 3. Verdict table: 268c\'s headline rows under the credited levy', '', 'The constant row is 268c\'s own pace (x 23.7 and 49.4; first 3,000 paths of its draws, so within sampling of the 10,000-path rows of 268c). The credited rows are at each case\'s own boundary x (stage 1 `x used`), the pace it supports; the last column is each case at 268c\'s pace. '
              'Success under A1 to A4 is shown with the levy\'s return shocked with the scenario, and (in brackets) unshocked as in 268c: 268c\'s scenarios stall or crash the households\' growth and the fund\'s return only.', ''])
    for sit in ('a', 'b'):
        L.extend([f'### Situation {sit}', '', '| case | x | success at the 75% line, a screening share (95% interval) | fund failure (diagnostic) | six: median (p10 to p90); never | nine: median; never | A1 | A2 | A3 | A4 | success at 268c\'s pace |', '|---|---|---|---|---|---|---|---|---|---|---|'])
        for case in ('constant', 'corner_low', 'central', 'corner_high'):
            ks = [k for k in S if k[0] == 'verdict' and k[1] == case and k[2] == sit and k[4] == 'none']
            if not ks:
                continue
            k0 = ks[0]
            d = S[k0]
            xs_, adv_cells = k0[3], []
            for adv in ('A1', 'A2', 'A3', 'A4'):
                sh = S.get(('verdict', case, sit, xs_, adv, 'sh'))
                ns = S.get(('verdict', case, sit, xs_, adv, 'ns'))
                adv_cells.append(f'{pc(sh["success"], 0)} ({pc(ns["success"], 0)})' if sh and ns else pc((ns or sh)['success'], 0) if (ns or sh) else '-')
            p268 = S.get(('pace268', case, sit, next((k[3] for k in S if k[0] == 'pace268' and k[1] == case and k[2] == sit), ''), 'none', 'ns')) or (d if case == 'constant' else None)   # constant: its verdict row is at 268c's pace
            L.append(f'| {label[case]} | {xs_} | {pc(d["success"])} ({pc(d["success_lo"])} to {pc(d["success_hi"])}) | {pc(d["fund_failure"])} | {f2(d["years_six"][1], 0)} ({f2(d["years_six"][0], 0)} to {f2(d["years_six"][3], 0)}); {pc(d["never_six"], 0)} | '
                     f'{f2(d["years_nine"][1], 0)}; {pc(d["never_nine"], 0)} | {" | ".join(adv_cells)} | {pc(p268["success"]) if p268 else "-"} |')
        L.append('')

    # 4. the drain on companies
    L.extend(['## 4. The drain on companies', '', f'Gross levy = what the listed companies pay (the credit nets against shareholders inside the household base, so only the net part, (1 - s_in) of it, falls on holders outside the base; shareholders inside bear nothing net of the credit). '
              f'Shares of the corporate profit base use gross operating surplus, {GOS[0]}% of GDP (2025; the 2015 to 2025 range is {GOS[0]} to {GOS[1]}%); the multiple of the corporation tax it replaces uses {CT_RETIRED}% of GDP (I-D7b); '
              f'what companies pay today is £87.9bn of CT liabilities in 2024-25, about {CT_TODAY:.2f}% of 2025 GDP (£3,044.6bn), **19.3% of trading profits: a liabilities-to-trading-profits proxy, not an effective rate** (283r, OA-20261205-07). Constant 2.82% is shown for comparison.', ''])
    for sit in ('a', 'b'):
        L.extend([f'### Situation {sit}: gross levy by decade, calm paths (percent of GDP, p10 / median / mean / p90 over 3,000 paths of the decade mean)', '', '| case | x | ' + ' | '.join(f'yr {dd}' for dd in DEC) + ' |', '|---|---|' + '---|' * len(DEC)])
        for case in ('constant', 'corner_low', 'central', 'corner_high'):
            k = next((k for k in sorted(R) if k[0] == 'verdict' and k[1] == case and k[2] == sit and k[4] == 'none'), None)
            if k:
                L.append(f'| {label[case]} | {k[3]} | ' + ' | '.join('/'.join(f2(v, 3) for v in q4(R[k]['gross'][i])) for i in range(len(DEC))) + ' |')
        L.extend(['', f'### Situation {sit}: the 100-year mean gross levy against its yardsticks (calm paths)', '', '| case | gross, % of GDP | share of profit base (20.4% / 23.2%) | multiple of the CT it replaces (3.37%) | multiple of what companies pay today (2.89%) | net (outside holders), % of GDP | credit (inside holders), % of GDP |', '|---|---|---|---|---|---|---|'])
        for case in ('constant', 'corner_low', 'central', 'corner_high'):
            k = next((k for k in sorted(R) if k[0] == 'verdict' and k[1] == case and k[2] == sit and k[4] == 'none'), None)
            if k:
                gm, nm = float(R[k]['gross'].mean()), float(R[k]['M1b'].mean())
                L.append(f'| {label[case]} | {gm:.3f} | {100 * gm / GOS[0]:.2f}% / {100 * gm / GOS[1]:.2f}% | {gm / CT_RETIRED:.3f} | {gm / CT_TODAY:.3f} | {nm:.3f} | {gm - nm:.3f} |')
        L.append('')
        for case in ('central', 'corner_high'):
            L.extend([f'### Situation {sit}: {label[case]}: gross levy in calm and adverse scenarios (mean over paths of the decade mean, % of GDP; levy shocked with the scenario)', '', '| scenario | ' + ' | '.join(f'yr {dd}' for dd in DEC) + ' | 100-yr mean |', '|---|' + '---|' * (len(DEC) + 1)])
            ks = {adv: next((k for k in sorted(R) if k[0] == 'verdict' and k[1] == case and k[2] == sit and k[4] == adv and k[5] == ('ns' if adv == 'none' else 'sh')), None) for adv in ('none', 'A1', 'A2', 'A3', 'A4')}
            for adv, k in ks.items():
                if k:
                    gm = R[k]['gross']
                    L.append(f'| {"calm" if adv == "none" else adv} | ' + ' | '.join(f2(float(gm[i].mean()), 3) for i in range(len(DEC))) + f' | {float(gm.mean()):.3f} |')
            L.extend(['', f'p10 / p90 of the same, window of the shock (A1 years 30 to 49, decades 40 and 50; A2 year 40; A3 years 20 to 59; A4 years 30 and 60), in decade 50: ' +
                      '; '.join(f'{"calm" if adv == "none" else adv} {f2(q4(R[k]["gross"][4])[0], 3)} / {f2(q4(R[k]["gross"][4])[3], 3)}' for adv, k in ks.items() if k), ''])
    for (g, case, sit, x, adv, sh), r in sorted(R.items()):
        if g == 'verdict':
            for i, dd in enumerate(DEC):
                ROWS.append(dict(group='gross_levy_by_decade', case=case, sit=sit, x=x, scenario=adv, levy_shocked=sh, decade=dd, gross_p10_med_mean_p90=json.dumps(q4(r['gross'][i])), net_p10_med_mean_p90=json.dumps(q4(r['M1b'][i]))))


section('stage 1', stage1)
section('stage 2', final)
NO_AXES = "**Failure axes: no axes in this study.** It kept the per-path flags of failure (a political-failure or fund-failure year at 1e-9 of GDP), not each path's maximum gap, years in breach or lowest runway, so the three axes of 382c (severity, persistence, lowest runway from year 50) cannot be printed from its data; the headline run's pages carry them (`results/292c-headline/`). The failure columns below are numerical diagnostics, not material verdicts, and are never a fallback for the axes; \"never\" means not by the horizon. The success share at the 75% line is a screening share, not a verdict, and its size of shortfall is not kept (no axes)."
L.insert(1, '')
L.insert(2, NO_AXES)
open(f'{out}/tables.md', 'w').write('\n'.join(L) + '\n')
if ROWS:
    keys = list(dict.fromkeys(k for r in ROWS for k in r))
    with open(f'{out}/cases.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(ROWS)
print('\n'.join(L))

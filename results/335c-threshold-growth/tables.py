"""335c tables. Reads DIR (contrib.json and replace.json, whichever exist): python -I results/335c-threshold-growth/tables.py DIR. Writes DIR/tables.md. A section that raises says so and the rest runs."""
import sys, os, json, traceback

D = sys.argv[1] if len(sys.argv) > 1 else 'out'
rd = lambda f: json.load(open(f'{D}/{f}')) if os.path.exists(f'{D}/{f}') else None
pp = lambda v: '-' if v is None or v != v else f'{100 * v:.2f}'
pc = lambda v: '-' if v is None or v != v else f'{100 * v:.1f}%'
f2 = lambda v: '-' if v is None or v != v else f'{v:.2f}'
L = ['# 335c: why the lowest wealth lines grow faster than the threshold', '']
NAMES = dict(start_mix='class returns at year-1 weights', drift='drift of the class weights', debt_rule='debt rule (negative balance earns 0)', saving='new saving', accrual='pension accrual', total='total')


def section(name, fn):
    try:
        fn()
    except Exception:
        L.extend([f'## {name}', '', 'This section failed:', '```', traceback.format_exc()[-1500:], '```', ''])


def contrib():
    c = rd('contrib.json')
    if not c:
        return
    L.extend([f"Contrib stage: commit {c['commit']}, seed {c['seed']}, kernel run {c['n']} paths. Percentages are points of the line's opening wealth, a year; means are over years 1 to 100 of the untaxed mean-path walk "
              "(scenario class rates, no path deviation, no tax: a line below the threshold pays nothing). Situations: raw = no reinvestment boost, a = 1.1% (net financial and pension, s 68.64%), b = 2.1% (all four classes, +3.509 pp).", ''])
    for sit, r in c['sits'].items():
        if 'failed' in r:
            L.extend([f'## Situation {sit} failed', '```', r['failed'], '```', ''])
            continue
        lab = r['labels']
        L.extend([f"## Situation {sit} (x {r['x']}, GDP per head {pp(r['gdp_g'])}% a year, class rates: " + ', '.join(f'{k} {pp(v)}%' for k, v in r['class_rates'].items()) + f", income growth {pp(r['income_growth'])}%; max split check {r['check_max_abs']:.1e})", '',
                  '### Growth of the lines and where it comes from (mean over years 1 to 100, percentage points)', '',
                  '| line | wealth / threshold, year 1 | growth a year: mean path (307c measure) | growth a year: kernel median (307c) | first year above: mean path / kernel median | start-mix returns | drift of mix | debt rule | saving | pension accrual | reinvested yield (255c, a only) | total (mean of yearly) |',
                  '|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|'])
        for i, lb in enumerate(lab):
            k = r['kernel']
            fy = k['first_year'][i]
            L.append(f"| {lb} | {f2(r['ratio_year1'][i])} | {pp(r['growth_meanpath_307'][i])} | {pp(k['growth'][i])} | {r['first_above_meanpath'][i] or 'never'} / {fy['median'] or 'never'} ({pc(fy['never'])} never) | "
                     + ' | '.join(pp(r['mean'][p][i]) for p in ('start_mix', 'drift', 'debt_rule', 'saving', 'accrual')) + f" | {pp(r['mean']['total'][i] - sum(r['mean'][p][i] for p in ('start_mix', 'drift', 'debt_rule', 'saving', 'accrual')))} | {pp(r['mean']['total'][i])} |")
        L.extend(['', f"Kernel: index growth {pp(r['kernel']['index_growth'])}% a year, {r['kernel']['phases']} death phases; the walk above and the kernel agree when the line is untaxed and the path deviation averages out.", '',
                  '### The lowest lines by year (percentage points of opening wealth; the year\'s growth and its parts)', '', '| line | year | total | start-mix returns | drift | debt rule | saving | accrual | property | net financial | physical | pension |', '|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|'])
        for i in range(min(6, len(lab))):
            for j, y in enumerate(r['snap_years']):
                if y in (1, 10, 30, 100):
                    L.append(f"| {lab[i]} | {y} | " + ' | '.join(pp(r['snap'][p][j][i]) for p in ('total', 'start_mix', 'drift', 'debt_rule', 'saving', 'accrual', 'ret_property', 'ret_net_financial', 'ret_physical', 'ret_pension')) + ' |')
        L.extend(['', '### Inputs of the lines (year 1)', '', '| line | wealth £m per adult | income £m a year | saving ratio | pension accrual | property | net financial | physical | pension (shares of wealth) |', '|---|---:|---:|---:|---:|---:|---:|---:|---:|'])
        for i, lb in enumerate(lab):
            L.append(f"| {lb} | {r['wealth'][i]:.4f} | {r['income'][i]:.4f} | {f2(r['saving_ratio'][i])} | {f2(r['accrual_share'][i])} | " + ' | '.join(f2(r['start_weights'][c][i]) for c in ('property', 'net_financial', 'physical', 'pension')) + ' |')
        L.append('')


def replace():
    c = rd('replace.json')
    if not c:
        return
    L.extend([f"## Replaced rates (replace stage: commit {c['commit']}, seed {c['seed']}, {c['n']} paths)", '',
              'D1-D5 / D1-D10a: the lines whose yearly growth is capped at the rate by a shift of the mean-path excess (a driver patch; the model run is the first row of each situation). Payer share = share of adults paying, median over paths.', '',
              '| case | rate | lines | payers y1 | y20 | y50 | y70 | y100 | mean y100 | paths all paying y100 | nine never fully replaced | nine median year | six never | six median year | fund failure (diagnostic) | political failure (diagnostic) | lowest-lines growth, mean path (D1 / D3 / D5) |',
              '|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|'])
    for key, r in c['cases'].items():
        if 'failed' in r:
            L.append(f'| {key} | failed | | | | | | | | | | | | | | | `{r["failed"][-200:]!r}` |')
            continue
        p = r['payers_median']
        cg = r['cagr_meanpath']
        L.append(f"| {key} | {'model' if r['rate'] is None else pp(r['rate']) + '%'} | {r['lines'] or '-'} | {pc(p[0])} | {pc(p[19])} | {pc(p[49])} | {pc(p[69])} | {pc(p[-1])} | {pc(r['payers_mean_y100'])} | {pc(r['payers_y100_all'])} | "
                 f"{pc(r['nine_never'])} | {r['nine_median_year'] or '-'} | {pc(r['six_never'])} | {r['six_median_year'] or '-'} | {pc(r['fund_failure'])} | {pc(r['political_failure'])} | {pp(cg[0])} / {pp(cg[2])} / {pp(cg[4])} |")
    L.append('')


section('contrib', contrib)
section('replace', replace)
NO_AXES = "**Failure axes: no axes in this study.** It kept the per-path flags of failure (a political-failure or fund-failure year at 1e-9 of GDP), not each path's maximum gap, years in breach or lowest runway, so the three axes of 382c (severity, persistence, lowest runway from year 50) cannot be printed from its data; the headline run's pages carry them (`results/292c-headline/`). The failure columns below are numerical diagnostics, not material verdicts, and are never a fallback for the axes; \"never\" means not by the horizon."
L.insert(1, '')
L.insert(2, NO_AXES)
open(f'{D}/tables.md', 'w').write('\n'.join(L) + '\n')
print('\n'.join(L))

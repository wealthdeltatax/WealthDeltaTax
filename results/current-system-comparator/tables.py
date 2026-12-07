"""308c tables: reads OUT/{rows,marks,checks}.jsonl and meta.json from `run.py`; writes OUT/tables.md and OUT/cells.csv. Run: python -I results/current-system-comparator/tables.py DIR.
Every cell pools three seeds of 200 paths per (situation, path, scenario). Gap = spending less revenue, percent of GDP; a year "has a gap" above 0.1. `largest gap` is the per-path maximum (P10 / median / P90 across paths); `run` is the longest
run of years with a gap (median / P90); `>3`, `>10` the share of paths with a run longer than 3 and 10 years; `any` the share with any gap year; `vol` the median sd of the annual change of the revenue share (pp). A section that raises
prints 'This section failed' with the last traceback line."""
import sys, json, csv, traceback

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
L = lambda f: [json.loads(l) for l in open(f'{OUT}/{f}')]
ROWS, MARKS, CHECKS = L('rows.jsonl'), L('marks.jsonl'), L('checks.jsonl')
META = json.load(open(f'{OUT}/meta.json'))
MD = []
IDX = {}
for r in ROWS:
    IDX[(r['sit'], r['path'], r['scen'], r['system'], r['unit'], r['response'], r['age'], r['ero'], r['variant'])] = r
PATHS = ('fixed', 'w10m_n100_log_linear')
PN = {'fixed': 'fixed threshold', 'w10m_n100_log_linear': '10m start over 100 years'}


def w(s=''):
    MD.append(s)


def get(sit, path, scen, system, resp='R2', unit='nine', age=0.0, ero=0.0, var=''):
    return IDX.get((sit, path, scen, system, unit, resp, age, ero, var))


def cell(r):
    if r is None:
        return 'n/a'
    return (f"{r['gap_max'][0]:.1f} / {r['gap_max'][1]:.1f} / {r['gap_max'][2]:.1f} | {r['run'][1]:.0f} / {r['run'][2]:.0f} | {100 * r['any_gap']:.0f}% | {100 * r['run_gt3']:.0f}% | {100 * r['run_gt10']:.0f}% | {r['vol']:.2f}")


HDR = '| largest gap, P10 / median / P90 | run, median / P90 | any | >3 | >10 | vol |'
SEP = '|---|---|---:|---:|---:|---:|'


def section(name, fn):
    try:
        fn()
    except Exception:
        w(f'*This section failed ({name}): {traceback.format_exc().splitlines()[-1]}*')
        w()


def record():
    w('# 308c: the current tax system under the same draws and shocks as the WDT')
    w()
    w(f"Run record: commit {META['commit']}, {META['minutes']} min, seeds {META['seeds']}, {META['paths']} paths each, {META['jobs']} jobs. The 268c council, tranche levy net 1% of GDP, decoupled retirement, 299c's base pace; the unit is the nine taxes "
      f"(model-specs/comparator.md). Gap threshold {META['gap_min']}% of GDP. The council's GDP growth is the same on every path (spec section 3): the current system moves on the draws only through the asset channel (R2) and the no-growth shocks.")
    w()
    w('## The identities of spec section 2 (scenario none, zero drift, no response)')
    w()
    mx = lambda k: max(c[k] for c in CHECKS)
    w(f"Over {len(CHECKS)} runs: the current system's revenue minus the pack's shares, largest absolute difference {mx('max_abs_cur_minus_pack'):.1e} (0 differences); WDT revenue minus current revenue minus M1, {mx('max_abs_W_minus_cur_minus_M1'):.1e}; "
      f"sum of PHI x b minus M1d, {mx('max_abs_sumPhiB_minus_M1d'):.1e}.")
    w()


def headline():
    w('## Headline: scenario none, zero drift, nine taxes')
    w()
    w('R0 fixed shares (the current system has no gap by construction); R1 GDP response (no GDP shock in the draws, so also no gap); R2 adds the asset response (D15 central eta). WDT rows are the same runs.')
    w()
    for sit in ('a', 'b'):
        w(f'### Situation {sit}')
        w()
        w('| path | response | system ' + HDR)
        w('|---|---|---' + SEP)
        for path in PATHS:
            for resp in ('R0', 'R2'):
                for system in ('current', 'WDT'):
                    w(f"| {PN[path]} | {resp} | {system} | {cell(get(sit, path, 'none', system, resp))} |")
        w()


def scenarios():
    w('## Shocks (both systems, the same run), response R2, zero drift, nine taxes')
    w()
    w('A1 to A4 hit asset values and the fund (not GDP); ng5, ng10, ng20 stop real GDP growth for ten years from year 5, 10, 20. At R0 and R1 the current system has no gap under A1 to A4.')
    w()
    for sit in ('a', 'b'):
        w(f'### Situation {sit}')
        w()
        w('| path | scenario | system ' + HDR)
        w('|---|---|---' + SEP)
        for path in PATHS:
            for scen in ('A1', 'A2', 'A3', 'A4', 'ng5', 'ng10', 'ng20'):
                for system in ('current', 'WDT'):
                    w(f"| {PN[path]} | {scen} | {system} | {cell(get(sit, path, scen, system))} |")
        w()


def drift():
    w('## Drift sweep: ageing a (pp of GDP per decade) x labour-share fall d (% per decade), scenario none, nine taxes')
    w()
    w('Each cell: share of paths with a run of gap years longer than 10 (current / WDT), and the median largest gap (current / WDT). Never a forecast.')
    w()
    for sit in ('a', 'b'):
        for path in PATHS:
            for resp in ('R0', 'R2'):
                w(f'### Situation {sit}, {PN[path]}, response {resp}')
                w()
                w('| a \\ d | ' + ' | '.join(f'{d:g}' for d in (0.0, 2.5, 5.0)) + ' |')
                w('|---|---|---|---|')
                for a in (0.0, 1.5, 3.0):
                    cells = []
                    for d in (0.0, 2.5, 5.0):
                        c, x = get(sit, path, 'none', 'current', resp, age=a, ero=d), get(sit, path, 'none', 'WDT', resp, age=a, ero=d)
                        cells.append(f"{100 * c['run_gt10']:.0f}% / {100 * x['run_gt10']:.0f}%; {c['gap_max'][1]:.1f} / {x['gap_max'][1]:.1f}")
                    w(f'| {a:g} | ' + ' | '.join(cells) + ' |')
                w()


def variants():
    w('## One at a time: each elasticity and the response window at its low and high (R2, scenario ng10: GDP growth zero for ten years from year 10, zero drift, nine taxes)')
    w()
    tags = sorted({r['variant'] for r in ROWS if r['variant']})
    for sit in ('a', 'b'):
        w(f'### Situation {sit}, fixed threshold')
        w()
        w('| variant | current: any / >10 / median largest gap | WDT: any / >10 / median largest gap |')
        w('|---|---|---|')
        for tag in [''] + tags:
            c, x = get(sit, 'fixed', 'ng10', 'current', var=tag), get(sit, 'fixed', 'ng10', 'WDT', var=tag)
            f = lambda r: f"{100 * r['any_gap']:.0f}% / {100 * r['run_gt10']:.0f}% / {r['gap_max'][1]:.1f}"
            w(f"| {tag or 'central'} | {f(c)} | {f(x)} |")
        w()


def six():
    w('## The six taxes of phase 1 as the unit (scenario none, zero drift)')
    w()
    w('Spending to be funded is the six taxes\' share today (8.11% of GDP); the WDT arm\'s relief is net of the retired receipts of taxes 7 to 9.')
    w()
    for sit in ('a', 'b'):
        w(f'### Situation {sit}')
        w()
        w('| path | response | system ' + HDR)
        w('|---|---|---' + SEP)
        for path in PATHS:
            for resp in ('R0', 'R2'):
                for system in ('current', 'WDT'):
                    w(f"| {PN[path]} | {resp} | {system} | {cell(get(sit, path, 'none', system, resp, unit='six'))} |")
        w()


def marks():
    w('## The WDT\'s marks of these runs beside the current system\'s equivalents (scenario none, response R2, zero drift)')
    w()
    w('Marks: political success; fund failure (`insolvent_year > 0`, the 301c definition, an unpaid running cost counts); unpaid refund / unpaid cost in years 1 to 5; years to replace the six and the nine (median, share not finished in 100 years). '
      'Equivalent for the current system: the share of paths with a gap run over 3 years and over 10 years.')
    w()
    w('| sit | path | success | fund failure | unpaid refund y1-5 | unpaid cost y1-5 | six: median / never | nine: median / never | current: gap run >3 / >10 | WDT: gap run >3 / >10 |')
    w('|---|---|---:|---:|---:|---:|---|---|---|---|')
    for m in MARKS:
        if m['scen'] != 'none':
            continue
        n = m['n']
        c, x = get(m['sit'], m['path'], 'none', 'current'), get(m['sit'], m['path'], 'none', 'WDT')
        yr = lambda d: f"{d['median']:.0f} / {100 * (1 - d['done']):.0f}%" if d['median'] is not None else f"n/a / {100 * (1 - d['done']):.0f}%"
        w(f"| {m['sit']} | {PN[m['path']]} | {100 * m['success'] / n:.1f}% | {100 * m['fund_fail'] / n:.1f}% | {100 * m['refund_unpaid_y1_5'] / n:.1f}% | {100 * m['cost_unpaid_y1_5'] / n:.1f}% | {yr(m['six_years'])} | {yr(m['nine_years'])} | "
          f"{100 * c['run_gt3']:.0f}% / {100 * c['run_gt10']:.0f}% | {100 * x['run_gt3']:.0f}% / {100 * x['run_gt10']:.0f}% |")
    w()


def csv_out():
    keys = list(ROWS[0])
    flat = []
    for r in ROWS:
        d = {k: v for k, v in r.items() if k not in ('gap_max', 'run')}
        for nm, v in (('gap_max', r['gap_max']), ('run', r['run'])):
            for p, x in zip(('p10', 'p50', 'p90'), v):
                d[f'{nm}_{p}'] = x
        flat.append(d)
    with open(f'{OUT}/cells.csv', 'w', newline='') as fh:
        wr = csv.DictWriter(fh, fieldnames=list(flat[0]))
        wr.writeheader()
        wr.writerows(flat)


for nm, fn in (('record', record), ('headline', headline), ('scenarios', scenarios), ('drift', drift), ('variants', variants), ('six', six), ('marks', marks), ('csv', csv_out)):
    section(nm, fn)
open(f'{OUT}/tables.md', 'w').write('\n'.join(MD) + '\n')
print('\n'.join(MD))

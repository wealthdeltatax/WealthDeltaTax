"""308c tables: reads OUT/{rows,marks,checks}.jsonl and meta.json from `run.py`; writes OUT/tables.md and OUT/cells.csv. Run: python -I results/308c-current-system-comparator/tables.py DIR.
Every cell pools three seeds of 200 paths per (situation, path, scenario). Gap = spending less revenue, percent of GDP; a year "has a gap" above 0.1. `largest gap` is the per-path maximum (P10 / median / P90 across paths); `run` is the longest
run of years with a gap (median / P90); `>3`, `>10` the share of paths with a run longer than 3 and 10 years; `any` the share with any gap year; `vol` the median sd of the annual change of the revenue share (pp). A section that raises
prints 'This section failed' with the last traceback line."""
import os, sys, json, csv, traceback

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
L = lambda f: [json.loads(l) for l in open(f'{OUT}/{f}')]
ROWS, MARKS, CHECKS = L('rows.jsonl'), L('marks.jsonl'), L('checks.jsonl')
REACH = L('reach.jsonl') if os.path.exists(f'{OUT}/reach.jsonl') else []
INPUTS = {r['id']: r for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'inputs-real.csv'), encoding='utf-8'))}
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
                w('| a \\ d | ' + ' | '.join(f'{d:g}' for d in META['ero']) + ' |')
                w('|---|---|---|---|')
                for a in META['age']:
                    cells = []
                    for d in META['ero']:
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


def ranges():
    w('## The ranges of this run (378c S2)')
    w()
    w(f"Ranges: **{META.get('ranges', 'judgement')}**. Ageing a = {META['age']} pp of GDP a decade, labour-share erosion d = {META['ero']} % a decade (low, central, high). With `real` the central ageing is the OBR long-run order of magnitude (inputs-real.csv `ageing`) and the erosion is zero or the "
      "ONS labour-share trend over two windows (`erosion`); the ends of ageing are the old judgement sweep. The elasticities to GDP, the window and the wealth response eta are the old judgement rows, kept as sensitivities (inputs-real.csv status column); no response is given a central value the evidence does not support. "
      f"The starting receipts are the **{META.get('vintage', 'pack')}** vintage: " + ("the real series (OBR October 2026 outturn, National Accounts basis; the nine sum to " + f"{META['b0_nine']}% of GDP), with the WDT's relief re-sized to them at the same retirement pace (relief = M1 + sum PHI x B0; the pace is not re-solved). The pack vintage (31.46%) is the sensitivity: run 48979981730." if META.get('vintage') == 'real' else "the pack's old vintage (31.46% for the nine), as run 8 uses; the real series is the sensitivity table below."))
    w()


def reach():
    w('## Receipts per unit of household wealth (zero drift, no shock): how the base erodes when wealth outgrows income')
    w()
    w('Index = (receipts as % of GDP in year t / receipts in year 1) / (household wealth over GDP in year t / year 1). It is 1 when receipts keep pace with wealth, and falls toward 1/(wealth multiple) when receipts follow income and not wealth. Median wealth multiple = household wealth over GDP '
      'against year 1. R0 = receipts fixed at today\'s shares of GDP (no response); R2 = GDP and asset response at the old judgement central. P10 / median / P90 across the pooled paths. This measures what the instrument holds, it is not an estimate of UK behaviour: '
      'the 0.5 asset response of R2 is a judgement and the draws carry no wage or realisation response.')
    w()
    for sit in ('a', 'b'):
        for path in PATHS:
            rows = [r for r in REACH if r['sit'] == sit and r['path'] == path]
            if not rows:
                continue
            w(f'### Situation {sit}, {PN[path]}')
            w()
            w('| year | wealth multiple (median) | current R0 | current R2 | WDT R0 | WDT R2 | current receipts % GDP, R2 (median) |')
            w('|---|---:|---|---|---|---|---:|')
            for y in sorted({r['year'] for r in rows}):
                g = {(r['system'], r['response']): r for r in rows if r['year'] == y}
                f = lambda k: f"{g[k]['index_p10']:.2f} / {g[k]['index_p50']:.2f} / {g[k]['index_p90']:.2f}" if k in g else 'n/a'
                mult = next(iter(g.values()))['wealth_multiple_median']
                c2 = g.get(('current', 'R2'))
                w(f"| {y} | {mult:.2f} | {f(('current', 'R0'))} | {f(('current', 'R2'))} | {f(('WDT', 'R0'))} | {f(('WDT', 'R2'))} | {c2['receipts_pct_gdp_median']:.2f} |" if c2 else f'| {y} | {mult:.2f} | n/a | n/a | n/a | n/a | n/a |')
            w()


def vintage():
    I = lambda k, c: float(INPUTS[k][c])
    taxes = ('income_tax', 'nics', 'vat', 'corporation_tax', 'business_rates', 'council_tax', 'cgt', 'iht', 'stamp_duties')
    pack = {k: I('b0_' + k, 'pack_central') for k in taxes}
    real = {k: I('b0_' + k, 'real_central') for k in taxes}
    six = ('iht', 'stamp_duties', 'cgt', 'business_rates', 'council_tax', 'corporation_tax')
    w('## The two vintages of the starting receipts (computed from inputs-real.csv)')
    w()
    w('The run uses the ' + META.get('vintage', 'pack') + ' vintage; the other is the sensitivity (a separate run, never mixed into a line). Income tax and NICs are the two taxes eroded by a falling labour share.')
    w()
    w('| | pack vintage (cash basis, forecast) | real series (National Accounts, 2025-26 outturn) | shift |')
    w('|---|---:|---:|---:|')
    for nm, ks in (('nine taxes, % of GDP', taxes), ('six taxes of phase 1', six), ('income tax and NICs', ('income_tax', 'nics'))):
        a, b = sum(pack[k] for k in ks), sum(real[k] for k in ks)
        w(f'| {nm} | {a:.3f} | {b:.3f} | {b - a:+.3f} |')
    ea, eb = (pack['income_tax'] + pack['nics']) / sum(pack.values()), (real['income_tax'] + real['nics']) / sum(real.values())
    w(f'| erodable share of the nine (income tax and NICs) | {100 * ea:.1f}% | {100 * eb:.1f}% | {100 * (eb - ea):+.1f} pp |')
    nw, gdp = I('household_net_worth', 'real_central'), I('gdp', 'real_central') / 1000.0
    w(f"| income tax and NICs as a share of household net worth (net worth {nw:.1f} tn, ONS National Balance Sheet 2025, over GDP {gdp:.2f} tn; labelled mix of vintages) | {sum(pack[k] for k in ('income_tax', 'nics')) / (nw / gdp):.2f}% | {sum(real[k] for k in ('income_tax', 'nics')) / (nw / gdp):.2f}% | |")
    w()
    w('Receipts lost to erosion after t years, % of GDP, at each vintage (erodable receipts times the fall 1 - (1 - d/100)^(t/10)):')
    w()
    w('| d, % a decade | year 50, pack | year 50, real | year 100, pack | year 100, real |')
    w('|---|---:|---:|---:|---:|')
    ea_p, ea_r = pack['income_tax'] + pack['nics'], real['income_tax'] + real['nics']
    for d in META['ero']:
        f = lambda e, t: e * (1 - (1 - d / 100.0) ** (t / 10.0))
        w(f'| {d} | {f(ea_p, 50):.2f} | {f(ea_r, 50):.2f} | {f(ea_p, 100):.2f} | {f(ea_r, 100):.2f} |')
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
    if REACH:
        with open(f'{OUT}/reach.csv', 'w', newline='') as fh:
            wr = csv.DictWriter(fh, fieldnames=list(REACH[0]))
            wr.writeheader()
            wr.writerows(REACH)


for nm, fn in (('record', record), ('ranges', ranges), ('reach', reach), ('vintage', vintage), ('headline', headline), ('scenarios', scenarios), ('drift', drift), ('variants', variants), ('six', six), ('marks', marks), ('csv', csv_out)):
    section(nm, fn)
open(f'{OUT}/tables.md', 'w').write('\n'.join(MD) + '\n')
print('\n'.join(MD))

"""341c tables: python results/341c-line-anchor/tables.py DIR  (reads DIR/decompose.json, DIR/decompose_anchored.json or DIR/runs.jsonl; writes DIR/tables.md)."""
import sys, os, json

DIR = sys.argv[1]
def decomp(d):
    pc = lambda v: 'n/a' if v is None else f'{100 * v:.2f}'
    o = [f"# 341c {'S2 anchored' if d['stage'] == 'anchored' else 'S1'}: the arm's aggregate wealth growth{' under line_anchor external' if d['stage'] == 'anchored' else ''} (n = {d['n']}, seed {d['seed']}, commit {d['commit']})", '', 'Points a year unless stated. Untaxed mean-path walk of the lines, weighted by adults and opening wealth.' + (' Under `external` the row `255c reinvested yield` is the walk residual: 255c yield, less what the anchor takes out of the saving, the accrual and the class returns.' if d['stage'] == 'anchored' else ''), '']
    names = {'start_mix': 'class returns, year-1 weights', 'drift': 'drift of the class weights', 'debt_rule': 'debt rule', 'saving': 'saving (1% of income)', 'accrual': 'pension accrual (5%)', 'yield': '255c reinvested yield'}
    S = d['sits']
    ok = [s for s in ('raw', 'a', 'b') if s in S and 'failed' not in S[s]]
    for s in S:
        if s not in ok:
            o += [f'## {s}: FAILED', '', f"`{S.get(s, {}).get('failed', 'missing')}`", '']
    if ok:
        o += ['## All lines, mean of years 1 to 100', '', '| | ' + ' | '.join(ok) + ' |', '|---|' + '---:|' * len(ok)]
        for p in names:
            o.append(f'| {names[p]} | ' + ' | '.join(pc(S[s]['parts_mean'][p]) for s in ok) + ' |')
        o.append('| **sum of the parts (mean of the yearly growth)** | ' + ' | '.join(pc(S[s]['agg_total_mean']) for s in ok) + ' |')
        o.append('| aggregate, 100-year rate | ' + ' | '.join(pc(S[s]['agg_cagr']) for s in ok) + ' |')
        o.append('| GDP per head (the index) | ' + ' | '.join(pc(S[s]['gdp_g']) for s in ok) + ' |')
        o.append('| **aggregate over the index** | ' + ' | '.join(pc(S[s]['agg_cagr_over_index']) for s in ok) + ' |')
        o.append('| anchor over the index | ' + ' | '.join(pc(S[s]['anchor_extra']) for s in ok) + ' |')
        o.append('| **excess over the anchor** | ' + ' | '.join(pc(S[s]['agg_cagr_over_index'] - S[s]['anchor_extra']) for s in ok) + ' |')
        o.append('| identity residual, largest year (points) | ' + ' | '.join(pc(S[s]['identity_resid_max']) for s in ok) + ' |')
        o += ['', '## By year (aggregate, points a year)', '']
        for s in ok:
            o += [f'### {s}', '', '| year | total | ' + ' | '.join(names[p] for p in names) + ' |', '|---:|---:|' + '---:|' * len(names)]
            for y, r in S[s]['parts_year'].items():
                o.append(f"| {y} | {pc(r['total'])} | " + ' | '.join(pc(r[p]) for p in names) + ' |')
            o.append('')
        o += ['## By line group: wealth share and contribution to the aggregate (mean of years 1 to 100)', '']
        for s in ok:
            o += [f'### {s}', '', '| group | wealth share, y1 | wealth share, y100 | own growth, 100-yr | contribution | of which flows (saving + accrual) | of which returns, drift, yield |', '|---|---:|---:|---:|---:|---:|---:|']
            for g, r in S[s]['groups'].items():
                c = r['contribution_mean']
                o.append(f"| {g} | {pc(r['wealth_share_year1'])}% | {pc(r['wealth_share_year100'])}% | {pc(r['cagr'])} | {pc(r['contribution_total'])} | {pc(c['saving'] + c['accrual'])} | {pc(c['start_mix'] + c['drift'] + c['debt_rule'] + c['yield'])} |")
            o.append('')
        o += ['## The kernel run (taxed): the 237c measure, 255c calibration', '', '| | ' + ' | '.join(ok) + ' |', '|---|' + '---:|' * len(ok)]
        for lab, f in (('payer wealth over GDP, growth a year (237c measure)', 'payer_growth_237c'), ('all lines wealth over GDP, same measure', 'all_growth_237c')):
            o.append(f'| {lab} | ' + ' | '.join(pc(S[s]['kernel'][f]) for s in ok) + ' |')
        for lab, f in (('payer wealth over GDP, median, years 1 / 10 / 50 / 100', 'payer_over_gdp_median'), ('all lines wealth over GDP, median, years 1 / 10 / 50 / 100', 'all_over_gdp_median')):
            o.append(f'| {lab} | ' + ' | '.join(' / '.join('n/a' if v is None else f'{v:.2f}' for v in S[s]['kernel'][f]) for s in ok) + ' |')
        o.append('| payers, share of adults, year 1 | ' + ' | '.join(pc(S[s]['kernel']['payer_adults_share_year1']) for s in ok) + ' |')
        o += ['', '## Splitting the excess: the same measure (growth of wealth over GDP a year) four ways', '', '| | ' + ' | '.join(ok) + ' |', '|---|' + '---:|' * len(ok)]
        o.append('| 1. mean-path walk, untaxed, all lines, over the index (log) | ' + ' | '.join(pc(S[s]['agg_log_over_index']) for s in ok) + ' |')
        o.append('| 2. untaxed, every path on its own returns, mean path of the ratio, all lines | ' + ' | '.join(pc(S[s]['free']['all']['growth_meanpath']) for s in ok) + ' |')
        o.append('| 3. untaxed, median over paths (the 237c measure), all lines | ' + ' | '.join(pc(S[s]['free']['all']['growth_median_237c']) for s in ok) + ' |')
        o.append('| 3b. the same, lines D6 and above | ' + ' | '.join(pc(S[s]['free']['d6up']['growth_median_237c']) for s in ok) + ' |')
        o.append('| 4. taxed kernel run, median (the 237c measure), all lines | ' + ' | '.join(pc(S[s]['kernel']['all_growth_237c']) for s in ok) + ' |')
        o.append('| 4b. taxed kernel run, median, payer wealth (255c calibrates this) | ' + ' | '.join(pc(S[s]['kernel']['payer_growth_237c']) for s in ok) + ' |')
        o.append('| anchor | ' + ' | '.join(pc(S[s]['anchor_extra']) for s in ok) + ' |')
        o.append('| volatility (1 less 3 on the same lines, approximately) | ' + ' | '.join(pc(S[s]['agg_log_over_index'] - S[s]['free']['all']['growth_median_237c']) for s in ok) + ' |')
        o.append('| tax (3 less 4) | ' + ' | '.join(pc(S[s]['free']['all']['growth_median_237c'] - S[s]['kernel']['all_growth_237c']) for s in ok) + ' |')
        o.append('')
    return o


def study(rows):
    pc = lambda v: 'n/a' if v is None else f'{100 * v:.1f}'
    f1 = lambda v: 'n/a' if v is None else f'{v:.2f}'
    mean = lambda xs: sum(xs) / len(xs) if xs else None
    names = {('arm', 'persons'): 'arm, persons (as before)', ('arm', 'cohort'): 'arm, cohort', ('external', 'persons'): 'external, persons', ('external', 'cohort'): 'external, cohort'}
    o = [f"# 341c S3: the line anchor against the arm (paths {rows[0]['n']}, horizon {rows[0]['horizon']}, seeds {sorted({r['seed'] for r in rows})}, commit {rows[0]['commit']})", '',
         "299c's base cell as 336c: tranche levy at net 1% of GDP, fixed threshold GBP 150,000, x solved for the arm as it is (not re-solved), cost rule own, no opening reserve, promise floor off. Each cell is the mean over the seeds of the median over paths.", '']
    ys = sorted({int(y) for r in rows for y in r['wealth_all']})
    for sit in ('a', 'b'):
        R = {k: [r for r in rows if r['sit'] == sit and (r['anchor'], r['lines']) == k] for k in names}
        R = {k: v for k, v in R.items() if v}
        cols = lambda key, y, i=1: mean([r[key][str(y)][i] for r in R[k] if str(y) in r[key]])
        for title, key, unit in (('Wealth of all lines over GDP (a multiple)', 'wealth_all', ''), ('Payer wealth over GDP, the base of the tax (a multiple)', 'wealth_pay', ''), ('Fund stock over GDP (%)', 'fund', '')):
            o += [f'## Situation {sit}: {title}', '', '| value | ' + ' | '.join(f'y{y}' for y in ys) + ' |', '|---|' + '---:|' * len(ys)]
            for k in R:
                o.append(f'| {names[k]} | ' + ' | '.join(f1(cols(key, y)) if key != 'fund' else f1(cols(key, y)) for y in ys) + ' |')
            o.append('')
        o += [f'## Situation {sit}: receipts over GDP (%, ten-year window to the year, median over paths)', '', '| value | ' + ' | '.join(f'gross y{y}' for y in ys) + ' | ' + ' | '.join(f'net y{y}' for y in ys) + ' |', '|---|' + '---:|' * (2 * len(ys))]
        for k in R:
            g = lambda kind, y: mean([r['window'][str(y)][kind] for r in R[k] if str(y) in r['window'] and r['window'][str(y)][kind] is not None])
            o.append(f'| {names[k]} | ' + ' | '.join(f1(g('gross', y)) for y in ys) + ' | ' + ' | '.join(f1(g('net', y)) for y in ys) + ' |')
        o.append('')
        o += [f'## Situation {sit}: the headline', '', '| value | growth, payer wealth over GDP, 237c (%) | growth, all lines (%) | payer share y50 | y100 | y300 | six, median year | never | nine, median year | never | political failure (diagnostic) | unpaid refund | peak unpaid, % of GDP | longest unpaid run, years |', '|---|' + '---:|' * 13]
        for k in R:
            ps = lambda y: mean([r['payer_share'][str(y)][1] for r in R[k] if str(y) in r['payer_share']])
            m_ = lambda key: mean([r[key] for r in R[k] if r[key] is not None])
            sev = lambda key: mean([r['severity'][key]['median'] for r in R[k] if r.get('severity') and r['severity'].get(key)])
            o.append(f"| {names[k]} | {pc(m_('growth_pay_237c'))} | {pc(m_('growth_all_237c'))} | {pc(ps(50))} | {pc(ps(100))} | {pc(ps(300))} | {f1(m_('y6_median'))} | {pc(m_('never6'))} | {f1(m_('y9_median'))} | {pc(m_('never9'))} | "
                     f"{pc(mean([r['political'] / r['n'] for r in R[k]]))} | {pc(mean([r['refund_fail_share'] for r in R[k]]))} | {f1(sev('refund_peak'))} | {f1(sev('refund_run'))} |")
        o.append('')
        o += [f'## Situation {sit}: seed spread (max less min over the seeds)', '', '| value | six, median year | nine, median year | wealth of all lines y100 | receipts y100 gross |', '|---|---:|---:|---:|---:|']
        for k in R:
            sp = lambda f: (lambda v: 'n/a' if len(v) < 2 else f'{max(v) - min(v):.2f}')([f(r) for r in R[k] if f(r) is not None])
            o.append(f"| {names[k]} | {sp(lambda r: r['y6_median'])} | {sp(lambda r: r['y9_median'])} | {sp(lambda r: r['wealth_all']['100'][1] if '100' in r['wealth_all'] else None)} | {sp(lambda r: r['window']['100']['gross'] if '100' in r['window'] else None)} |")
        o.append('')
    return o


if os.path.exists(f'{DIR}/runs.jsonl'):
    out = study([json.loads(l) for l in open(f'{DIR}/runs.jsonl')])
else:
    name = 'decompose_anchored.json' if os.path.exists(f'{DIR}/decompose_anchored.json') else 'decompose.json'
    out = decomp(json.load(open(f'{DIR}/{name}')))
NO_AXES = "**Failure axes: no axes in this study.** It kept the per-path flags of failure (a political-failure or fund-failure year at 1e-9 of GDP), not each path's maximum gap, years in breach or lowest runway, so the three axes of 382c (severity, persistence, lowest runway from year 50) cannot be printed from its data; the headline run's pages carry them (`results/292c-headline/`). The failure columns below are numerical diagnostics, not material verdicts, and are never a fallback for the axes; \"never\" means not by the horizon."
out.insert(1, '')
out.insert(2, NO_AXES)
open(f'{DIR}/tables.md', 'w').write('\n'.join(out))
print('\n'.join(out))

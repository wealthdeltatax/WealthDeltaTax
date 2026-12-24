"""430c: tables from `out/results.json` (written by run.py). Usage: python -I results/430c-ldw-majority/tables.py out   -> out/tables.md (the tables quoted by the report)."""
import sys, json
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from run import interp, RETURNS  # noqa: E402  (run.py guards its main)

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else 'out')
R = json.load(open(OUT / 'results.json'))
M, CELLS = R['meta'], R['cells']
NINE = M['nine_receipts_pct_gdp']
APH = sum(M['adults_k']) / sum(M['households_k'])
p = lambda x, d=1: f'{x:.{d}f}'
pct = lambda x, d=1: f'{100 * x:.{d}f}%'
rng = lambda s, f, d=1: f'{f(s["median"], d)} ({f(s["p10"], d)} to {f(s["p90"], d)})'
L = []


def shape_cells(sh):
    return sorted([c for c in CELLS if c['shape'] == sh and not c['capped']], key=lambda c: c['receipts'])


def reach(sh):
    return max(c['receipts'] for c in CELLS if c['shape'] == sh)


def at_receipts(sh, target, getter):
    """A statistic interpolated at WDT receipts `target` (% of GDP) on the shape's solved cells (cells at the cap are included at their achieved receipts)."""
    cs = sorted({round(c['receipts'], 6): c for c in CELLS if c['shape'] == sh}.values(), key=lambda c: c['receipts'])
    return interp([c['receipts'] for c in cs], [getter(c) for c in cs], target)


L += ['# 430c S2: the majority block, steady state, threshold all adults', '',
      f'Run settings: {M["paths"]} paths by {len(M["seeds"])} seeds, {M["window"]} years of returns, every line a payer (threshold GBP {M["w_min_gbp_per_adult"]:,.0f} an adult; the lowest line holds GBP {M["w_lowest_line_gbp"]:,.0f}), '
      f'rate = min(scale x shape, {M["cap"]}), legacy-arm line flows, wealth and income independent. The nine\'s pounds carry the one factor **{M["factor"]:.4f}** (pack bill over the nine\'s receipts; the nine\'s receipts here sum to '
      f'**{NINE:.2f}% of GDP** from the pack lines). Households per adult figures use {APH:.2f} adults a household (the base). Median (p10 to p90) over the pooled paths.', '']

L += ['## 1. What the WDT can raise, and what it must (receipts, % of GDP)', '',
      '| shape | most the WDT raises at the rate cap | fund yield needed for the nine (% of GDP) | scale at the nine (if reachable) |', '|---|---|---|---|']
for sh in M['shapes']:
    mx = reach(sh)
    cap_cells = [c for c in CELLS if c['shape'] == sh and c['capped']]
    L.append(f'| {sh} | {p(mx, 2)} | {p(max(NINE - mx, 0), 2)} | {"not reachable: the cap binds" if cap_cells else p([c for c in CELLS if c["shape"] == sh and c["target"] == NINE][0]["scale"], 3)} |')
L += ['', 'The fund yield needed is the nine\'s receipts less what the WDT can raise at the cap: below it no rate closes the budget. In every shape the WDT alone cannot replace the nine; a fund is part of the steady state.', '']

L += ['## 2. The block against the WDT receipts the fund leaves to raise', '',
      'Block = share of households (and of adults) whose WDT is below their share of the nine. Rows are the WDT receipts (the nine\'s receipts less the fund\'s yield). Scale: the multiple of the shape that raises them.', '',
      '| shape | WDT receipts, % GDP | scale | capped | block: households | block: adults | members: saving GBP a year (household) | saving % of income | saving % of previous tax | pay more: share of households | pay more: GBP a year |',
      '|---|---|---|---|---|---|---|---|---|---|---|']
for sh in M['shapes']:
    seen = set()
    for c in sorted([c for c in CELLS if c['shape'] == sh], key=lambda c: -c['receipts']):
        if round(c['receipts'], 6) in seen:                              # targets above what the cap allows all land on the same cell
            continue
        seen.add(round(c['receipts'], 6))
        s = c['stats']
        L.append(f'| {sh} | {p(c["receipts"], 2)} | {"cap" if c["capped"] else format(c["scale"], ".4g")} | {"yes" if c["capped"] else ""} | {rng(s["share_hh"], pct)} | {rng(s["share_adults"], pct)} | {rng(s["gain_gbp"], p, 0)} | '
                 f'{rng(s["gain_pct_income"], p)} | {rng(s["gain_pct_tax"], p)} | {pct(1 - s["share_hh"]["median"])} | {rng(s["pay_more_gbp"], p, 0)} |')
L.append('')

L += ['## 3. Fund cases: the fund size and return, read at the WDT receipts they leave', '',
      'Fund yield = return x size (% of GDP). WDT receipts = the nine less the yield (0 where the yield covers the nine). A size is read from the walk (`fund_paths.json`: a stored 319c table, not credible as a steady state: 341c) '
      'and from a grid; 426c\'s figure replaces the walk\'s when it merges.', '']
F = R['fund']
sizes = [(f'walk a (year {F["fund_pct_gdp"]["a"]["year"]})', F['fund_pct_gdp']['a']['value']), (f'walk b (year {F["fund_pct_gdp"]["b"]["year"]})', F['fund_pct_gdp']['b']['value'])] + [(f'{g}', float(g)) for g in F['grid_pct_gdp']]
for sh in M['shapes']:
    L += [f'### {sh}', '', '| fund size, % GDP | return | yield, % GDP | WDT receipts, % GDP | reachable | block: households | block: adults | saving % of previous tax | pay more: share of households |', '|---|---|---|---|---|---|---|---|---|']
    mx = reach(sh)
    for name, fs in sizes:
        for r in RETURNS:
            y = r * fs / 100
            need = max(NINE - y, 0.0)
            ok = need <= mx + 1e-9
            if need <= min(c['receipts'] for c in CELLS if c['shape'] == sh):
                need = min(c['receipts'] for c in CELLS if c['shape'] == sh)
            sh_h = at_receipts(sh, min(need, mx), lambda c: c['stats']['share_hh']['median']) if ok else float('nan')
            sh_a = at_receipts(sh, min(need, mx), lambda c: c['stats']['share_adults']['median']) if ok else float('nan')
            gt = at_receipts(sh, min(need, mx), lambda c: c['stats']['gain_pct_tax']['median']) if ok else float('nan')
            L.append(f'| {name} | {r}% | {p(y, 2)} | {p(max(NINE - y, 0), 2)} | {"yes" if ok else "no: the cap binds"} | {pct(sh_h) if ok else ""} | {pct(sh_a) if ok else ""} | {p(gt) if ok else ""} | {pct(1 - sh_h) if ok else ""} |')
    L.append('')
L += ['Break-even fund size (% of GDP) at which the fund alone carries the nine (WDT nothing): ' + ', '.join(f'{r}%: {100 * NINE / r:,.0f}' for r in RETURNS) + '.', '']

L += ['## 4. Detail: who is in the block, council_logistic shape, by WDT receipts', '']
cs = sorted({round(c['receipts'], 6): c for c in CELLS if c['shape'] == 'council_logistic'}.values(), key=lambda c: -c['receipts'])      # targets above the cap land on one cell
L += ['Block share by income decile (households; median over paths):', '', '| WDT receipts, % GDP | ' + ' | '.join(f'D{d}' for d in range(1, 11)) + ' |', '|---|' + '---|' * 10]
for c in cs:
    L.append(f'| {p(c["receipts"], 2)} | ' + ' | '.join(pct(x, 0) for x in c['by_decile']['median']) + ' |')
L += ['', 'Share of each wealth line\'s households in the complement (pay more tax than before), median over paths, by WDT receipts:', '',
      '| line | wealth GBP an adult | ' + ' | '.join(f'{p(c["receipts"], 1)}% GDP' for c in cs) + ' |', '|---|---|' + '---|' * len(cs)]
for i, lab in enumerate(M['labels']):
    L.append(f'| {lab} | {M["wealth_gbp_per_adult"][i]:,.0f} | ' + ' | '.join(pct(c['by_line_out']['median'][i], 0) for c in cs) + ' |')
L += ['', 'Rate (% of the year\'s gain) each line pays, by WDT receipts (the shape times the scale, capped):', '', '| line | ' + ' | '.join(f'{p(c["receipts"], 1)}% GDP' for c in cs) + ' |', '|---|' + '---|' * len(cs)]
for i, lab in enumerate(M['labels']):
    L.append(f'| {lab} | ' + ' | '.join(p(c['rate_at_line_pct'][i], 1) for c in cs) + ' |')
L += ['', 'Per adult (household figures over the base\'s adults a household): the members\' saving in the rows of section 2 divided by ' + p(APH, 2) + '.', '']
(OUT / 'tables.md').write_text('\n'.join(L) + '\n')
print(f'wrote {OUT / "tables.md"}')

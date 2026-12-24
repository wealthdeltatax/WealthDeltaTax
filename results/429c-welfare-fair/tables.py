"""429c: tables.md, grid.csv, flips.csv and chart.svg from results.json. No numbers are computed beyond ranking, differences and linear interpolation.
Run: python -I results/429c-welfare-fair/tables.py [DIR]"""
import sys, os, json, csv

LABEL = dict(flat='Flat WDT', flat_env='Flat WDT, refunds capped (envelope)', prog='Progressive WDT', inc0='Income tax, no loss offset', incCF='Income tax, losses carried forward', cgt0='CGT, all taxed at year 30',
             cgt3='CGT, 3% realised a year, rest at year 30', cgt10='CGT, 10% realised a year, rest at year 30', up3='CGT, 3% realised, rest forgiven (death uplift)', up10='CGT, 10% realised, rest forgiven (death uplift)',
             stock='Stock wealth tax', cons='Consumption tax')
SETS = {'259c comparators': ['flat', 'flat_env', 'prog', 'inc0', 'incCF', 'cgt0', 'cgt3', 'cgt10', 'stock', 'cons'],
        'CGT with death uplift': ['flat', 'flat_env', 'prog', 'inc0', 'incCF', 'up3', 'up10', 'stock', 'cons']}
COLOUR = dict(flat='#1b6ca8', flat_env='#5aa0d6', prog='#0b3d63', inc0='#b0662c', incCF='#d99a5b', cgt0='#2e7d4f', cgt3='#62a87c', cgt10='#9ac9a8', up3='#7a4fa3', up10='#ab87c9', stock='#8a8a8a', cons='#c9a227', none='#eeeeee')
SHORT = dict(flat='WDT', flat_env='WDT cap', prog='WDT prog', inc0='Inc', incCF='Inc CF', cgt0='CGT0', cgt3='CGT3', cgt10='CGT10', up3='Up3', up10='Up10', stock='Stock', cons='Cons', none='none')
WDT = ('flat', 'flat_env', 'prog')


def table(head, rows):
    return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(x) for x in r) + ' |' for r in rows]) + '\n'


def grid(cell):
    return {(g['theta'], g['h']): g['systems'] for g in cell['grid']}


def cew(e):
    return e.get('cew_bp') if e else None


def num(v, fmt='{:.0f}'):
    return 'out of reach' if v is None else fmt.format(v)


def ranked(systems, names):
    return sorted((s for s in names if cew(systems[s]) is not None), key=lambda s: -systems[s]['cew_bp'])


def crossing(xs, diffs):
    """Where the sign of diff first changes (linear interpolation); None diffs end the range. Returns (sign at the start, crossing or None, last x with both reachable)."""
    lead = prev = last = None
    for x, d in zip(xs, diffs):
        if d is None:
            break
        last = x
        if prev is None:
            lead = d > 0
        elif (prev[1] > 0) != (d > 0):
            return lead, prev[0] + (x - prev[0]) * prev[1] / (prev[1] - d), x
        prev = (x, d)
    return lead, None, last


def gap(systems, a, b):
    x, y = cew(systems[a]), cew(systems[b])
    return None if x is None or y is None else x - y


def says(c, xs, unit, scale):
    lead, at, last = c
    if lead is None:
        return 'out of reach'
    who = 'WDT cheaper' if lead else 'WDT dearer'
    if at is not None:
        return f'{who}, flips at {scale * at:.3g}{unit}'
    return f'{who} throughout' + ('' if last == xs[-1] else f' (to {scale * last:g}{unit}, then out of reach)')


def legend(used, width, y):
    """The colour key, wrapped to the chart's width; returns (elements, the y of the last row)."""
    o, x = [], 10
    for s in [s for s in COLOUR if s in used]:
        text = LABEL.get(s, 'none reachable')
        step = 34 + 6 * len(text)
        if x + step > width:
            x, y = 10, y + 18
        o.append(f'<rect x="{x}" y="{y - 10}" width="12" height="12" fill="{COLOUR[s]}"/><text x="{x + 16}" y="{y}">{text}</text>')
        x += step
    return o, y


def svg(J):
    cells, thetas, hs = J['cells'], J['thetas'], J['hs']
    cw, ch, left, top = 46, 26, 60, 70
    pw, ph = left + cw * len(thetas) + 30, top + ch * len(hs) + 40
    W, H = 2 * pw, len(cells) * ph + 110
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="sans-serif" font-size="11">', f'<rect width="{W}" height="{H}" fill="#fff"/>',
         f'<text x="10" y="20" font-size="15">Cheapest system for the taxpayer across the price of market risk (theta) and the regime hazard (h, the same for every system)</text>',
         f'<text x="10" y="38">Colour and first label: cheapest system. Number: rank of the flat WDT (1 = cheapest; - = it cannot raise the revenue). 429c, run {J["run_id"]}, commit {J["commit"]}.</text>']
    used = []
    for i, c in enumerate(cells):
        g = grid(c)
        for j, (title, names) in enumerate(SETS.items()):
            x0, y0 = j * pw, 40 + i * ph
            o.append(f'<text x="{x0 + 10}" y="{y0 + 30}" font-size="12" font-weight="bold">Situation {c["key"][0]}, {c["level"]} level ({100 * c["rho"]:.3f}% of wealth): {title}</text>')
            for a, t in enumerate(thetas):
                o.append(f'<text x="{x0 + left + a * cw + cw / 2}" y="{y0 + top - 8}" text-anchor="middle">{t:g}</text>')
            for b, h in enumerate(hs):
                y = y0 + top + b * ch
                o.append(f'<text x="{x0 + left - 6}" y="{y + 17}" text-anchor="end">h {100 * h:g}%</text>')
                for a, t in enumerate(thetas):
                    r = ranked(g[(t, h)], names)
                    best = r[0] if r else 'none'
                    used.append(best)
                    rank = r.index('flat') + 1 if 'flat' in r else '-'
                    x = x0 + left + a * cw
                    o.append(f'<rect x="{x}" y="{y}" width="{cw - 1}" height="{ch - 1}" fill="{COLOUR[best]}"/>')
                    ink = '#111' if best in ('flat_env', 'incCF', 'cgt10', 'up10', 'cons', 'none', 'cgt3', 'inc0', 'stock') else '#fff'
                    o.append(f'<text x="{x + cw / 2}" y="{y + 11}" text-anchor="middle" font-size="8" fill="{ink}">{SHORT[best]}</text><text x="{x + cw / 2}" y="{y + 22}" text-anchor="middle" fill="{ink}">{rank}</text>')
            o.append(f'<text x="{x0 + left + cw * len(thetas) / 2}" y="{y0 + top + ch * len(hs) + 14}" text-anchor="middle">theta, share of the market price of risk</text>')
    o += legend(used, W, H - 40)[0]
    return '\n'.join(o) + '\n</svg>\n'


def main(d):
    J = json.load(open(os.path.join(d, 'results.json')))
    cells, thetas, hs = J['cells'], J['thetas'], J['hs']
    name = lambda c: f"{c['key']} ({100 * c['rho']:.3f}%)"
    md = [f"# 429c tables (run {J['run_id']}, commit {J['commit']}; 20,000 paths, 30 years, gamma 2 unless stated; certainty-equivalent wealth against no tax, bp; negative = worse for the taxpayer)\n"]
    bad = [c for c in J['early_check'] if not c['ok']]
    worst = max((abs(c['diff']) for c in J['early_check'] if c['diff'] is not None), default=0.0)
    md.append(f"## Early check\n\n{len(J['early_check'])} cells against the stored 259c, 271c, 281c and council figures: {len(bad)} differ; largest difference {worst:.1e} bp. 281c one-price flips at g11 1x: " +
              ('not run (smoke)' if J['flips_281c'] is None else f"{sum(f['ok'] for f in J['flips_281c'])} of {len(J['flips_281c'])} equal") + '.\n')
    md.append('## 1. Equal robustness: theta 0, h 0 [95% paired bootstrap]; rank among all systems\n')
    rows = []
    for s in LABEL:
        r = [LABEL[s]]
        for c in cells:
            S = grid(c)[(0.0, 0.0)]
            e = S[s]
            r.append('out of reach' if cew(e) is None else f"{e['cew_bp']:.0f} [{e['ci'][0]:.0f}, {e['ci'][1]:.0f}] ({ranked(S, list(LABEL)).index(s) + 1})")
        rows.append(r)
    md.append(table(['system'] + [name(c) for c in cells], rows))
    md.append('## 2. The same hazard h for every system, theta 0: CEW bp\n')
    for c in cells:
        g = grid(c)
        md.append(f'### {name(c)}\n\n' + table(['system'] + [f'h {100 * h:g}%' for h in hs], [[LABEL[s]] + [num(cew(g[(0.0, h)][s])) for h in hs] for s in LABEL]))
    if len(thetas) > 1:
        md.append('## 3. One price theta for every system, h 0: CEW bp\n')
        for c in cells:
            g = grid(c)
            md.append(f'### {name(c)}\n\n' + table(['system'] + [f'theta {t:g}' for t in thetas], [[LABEL[s]] + [num(cew(g[(t, 0.0)][s])) for t in thetas] for s in LABEL]))
    md.append('## 4. Which comparisons are unchanged and which flip: WDT variant against each rival\n\nAlong theta (h 0), along the same h (theta 0), and over the whole theta x h grid (share of the reachable points where the WDT variant is cheaper).\n')
    flips = []
    for c in cells:
        g = grid(c)
        for w in WDT:
            for s in LABEL:
                if s in WDT:
                    continue
                th = says(crossing(thetas, [gap(g[(t, 0.0)], w, s) for t in thetas]), thetas, '', 1)
                hz = says(crossing(hs, [gap(g[(0.0, h)], w, s) for h in hs]), hs, '%', 100)
                pts = [gap(g[k], w, s) for k in g]
                pts = [p for p in pts if p is not None]
                share = f'{100 * sum(p > 0 for p in pts) / len(pts):.0f}% of {len(pts)}' if pts else 'none reachable'
                flips.append([c['key'], w, s, th, hz, share])
        md.append(f'### {name(c)}\n\n' + table(['WDT variant', 'rival', 'along theta', 'along h', 'cheaper on the grid'], [[LABEL[r[1]], LABEL[r[2]], r[3], r[4], r[5]] for r in flips if r[0] == c['key']]))
    md.append("## 5. h differing, theta 0: the highest hazard on the flat WDT at which it is still cheaper than the rival\n\nColumns: the rival's own hazard. Linear interpolation on the h grid. 'never' = dearer even with h_WDT 0; '> 5%' = cheaper over the whole grid.\n")
    for c in cells:
        g = grid(c)
        rows = []
        for s in LABEL:
            if s in WDT:
                continue
            r = [LABEL[s]]
            for h in hs:
                b = cew(g[(0.0, h)][s])
                if b is None:
                    r.append('rival out of reach')
                    continue
                lead, at, last = crossing(hs, [None if cew(g[(0.0, hw)]['flat']) is None else cew(g[(0.0, hw)]['flat']) - b for hw in hs])
                r.append('never' if not lead and at is None else (f'{100 * at:.2g}%' if at is not None and lead else (f'cheaper above {100 * at:.2g}%' if at is not None else ('> 5%' if last == hs[-1] else f'> {100 * last:g}% (then out of reach)'))))
            rows.append(r)
        md.append(f'### {name(c)}\n\n' + table(['rival'] + [f'rival h {100 * h:g}%' for h in hs], rows))
    md.append('## 6. Risk aversion, theta 0, h 0: CEW bp at gamma 1 / 2 / 4\n\n' +
              table(['system'] + [name(c) for c in cells], [[LABEL[s]] + [' / '.join(num(grid(c)[(0.0, 0.0)][s].get(k)) for k in ('cew_g1_bp', 'cew_bp', 'cew_g4_bp')) for c in cells] for s in LABEL]))
    if cells[0]['fund']:
        md.append("## 7. The state's receipts valued at the fund's return (theta 0, h 0): CEW bp. 1% is section 1\n")
        for c in cells:
            md.append(f'### {name(c)}\n\n' + table(['system', 'safe 1%'] + [f"fund {100 * f['rf']:g}%" for f in c['fund']], [[LABEL[s], num(cew(grid(c)[(0.0, 0.0)][s]))] + [num(cew(f['systems'][s])) for f in c['fund']] for s in LABEL]))
    md.append('## Cheapest system over theta (columns) and the same h (rows)\n')
    for c in cells:
        g = grid(c)
        for title, names in SETS.items():
            md.append(f'### {name(c)}: {title}\n\n' + table(['h \\ theta'] + [f'{t:g}' for t in thetas], [[f'{100 * h:g}%'] + [SHORT[(ranked(g[(t, h)], names) or ['none'])[0]] for t in thetas] for h in hs]))
    open(os.path.join(d, 'tables.md'), 'w').write('\n'.join(md))
    with open(os.path.join(d, 'grid.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['cell', 'revenue_share_of_wealth', 'theta', 'h', 'system', 'rate', 'cew_bp', 'cew_g1_bp', 'cew_g4_bp'])
        for c in cells:
            for p in c['grid']:
                for s, e in p['systems'].items():
                    w.writerow([c['key'], round(c['rho'], 6), p['theta'], p['h'], s] + [('' if e.get(k) is None else round(e[k], 6)) for k in ('rate', 'cew_bp', 'cew_g1_bp', 'cew_g4_bp')])
    with open(os.path.join(d, 'flips.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['cell', 'wdt_variant', 'rival', 'along_theta_h0', 'along_h_theta0', 'wdt_cheaper_on_grid'])
        w.writerows(flips)
    open(os.path.join(d, 'chart.svg'), 'w').write(svg(J))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'results/429c-welfare-fair')

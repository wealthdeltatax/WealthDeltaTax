"""259c: the tables of the report from `results.json` (no model run): python -I results/259c-welfare-check/tables.py [DIR]. Writes `tables.md`, `headline.csv`, `sweep.csv` in DIR."""
import sys, json, csv
D = sys.argv[1] if len(sys.argv) > 1 else 'results/259c-welfare-check'
J = json.load(open(f'{D}/results.json'))
SYS = ['flat', 'flat_env', 'prog', 'inc0', 'incCF', 'cgt0', 'cgt3', 'cgt10', 'stock', 'cons']
LAB = dict(flat='Flat symmetric WDT', flat_env='Flat WDT, refunds capped (envelope)', prog='Progressive symmetric WDT', inc0='Income tax, no loss offset', incCF='Income tax, losses carried forward',
           cgt0='CGT, full deferral', cgt3='CGT, 3% realised a year', cgt10='CGT, 10% realised a year', stock='Stock wealth tax', cons='Consumption tax')
bp = lambda v: '–' if v is None else f'{1e4 * v:.0f}'
rate = lambda v, s='': 'out of reach' if v is None or v != v else (f'x{v:.2f} of the schedule' if s == 'prog' else f'{100 * v:.2f}%')


def table(head, rows):
    return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '|'.join(['---'] * len(head)) + '|'] + ['| ' + ' | '.join(str(c) for c in r) + ' |' for r in rows]) + '\n'


out = []
lt = J['limit_tests']
out.append('## Limit tests of the model\n\n' + table(['test', 'result'], [[k, (f'{v:.2e}' if isinstance(v, float) else v)] for k, v in lt.items()]))
out.append('## The model inputs\n\n' + table(['decade', 'net WDT over payer wealth, % a year (217c, x 5%, M2 proxy)'], [[k, f'{v:.3f}'] for k, v in J['m2_proxy_pct_by_decade'].items()] + [['mean over the 100 years', f"{J['m2_proxy_pct_mean']:.3f}"]]) +
           '\nPre-tax arithmetic growth of payer wealth by case (GDP growth 1.57% + growth over GDP of -0.06%, 1.1%, 2.1% + the tax drag above): ' + ', '.join(f'{k} {100 * v:.2f}%' for k, v in J['return_levels'].items()) + f". Return sd {100 * J['sigma']:.2f}% (register I-D1b). JST 'capital_tr' real, 1947 to 2019: mean {100 * J['hist_stats']['mean']:.2f}%, sd {100 * J['hist_stats']['sd']:.2f}% (shifted to each case's mean in the historical runs).\n")
H = J['headline']


def head_table(kind, level, disc, g='2.0'):
    rows = []
    for s in SYS:
        r = [LAB[s]]
        for cn in ('g0', 'g11', 'g21'):
            h = H[f'{kind}/{cn}/{level}/{disc}']
            c = h['gamma'][g].get(s)
            if c is None or c['cew'] is None:
                r += ['out of reach', '–']
                continue
            r += [f"{rate(h['rates'][s], s)}", f"{bp(c['cew'])} [{bp(c['ci'][0])}, {bp(c['ci'][1])}]"]
        rows.append(r)
    return table(['system'] + [f'{cn} rate' if i == 0 else f'{cn} CEW, bp over 30 years [95%]' for cn in ('g0', 'g11', 'g21') for i in (0, 1)], rows)


def diff_table(kind, level, disc, g='2.0'):
    rows = []
    for s in SYS:
        if s == 'flat':
            continue
        r = [LAB[s]]
        for cn in ('g0', 'g11', 'g21'):
            h = H[f'{kind}/{cn}/{level}/{disc}']
            c, f = h['gamma'][g].get(s), h['gamma'][g].get('flat')
            if c is None or c['cew'] is None or f is None or f['cew'] is None:
                r.append('–')
                continue
            d = c.get('diff_ref_ci')
            r.append(f"{bp(f['cew'] - c['cew'])} [{bp(-d[1])}, {bp(-d[0])}]" if d else bp(f['cew'] - c['cew']))
        rows.append(r)
    return table(['flat WDT advantage over (bp over 30 years, positive = WDT cheaper)', 'g0', 'g11', 'g21'], rows)


for kind in ('ln', 'hist'):
    for level, lv in (('model', f"the model's level (0.48% of wealth a year)"), ('paper2pct', "the old paper's level (2% of wealth a year)")):
        for disc, dn in (('rf1', 'receipts discounted at 1% (a safe rate)'), ('rfm', "receipts discounted at the asset's own mean return"), ('q', 'receipts at their market price (risk-neutral valuation, safe rate 1%)')):
            out.append(f"## Headline, {'lognormal' if kind == 'ln' else 'historical block bootstrap'} returns, {lv}, {dn}; gamma 2\n\n" + head_table(kind, level, disc) + '\n' + diff_table(kind, level, disc))
for g in ('1.0', '4.0'):
    out.append(f'## Headline, lognormal, model level, receipts at 1%, case g11, gamma {g[0]}\n\n' + table(['system', 'rate', 'CEW bp [95%]'], [[LAB[s], rate(H['ln/g11/model/rf1']['rates'][s], s), f"{bp(H['ln/g11/model/rf1']['gamma'][g][s]['cew'])} [{bp(H['ln/g11/model/rf1']['gamma'][g][s]['ci'][0])}, {bp(H['ln/g11/model/rf1']['gamma'][g][s]['ci'][1])}]"] for s in SYS if H['ln/g11/model/rf1']['gamma'][g].get(s) and H['ln/g11/model/rf1']['gamma'][g][s]['cew'] is not None]))
h = H['ln/g11/model/rf1']
out.append('## What the state bears: revenue risk (lognormal, g11, model level, receipts at 1%)\n\n' + table(['system', 'sd / mean of the PV of receipts', 'share of paths with net outflow', 'CEW per year, bp (gamma 2)'], [[LAB[s], f"{h['revenue_cv'][s]['cv']:.2f}", f"{100 * h['revenue_cv'][s]['share_negative']:.1f}%", f"{1e4 * h['gamma']['2.0'][s]['per_year']:.1f}"] for s in SYS if s in h['revenue_cv']]))
SW = J['sweep']
mult = J['m2_proxy_pct_mean']
for k, v in SW.items():
    rows = []
    for r in v['grid']:
        c = v['cew_g2'][str(r)]
        feas = {s: x for s, x in c.items() if x is not None}
        best = max(feas, key=feas.get) if feas else '–'
        rows.append([f'{100 * r:.2f}% ({100 * r / mult:.1f}x)'] + [bp(c.get(s)) for s in SYS] + [LAB.get(best, best)])
    out.append(f'## Revenue-level sweep, case/discounting {k}, gamma 2: CEW in bp over 30 years (x = multiple of the model\'s mean level, 0.48%)\n\n' + table(['revenue level a year'] + [LAB[s] for s in SYS] + ['cheapest'], rows) +
               '\nOrder flips (linear interpolation between grid points): ' + ('; '.join(f"{LAB[x['a']]} vs {LAB[x['b']]} at {x['rho_pct']:.2f}% ({LAB[x['a']] if x['a_better_below'] else LAB[x['b']]} cheaper below)" for x in v['crossings']) or 'none') + '\n')
for k, v in J['hetero'].items():
    nm = v['names']
    rows = [['no tax', '–'] + [''] * len(nm) + [f"{v['res']['none']['conc']:.1f}"]]
    for s in ('flat', 'flat_env', 'prog', 'inc0', 'incCF', 'cgt0', 'stock', 'cons'):
        x = v['res'][s]
        rows.append([LAB[s], 'out of reach'] + [''] * len(nm) + ['–'] if x is None else [LAB[s], rate(x['rate'], s)] + [bp(c) for c in x['cew']] + [f"{x['conc']:.1f}"])
    out.append(f'## Heterogeneous returns: {k} (gamma 2, CEW in bp over 30 years by type; concentration = last over first type, ratio of mean terminal wealth)\n\n' + table(['system', 'rate'] + nm + ['concentration'], rows))
rows = []
for vn, v in J['sensitivity'].items():
    for lvl, t in v.items():
        c = t['gamma']['2.0']
        rows.append([vn, f'{100 * float(lvl):.2f}%'] + [bp(c[s]['cew']) if c.get(s) and c[s]['cew'] is not None else 'out of reach' for s in ('flat', 'flat_env', 'prog', 'inc0', 'incCF', 'cgt0', 'stock', 'cons')])
out.append('## Sensitivities (case g11, lognormal, gamma 2; CEW bp over the horizon): sd, discount rate, horizon\n\n' + table(['variant', 'revenue level'] + [LAB[s] for s in ('flat', 'flat_env', 'prog', 'inc0', 'incCF', 'cgt0', 'stock', 'cons')], rows))
out.append('## CGT lock-in (M14 style): cost of a CGT that realises the embedded gain on a switch to a diversified asset\n\n' + table(['CGT rate', 'sd of asset A', 'embedded gain share', 'cost, bp of CE', 'locked in (stays in A)'], [[f"{100 * x['tauc']:.1f}%", f"{100 * x['sdA']:.1f}%", f"{x['ge']:.1f}", bp(x['lock_in_cost']), x['locked_in']] for x in J['lockin']]))
out.append("## The old paper's series against the JST file (UK, 1947 to 2019)\n\n" + table(['series', 'mean %', 'sd % (n-1)', 'geometric %'], [[k, f"{v['mean_pct']:.2f}", f"{v['sd_pct']:.2f}", f"{v['geo_pct']:.2f}"] for k, v in J['jst'].items()]) + '\nWhat the old paper\'s own rates imply: ' + json.dumps({k: round(v, 4) for k, v in J['paper_implied'].items()}) + '\n\n' +
           table(['gain mean', 'sd', 'gamma', 'flat WDT rate', 'flat WDT CEW (one period, bp)', 'income rate', 'income CEW (bp)'], [[f"{100 * x['mu']:.2f}%", f"{100 * x['sd']:.2f}%", x['gamma'], f"{100 * x['wdt_rate']:.2f}%", bp(x['wdt_cew']), f"{100 * x['income_rate']:.2f}%", bp(x['income_cew'])] for x in J['two_state']]) + '\n(The paper\'s Ver. B reports flat WDT -1.8198, -1.7525, -1.6188% and income tax the same, at rate 33.404%.)\n')
open(f'{D}/tables.md', 'w').write('\n'.join(out))
with open(f'{D}/headline.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['kind', 'case', 'level', 'discount', 'gamma', 'system', 'rate', 'cew', 'ci_lo', 'ci_hi', 'per_year', 'diff_to_flat_lo', 'diff_to_flat_hi'])
    for k, h in H.items():
        for g, d in h['gamma'].items():
            for s, c in d.items():
                if c['cew'] is not None:
                    w.writerow([h['kind'], h['case'], h['level'], h['disc'], g, s, h['rates'][s], c['cew'], c['ci'][0], c['ci'][1], c['per_year'], *(c['diff_ref_ci'] or [None, None])])
with open(f'{D}/sweep.csv', 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['case_discount', 'gamma', 'revenue_level', 'system', 'rate', 'cew'])
    for k, v in SW.items():
        for g in ('1', '2', '4'):
            for r in v['grid']:
                for s, x in v[f'cew_g{g}'][str(r)].items():
                    w.writerow([k, g, r, s, v['rates'][str(r)].get(s), x])
print('wrote tables.md headline.csv sweep.csv')

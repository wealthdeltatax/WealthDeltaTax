"""290c: the incremental market risk of swapping the six retired taxes (and corporation tax) for the WDT. Arithmetic on committed files only (281c's `betas.csv`, `sweep.csv`); nothing simulated, nothing under `model/`, `wfr.py` or `risk.py`.
Unit: the receipts beta of 281c (cov of a stream's PV per unit of expected PV with the market-return PV per unit of its mean). A tax whose receipts move one for one with the asset price has the beta of the stock wealth tax (receipts = a share of the holding), taken from 281c at the model revenue level; a tax with an asset-linked share s has s times that beta. All shares are 289r's judgements (confidence low).
Run on Actions:  python -I results/290c-welfare-risk-swap/swap.py --out out"""
import argparse, csv, json, os, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument('--out', default='results/290c-welfare-risk-swap')
ap.add_argument('--ext', default='results/281c-welfare-extension')
A = ap.parse_args()

# weights, % of GDP, 2025-26 (I-T3h, I-T3i, I-T3k, I-T3l, I-T3m, I-T3n; I-D7b)
W = dict(cgt=0.77, iht=0.27, sdlt=0.50, sdshares=0.16, rates=1.29, council=1.75, ct=3.37)
NAME = dict(cgt='CGT', iht='Inheritance tax', sdlt='Stamp duty, property', sdshares='Stamp duty, shares', rates='Business rates', council='Council tax', ct='Corporation tax')
SIX = ('cgt', 'iht', 'sdlt', 'sdshares', 'rates', 'council')
# 289r section 3: asset-price-linked share of receipts, (low, central, high); judgement, confidence low
S = dict(cgt=(.6, .8, 1.), iht=(.2, .4, .6), sdlt=(.6, .8, 1.), sdshares=(.4, .7, .9), ct=(.05, .15, .3), council=(0., .02, .05), rates=(.05, .10, .2))
ENDS = ('low', 'central', 'high')
CGT_ELAS, CGT_FIN = 2.7, (.5, .7, .9)           # OBR EFO March 2026 Box 3.1; financial share: judgement
THETAS = ('0.0', '0.2', '0.5', '1.0')           # 281c's grid; 271c's supported range 0.2 to 0.9, centre 0.5
CASES = ('g11', 'g21')


def basket(unit, e, reading, six_only):
    """Receipts-weighted beta of the basket at end e (0, 1, 2); reading 'share' or 'obr' for CGT."""
    keys = SIX if six_only else tuple(W)
    tot = 0.0
    for k in keys:
        s = S[k][e]
        if k == 'cgt' and reading == 'obr':
            s = CGT_FIN[e] * CGT_ELAS
        tot += W[k] * s * unit
    return tot / sum(W[k] for k in keys)


def main():
    total = sum(W.values())
    six = sum(W[k] for k in SIX)
    print(f'weights: six {six:.2f}, with corporation tax {total:.2f} (% of GDP)', flush=True)
    if abs(total - 8.11) > 0.005:
        sys.exit(f'EARLY CHECK FAILED: weights sum to {total:.4f}, not 8.11')
    beta = {}
    for r in csv.DictReader(open(os.path.join(A.ext, 'betas.csv'))):
        if r['revenue_multiple'] == '1' and r['system'] in ('flat', 'stock'):
            beta[(r['case'], r['system'], r['market'])] = (float(r['beta']), float(r['lo']), float(r['hi']))
    cew = {}
    for r in csv.DictReader(open(os.path.join(A.ext, 'sweep.csv'))):
        if r['revenue_multiple'] == '1' and r['pricing'] == 'one_price' and r['system'] == 'flat':
            cew[(r['case'], r['theta'])] = float(r['cew_bp'])
    rows, res = [], {}
    for case in CASES:
        for mk in ('ret', 'gain'):
            unit = beta[(case, 'stock', mk)][0]
            wdt, lo, hi = beta[(case, 'flat', mk)]
            for reading in ('share', 'obr'):
                for six_only in (False, True):
                    for e, end in enumerate(ENDS):
                        b = basket(unit, e, reading, six_only)
                        for th in THETAS:
                            charge_total = cew[(case, th)] - cew[(case, '0.0')]
                            f = lambda w: charge_total * (w - b) / w
                            ratio = b / wdt
                            rows.append(dict(case=case, market=mk, cgt_reading=reading, basket='six' if six_only else 'six+ct', end=end, unit_beta=unit, wdt_beta=wdt, wdt_lo=lo, wdt_hi=hi,
                                             basket_beta=b, diff=wdt - b, diff_lo=lo - b, diff_hi=hi - b, ratio=ratio, theta=th, flat_total_charge_bp=charge_total,
                                             swap_charge_bp=f(wdt), swap_charge_lo=f(lo), swap_charge_hi=f(hi)))
    json.dump(dict(weights=W, shares=S, sum_six=six, sum_all=total, rows=rows), open(os.path.join(A.out, 'swap.json'), 'w'), indent=1)
    with open(os.path.join(A.out, 'swap.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})
    commit = subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    md = [f'# 290c tables (commit {commit}; arithmetic on 281c\'s committed `betas.csv` and `sweep.csv`, model revenue level 1x)\n',
          '**Every asset-price-linked share below is a judgement of 289r (confidence low), not a measurement; the CGT financial share is also a judgement.**\n']
    t = lambda head, body: '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(map(str, x)) + ' |' for x in body]) + '\n'
    md.append('## Weights (early check)\n\n' + t(['tax', 'weight, % of GDP', 'linked share low / central / high'], [[NAME[k], f'{W[k]:.2f}', ' / '.join(f'{100 * x:g}%' for x in S[k])] for k in W] +
                                               [['six (without corporation tax)', f'{six:.2f}', ''], ['six + corporation tax', f'{total:.2f}', 'sum is 8.11: passed']]) +
              f'\nCGT second reading: OBR elasticity {CGT_ELAS} on the financial part, financial share 50 / 70 / 90% (judgement), replacing the linked share.\n')
    md.append('## Betas (market-return measure): WDT, unit, basket\n\n' + t(['case', 'WDT beta [95%]', 'unit (stock tax) beta', 'end', 'basket six+CT, CGT share', 'basket six+CT, CGT OBR', 'basket six, CGT share', 'basket six, CGT OBR'],
          [[c, '{:.2f} [{:.2f}, {:.2f}]'.format(*beta[(c, 'flat', 'ret')]), f"{beta[(c, 'stock', 'ret')][0]:.2f}", end] +
           [f"{basket(beta[(c, 'stock', 'ret')][0], e, rd, so):.3f}" for so in (False, True) for rd in ('share', 'obr')] for c in CASES for e, end in enumerate(ENDS)]))
    md.append('## Difference and risk charge (market-return measure, six + corporation tax, CGT share reading)\n\nDifference = WDT beta minus basket beta, with 281c\'s interval on the WDT beta. Charge = the flat WDT\'s own charge in 281c (CEW at the price minus CEW at price 0, bp; negative = cost to the taxpayer) times difference / WDT beta; the interval carries 281c\'s interval on the WDT beta. A linear scaling in beta, as 281c\'s per-system price is.\n\n' +
              t(['case', 'end', 'ratio basket/WDT', 'difference [95%]', 'flat WDT charge at theta 0.2 / 0.5 / 1', 'swap charge at theta 0.2', 'at 0.5', 'at 1'],
                [[r['case'], r['end'], f"{r['ratio']:.2f}", f"{r['diff']:.2f} [{r['diff_lo']:.2f}, {r['diff_hi']:.2f}]"] +
                 [' / '.join(f"{cew[(r['case'], x)] - cew[(r['case'], '0.0')]:.0f}" for x in THETAS[1:])] +
                 [f"{q['swap_charge_bp']:.0f} [{q['swap_charge_lo']:.0f}, {q['swap_charge_hi']:.0f}]" for q in rows if q['case'] == r['case'] and q['market'] == 'ret' and q['cgt_reading'] == 'share' and q['basket'] == 'six+ct' and q['end'] == r['end'] and q['theta'] in THETAS[1:]]
                 for r in rows if r['theta'] == '0.0' and r['market'] == 'ret' and r['cgt_reading'] == 'share' and r['basket'] == 'six+ct']))
    # downturn check (289r section 2, nominal; worst single year in each window; plausibility only)
    EQ = dict(cgt=1, sdshares=1, ct=1, iht=.5)          # index loading: equity; IHT half equity, half housing
    HO = dict(sdlt=1, rates=1, council=1, iht=.5)
    ACT = {'2008-10': dict(cgt=-68.3, iht=-25.8, sdlt=-51.8, sdshares=-23.1, ct=-16.6, council=2.7, rates=2.9),
           '2020-21': dict(cgt=13.3, iht=4.0, sdlt=-25.3, sdshares=1.6, ct=-18.0, council=5.6, rates=-37.8),
           '2022-24': dict(cgt=-14.4, iht=5.8, sdlt=-24.4, sdshares=-15.4, ct=10.0, council=5.3, rates=1.9)}
    MK = {'2008-10': (-32.8, -8.6), '2020-21': (-12.5, None), '2022-24': (-3.2, None)}   # FTSE All-Share price return (2008, 2020, 2022); UK HPI (2009); housing not read for the later windows
    dt = []
    for win, act in ACT.items():
        eq, ho = MK[win]
        for e, end in enumerate(ENDS):
            num = den = wa = 0.0
            for k in W:
                if k in HO and ho is None:
                    continue
                load = (EQ.get(k, 0) * eq + (HO.get(k, 0) * ho if ho is not None else 0)) / 100.0
                num += W[k] * S[k][e] * load
                wa += W[k] * act[k] / 100.0
                den += W[k]
            dt.append([win, end, f'{100 * num / den:.1f}%', f'{100 * wa / den:.1f}%', f'{den:.2f}'])
    md.append('## Downturn check (nominal; implied = sum of weight x linked share x market move, over the weights used; actual = weighted worst-year receipts change; not a fit)\n\nMarket moves: 2008-10 equity -32.8%, housing -8.6%; 2020-21 equity -12.5%; 2022-24 equity -3.2% (289r). Housing was not read for 2020-21 and 2022-24, so housing-linked taxes are left out there (weights used shown). Business rates 2020-21 is relief-driven (289r). IHT loads half on each index.\n\n' +
              t(['window', 'end', 'implied basket fall', 'actual weighted change', 'weights used, % GDP'], dt))
    md.append('Other readings (CGT OBR, six only, untaxed-gains measure): `swap.csv`.\n')
    open(os.path.join(A.out, 'tables.md'), 'w').write('\n'.join(md))
    print('done', flush=True)


if __name__ == '__main__':
    os.makedirs(A.out, exist_ok=True)
    main()

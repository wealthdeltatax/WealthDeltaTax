"""565c: tables.md from rows.csv.gz, with share 0 against 560c's committed rows. ANALYSIS ONLY, standard library.
  python -I results/565c-giving/tables.py"""
import csv
import gzip
from pathlib import Path

HERE = Path(__file__).parent
RULES = ('area', 'endpoint', 'peak')
SAME = ('tier1_paths_pct', 'tier2_paths_pct', 'receipts_pct_gdp_y1_30', 'fund_pct_gdp_p50_y100', 'retired_year_p50', 'shortfall_paths_pct_gt_0p5')


def mean(rows, col):
    v = [float(r[col]) for r in rows if r.get(col) not in (None, '', 'nan')]
    return sum(v) / len(v) if v else None


def fmt(x, n=2):
    return '-' if x is None else f'{x:.{n}f}'


def table(head, body):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(c) for c in r) + ' |' for r in body] + ['']


def main():
    with gzip.open(HERE / 'rows.csv.gz', 'rt', newline='') as fh:
        rows = list(csv.DictReader(fh))
    by = {}
    for r in rows:
        head, _, base = r['cell'].partition('@')
        base = base or head
        rule, _, scen = base.split('|')
        by.setdefault((r['form'], r['tag'], rule, scen), []).append(r)
    scen = sorted({k[3] for k in by})
    assert {len(v) for v in by.values()} == {3}, 'three seeds a cell'
    old = {}
    for name in ('core', 'peak'):
        for r in csv.DictReader(open(HERE.parent / '560c-baseline' / f'rows-{name}.csv', newline='')):
            old[(r['cell'], r['seed'])] = r
    out = ['# 565c tables', '', 'Model results under named scenarios, not forecasts. Mean of three seeds, 1,000 paths each. Gift shares are assumed. **death**: one-off gift at each death, every household, one recipient (the heir), '
           'except where a `sep` arm taxes the recipients apart. **life**: rich-list lines only, a lifetime gift.', '']

    body, worst = [], {c: 0.0 for c in SAME}
    pairs = [(r, old[(r['cell'], r['seed'])]) for r in rows if r['form'] == 'death' and r['tag'] == 's0']
    for r, o in pairs:
        for c in SAME:
            worst[c] = max(worst[c], abs(float(r[c]) - float(o[c])))
    out += ['## 1. Share 0 against 560c', '', f'{len(pairs)} cell-seeds matched to `results/560c-baseline/rows-core.csv` and `rows-peak.csv`.', ''] + table(['column', 'largest absolute difference'], [[c, f'{v:.6g}'] for c, v in worst.items()])

    cols = [('tier 1 %', 'tier1_paths_pct', 1), ('tier 2 %', 'tier2_paths_pct', 1), ('short %', 'shortfall_paths_pct_gt_0p5', 2), ('retired P50', 'retired_year_p50', 0), ('fund y100', 'fund_pct_gdp_p50_y100', 0),
            ('receipts y31-100', 'receipts_y31_100', 2), ('refunds y31-100', 'refunds_y31_100', 2), ('gift', 'gift_pct_gdp_y31_100', 2), ('giver refund', 'gift_refund_pct_gdp_y31_100', 2), ('tax on heirs and recipients', 'heir_tax_pct_gdp_y31_100', 2),
            ('of it: on the gift apart', 'gift_tax_pct_gdp_y31_100', 2), ('of it: on the estate alone', 'estate_tax_pct_gdp_y31_100', 2)]
    tags = ['s0', 's10', 's25', 's50', 's50-norefund', 's50-sep1', 's50-sep10000', 's50-norefund-sep1', 's100', 's100-norefund', 's100-sep1', 's100-sep10', 's100-sep100', 's100-sep10000', 's100-norefund-sep1']
    out += ['## 2. Death form (GDP figures in %, years 31 to 100)', '']
    for s in scen:
        for rule in RULES:
            out += [f'### {rule}, {s}', ''] + table(['arm'] + [c[0] for c in cols], [[t] + [fmt(mean(by[('death', t, rule, s)], c), n) for _, c, n in cols] for t in tags])

    t1 = lambda t, rule, s: mean(by[('death', t, rule, s)], 'tier1_paths_pct')
    out += ['## 3. Tier 1: change from share 0, points of paths (death form)', '']
    for share in (50, 100):
        arms = [f's{share}{a}' for a in ('', '-norefund', '-sep1', '-norefund-sep1', '-sep10000')]
        out += [f'### share {share / 100:g}', ''] + table(['rule', 'scenario', 'share 0, tier 1 %', 'full', 'no giver refund', 'recipient apart (1)', 'neither', 'apart (10,000)'],
                                                          [[rule, s, fmt(t1('s0', rule, s), 1)] + [fmt(t1(a, rule, s) - t1('s0', rule, s), 1) for a in arms] for rule in RULES for s in scen])

    life = sorted({k[1] for k in by if k[0] == 'life' and not k[1].endswith('base')})
    body = []
    for t in life:
        n, w, every = t.split('-')
        base = f'{n}-{w}-base'
        for rule in RULES:
            for s in scen:
                a, b = by[('life', t, rule, s)], by[('life', base, rule, s)]
                got, k = mean(a, 'life_received_bn_y1'), mean(a, 'life_recipients_k')
                each = got / k                                         # GBP bn / thousand = GBP m
                d = lambda c: mean(a, c) - mean(b, c)
                body.append([n[1:], w[1:], every, rule, s, fmt(mean(a, 'life_given_bn_y1'), 1), f'{each:.3g}', 'yes' if float(w[1:]) + each > mean(a, 'threshold_start_m') else 'no',
                             fmt(mean(b, 'life_rich_share_pct_y30'), 3), fmt(mean(a, 'life_rich_share_pct_y30'), 3), fmt(mean(b, 'life_rich_share_pct_y100'), 4), fmt(mean(a, 'life_rich_share_pct_y100'), 4),
                             fmt(d('tier1_paths_pct'), 1), fmt(d('receipts_y1_30'), 3), fmt(d('refunds_y1_30'), 3), fmt(d('fund_pct_gdp_p50_y100'), 0)])
    out += ['## 4. Life form: each against its own share-0 baseline (same recipients)', '', 'GBP; shares of all household wealth; differences are arm less baseline.', '']
    out += table(['recipients', 'each starts, GBP m', 'gift', 'rule', 'scenario', 'given y1, bn', 'each gets y1, GBP m', 'above threshold', 'rich-list share y30: base', 'arm', 'y100: base', 'arm',
                  'tier 1', 'receipts y1-30', 'refunds y1-30', 'fund y100'], body)

    body = []
    for n, w in (('n1', 'w0.001'), ('n10', 'w0.001'), ('n100', 'w0.001'), ('n10000', 'w0.001'), ('n1', 'w10'), ('n10', 'w10')):
        for rule in RULES:
            for s in scen:
                a, b = by[('life', f'{n}-{w}-base', rule, s)], by[('death', 's0', rule, s)]
                body.append([n[1:], w[1:], rule, s] + [fmt(mean(a, c) - mean(b, c), d) for c, d in (('tier1_paths_pct', 1), ('receipts_y1_30', 3), ('fund_pct_gdp_p50_y100', 0))])
    out += ['## 5. What adding the recipient lines alone moves (baseline less share 0)', ''] + table(['recipients', 'each, GBP m', 'rule', 'scenario', 'tier 1', 'receipts y1-30', 'fund y100'], body)
    body = []
    for t in ('n1-w0.001', 'n10-w0.001', 'n100-w0.001', 'n10000-w0.001'):
        for rule in RULES:
            for s in scen:
                arms = [t + '-base', t + '-once'] + ([t + '-yearly'] if ('life', t + '-yearly', rule, s) in by else [])
                for tag in arms:
                    k = by[('life', tag, rule, s)]
                    cells = []
                    for y in (1, 30, 100):
                        g, rc, sh = (mean(k, f'life_{x}_y{y}') for x in ('givers_wealth_bn', 'recipients_wealth_bn', 'givers_share_pct'))
                        cells += [fmt(sh, 3), fmt(rc * sh / g, 3)]
                    body.append([t.split('-')[0][1:], tag.rsplit('-', 1)[1], rule, s] + cells)
    out += ['## 6. Life form: shares of household wealth held by givers and by recipients, %', ''] + table(
        ['recipients', 'gift', 'rule', 'scenario', 'givers y1', 'recipients y1', 'givers y30', 'recipients y30', 'givers y100', 'recipients y100'], body)
    (HERE / 'tables.md').write_text('\n'.join(out))
    print('tables.md written')


if __name__ == '__main__':
    main()

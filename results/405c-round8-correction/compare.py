"""405c: compare two ONS WAS Round 8 wealth workbooks cell by cell for every register row that rests on them.
Run from the repo root:  python3 -I results/405c-round8-correction/compare.py NEW_TOTAL.xlsx [NEW_FINANCIAL.xlsx] [--csv OUT.csv] [--flag 0.5]
The base is the held January 2025 edition (`data/rates/totalwealthtables.xlsx`, `financialwealthtables.xlsx`), or --base-total / --base-fin. With no second workbook the base is read against itself (all zero).
`python3 -I results/405c-round8-correction/compare.py --exposure [0.1]` prints how far that percent in total wealth moves the 5.65 base and the size reads (390c chain).
Every row names its cells (sheet and row; the column is the one whose row-3 header reads April 2020 to March 2022, so a corrected workbook that adds a period is still read at the same period).
Kinds: reported (a cell is the number), derived (arithmetic on cells), interpolated (between cells, with bounds or an external input named in the note), denominator (the cell is only the base of a ratio whose numerator is not in the workbook), modelled (the register number needs the workbook's cells plus a model), none (no cell).
Pure reading and arithmetic: no model code, no run."""
import csv, json, math, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
BASE_TOTAL = os.path.join(ROOT, 'data/rates/totalwealthtables.xlsx')
BASE_FIN = os.path.join(ROOT, 'data/rates/financialwealthtables.xlsx')
GDP_BN_DEFAULT = 2211.48                                   # the pack GDP (data/country-packs/GBR/wealth_distribution.csv, gdp/all), used when the pack is absent
HH_BOUNDS = [(104e3, 97.9), (293e3, 90.2), (567e3, 73.4), (1208e3, 40.7)]      # decile bounds in pounds (model-specs/inputs.md; not in the workbook) with the cumulative share above them, recomputed below from Table 2.2
D10_BOUND = 1208e3
HH_POINTS = [85e3, 200e3, 300e3, 500e3, 1e6]               # Table 2.5 band edges
D4C_THRESHOLD = 267412.0                                   # the 106c/107c equivalent household threshold for I-D4c (research/notes/012r-b1-derivations.md)


def gdp_bn():
    try:
        for r in csv.DictReader(open(os.path.join(ROOT, 'data/country-packs/GBR/wealth_distribution.csv'), encoding='utf-8')):
            if r['variable'] == 'gdp' and r['band'] == 'all':
                return float(r['value'])
    except OSError:
        pass
    return GDP_BN_DEFAULT


def register(i):
    for r in json.load(open(os.path.join(ROOT, 'data/input-register/inputs.json'), encoding='utf-8'))['inputs']:
        if r['id'] == i:
            return float(r['central'])


class Book:
    """Reads one pair of workbooks at the April 2020 to March 2022 column of each sheet."""
    def __init__(self, total, fin=None):
        import openpyxl
        self.wb = {'T': openpyxl.load_workbook(total, data_only=True)}
        if fin:
            self.wb['F'] = openpyxl.load_workbook(fin, data_only=True)
        self._col = {}

    def sheet(self, name):
        for k in ('T', 'F'):
            if k in self.wb and name in self.wb[k].sheetnames:
                return self.wb[k][name]
        return None

    def col(self, name):
        if name not in self._col:
            ws, hit = self.sheet(name), None
            for c in range(1, ws.max_column + 1):
                t = re.sub(r'\s+', ' ', str(ws.cell(3, c).value or ''))
                if 'April 2020' in t and 'March 2022' in t:
                    hit = c
            if hit is None:
                raise KeyError(f'{name}: no April 2020 to March 2022 column in row 3')
            self._col[name] = hit
        return self._col[name]

    def has(self, name):
        return self.sheet(name) is not None

    def get(self, name, row):
        v = self.sheet(name).cell(row, self.col(name)).value
        try:
            return float(v)
        except (TypeError, ValueError):
            return None

    def coord(self, name, row):
        return self.sheet(name).cell(row, self.col(name)).coordinate


def rs(g, sheet, a, b=None):
    return sum(g(sheet, r) for r in range(a, (b or a) + 1))


def loginterp(points, x):
    """points: list of (threshold, value) ascending in threshold; log-linear in the threshold."""
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * math.log(x / x0) / math.log(x1 / x0)
    raise ValueError(x)


def wealth_above(g, x):
    """Share (percent) of total wealth held above x: the Table 2.2 decile sums cumulated from the top, at the decile bounds, log-linear in x."""
    dec = [g('Table 2.2', r) for r in range(4, 14)]
    t = sum(dec)
    cum = [100 * sum(dec[k:]) / t for k in (3, 5, 7, 9)]            # above the D4, D6, D8, D10 bounds
    return loginterp(list(zip([b for b, _ in HH_BOUNDS], cum)), x)


def hh_above(g, x):
    """Share (percent) of households at or above x: Table 2.5 weighted band counts, log-linear between the band edges."""
    n = [g('Table 2.5', r) for r in range(44, 51)]
    tot = g('Table 2.5', 51)
    pts = [(e, 100 * sum(n[k:]) / tot) for e, k in zip(HH_POINTS, range(2, 7))]
    return loginterp(pts, x)


def pareto(g, e):
    """The 022r tail: D10 plus the missing wealth e (share of total) over the Table 2.2 D10 household count, alpha from the mean above the D10 bound."""
    t, d10 = rs(g, 'Table 2.2', 4, 13), g('Table 2.2', 13)
    n10, nn = g('Table 2.2', 73), g('Table 2.5', 51)
    m = (d10 + e * t) * 1e6 / n10
    a = (m / D10_BOUND) / (m / D10_BOUND - 1)
    def hs(x): return 0.1 * (x / D10_BOUND) ** -a
    return a, hs, None


def e_tail():
    return register('I-D4e') / 100


def tail_share(g, x, which):
    a, hs, ws = pareto(g, e_tail())
    t = rs(g, 'Table 2.2', 4, 13)
    if which == 'h':
        return 100 * hs(x)
    return 100 * hs(x) * g('Table 2.5', 51) * a * x / (a - 1) / (t * 1e6 * (1 + e_tail()))


def top1(g):
    a, hs, ws = pareto(g, e_tail())
    x1 = D10_BOUND * (0.1 / 0.01) ** (1 / a)
    t = rs(g, 'Table 2.2', 4, 13)
    return 100 * 0.01 * g('Table 2.5', 51) * a * x1 / (a - 1) / (t * 1e6 * (1 + e_tail()))


GROUPS = {'D4-5': (3, 5), 'D6-7': (5, 7), 'D8-9': (7, 9), 'D10': (9, 10)}


def gsum(g, base, grp):
    lo, hi = GROUPS[grp]
    return sum(g('Table 2.2', base + i) for i in range(lo, hi))


def t4(g, grp):                                                        # net property plus net financial, £bn
    return (gsum(g, 14, grp) + gsum(g, 24, grp)) / 1000


def share(g, base, grp):                                               # a class over total wealth, percent
    return 100 * gsum(g, base, grp) / gsum(g, 4, grp)


def rows():
    GDP = gdp_bn()
    R = []
    def add(i, kind, unit, cells, fn=None, note='', gdp=None):
        R.append(dict(id=i, kind=kind, unit=unit, cells=cells, fn=fn, note=note, gdp=gdp, reg=register(i)))
    T21, T22, T25, T26 = 'Table 2.1', 'Table 2.2', 'Table 2.5', 'Table 2.6'
    add('I-D4a', 'reported', 'x GDP', [(T21, '8 (reported, £bn)'), (T22, '4-13 (cross-check: deciles sum)')], lambda g: g(T21, 8) / GDP, 'Table 2.1 total wealth incl. pensions, £bn, over the pack GDP; the ratio is derived', 'x')
    add('I-D4c', 'interpolated', '% of total wealth', [(T22, '4-13')], lambda g: wealth_above(g, D4C_THRESHOLD), 'log-linear between the D4, D6 decile bounds at the 106c household threshold £267,412 (bounds from inputs.md, not the workbook); the method does not reproduce 91.5 exactly, see map.md')
    for i, lab in (('I-D9a', 'D4-5'), ('I-D9b', 'D6-7'), ('I-D9c', 'D8-9'), ('I-D9d', 'D10')):
        add(i, 'modelled', '£ per year', [(T26, '4-14 (25th pct by income decile)'), (T26, '15-25 (median)'), (T26, '26-36 (75th)'), (T26, '48-58 (weighted counts)')], None, f'mean gross income of wealth {lab}: lognormal fit to the Table 2.6 quartiles by income decile (012r), anchored to external income means (S9); no cell is the number')
    for i, lab in (('I-D9i', 'D1'), ('I-D9j', 'D2'), ('I-D9k', 'D3')):
        add(i, 'modelled', '£ per year', [(T26, '4-14'), (T26, '15-25'), (T26, '26-36')], None, f'same method as I-D9a for wealth {lab}')
    for i, (a, b) in (('I-D9e', (27, 28)), ('I-D9f', (29, 30)), ('I-D9g', (31, 32))):
        k = a - 27
        add(i, 'derived', '% of total wealth', [(T22, f'{a}-{b} over {7 + k}-{8 + k}')], (lambda a=a, b=b, k=k: lambda g: 100 * (g(T22, a) + g(T22, b)) / (g(T22, 7 + k) + g(T22, 8 + k)))(), 'net financial wealth over total wealth, two deciles pooled')
    add('I-D9h', 'derived', '% of total wealth', [(T22, '33 over 13')], lambda g: 100 * g(T22, 33) / g(T22, 13), 'D10')
    for i, r in (('I-D9l', 1), ('I-D9m', 2), ('I-D9n', 3)):
        add(i, 'derived', '% of total wealth', [(T22, f'{23 + r} over {3 + r}')], (lambda r=r: lambda g: 100 * g(T22, 23 + r) / g(T22, 3 + r))(), f'decile {r}: net financial over total wealth')
    add('I-W5a', 'derived', '% of total wealth', [(T22, '13 over 4-13')], lambda g: 100 * g(T22, 13) / rs(g, T22, 4, 13), 'top decile share')
    add('I-W5b', 'derived', '% of total wealth', [(T22, '13, 4-13, 73'), (T25, '51')], top1, 'Pareto tail on the top decile plus the missing wealth I-D4e (an input, not in the workbook): share of the top 1% of households')
    add('I-W5c', 'none', '% of adult wealth', [], None, 'Advani, Summers and Tarrant (SW5); not this workbook')
    add('I-W5d', 'none', '% of adult wealth', [], None, 'Advani, Summers and Tarrant (SW5); not this workbook')
    add('I-W5e', 'derived', '% of total wealth', [(T22, '44-53 over 4-13'), (T21, '13 (cross-check: 35 percent)')], lambda g: 100 * rs(g, T22, 44, 53) / rs(g, T22, 4, 13), 'private pension wealth over total wealth')
    for tag, x in (('a', 150e3), ('b', 250e3), ('c', 500e3), ('d', 1e6)):
        add(f'I-W6{tag}1', 'interpolated', '% of households', [(T25, '44-51 (weighted counts by band)')], (lambda x=x: lambda g: hh_above(g, x))(), f'log-linear in the threshold between the Table 2.5 band edges (£85k, 200k, 300k, 500k, 1m), at £{x:,.0f}')
        add(f'I-W6{tag}2', 'interpolated', '% of total wealth', [(T22, '4-13')], (lambda x=x: lambda g: wealth_above(g, x))(), f'log-linear between decile bounds £104k, 293k, 567k, 1,208k (bounds from inputs.md) at £{x:,.0f}')
    for tag, x in (('e', 2e6), ('f', 5e6), ('g', 10e6)):
        add(f'I-W6{tag}1', 'derived', '% of households', [(T22, '13, 73, 4-13'), (T25, '51')], (lambda x=x: lambda g: tail_share(g, x, 'h'))(), f'Pareto tail (022r) at £{x:,.0f}; needs the external I-D4e')
        add(f'I-W6{tag}2', 'derived', '% of total wealth', [(T22, '13, 73, 4-13'), (T25, '51')], (lambda x=x: lambda g: tail_share(g, x, 'w'))(), f'Pareto tail (022r) at £{x:,.0f}')
    for i, grp in (('I-T4a', 'D4-5'), ('I-T4b', 'D6-7'), ('I-T4c', 'D8-9'), ('I-T4d', 'D10')):
        lo, hi = GROUPS[grp]
        add(i, 'derived', '£ bn', [(T22, f'{14 + lo}-{13 + hi} (property)'), (T22, f'{24 + lo}-{23 + hi} (financial)')], (lambda grp=grp: lambda g: t4(g, grp))(), f'net property plus net financial wealth, {grp}', 'bn')
    add('I-T4f', 'derived', '£ bn', [(T22, '23, 33 (D10 property, financial)')], lambda g: register('I-T4e') / 100 * t4(g, 'D10'), 'accrued gains D10 = I-T4e (35%, external) x the D10 gain-bearing wealth', 'bn')
    for i, grp, base in (('I-T6b', 'D6-7', 44), ('I-T6c', 'D8-9', 44), ('I-T6d', 'D10', 44), ('I-T6e', 'D6-7', 14), ('I-T6f', 'D8-9', 14), ('I-T6g', 'D10', 14), ('I-T6h', 'D6-7', 24), ('I-T6i', 'D8-9', 24), ('I-T6j', 'D10', 24)):
        lo, hi = GROUPS[grp]
        cls = {44: 'private pension', 14: 'net property', 24: 'net financial'}[base]
        add(i, 'derived', '% of total wealth', [(T22, f'{base + lo}-{base + hi - 1} over {4 + lo}-{3 + hi}')], (lambda base=base, grp=grp: lambda g: share(g, base, grp))(), f'{cls} wealth over total wealth, {grp}')
    add('I-T2c', 'denominator', '£ bn', [(T22, '24-33 (net financial, all)')], lambda g: rs(g, T22, 24, 33) / 1000, 'numerator (taxable dividends and interest) is HMRC/ONS income data; the ratio moves by minus the percent change of this cell sum', 'bn')
    add('I-T2d', 'none', '% of total', [], None, 'a share of income received by wealth decile 10: no wealth workbook cell')
    add('I-T2e', 'denominator', '£ bn', [(T22, '33 (net financial D10)')], lambda g: g(T22, 33) / 1000, 'numerator (income tax on investment income, D10) external; ratio moves by minus this cell', 'bn')
    add('I-T4e', 'none', '% of value', [], None, 'accrued gains share of market value: external (HMRC/ONS); only its D10 base I-T4d is in the workbook')
    add('I-T5e', 'denominator', '£ bn', [(T22, '14-33 (property plus financial, all)')], lambda g: rs(g, T22, 14, 33) / 1000, 'realised gains (HMRC) over gain-bearing wealth: the denominator is this cell sum', 'bn')
    add('I-T5f', 'denominator', '£ bn', [(T22, '23, 33 (D10 property and financial)')], lambda g: (g(T22, 23) + g(T22, 33)) / 1000, 'realised gains over D10 gain-bearing wealth', 'bn')
    add('I-T6m', 'denominator', '£ bn', [(T21, '8 (total wealth incl. pensions)')], lambda g: g(T21, 8), 'ISA holdings (HMRC, ST8) over total household wealth: the denominator is Table 2.1 cell row 8 (= Table 2.2 sum)', 'bn')
    add('I-H4a', 'denominator', '£ bn', [(T22, '13 (D10 total wealth)')], lambda g: g(T22, 13) / 1000, 'income tax paid by additional-rate taxpayers (HMRC, SH7) per pound of wealth: the wealth is this cell', 'bn')
    add('X-5.12', 'reported', '£ bn', [('Table 5.12', '6 (net financial, reported)'), (T22, '24-33 (cross-check: sums to it)')], lambda g: g('Table 5.12', 6) if g.has('Table 5.12') else None, 'cross-check for I-D9e to n: Table 5.12 net financial wealth against the Table 2.2 sum (financial workbook needed)', 'bn')
    return R


def run(base, new, flag=0.5):
    GDP = gdp_bn()
    out = []
    gb, gn = (lambda s, r: base.get(s, r)), (lambda s, r: new.get(s, r))
    gb.has, gn.has = base.has, new.has
    for r in rows():
        if r['id'] == 'X-5.12' and not (base.has('Table 5.12') and new.has('Table 5.12')):
            continue
        if r['fn'] is not None:
            b, n = r['fn'](gb), r['fn'](gn)
        else:                                                              # no single number: the largest change over its cells
            b = n = None
        pct = None if b in (None, 0) or n is None else 100 * (n - b) / abs(b)
        cellmax = None
        if r['fn'] is None:
            cellmax = max_cell_change(base, new, r)
            pct = cellmax
        pgdp = None
        if r['gdp'] == 'x' and b is not None:
            pgdp = 100 * (n - b)
        elif r['gdp'] == 'bn' and b is not None:
            pgdp = 100 * (n - b) / GDP
        out.append(dict(id=r['id'], kind=r['kind'], unit=r['unit'], register=r['reg'], before=b, after=n, change=None if b is None else n - b, pct=pct, pct_gdp=pgdp, flagged=pct is not None and abs(pct) > flag, note=r['note']))
    return out


def max_cell_change(base, new, r):
    best = 0.0
    for sheet, spec in r['cells']:
        m = re.match(r'(\d+)(?:-(\d+))?', spec)
        lo, hi = int(m.group(1)), int(m.group(2) or m.group(1))
        for row in range(lo, hi + 1):
            b, n = base.get(sheet, row), new.get(sheet, row)
            if b not in (None, 0) and n is not None:
                best = max(best, abs(100 * (n - b) / abs(b)))
    return best


def fmt(x, d=3):
    return '' if x is None else f'{x:,.{d}f}'


def exposure(pct=0.1):
    d = pct / 100
    run1, loss, e = 5.65, register('I-D5a') / 100, register('I-D4e') / 100
    g = 0.0157                                                             # the run's GDP growth (390c, results/390c-wealth-reconcile/reconcile.py)
    bk = Book(BASE_TOTAL)
    t = sum(bk.get('Table 2.2', r) for r in range(4, 14)) / 1000
    x = t / gdp_bn()
    prop = run1 * d
    topx = d * x * (1 + e) * (1 - loss) / (1 + g)
    print(f'A rise of {pct}% in total wealth (390c chain: register I-D4a over the pack GDP, plus the tail I-D4e, less the launch loss I-D5a on the payer lines, over year-1 GDP):')
    print(f'  I-D4a {x:.3f} x GDP moves by {d * x:+.4f} x GDP ({100 * d * x:+.3f}% of GDP)')
    print(f'  the {run1} base, spread over every decile alike: {prop:+.4f} x GDP ({run1:.4f} to {run1 + prop:.4f})')
    print(f'  the same rise all in the top decile (a pension reclassification would sit there): {topx:+.4f} x GDP')
    print(f'  every read of a fund against the base ("L over base") moves by {-100 * d / (1 + d):+.3f}% of itself; a fund of 10% of GDP is {10 / run1:.3f}% of the base, {10 / (run1 + prop):.3f}% after')
    print('  the loss and tail inputs I-D5a and I-D4e do not change with the workbook, so the move is first-order proportional.')


def main(argv):
    if '--exposure' in argv:
        i = argv.index('--exposure')
        pct = float(argv[i + 1]) if i + 1 < len(argv) and not argv[i + 1].startswith('-') else 0.1
        return exposure(pct)
    opt = lambda k, dflt=None: argv[argv.index(k) + 1] if k in argv else dflt
    flag = float(opt('--flag', 0.5))
    pos = [a for i, a in enumerate(argv) if not a.startswith('--') and (i == 0 or not argv[i - 1].startswith('--'))]
    bt, bf = opt('--base-total', BASE_TOTAL), opt('--base-fin', BASE_FIN)
    nt = pos[0] if pos else bt
    nf = pos[1] if len(pos) > 1 else (bf if nt == bt else None)
    base = Book(bt, bf if os.path.exists(bf) else None)
    new = Book(nt, nf if nf and os.path.exists(nf) else None)
    res = run(base, new, flag)
    print(f'{"row":8} {"kind":12} {"register":>10} {"before":>14} {"after":>14} {"change":>12} {"% chg":>8} {"% GDP":>8}  flag')
    for r in res:
        print(f'{r["id"]:8} {r["kind"]:12} {fmt(r["register"], 2):>10} {fmt(r["before"]):>14} {fmt(r["after"]):>14} {fmt(r["change"], 4):>12} {fmt(r["pct"], 3):>8} {fmt(r["pct_gdp"], 3):>8}  {"MOVED" if r["flagged"] else ""}')
    n = sum(r['flagged'] for r in res)
    print(f'{n} of {len(res)} rows move more than {flag}%')
    if opt('--csv'):
        with open(opt('--csv'), 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=list(res[0])); w.writeheader(); w.writerows(res)
    return n


if __name__ == '__main__':
    main(sys.argv[1:])

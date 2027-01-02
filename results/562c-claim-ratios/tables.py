"""562c: python -I results/562c-claim-ratios/tables.py RUN_DIR
Merges the decoded files of the nine jobs into CSVs beside this file and writes tables.md. RUN_DIR holds one folder per job (project/tools/decode_read.py)."""
import csv
import gzip
import io
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).parent
TYPES = {'property': 'property', 'private company': 'private company', 'chattels and art': 'chattels and art', 'other': 'other'}


def read(path):
    op = gzip.open if str(path).endswith('.gz') else open
    with op(path, 'rt', newline='') as f:
        return list(csv.DictReader(f))


def merge(run):
    for name, packed in (('cells.csv', True), ('catch.csv', False), ('choose.csv', False), ('handpaths.csv', True), ('redeclare.csv', True)):
        parts, extra = [], name == 'choose.csv'
        for p in sorted(Path(run).glob(f'study_*/{name}'), key=lambda q: int(re.search(r'study_(\d)', str(q)).group(1))):
            parts += read(p)
        out = io.StringIO()
        w = csv.DictWriter(out, fieldnames=list(parts[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(parts)
        data = out.getvalue().encode()
        if packed:
            (HERE / f'{name}.gz').write_bytes(gzip.compress(data, mtime=0))
        else:
            (HERE / name).write_bytes(data)
    for name in ('matched.csv', 'check543c.csv', 'hand.txt'):
        shutil.copy(next(Path(run).glob(f'study_8*/{name}')), HERE / name)


def md(head, rows):
    return '\n'.join(['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(c) for c in r) + ' |' for r in rows]) + '\n'


def num(x):
    return float(x) if x not in ('', None) else None


def money(x):
    v = num(x)
    if v is None:
        return '-'
    if v == 0:
        return '0'
    return f'{v:+.3f}' if abs(v) < 10 else f'{v:+.1f}' if abs(v) < 100 else f'{v:+.0f}'


def pct(x, signed=True):
    v = num(x)
    return '-' if v is None else f'{100 * v:+.1f}%' if signed else f'{100 * v:.0f}%'


def cell(r, who='h', rate='474'):
    return f'{pct(r[f"{who}{rate}_share"])} ({money(r[f"{who}{rate}_mean"])})'


def both(r, rate='474'):
    return f'{cell(r, "h", rate)} / {cell(r, "s", rate)}'


def band(rows, level, rate='474'):
    """The widest unbroken run of claim ratios containing 1 with both shares within `level`; and the side that stops it at each end."""
    by = {float(r['e']): r for r in rows}
    ratios = sorted(by)
    inside = lambda c: all(num(by[c][f'{w}{rate}_share']) is not None and abs(num(by[c][f'{w}{rate}_share'])) <= level + 1e-12 for w in 'hs')
    i = ratios.index(1.0)
    if not inside(1.0):                                               # with a spread, even a median on the value can move more than the level
        r = by[1.0]
        return 'none (1.00 is outside)', f'at 1.00: holder {pct(r[f"h{rate}_share"])}, state {pct(r[f"s{rate}_share"])}'
    lo = hi = i
    while lo > 0 and inside(ratios[lo - 1]):
        lo -= 1
    while hi < len(ratios) - 1 and inside(ratios[hi + 1]):
        hi += 1
    stops = []
    for j in (lo - 1, hi + 1):
        if not 0 <= j < len(ratios):
            stops.append('grid end')
            continue
        r = by[ratios[j]]
        over = [n for w, n in (('h', 'holder'), ('s', 'state')) if abs(num(r[f'{w}{rate}_share']) or 9) > level]
        stops.append(' and '.join(over))
    mark = lambda c, end: f'{c:.2f}' + ('+' if end and c == ratios[-1] else '-' if not end and c == ratios[0] else '')
    return f'{mark(ratios[lo], False)} to {mark(ratios[hi], True)}', f'{stops[0]} / {stops[1]}'


def main(run):
    merge(run)
    cells, catch, choose, hand = (read(HERE / n) for n in ('cells.csv.gz', 'catch.csv', 'choose.csv', 'handpaths.csv.gz'))
    idx = {(r['variant'], r['type'], r['rule'], r['strategy']): r for r in cells}
    types, rules = list(TYPES), ('area', 'end-point')
    best = {(r['type'], r['rule']): r['strategy'] for r in cells if r['variant'] == 'central' and r['best_cheat'] == '1'}
    get = lambda s, t, rule='area', v='central': idx[v, t, rule, s]
    out = ['# 562c tables', '',
           'Made by `tables.py` from the run files. Holder: positive = the holder is better off than the honest holder of the same kind. State: positive = the state is better off. Share of the honest figure, then GBP m. Present value at 4.74% unless said. GBP 10m, sale at year 30, unless said.', '']

    def sect(title, head, rows, note=''):
        out.extend([f'## {title}', ''] + ([note, ''] if note else []) + [md(head, rows)])

    def bands(variant, rule_list, rate='474', levels=(0.01, 0.03, 0.05)):
        rows = []
        for t in types:
            for rule in rule_list:
                for k, rhythm in (('1', 'every year'), ('5', 'every 5'), ('0', 'once')):
                    for spread in ('none', 'random', 'lean'):
                        group = [r for r in cells if r['variant'] == variant and r['type'] == t and r['rule'] == rule and r['strategy'].startswith(f'band {spread} ') and r['k'] == k]
                        got = [band(group, x, rate) for x in levels]
                        rows.append([t, rule, rhythm, spread] + [g[0] for g in got] + [got[0][1]])
        return rows

    head = ['type', 'rule', 'declares', 'spread', 'within 1%', 'within 3%', 'within 5%', 'stops the 1% band (low / high)']
    sect('T1 Neutral band (claim ratios 0.70 to 1.40; + and - mark the edge of the grid)', head, bands('central', rules))
    sect('T1b Neutral band at 1.75%', head, bands('central', ('area',), '175'))

    rows = []
    for t in types:
        for rule in rules:
            for c in ('0.7', '0.85', '1.0', '1.15', '1.4'):
                for k, lab in (('1', 'every year'), ('0', 'once')):
                    r = get(f'band none c={c} k={k}', t, rule)
                    rows.append([t, rule, lab, c, cell(r), cell(r, 's'), money(r['h474_p5']), money(r['h474_p95']), pct(r['h474_paths'], False)])
    sect('T1c The band points behind T1 (no spread)', ['type', 'rule', 'declares', 'ratio', 'holder', 'state', 'holder p5', 'holder p95', 'paths holder gains'], rows)

    named = ['hold e=0.5', 'hold e=1.5', 'hold e=2.0', 'ratio e=0.5 l=0.5 k=1', 'ratio e=0.5 l=0.5 k=5', 'ratio e=1.0 l=0.5 k=1', 'ratio e=1.0 l=0.67 k=1', 'ratio e=1.0 l=0.5 k=5',
             'ratio e=2.0 l=0.5 k=5', 'ratio e=2.0 l=1.0 k=5', 'ratio e=2.0 l=2.0 k=5', 'helps fall=0.1 refund e=1.0', 'helps fall=0.1 any e=1.0', 'helps fall=0.1 refund e=2.0',
             'high-low fall e=2.0 l=1.0', 'high-low age5 e=2.0 l=1.0', 'high-low age5 e=1.25 l=1.0']
    rows = []
    for t in types:
        for rule in rules:
            for s in named:
                r = get(s, t, rule)
                rows.append([t, rule, s, cell(r), cell(r, 's'), cell(r, 'h', '175'), cell(r, 'h', '0'), money(r['h474_p50']), money(r['h474_p5']), money(r['h474_p95']), pct(r['h474_paths'], False),
                             pct(r['s474_paths'], False), pct(r['auction_ever'], False), pct(r['unpaid_share'], False), money(r['h474_vs_hold']), r['end_wealth']])
    sect('T2 Strategies', ['type', 'rule', 'strategy', 'holder', 'state', 'holder 1.75%', 'holder undiscounted', 'median', 'p5', 'p95', 'paths holder gains', 'paths state loses', 'auction ever', 'bill exceeds holding', 'holder against honest-once (GBP m)', 'end wealth (GBP m)'], rows,
         'For an adaptive strategy (`helps`, `high-low`) the main columns compare with truthful figures on the same timing; the last column compares with a holder who declares once, truthfully.')

    rows = []
    for t in types:
        for rule in rules:
            s = best[t, rule]
            r = get(s, t, rule)
            pick = next(x for x in choose if x['type'] == t and x['rule'] == rule and x['strategy'] == s)
            rows.append([t, rule, s, cell(pick), cell(r), cell(r, 'h', '175'), cell(r, 'h', '0'), cell(r, 's'), money(r['h474_p5']), money(r['h474_p95']), pct(r['unpaid_share'], False),
                         get('band none c=1.0 k=1' if r['k'] == '1' else 'band none c=1.0 k=0' if r['k'] == '0' else 'band none c=1.0 k=5', t, rule)['end_wealth'], r['end_wealth']])
    sect('T3 Best cheat (chosen on the choosing set, scored on 543c\'s set)', ['type', 'rule', 'strategy', 'on the choosing set', 'scored, 4.74%', 'scored, 1.75%', 'undiscounted', 'state', 'holder p5', 'holder p95', 'bill exceeds holding', 'end wealth, honest', 'end wealth, cheat'], rows)

    want = ['band none c=1.0 k=1', 'band none c=0.85 k=0', 'band none c=0.7 k=0', 'hold e=0.5', 'hold e=2.0', 'ratio e=1.0 l=0.5 k=1', 'ratio e=1.0 l=0.5 k=5', 'ratio e=1.0 l=0.67 k=1', 'helps fall=0.0 refund e=2.0']
    rows = []
    for t in types:
        for s in want:
            r = next(x for x in catch if x['type'] == t and x['rule'] == 'area' and x['strategy'] == s)
            rows.append([t, s, pct(r['entry_flag'], False), pct(r['auction_entry_figure'], False), pct(r['auction_later_declared_figure'], False),
                         ', '.join(pct(r[f'by{y}'], False) for y in (1, 5, 10, 20, 30)), r['mean_year_if_caught'], pct(r['never'], False), r['looks'], r['flags']])
    sect('T4 Catch point (area rule; the check does not depend on the rule)', ['type', 'strategy', 'entry look flags', 'auction of the entry figure while it stands', 'auction of a later declared figure while it stands', 'any auction by year 1, 5, 10, 20, 30', 'mean year of first auction, if any', 'never', 'looks per holder', 'flags per holder'], rows)

    rows = [[t, s, both(get(s, t)), both(get(s, t, 'end-point'))] for t in types for s in ['hold e=2.0', 'hold e=0.5', 'ratio e=1.0 l=0.5 k=1', 'ratio e=1.0 l=0.5 k=5', 'ratio e=0.5 l=0.5 k=1', 'high-low age5 e=1.25 l=1.0', 'band none c=0.85 k=1', 'band none c=1.15 k=0']]
    sect('T5 Area against end-point (holder / state)', ['type', 'strategy', 'area', 'end-point'], rows)

    def endings(rule):
        rows = []
        pairs = [('death30 Q0', 'gift30 Q0'), ('death30 Q10', 'gift30 Q10'), ('death30 Q100', 'gift30 Q100'), ('death20 Q0 sale', 'gift20 Q0'), ('death20 Q0 held', 'gift20 Q0')]
        for t in types:
            for dv, gv in pairs:
                for s in ('band none c=1.0 k=0', 'last-word k=1', 'last-word k=0', 'hold e=2.0', 'ratio e=1.0 l=0.5 k=1'):
                    d, g = get(s, t, rule, dv), get(s, t, rule, gv)
                    total, base = num(d['h474_honest']), num(g['h474_honest'])
                    mine, gmine = total - num(d['h474_mean']), base - num(g['h474_mean'])
                    rows.append([t, dv, 'honest, once' if s.startswith('band') else s, f'{gmine:.3f}', f'{mine - gmine:+.3f}', f'{mine:.3f}', money(d['h474_mean']), money(d['h474_recipient']), money(d['s474_mean'])])
        return rows

    head = ['type', 'ending', 'strategy', 'tax: gift of the same estate', 'death route adds', 'total paid through death', "holder's gain", 'of which the heir', 'state']
    for rule in rules:
        sect(f'T6 Death against giving, {rule} (GBP m, present value of tax less refunds plus fees)', head, endings(rule),
             'The gift of the same estate is on the death date with the same strategy (no look at a gift). `death20 held`: the heir never sells, so gain left at year 30 is not taxed.')

    rows = []
    for t in types:
        for rule in rules:
            for v in ('gift10 Q0', 'gift10 Q10', 'gift10 Q100', 'gift20 Q0', 'gift30 Q0'):
                for s in ('low-gift honest k=0', 'low-gift honest k=1', 'low-gift hold e=2.0', 'hold e=2.0'):
                    r = get(s, t, rule, v)
                    rows.append([t, rule, v, s, cell(r), money(num(r['h474_mean']) - num(r['h474_recipient'])), money(r['h474_recipient']), cell(r, 's'), cell(r, 'h', '0')])
    sect('T6b Gifts: giver, recipient and together (agreed figure half of value on the low-gift rows)', ['type', 'rule', 'ending', 'strategy', 'together', 'giver (GBP m)', 'recipient (GBP m)', 'state', 'together, undiscounted'], rows)

    rows = []
    for t in types:
        for rule in rules:
            for s in ('last-word k=0', 'last-word k=1', 'last-word k=5', 'ratio e=1.0 l=0.5 k=1', 'hold e=0.5'):
                a, b = get(s, t, rule, 'death30 Q0'), get(s, t, rule, 'death30 Q0 scrutiny')
                rows.append([t, rule, s, both(a), both(b), ])
    sect('T7b Estate scrutiny at death (holder / state)', ['type', 'rule', 'strategy', 'no scrutiny', 'with scrutiny'], rows)

    variants = ['central', 'new figure age 0', 'new figure age 0.5', 'new figure age 2', 'new figure looked at', 'rate 0.5%', 'rate 1%', 'rate 5%', 'rate 10%', 'rate 1% age 0', 'rate 1% age 2', 'rate 5% age 0', 'rate 5% age 2', 'rho 0', 'rho 0.6', 'body errors for life', 'keeps misstating', 'spread half', 'unit price 543c']
    for rule in rules:
        rows = []
        for t in types:
            for s in dict.fromkeys([best[t, rule], 'hold e=2.0', 'ratio e=1.0 l=0.5 k=1', 'ratio e=0.5 l=0.5 k=5']):
                rows.append([t, s] + [pct(get(s, t, rule, v)['h474_share']) if (v, t, rule, s) in idx else '-' for v in variants])
        sect(f'T8 Check variants, {rule}: holder gain, share of honest tax', ['type', 'strategy'] + variants, rows)
    head = ['type', 'rule', 'declares', 'spread', 'within 1%', 'within 3%', 'within 5%', 'stops the 1% band (low / high)']
    for v in ('new figure age 0', 'new figure looked at', 'rate 5%', 'spread half', 'size 100', 'size 1000', 'window 5'):
        sect(f'T8b Neutral band, area rule, {v}', head, bands(v, ('area',)))

    rows = [[t, rule, s, both(get(s, t, rule)), both(get(s, t, rule, 'window 5'))] for t in types for rule in rules
            for s in dict.fromkeys([best[t, rule], 'hold e=2.0', 'ratio e=0.5 l=0.5 k=5', 'ratio e=1.0 l=0.5 k=1', 'high-low age5 e=2.0 l=1.0']) if ('window 5', t, rule, s) in idx]
    sect('T9 Window 5 years against 1 (holder / state; rhythm 1 becomes 5 under window 5)', ['type', 'rule', 'strategy', 'window 1', 'window 5'], rows)

    matched = read(HERE / 'matched.csv')
    sect('T10 Matched paths (opening 10, closing 20, closed at year 10; no looks; GBP m)', list(matched[0]), [list(r.values()) for r in matched])

    rows = []
    for t in types:
        for rule in rules:
            for s in dict.fromkeys([best[t, rule], 'hold e=2.0', 'ratio e=1.0 l=0.5 k=1', 'ratio e=0.5 l=0.5 k=5']):
                sizes = [get(s, t, rule, v) if (v, t, rule, s) in idx else None for v in ('central', 'size 100', 'size 1000')]
                rows.append([t, rule, s] + [cell(r) if r else '-' for r in sizes])
    sect('T11 Wealth GBP 10m, 100m, 1bn (holder)', ['type', 'rule', 'strategy', '10m', '100m', '1bn'], rows)
    paths = list(dict.fromkeys(r['path'] for r in hand))
    hidx = {(r['type'], r['rule'], r['path'], r['strategy']): r for r in hand}
    rows = []
    for t in types:
        for s in ('hold e=2.0', 'hold e=0.5', 'ratio e=1.0 l=0.5 k=1', 'helps fall=0.0 refund e=2.0'):
            rows.append([t, s] + [f'{money(hidx[t, "area", p, s]["h_gain"])} / {money(hidx[t, "area", p, s]["s_diff"])}' for p in paths])
    sect('T11b Hand paths, area rule (holder gain / state difference, GBP m)', ['type', 'strategy'] + paths, rows)
    again = read(HERE / 'redeclare.csv.gz')
    order = {'1': 0, '2': 1, '5': 2, '10': 3}
    def redeclare(keep, lead):
        one = {(r['variant'], r['type'], r['rule'], float(r['e']), r['k'], r['spread']): r for r in again if keep(r)}      # a strategy listed under two names gives one row
        got = sorted(one.values(), key=lambda r: (types.index(r['type']), r['rule'], float(r['e']), order[r['k']]))
        return [[r[c] for c in lead] + [money(r['tax0_diff']), money(r['tax474_diff']), money(r['tax175_diff']), pct(r['tax0_paths_higher'], False), money(r['wealth_diff']), money(r['wealth_p5']), money(r['wealth_p95']),
                pct(r['wealth_paths_higher'], False), f"{money(r['tax0_low'])} / {money(r['tax0_mid'])} / {money(r['tax0_high'])}", f"{money(r['wealth_low'])} / {money(r['wealth_mid'])} / {money(r['wealth_high'])}"] for r in got]
    cols = ['tax paid, undiscounted', 'tax PV 4.74%', 'tax PV 1.75%', 'paths paying more', 'final wealth', 'wealth p5', 'wealth p95', 'paths ending richer', 'tax by path third (low / mid / high)', 'wealth by path third']
    note = 'Declares once MINUS redeclares every k years, same ratio and spread, GBP m on GBP 10m. Tax above zero: not redeclaring pays more. Wealth above zero: not redeclaring ends richer.'
    sect('T12 Not redeclaring, truthful figures', ['type', 'rule', 'k'] + cols, redeclare(lambda r: r['variant'] == 'central' and float(r['e']) == 1 and r['spread'] == 'none', ['type', 'rule', 'k']), note)
    sect('T12b Not redeclaring, other ratios and spreads (area, against every year and every 5)', ['type', 'ratio', 'spread', 'k'] + cols,
         redeclare(lambda r: r['variant'] == 'central' and r['rule'] == 'area' and r['k'] in ('1', '5') and not (float(r['e']) == 1 and r['spread'] == 'none') and r['e'] in ('0.5', '0.7', '0.85', '1', '1.15', '1.4', '2'), ['type', 'e', 'spread', 'k']), note)
    sect('T12c Not redeclaring, truthful, against every year, by ending and variant (area)', ['type', 'variant'] + cols,
         redeclare(lambda r: r['rule'] == 'area' and r['k'] == '1' and float(r['e']) == 1 and r['spread'] == 'none', ['type', 'variant']), note)
    rows = [[t, p, k, money(float(hidx[t, 'area', p, 'band none c=1.0 k=0']['tax0']) - float(hidx[t, 'area', p, f'band none c=1.0 k={k}']['tax0'])),
             money(float(hidx[t, 'area', p, 'band none c=1.0 k=0']['wealth']) - float(hidx[t, 'area', p, f'band none c=1.0 k={k}']['wealth']))] for t in types for p in paths for k in ('1', '5')]
    sect('T12d Not redeclaring on the hand paths (area, truthful)', ['type', 'path', 'k', 'tax paid, undiscounted', 'final wealth'], rows, note)
    (HERE / 'tables.md').write_text('\n'.join(out))


if __name__ == '__main__':
    main(sys.argv[1])

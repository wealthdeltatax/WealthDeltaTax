"""550c: tables.md from cells.csv. Money is GBP bn a year (mean of the window's years), except lost refunds: GBP bn over the window. Shares are of adults and line-years, in percent."""
import csv
import sys
from pathlib import Path

GROUPS = (('D1-D5', ('D1', 'D2', 'D3', 'D4', 'D5')), ('D6-D9', ('D6', 'D7', 'D8', 'D9')), ('D10', ('D10a', 'D10b')), ('rich list', ('RL1', 'RL2', 'RL3')), ('all', None))
MONEY = ('receipts', 'refunds', 'net', 'wealth', 'wealth_free', 'lost_refunds', 'lien_balance', 'unpaid')
SHARE = ('payer_share', 'lien_share', 'bill_over_nf', 'bill_years')
HEAD = ('receipts', 'refunds', 'net', 'wealth', 'wealth_free', 'lost_refunds', 'payer_share', 'bill_years', 'bill_over_nf', 'lien_share', 'lien_balance', 'unpaid')


def agg(rows, lines):
    rs = [r for r in rows if lines is None or r['line'] in lines]
    n = sum(float(r['adults_k']) for r in rs)
    out = {k: sum(float(r['adults_k']) * float(r[k]) for r in rs) for k in MONEY}             # thousands of adults x GBP m = GBP bn
    out.update({k: 100.0 * sum(float(r['adults_k']) * float(r[k]) for r in rs) / n for k in SHARE})
    return out


def fmt(v):
    v = 0.0 if abs(v) < 5e-7 else v
    return f'{v:,.0f}' if abs(v) >= 1000 else f'{v:.1f}' if abs(v) >= 10 else f'{v:.3g}'


def main():
    out = Path(sys.argv[1])
    rows = list(csv.DictReader(open(out / 'cells.csv')))
    lines = ['# 550c: differences within a group', '',
             'Money: GBP bn a year (mean of the window\'s years); lost_refunds: GBP bn over the window; unpaid and lien_balance: GBP bn outstanding (end of window; mean). wealth (taxed) and wealth_free (untaxed): total GBP bn at the window\'s end. "equal wealth": returns lowered until untaxed wealth matches the representative\'s every year. Shares: percent of adults and line-years.', '']
    base = {}
    for r in rows:
        base.setdefault((r['rule'], r['backdrop'], r['spread'], r['sd']), int(r['households']))
    check, rows = [r for r in rows if int(r['households']) != base[r['rule'], r['backdrop'], r['spread'], r['sd']]], [r for r in rows if int(r['households']) == base[r['rule'], r['backdrop'], r['spread'], r['sd']]]
    lines += ['## Doubling the households', '', '| rule | backdrop | spread | years | ' + ' | '.join(HEAD[:7]) + ' |', '|---' * 11 + '|']
    for key in dict.fromkeys((r['rule'], r['backdrop'], r['spread'], r['sd'], r['years']) for r in check):
        one, two = (agg([r for r in rs if (r['rule'], r['backdrop'], r['spread'], r['sd'], r['years']) == key], None) for rs in (rows, check))
        lines.append(f'| {key[0]} | {key[1]} | {key[2]} {key[3]} | {key[4]} | ' + ' | '.join(f'{fmt(one[k])} / {fmt(two[k])}' for k in HEAD[:7]) + ' |')
    lines.append('')
    keys = dict.fromkeys((r['rule'], r['backdrop'], r['years']) for r in rows)
    arms = list(dict.fromkeys((r['spread'], r['sd']) for r in rows))
    for rule, back, years in keys:
        cell = {a: [r for r in rows if (r['rule'], r['backdrop'], r['years'], r['spread'], r['sd']) == (rule, back, years, *a)] for a in arms}
        lines += [f'## {rule}, {back}, years {years}', '', '| spread | SD | ' + ' | '.join(HEAD) + ' |', '|---' * (len(HEAD) + 2) + '|']
        for a in arms:
            v = agg(cell[a], None)
            lines.append(f'| {a[0]} | {a[1]} | ' + ' | '.join(fmt(v[k]) for k in HEAD) + ' |')
        lines += ['', f'By group ({rule}, {back}, years {years}):', '', '| group | spread | SD | ' + ' | '.join(HEAD) + ' |', '|---' * (len(HEAD) + 3) + '|']
        for name, ls in GROUPS[:-1]:
            for a in arms:
                v = agg(cell[a], ls)
                lines.append(f'| {name} | {a[0]} | {a[1]} | ' + ' | '.join(fmt(v[k]) for k in HEAD) + ' |')
        lines.append('')
    (out / 'tables.md').write_text('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()

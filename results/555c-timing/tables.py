"""Tables of 555c S2: python -I results/555c-timing/tables.py DIR (reads gains.csv; writes tables.md).
Every figure is per cent of the opening value against the named honest holder, positive better for the holder (state columns: better for the state), except wealth: per cent of the honest holder's end wealth."""
import csv
import sys
from pathlib import Path

RULES, CHECKS = ('area', 'end-point'), ('none', 'sigma 0.30')
FORESIGHT = 'the peak (foresight)'
PATHS = ['market'] + ['rise x2, fall back', 'jump, held, fall', 'fall, recover', 'rise, then flat'] + ['0.00% a year', '3.00% a year', '4.74% a year', '10.00% a year']


def family(name):
    """'timing': when an honest figure is declared, or a high one set before a fall. 'level': a low or high figure that is not timed."""
    return 'level' if name.startswith('entry ') else 'honest' if name.startswith('honest ') else 'timing'


def pct(v):
    v = 100 * float(v)
    return '0' if abs(v) < 0.005 else f'{v:+.2f}'


def table(title, head, rows):
    return [f'## {title}', '', '| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(v) for v in r) + ' |' for r in rows] + ['']


def main(out_dir):
    rows = list(csv.DictReader(open(Path(out_dir) / 'gains.csv')))
    at = {(r['path'], float(r['size']), r['rule'], r['check'], r['strategy']): r for r in rows}
    sizes = sorted({float(r['size']) for r in rows})
    size = 10.0
    names = list(dict.fromkeys(r['strategy'] for r in rows))
    paths = [p for p in PATHS if (p, size, 'area', 'none', 'honest yearly') in at]
    checks = list(dict.fromkeys(r['check'] for r in rows))
    out = ['# 555c S2 tables', '', 'Per cent of the opening value, against the honest holder named in the strategy; positive is better for the holder. "PV" is tax less refunds and owner fees at 4.74% over 60 years. "End wealth" is per cent of that honest holder\'s wealth after the sale in year 60, less owner fees. Market: 1,000 paths.', '']

    def best(path, s, rule, check, foresight, key):
        pool = [at[path, s, rule, check, n] for n in names if family(n) == 'timing' and (at[path, s, rule, check, n]['knows'] == FORESIGHT) == foresight]
        r = max(pool, key=lambda r: float(r[key]))
        return pct(r[key]), r['strategy']

    head = ['check', 'foresight', 'area: best', 'area: strategy', 'end-point: best', 'end-point: strategy']
    for key, label in (('gain_all_r474', 'PV'), ('wealth_all', 'end wealth'), ('gain_30_r474', 'PV, first 30 years (tax still to come not counted)')):
        out += table(f'Best timing strategy, market paths, GBP 10m: {label}', head,
                     [[c, 'yes' if f else 'no', *best('market', size, 'area', c, f, key), *best('market', size, 'end-point', c, f, key)] for c in checks for f in (False, True)])
    for check in CHECKS:
        head = ['strategy', 'knows'] + [f'{m}: {r}' for m in ('PV', 'end wealth', 'share that gains', 'state PV') for r in RULES]
        body = []
        for n in names:
            if family(n) != 'timing':
                continue
            a, e = (at['market', size, r, check, n] for r in RULES)
            body.append([n, a['knows'], pct(a['gain_all_r474']), pct(e['gain_all_r474']), pct(a['wealth_all']), pct(e['wealth_all']), a['share_gain'], e['share_gain'], pct(a['state_all_r474']), pct(e['state_all_r474'])])
        out += table(f'Timing strategies, market paths, GBP 10m, check: {check}', head, body)
    for label, key in (('PV', 'gain_all_r474'), ('end wealth', 'wealth_all')):
        out += table(f'Best timing strategy by holder size, market paths: {label}', ['GBP m', 'check', 'area, no foresight', 'end-point, no foresight', 'area, foresight', 'end-point, foresight'],
                     [[f'{s:g}', c] + [best('market', s, r, c, f, key)[0] for f in (False, True) for r in RULES] for s in sizes for c in CHECKS])
        out += table(f'Best timing strategy by path, GBP 10m: {label}', ['path', 'check', 'area, no foresight', 'end-point, no foresight', 'area, foresight', 'end-point, foresight'],
                     [[p, c] + [best(p, size, r, c, f, key)[0] for f in (False, True) for r in RULES] for p in paths for c in CHECKS])
    for check in CHECKS:
        head = ['strategy'] + [f'{m}: {r}' for m in ('PV 30y', 'PV 60y', 'undiscounted 60y', 'tax PV', 'refunds PV', 'end wealth', 'state PV') for r in RULES]
        body = []
        for n in names:
            if family(n) != 'level':
                continue
            a, e = (at['market', size, r, check, n] for r in RULES)
            body.append([n] + [pct(x[k]) for k in ('gain_30_r474', 'gain_all_r474', 'gain_all_r0', 'paid_all_r474', 'refunded_all_r474', 'wealth_all', 'state_all_r474') for x in (a, e)])
        out += table(f'Low or high figure at entry, later or both, market paths, GBP 10m, check: {check}', head, body)
    out += table('State side of the best timing strategy without foresight (by holder PV), market paths, GBP 10m', ['check', 'rule', 'strategy', 'holder PV', 'state 4.74%', 'state 1.75%', 'state undiscounted', 'standard error of holder PV'],
                 [[c, r, best('market', size, r, c, False, 'gain_all_r474')[1]] + [pct(at['market', size, r, c, best('market', size, r, c, False, 'gain_all_r474')[1]][k]) for k in ('gain_all_r474', 'state_all_r474', 'state_all_r175', 'state_all_r0', 'se')] for c in checks for r in RULES])
    text = '\n'.join(out) + '\n'
    (Path(out_dir) / 'tables.md').write_text(text)
    print(text)


if __name__ == '__main__':
    main(sys.argv[1])

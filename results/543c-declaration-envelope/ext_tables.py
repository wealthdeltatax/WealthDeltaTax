"""Tables of the 543c S1 extension: python -I results/543c-declaration-envelope/ext_tables.py DIR (reads cells.npz; writes tables-ext.md, extension.csv)."""
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import ext as E                                                        # noqa: E402

COLS = ('gain', 'se', 'cost', 'beats', 'bad', 'entry', 'later', 'ever', 'entry_flag', 'looks', 'flags', 'calls')


def pct(v, d=1):
    return f'{100 * v:.{d}f}%' if v == 0 or abs(v) >= 0.5 * 10 ** -(d + 2) else f'{100 * v:.1g}%'


def table(head, rows):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(v) for v in r) + ' |' for r in rows] + ['']


def main(out_dir):
    out = Path(out_dir)
    z = np.load(out / 'cells.npz')
    ratios = z['ratios']
    one = int(np.argmin(abs(ratios - 1)))
    cases = [c for c in E.CASES if f'{c}|property|declares once|hand|gain' in z]
    kinds = [k for k in E.SIGMA if f'central|{k}|declares once|hand|gain' in z]
    get = lambda c, k, s, ps: {n: z[f'{c}|{k}|{s}|{ps}|{n}'] for n in COLS}

    def best(d, over):
        idx = np.where(ratios > 1 if over else ratios < 1)[0]
        n = idx[np.argmax(d['gain'][idx])]
        if d['gain'][n] <= max(2 * d['se'][n], 1e-6):
            return ['none', '', '', '']
        return [f'{ratios[n]:g}', pct(d['gain'][n], 2), pct(d['beats'][n], 0), pct(d['bad'][n], 1)]

    lines = ['# 543c S1 extension tables', '', 'Gain: mean present value (4.74%) of net tax and fees saved against ratio 1 for the same holder, share of the opening value. '
             '"none": no ratio that side gains more than two standard errors (hand paths: of the draws; simulated: across paths). "beats": share of paths whose expected gain is above zero. "bad case": 5th percentile of the gain over paths and draws. Central: entry margin 1 sigma, later 2 sigma, '
             'correlation 0.3, look rate 2% a year of the figure\'s age, errors afresh at each look, price true, fee GBP 20k, GBP 10m, sale at year 30, area rule. design-ext.md.', '']
    lines += ['## Honest holders (ratio 1), central', '']
    lines += table(['type', 'holder', 'paths', 'called at entry', 'called later, at least once', 'called ever'],
                   [[k, s, ps] + [pct(float(get('central', k, s, ps)[n][one]), 2) for n in ('entry', 'later', 'ever')] for k in kinds for s in E.STRATEGIES for ps in E.PATHSETS])
    lines += ['## What the honest holder pays, central', '', 'Present value of net tax and call fees, share of the opening value.', '']
    lines += table(['type', 'paths'] + list(E.STRATEGIES), [[k, ps] + [pct(float(get('central', k, s, ps)['cost'][one]), 2) for s in E.STRATEGIES] for k in kinds for ps in E.PATHSETS])
    lines += ['## First-body flags apart from auctions, central, simulated paths', '',
              'Flag: the first blind estimate differs by more than the margin (1 sigma at entry, 2 sigma later). Valuations per asset: one for each look, two more for each flag. "over the holding" is after entry, years 1 to 29.', '']
    for k in kinds:
        for s in E.STRATEGIES:
            d, rows = get('central', k, s, 'simulated'), []
            for r in (0.5, 0.8, 0.9, 1.0, 1.1, 1.25, 1.5, 2.0, 5.0):
                if not np.isclose(ratios, r).any():
                    continue
                n = int(np.argmin(abs(ratios - r)))
                per = lambda v: pct(float(v / d['looks'][n]), 2)
                rows.append([f'{r:g}', pct(d['entry_flag'][n]), pct(d['entry'][n], 2), per(d['flags'][n]), per(d['calls'][n]), f"{d['looks'][n]:.1f}", f"{d['flags'][n]:.2f}", f"{d['calls'][n]:.2f}",
                             f"{1 + 2 * d['entry_flag'][n]:.2f}", f"{d['looks'][n] + 2 * d['flags'][n]:.1f}"])
            lines += [f'### {k}, {s}', ''] + table(['ratio', 'entry: flagged', 'entry: auction', 'later, per look: flagged', 'later, per look: auction', 'later looks', 'later flags', 'later auctions',
                                                    'valuations at entry', 'valuations over the holding'], rows)
    for ps in E.PATHSETS:
        lines += [f'## Best misstatement, central, {ps} paths', '']
        lines += table(['type', 'holder', 'best over', 'gain', 'beats', 'bad case', 'best under', 'gain', 'beats', 'bad case'],
                       [[k, s] + best(get('central', k, s, ps), True) + best(get('central', k, s, ps), False) for k in kinds for s in E.STRATEGIES])
    if 'S1b sigma, central' in cases:
        both = (('S1b', 'S1b sigma, central'), ('S1c', 'central'))
        lines += ["## S1c against S1b: the central sigma changed (545r's values)", '', 'S1b rows use the earlier central sigma with everything else the same.', '']
        rows = []
        for k in kinds:
            for s in E.STRATEGIES:
                for ps in E.PATHSETS:
                    for name, c in both:
                        d = get(c, k, s, ps)
                        sig = (E.SIGMA_S1B if name == 'S1b' else E.SIGMA)[k][1]
                        rows.append([k, s, ps, name, f'{sig:.2f}'] + best(d, True)[:2] + best(d, False)[:2] + [pct(float(d['later'][one]), 2), pct(float(d['cost'][one]), 2)])
        lines += table(['type', 'holder', 'paths', 'stage', 'sigma', 'best over', 'gain', 'best under', 'gain', 'honest called later', 'honest pays'], rows)
    for k in kinds:
        for s in E.STRATEGIES:
            d = get('central', k, s, 'simulated')
            lines += [f'## Along the ratio: {k}, {s}, simulated paths, central', '']
            lines += table(['ratio', 'gain', 'standard error', 'beats', 'bad case', 'called at entry', 'called later'],
                           [[f'{r:g}', pct(d['gain'][n], 2), pct(d['se'][n], 2), pct(d['beats'][n], 0), pct(d['bad'][n], 1), pct(d['entry'][n], 1), pct(d['later'][n], 1)] for n, r in enumerate(ratios)])
    for k in kinds:
        for s in E.STRATEGIES:
            rows = []
            for c in cases:
                d = get(c, k, s, 'simulated')
                rows.append([c] + best(d, True)[:2] + best(d, False)[:2] + [pct(float(d['entry'][one]), 2), pct(float(d['later'][one]), 2)])
            lines += [f'## Cases: {k}, {s}, simulated paths', ''] + table(['case', 'best over', 'gain', 'best under', 'gain', 'honest called at entry', 'honest called later'], rows)
    (out / 'tables-ext.md').write_text('\n'.join(lines) + '\n')
    with open(out / 'extension.csv', 'w', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n')
        w.writerow(['case', 'type', 'holder', 'paths', 'ratio'] + list(COLS))
        for c in cases:
            for k in kinds:
                for s in E.STRATEGIES:
                    for ps in E.PATHSETS:
                        d = get(c, k, s, ps)
                        w.writerows([c, k, s, ps, f'{r:g}'] + [f'{d[n][i]:.6g}' for n in COLS] for i, r in enumerate(ratios))


if __name__ == '__main__':
    main(sys.argv[1])

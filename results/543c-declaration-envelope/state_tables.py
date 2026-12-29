"""Tables of 543c S1d: python -I results/543c-declaration-envelope/state_tables.py DIR (reads state.npz; writes tables-state.md, state.csv)."""
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import ext as E                                                        # noqa: E402
import state as S                                                      # noqa: E402

RATE_NAMES = ('4.74%', '1.75%', 'no discount')
SHOW = (0.8, 0.85, 1.0, 1.15, 1.5, 1.75, 2.0)


def pct(v, d=2):
    v = float(v)
    if abs(v) < 5e-9:
        return '0'
    return f'{100 * v:.{d}f}%' if abs(v) >= 0.5 * 10 ** -(d + 2) else f'{100 * v:.1g}%'


def table(head, rows):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(v) for v in r) + ' |' for r in rows] + ['']


def main(out_dir):
    out = Path(out_dir)
    z = np.load(out / 'state.npz')
    ratios = z['ratios']
    one = int(np.argmin(abs(ratios - 1)))
    kinds = [k for k in E.SIGMA if f'{k}|declares once|hand|valuations' in z]
    g = lambda k, s, ps, n: z[f'{k}|{s}|{ps}|{n}']

    def best(k, s, ps, which):
        """The holder's best ratio either side of 1 (S1c's rule: more than two standard errors), or None."""
        mean, se = g(k, s, ps, which)[:2]
        n = int(np.argmax(np.where(ratios != 1, mean, -np.inf)))
        return n if mean[n] > max(2 * se[n], 1e-6) else None

    lines = ['# 543c S1d tables: the state\'s side', '', 'Present values, share of the opening value (GBP 10m). S1c central values. Fee rule (WDT.md 4.7): the state bears a call\'s fee (GBP 20k) when the price is within the triggering margin of the declared value. '
             'State position = tax collected - refunds paid - fees borne by the state. "vs 1": against ratio 1 for the same holder, path by path and draw by draw; positive means the state is better off (so fewer refunds and fewer fees count as positive). '
             '"gains": share of paths whose mean is above zero. Single assets under chosen ratios: no system-wide total.', '']

    lines += ["## At the holder's best ratio of S1c (before the fee rule), 4.74%", '']
    for ps in E.PATHSETS:
        rows = []
        for k in kinds:
            for s in E.STRATEGIES:
                n = best(k, s, ps, 'holder_before')
                if n is None:
                    rows.append([k, s, 'none'] + [''] * 9)
                    continue
                pos = g(k, s, ps, 'position|0|diff')[:, n]
                rows.append([k, s, f'{ratios[n]:g}', pct(g(k, s, ps, 'holder_before')[0, n]), pct(g(k, s, ps, 'holder_after')[0, n])]
                            + [pct(g(k, s, ps, f'{m}|0|diff')[0, n]) for m in ('tax', 'refunds', 'net', 'fees')] + [pct(pos[0]), f'{pct(pos[2])} to {pct(pos[3])}', pct(pos[4], 0)])
        lines += [f'### {ps} paths', ''] + table(['type', 'holder', 'ratio', 'holder gain, owner pays all', 'holder gain, fee rule', 'tax vs 1', 'refunds vs 1', 'net tax vs 1', 'state fees vs 1', 'state position vs 1', '5th to 95th', 'state gains'], rows)

    lines += ["## The holder's best ratio before and after the fee rule", '']
    lines += table(['type', 'holder', 'paths', 'best, owner pays all', 'gain', 'best, fee rule', 'gain', 'honest holder saves'],
                   [[k, s, ps] + sum(([f'{ratios[n]:g}', pct(g(k, s, ps, w)[0, n])] if (n := best(k, s, ps, w)) is not None else ['none', ''] for w in ('holder_before', 'holder_after')), [])
                    + [pct(g(k, s, ps, 'fees|0|level')[one], 3)] for k in kinds for s in E.STRATEGIES for ps in E.PATHSETS])

    lines += ['## The honest holder: what the state gets (levels)', '', '"once - five": position of declares once less every 5 years, paired; its standard error beside it.', '']
    cross = []
    for ps in E.PATHSETS:
        rows = []
        for k in kinds:
            for i, rn in enumerate(RATE_NAMES):
                lv = {s: [float(g(k, s, ps, f'{m}|{i}|level')[one]) for m in S.STATE] for s in E.STRATEGIES}

                def pair(na, nb):
                    da = g(k, E.STRATEGIES[0], ps, f'line_position|{i}')[na] - g(k, E.STRATEGIES[1], ps, f'line_position|{i}')[nb]     # (paths, draws)
                    per = da.mean(axis=1)
                    se = np.sqrt(da.var(axis=1).sum() / da.shape[1]) / len(per) if ps == 'hand' else per.std() / np.sqrt(len(per))
                    dv = float(g(k, E.STRATEGIES[0], ps, f'pv_valuations|{i}')[na].mean() - g(k, E.STRATEGIES[1], ps, f'pv_valuations|{i}')[nb].mean())
                    return float(per.mean()), float(se), dv

                diff, se, _ = pair(one, one)
                for s in E.STRATEGIES:
                    rows.append([k, rn, s] + [pct(v) for v in lv[s]] + ([pct(diff), pct(se)] if s == E.STRATEGIES[0] else ['', '']))
                nb = [best(k, s, ps, 'holder_before') for s in E.STRATEGIES]
                for label, na, nc in (('both honest', one, one), ("each at its S1c best", one if nb[0] is None else nb[0], one if nb[1] is None else nb[1])):
                    d, e, dv = pair(na, nc)
                    c = d / dv * 10_000 if dv else float('nan')                      # share of GBP 10m per discounted valuation, in GBP thousand
                    higher = E.STRATEGIES[0] if d > 0 else E.STRATEGIES[1]
                    note = f'GBP {c:,.0f}k' if c > 0 else f'never: {higher} is ahead at any cost'
                    if abs(d) <= 2 * e:
                        note += ' (difference within two standard errors)'
                    cross.append([k, ps, rn, label, f'{ratios[na]:g} / {ratios[nc]:g}', pct(d), pct(e), f'{dv:.2f}', note])
        lines += [f'### {ps} paths', ''] + table(['type', 'discount', 'holder', 'tax', 'refunds', 'net tax', 'state fees', 'position', 'once - five', 'standard error'], rows)

    lines += ['## Cost per valuation at which the two holders change places for the state', '', 'Cost c per valuation, borne by the state and discounted like the rest: the places change at c = (position once - position five) / (discounted valuations once - five).', '']
    lines += table(['type', 'paths', 'discount', 'ratios', 'once / five ratio', 'once - five position', 'standard error', 'once - five valuations (discounted)', 'places change at'], cross)

    lines += ['## Valuations per asset (undiscounted, entry included)', '']
    lines += table(['type', 'holder', 'paths'] + [f'ratio {r:g}' for r in SHOW if np.isclose(ratios, r).any()],
                   [[k, s, ps] + [f"{g(k, s, ps, 'valuations')[int(np.argmin(abs(ratios - r)))]:.1f}" for r in SHOW if np.isclose(ratios, r).any()] for k in kinds for s in E.STRATEGIES for ps in E.PATHSETS])

    for i, rn in enumerate(RATE_NAMES):
        for ps in ('simulated',):
            lines += [f'## State position against ratio 1, {rn}, {ps} paths', '', 'Mean [5th to 95th], share of paths where the state gains.', '']
            rows = []
            for r in ratios:
                if not any(np.isclose(r, x) for x in SHOW):
                    continue
                n = int(np.argmin(abs(ratios - r)))
                cells = []
                for k in kinds:
                    for s in E.STRATEGIES:
                        m, _, lo, hi, sh = g(k, s, ps, f'position|{i}|diff')[:, n]
                        cells.append(f'{pct(m)} [{pct(lo, 1)} to {pct(hi, 1)}], {pct(sh, 0)}')
                rows.append([f'{r:g}'] + cells)
            lines += table(['ratio'] + [f'{k}, {s}' for k in kinds for s in E.STRATEGIES], rows)
    lines += ['Every ratio, both path sets, and all five quantities with their spreads: `state.csv`.', '']
    (out / 'tables-state.md').write_text('\n'.join(lines) + '\n')

    with open(out / 'state.csv', 'w', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n')
        stat = ('mean', 'se', 'p5', 'p95', 'gains')
        w.writerow(['type', 'holder', 'paths', 'discount', 'ratio', 'valuations'] + [f'holder_{t}_{n}' for t in ('before', 'after') for n in stat]
                   + [f'{m}_level' for m in S.STATE] + [f'{m}_vs1_{n}' for m in S.STATE for n in stat])
        f = lambda v: f'{float(v):.5g}'
        for k in kinds:
            for s in E.STRATEGIES:
                for ps in E.PATHSETS:
                    for i, rn in enumerate(RATE_NAMES):
                        for n, r in enumerate(ratios):
                            holder = [f(v) for t in ('before', 'after') for v in g(k, s, ps, f'holder_{t}')[:, n]] if i == 0 else [''] * 10      # the holder's gain is at 4.74% only
                            w.writerow([k, s, ps, rn, f'{r:g}', f(g(k, s, ps, 'valuations')[n])] + holder + [f(g(k, s, ps, f'{m}|{i}|level')[n]) for m in S.STATE]
                                       + [f(v) for m in S.STATE for v in g(k, s, ps, f'{m}|{i}|diff')[:, n]])


if __name__ == '__main__':
    main(sys.argv[1])

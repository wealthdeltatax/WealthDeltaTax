"""543c S1 tables: the chance of a unanimous call laid over run.py's cells. python -I results/543c-declaration-envelope/tables.py DIR (reads runs.npz; writes tables.md, envelope.csv, gains.csv)."""
import csv
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import run as R                                                        # noqa: E402  (run.py puts model/ on the path)
from model_v3.core import schedule as sc                               # noqa: E402

# spread of one body's estimate about the true value, sd of the log: low, central, high. design.md gives the sources and what is assumed.
SIGMA = {'property': (0.07, 0.10, 0.15), 'private company': (0.25, 0.45, 0.60), 'chattels and art': (0.20, 0.30, 0.40), 'other': (0.20, 0.35, 0.50)}
MARGINS, CM = (0, 1, 2, 3), 2                                          # trigger margin, in sigma
RHOS, CR = (0.0, 0.3, 0.6), 0.0
FEE = 0.02                                                             # GBP m a call, assumed
Z, W = np.polynomial.hermite_e.hermegauss(120)
W = W / W.sum()
phi = np.vectorize(lambda v: 0.5 * (1 + math.erf(v / math.sqrt(2))))


def chance(d, sigma, m, rho, flag=None):
    """Chance that one look calls the auction. d = ln(true / declared); m: the margin in sigma; flag: the flagging body's (None: m)."""
    u = np.asarray(d, float)[..., None] / sigma
    out = 0.0
    for s in (u, -u):                                                  # 'under-declared', 'over-declared'
        a = (s - math.sqrt(rho) * Z) / math.sqrt(1 - rho)
        k = 1.0 / math.sqrt(1 - rho)
        first = 1.0 if flag == -np.inf else phi(a - (m if flag is None else flag) * k)
        out = out + (first * phi(a - m * k) ** 2) @ W
    return out


class Cells:
    def __init__(self, z):
        self.pv, self.nom, self.wealth = z['pv'], z['nominal'], z['wealth']
        self.ratios, self.sizes, self.paths = z['ratios'], z['sizes'], list(z['paths'])
        self.one = int(np.argmin(abs(self.ratios - 1)))
        self.disc = (1 + R.DISC) ** -np.array(R.LOOKS, float)

    def gain(self, sigma, m, rho, strategy='every 5 years', size=10.0, end='sale', rule='area', price=1.0, q=1.0, fee=FEE,
             persistent=False, flag=None, figure=False, checks=True):
        """Expected present-value gain over ratio 1, as a share of the opening value, (ratios, paths); and the chance of being called at all."""
        i, j = list(R.RULES).index(rule), R.ENDS.index(end)
        k, s = R.STRATEGIES.index(strategy), int(np.argmin(abs(self.sizes - size)))
        pv = self.pv[i, j, k, R.PRICES.index(price)][..., s, :]        # (looks + 1, ratios, paths)
        looks = R.LOOKS if strategy == 'every 5 years' or figure else (0,)
        w = np.zeros((len(R.LOOKS), len(self.ratios), len(self.paths)))
        alive = np.ones(w.shape[1:])
        for n, t in enumerate(R.LOOKS):
            if not checks or t not in looks or (persistent and n):
                continue
            true = np.array([R.path(R.PATHS[p])[t] for p in self.paths]) if figure and strategy == 'entry only' else np.ones(len(self.paths))
            p = q * chance(np.log(true[None, :] / self.ratios[:, None]), sigma, m, rho, flag)
            w[n] = alive * p
            alive = alive * (1 - p)
        cost = (w * pv[:-1]).sum(axis=0) + alive * pv[-1] + fee * np.tensordot(self.disc, w, 1)
        return -(cost - cost[self.one]) / self.sizes[s], 1 - alive


def best(c, gain, called):
    """Largest mean gain over the paths each side of 1: (ratio, chance called, gain) or None."""
    g, out = gain.mean(axis=1), []
    for side in (c.ratios > 1, c.ratios < 1):
        idx = np.where(side)[0]
        n = idx[np.argmax(g[idx])]
        out.append((float(c.ratios[n]), float(called[n].mean()), float(g[n])) if g[n] > 1e-6 else None)
    return out


def pct(x, d=1):
    if 0 < abs(x) < 0.5 * 10 ** -(d + 2):
        return f'{100 * x:.1g}%'
    return f'{100 * x:.{d}f}%'


def cell(b):
    return ['none', '', ''] if b is None else [f'{b[0]:g}', pct(b[1]), pct(b[2], 2)]


def table(head, rows):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(str(v) for v in r) + ' |' for r in rows] + ['']


def hand_10_2():
    """WDT.md 10.2: a GBP 10m asset declared once, never reassessed, area rule: G = F(M) - F(V)."""
    area = sc.area_function(*R.H.ARGS)
    F = lambda w: float(np.asarray(area(np.asarray(float(w)))).reshape(-1)[0])
    rows, keep = [], dict(R.PATHS)
    for vt in (20.0, 100.0):
        R.PATHS['hand'] = ((0, 1), (30, vt / 10))
        base = R.run(np.array([1.0]), (10.0,), ['hand'], R.H.AREA, 'sale', 'entry only')[0].sum()
        for m in (1.05, 1.2, 2.0, 5.0, 10.0):
            held = R.run(np.array([m]), (10.0,), ['hand'], R.H.AREA, 'sale', 'entry only')[0].sum()
            M = min(max(vt, 10.0), 10 * m)
            g, bill = F(M) - F(10), F(vt) - F(10)
            rows.append([f'10 to {vt:g}', f'{m:g}', f'{g:.2f}', f'{g / bill:.0%}', f'{bill:.2f}', f'{base - held:.2f}'])
    R.PATHS.clear()
    R.PATHS.update(keep)
    return table(['asset', 'declared / true', 'sheltered, formula (GBP m)', 'of the honest bill', 'honest bill', 'kernel: net tax saved, sale at year 30'], rows)


def main(out_dir):
    out = Path(out_dir)
    c = Cells(np.load(out / 'runs.npz'))
    lines = ['# 543c S1 tables', '', 'Gain: expected present value at 4.74% of net tax and call fees saved against ratio 1 in the same strategy, as a share of the opening value. '
             'Central holder: GBP 10m, sale at year 30, area rule, auction at the true price, every declaration looked at, fee GBP 20k, errors drawn afresh each look. '
             'Mean over six listed paths, not probability weighted. Ratio: declared over true.', '', '## WDT.md 10.2 reproduced', ''] + hand_10_2()
    lines += ['## Chance that one look calls the auction (independent errors)', '']
    show = (0.5, 0.8, 0.9, 1.0, 1.1, 1.2, 1.5, 2.0, 5.0, 10.0)
    lines += table(['type (central sigma)', 'm'] + [f'{r:g}' for r in show],
                   [[f'{t} ({s[1]:g})', f'{m} sigma'] + [pct(float(chance(-math.log(r), s[1], m, 0.0))) for r in show] for t, s in SIGMA.items() for m in MARGINS])
    env = []
    for strategy in R.STRATEGIES:
        for t, sig in SIGMA.items():
            rows = []
            for n, s in enumerate(sig):
                for m in MARGINS if n == 1 else (CM,):
                    for rho in RHOS if n == 1 else (CR,):
                        g, called = c.gain(s, m, rho, strategy)
                        up, down = best(c, g, called)
                        h = float(chance(0.0, s, m, rho))
                        ever = float(called[c.one].mean())
                        rows.append([f'{s:g}', m, rho] + cell(up) + cell(down) + [pct(h, 3), pct(ever, 3)])
                        env.append([t, strategy, s, m, rho] + [v for b in (up, down) for v in (b or ('', '', ''))] + [h, ever])
            lines += [f'## Envelope: {t}, {strategy}', ''] + table(['sigma', 'm (sigma)', 'corr.', 'best over', 'chance called, any look', 'gain', 'best under', 'chance called, any look', 'gain', 'honest called, one look', 'honest called, ever'], rows)
    show = (0.5, 0.8, 0.9, 0.95, 1.0, 1.05, 1.1, 1.2, 1.5, 2.0, 5.0, 10.0)
    at = [int(np.argmin(abs(c.ratios - r))) for r in show]
    for strategy in R.STRATEGIES:
        lines += [f'## Gain along the ratio with no check, {strategy}', '']
        cases = [('central, mean of paths', {}, None)] + [(f'path: {p}', {}, i) for i, p in enumerate(c.paths)]
        cases += [('GBP 0.5m', dict(size=0.5), None), ('GBP 100m', dict(size=100.0), None), ('ended by death', dict(end='death'), None), ('end-point rule', dict(rule='end-point'), None)]
        rows = []
        for name, kw, p in cases:
            g = c.gain(1.0, 2, 0.0, strategy, checks=False, **kw)[0]
            g = g.mean(axis=1) if p is None else g[:, p]
            rows.append([name] + [f'{100 * g[n]:+.2f}' for n in at])
        lines += ['Per cent of the opening value.', ''] + table(['case'] + [f'{r:g}' for r in show], rows)
    for t in ('property', 'private company'):
        s = SIGMA[t][1]
        cases = [('central', {}), ('thin market, price 0.9', dict(price=0.9)), ('deterred bidders, price 0.8', dict(price=0.8)), ('fee 0', dict(fee=0.0)), ('fee GBP 100k', dict(fee=0.1)),
                 ('bodies look at 25%', dict(q=0.25)), ('bodies look at 5%', dict(q=0.05)), ('errors persist for the asset', dict(persistent=True)), ('one body first look, no flag margin', dict(flag=-np.inf)),
                 ('flag margin m - sigma', dict(flag=CM - 1)), ('flag margin m + sigma', dict(flag=CM + 1)), ('GBP 0.5m', dict(size=0.5)), ('GBP 100m', dict(size=100.0)), ('ended by death', dict(end='death')), ('end-point rule', dict(rule='end-point'))]
        for strategy in R.STRATEGIES:
            variants = cases + ([('standing figure judged every 5 years', dict(figure=True))] if strategy == 'entry only' else [])
            rows = []
            for name, kw in variants:
                g, called = c.gain(s, CM, CR, strategy, **kw)
                up, down = best(c, g, called)
                rows.append([name] + cell(up) + cell(down) + [pct(float(called[c.one].mean()), 3)])
            lines += [f'## Variants: {t} (sigma {s:g}, m 2 sigma), {strategy}', ''] + table(['case', 'best over', 'chance called', 'gain', 'best under', 'chance called', 'gain', 'honest called, ever'], rows)
    (out / 'tables.md').write_text('\n'.join(lines) + '\n')
    with open(out / 'envelope.csv', 'w', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n')
        w.writerow(['type', 'strategy', 'sigma', 'm_sigma', 'corr', 'over_ratio', 'over_called', 'over_gain', 'under_ratio', 'under_called', 'under_gain', 'honest_one_look', 'honest_ever'])
        w.writerows(env)
    with open(out / 'gains.csv', 'w', newline='') as fh:
        w = csv.writer(fh, lineterminator='\n')
        w.writerow(['strategy', 'rule', 'end', 'size', 'path', 'ratio', 'gain_no_check'])
        for strategy in R.STRATEGIES:
            for rule in R.RULES:
                for end in R.ENDS:
                    for size in c.sizes:
                        g = c.gain(1.0, 2, 0.0, strategy, size=size, end=end, rule=rule, checks=False)[0]
                        w.writerows([strategy, rule, end, size, p, r, f'{g[n, i]:.6f}'] for i, p in enumerate(c.paths) for n, r in enumerate(c.ratios))


if __name__ == '__main__':
    main(sys.argv[1])

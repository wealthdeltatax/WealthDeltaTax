"""513c: lifetime gifts under the WDT (the model's kernel) and under today's inheritance tax and capital gains tax. One giver, GBP m, the paths and schedule of 510c's hand cases, tax in shares.
The path runs as in 510c, then stays flat until the giver dies at the end of year 20. The estate goes in equal parts to the recipients of the lifetime gifts.
Run from the repo root: PYTHONPATH=model python results/513c-gifting/run.py (writes rows.csv and tables.md)."""
import csv
import importlib.util
from pathlib import Path

import numpy as np

from model_v3.core import kernel as K

HERE = Path(__file__).parent
spec = importlib.util.spec_from_file_location('hand510', HERE.parent / '510c-rate-rules' / 'hand.py')
H = importlib.util.module_from_spec(spec)
spec.loader.exec_module(H)

DEATH = 20
PATHS = {c['name']: c for c in H.CASES if c['name'] in ('one jump 10 to 20, declared yearly', 'steady rise 10 to 20, declared yearly', 'rise 10 to 20, back to 15', 'round trip 10, 100, 10',
                                                        'round trip 10, 100, 2', 'before a fall 5, 15, 15, 5: honest', 'top holder 100 to 200, keeps')}
TOP = 'top holder 100 to 200, keeps'
RULES = {'end-point': (H.END, {}), 'area': (H.AREA, {}), 'area, units, cap at receipt': (H.AREA, H.UNITS)}
TIMING = ('none', 'early', 'steady', 'late')
SHARE = (0.5, 0.9)                              # of the holding given away in all (not set by the brief)
RECIPIENTS = (1, 2, 4)
OWN = (0.0, 10.0)                               # each recipient's own wealth, flat cash
ANNUAL = 0.003                                  # GOV.UK: 3,000 pounds a year, inheritance tax; capital gains annual exempt amount is H.EXEMPT
TAPER = {3: 0.2, 4: 0.4, 5: 0.6, 6: 0.8}        # GOV.UK: share of the 40% that taper relief removes, by whole years survived (40, 32, 24, 16, 8%)

one = H.one


def path(name):
    v = list(PATHS[name]['values'])
    return v + [v[-1]] * (DEATH + 1 - len(v))


def shares(timing, total):
    """{year: share of the holding then held that is given}."""
    if timing == 'none':
        return {}
    if timing == 'early':
        return {1: total}
    if timing == 'late':
        return {DEATH - 1: total}
    s = 1.0 - (1.0 - total) ** (1.0 / (DEATH - 1))
    return {t: s for t in range(1, DEATH)}


def wdt(values, gifts, rule, n, own):
    """What the family ends with from the holding (the recipients' own wealth taken off), and the giver's wealth just before death."""
    rate, kw = RULES[rule]
    giver = K.Book(1, {'C': values[0]}, **kw)
    heir = K.Book(1, {'C': values[0]}, **kw)                 # one of n like recipients
    x = heir.R['C']
    x['f'], x['Wp'] = x['f'] * 0.0, x['Wp'] * 0.0
    heir.pen, heir.penp = heir.pen + own, heir.penp + own
    for t in range(1, DEATH + 1):
        g = values[t] / values[t - 1] - 1.0
        ops = K.step_year(giver, rate, 1.0, g, gifts.get(t, 0.0), t=t)
        given = sum(one(v) for kind, fl in ops if kind == 'growth' for v in fl.consumed.values())
        x['f'] = x['f'] + given / n / (x['V'] * (1.0 + g))     # units received before the year's growth, so they are worth given / n after it
        K.step_year(heir, rate, 1.0, g, 0.0, t=t)
    left = one(giver.family_true()) + one(K.unit_value(giver))
    x['f'] = x['f'] + giver.R['C']['f'] / n                   # death: the estate's shares and fund units pass, and are taxed as received
    heir.U = heir.U + giver.U / n
    K.step_year(heir, rate, 1.0, 0.0, 0.0, t=DEATH)
    each = one(heir.family_true()) + one(heir.pen) + one(K.unit_value(heir)) - own
    return n * each, left


class Iht:
    """Inheritance tax on a chain of transfers in date order: the nil band, and with `relief` business relief (100% to 2.5m, 50% above)."""
    def __init__(self, relief):
        self.relief, self.full, self.nil = relief, H.BR_FULL, H.NIL_BAND

    def tax(self, value, survived):
        if self.relief:
            covered = min(value, self.full)
            self.full -= covered
            value -= covered + H.BR_PART * (value - covered)
        used = min(value, self.nil)
        self.nil -= used
        return H.IHT * (value - used) * (1.0 - TAPER.get(survived, 0.0))


def today(values, gifts, business):
    """Today: a gift is a disposal at market value (capital gains tax, paid out of the gift) unless held over (business assets); a potentially exempt transfer, taxed only if the giver dies within 7 years; no capital gains tax at death."""
    held, basis, given = values[0], values[0], []
    for t in range(1, DEATH + 1):
        ratio = values[t] / values[t - 1]
        held *= ratio
        given = [(yr, amt, now * ratio) for yr, amt, now in given]
        if s := gifts.get(t, 0.0):
            amt, cost = s * held, s * basis
            tax = 0.0 if business else H.CGT * max(amt - cost - H.EXEMPT, 0.0)   # losses on gifts to family are not usable against other gains here
            held, basis = held - amt, basis - cost
            given.append((t, amt - tax, amt - tax))
    iht, out = Iht(business), 0.0
    for yr, amt, now in given:
        out += now - (iht.tax(max(amt - ANNUAL, 0.0), DEATH - yr) if DEATH - yr < 7 else 0.0)
    return out + held - iht.tax(held, 0), held


def cases():
    for name in PATHS:
        values = path(name)
        for timing in TIMING:
            for total in ((0.0,) if timing == 'none' else SHARE):
                gifts = shares(timing, total)
                for rule in RULES:
                    for n in RECIPIENTS:
                        for own in OWN:
                            yield name, 'WDT ' + rule, timing, total, n, own, *wdt(values, gifts, rule, n, own), values[-1]
                for business in (False, True):
                    yield name, 'today, business relief' if business else 'today, no business relief', timing, total, '', '', *today(values, gifts, business), values[-1]


def check(rows):
    """With no gifts, one recipient with nothing: 510c's heir table."""
    got = {(r[0], r[1]): r[6] for r in rows if r[2] == 'none' and r[4] in (1, '') and r[5] in (0.0, '')}
    for name, c in PATHS.items():
        dies = dict(c, dies=True)
        for rule, (fn, kw) in RULES.items():
            assert np.isclose(got[name, 'WDT ' + rule], H.wdt(dies, fn, kw), rtol=1e-9), (name, rule, got[name, 'WDT ' + rule], H.wdt(dies, fn, kw))
        for relief, label in ((False, 'today, no business relief'), (True, 'today, business relief')):
            assert np.isclose(got[name, label], H.inherited(H.present(c), relief), rtol=1e-9), (name, label)


def md(head, rows):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(r) + ' |' for r in rows] + ['']


def main():
    rows = list(cases())
    check(rows)
    with open(HERE / 'rows.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['path', 'system', 'timing', 'share_given', 'recipients', 'recipient_own_gbp_m', 'family_holds_gbp_m', 'total_tax_gbp_m', 'giver_left_gbp_m'])
        for name, system, timing, total, n, own, fam, left, end in rows:
            w.writerow([name, system, timing, total, n, own, f'{fam:.4f}', f'{end - fam:.4f}', f'{left:.4f}'])
    at = {r[:6]: r[6:] for r in rows}
    systems = ['WDT ' + r for r in RULES] + ['today, no business relief', 'today, business relief']

    def cell(name, system, timing, total, n, own):
        return at[name, system, timing, total, n if system.startswith('WDT') else '', own if system.startswith('WDT') else '']

    plans = [('none', 0.0)] + [(t, s) for t in TIMING[1:] for s in SHARE]
    label = lambda t, s: 'no gifts' if t == 'none' else f'{s:.0%} {t}'
    out = ['# 513c tables', '', f'`run.py`. GBP m. The path, then flat to the giver\'s death at the end of year {DEATH}. "Early": year 1. "Steady": equal shares of what is held, years 1 to {DEATH - 1}. "Late": year {DEATH - 1}. Every cell is in `rows.csv`.', '']
    for n, own in ((1, 0.0), (4, 0.0), (4, 10.0)):
        out += [f'## Top holder, 100 to 200: {n} recipient(s), each with {own:g} of their own', '']
        for i, title in ((0, 'What the family holds'), (1, 'Total tax (the holding\'s end value less what the family holds)'), (2, 'What the giver still holds at death')):
            body = []
            for t, s in plans:
                vals = [cell(TOP, sy, t, s, n, own) for sy in systems]
                body.append([label(t, s)] + [f'{(v[0] if i == 0 else v[2] - v[0] if i == 1 else v[1]):.3g}' for v in vals])
            out += [f'### {title}', ''] + md(['gifts'] + systems, body)
    out += ['## Top holder: recipients (90% given)', '']
    body = [[f'WDT {r}', t, str(n), f'{own:g}', f'{cell(TOP, "WDT " + r, t, 0.9 if t != "none" else 0.0, n, own)[0]:.3g}'] for r in RULES for t in TIMING for n in RECIPIENTS for own in OWN]
    out += md(['system', 'timing', 'recipients', 'own wealth each', 'family holds'], body)
    out += ['## Every path: what the family holds (no gifts, and the best gift plan)', '', 'Best over timing and share; WDT also over recipients, with recipients who have nothing. The plan is in brackets.', '']
    body = []
    for name in PATHS:
        row = [name.replace(', keeps', '').replace(', declared yearly', '').replace(': honest', '')]
        for sy in systems:
            keys = [(t, s, n) for t, s in plans for n in (RECIPIENTS if sy.startswith('WDT') else (1,))]
            t, s, n = max(keys, key=lambda k: cell(name, sy, k[0], k[1], k[2], 0.0)[0])
            plan = label(t, s) + (f', {n}' if sy.startswith('WDT') else '')
            row += [f'{cell(name, sy, "none", 0.0, 1, 0.0)[0]:.3g}', f'{cell(name, sy, t, s, n, 0.0)[0]:.3g} ({plan})']
        body.append(row)
    out += md(['path'] + [h for sy in systems for h in (f'{sy}: no gifts', 'best')], body)
    text = '\n'.join(out)
    (HERE / 'tables.md').write_text(text)
    print(text)


if __name__ == '__main__':
    main()

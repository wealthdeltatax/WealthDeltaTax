"""510c: hand cases. One holder, GBP m, threshold index 1, the study's schedule (tau_0 0.04, tau_m 0.9, k_ln 1, ratio 0.5, logistic_ln), the kernel of model/model_v3/core; tax in shares (Route C), no verification.
Run from the repo root: PYTHONPATH=model python results/510c-rate-rules/hand.py (writes hand.md)."""
from pathlib import Path

import numpy as np

from model_v3.core import base, kernel as K, pack as pk, schedule as sc

ROOT = Path(__file__).parents[2]
ARGS = (1.0, 0.04, 0.9, base.w_min(pk.load_pack(ROOT / 'data' / 'country-packs' / 'GBR'), 0.5), 'logistic_ln')
END = sc.rate_function(*ARGS)
AREA = sc.with_area(END, sc.area_function(*ARGS), 0.9)
UNITS = dict(refund_units=True)
FORMS = {"today's refunds": {}, 'units, cap at receipt': UNITS, 'units, lower, sold after 3y': dict(UNITS, cap_shares='lower', share_sale=3), 'units, lower, never sold': dict(UNITS, cap_shares='lower')}
COLUMNS = {f'{rule}: {form}': (fn, kw) for rule, fn in (('end-point', END), ('area', AREA)) for form, kw in FORMS.items()}
CGT, EXEMPT = 0.24, 0.003                                                          # GOV.UK, 2026 to 2027: higher rate 24%, annual exempt amount 3,000 pounds
IHT, NIL_BAND = 0.4, 0.325                                                        # GOV.UK: 40% above 325,000 pounds; the residence band is gone by these estate sizes (tapered above 2m)
BR_FULL, BR_PART = 2.5, 0.5                                                        # GOV.UK, from 6 April 2026: business relief 100% on the first 2.5m, 50% above
STOCK = 0.01                                                                       # the annual wealth tax comparator: an assumed rate, no source

one = lambda x: float(np.asarray(x).reshape(-1)[0])
steady = (10.0, 12.0, 14.0, 16.0, 18.0, 20.0)
FALL = (5.0, 15.0, 15.0, 5.0)


def case(name, values, mults=None, spend=None, sale=None, dies=False):
    """values[0] is the opening value; mults[t] declared over true in year t + 1; spend {year: share of the holding spent or given}; sale (year, share) sells for cash (no event under the WDT when the value does not move after)."""
    return dict(name=name, values=values, mults=mults or (1.0,) * (len(values) - 1), spend=spend or {}, sale=sale, dies=dies)


def held(values):
    """Declare the opening value until the last year."""
    return tuple(values[0] / v for v in values[1:-1]) + (1.0,)


CASES = (
    case('one jump 10 to 20, declared yearly', (10.0, 20.0, 20.0, 20.0, 20.0, 20.0)),
    case('one jump 10 to 20, old value held 5 years', (10.0, 20.0, 20.0, 20.0, 20.0, 20.0), held((10.0, 20.0, 20.0, 20.0, 20.0, 20.0))),
    case('steady rise 10 to 20, declared yearly', steady),
    case('steady rise 10 to 20, old value held', steady, held(steady)),
    case('rise 10 to 20, back to 15', (10.0, 12.0, 14.0, 16.0, 18.0, 20.0, 15.0)),
    case('round trip 10, 100, 10', (10.0, 100.0, 10.0)),
    case('round trip 10, 100, 2', (10.0, 100.0, 2.0)),
    case('before a fall 5, 15, 15, 5: honest', FALL),
    case('  declares double the year before', FALL, (1.0, 2.0, 1.0)),
    case('  sells half in year 2: honest', FALL, sale=(2, 0.5)),
    case('  sells half, declares double on the rest', FALL, (1.0, 2.0, 1.0), sale=(2, 0.5)),
    case('  spends or gives half in year 2: honest', FALL, spend={2: 0.5}),
    case('  spends or gives half, declares double', FALL, (1.0, 2.0, 1.0), spend={2: 0.5}),
    case('top holder 100 to 200, keeps', (100.0, 200.0, 200.0)),
    case('top holder 100 to 200, sells', (100.0, 200.0, 200.0), sale=(2, 1.0)),
    case('top holder 100 to 200, dies holding', (100.0, 200.0, 200.0), dies=True),
)


def unsell(book):
    """Put the sale's cash back as units (no change in value or base): the kernel's heir tax in shares is taken from units."""
    x = book.R['C']
    x['f'], x['Wp'] = x['f'] + book.pen / x['V'], x['Wp'] + book.penp
    book.pen, book.penp = book.pen * 0.0, book.penp * 0.0


def sell(book, share):
    """Sell a share of the holding for cash, after the year's assessment: no event under the WDT. The cash sits in `pen`, the kernel's balance that is assessed and does not move with the asset."""
    x = book.R['C']
    units = share * x['f']
    cash, declared = units * x['V'], units * x['dd']
    x['f'], x['Wp'] = x['f'] - units, x['Wp'] - declared
    book.pen, book.penp = book.pen + cash, book.penp + declared


def wdt(c, rate, kw):
    """End wealth: shares kept at the true price, plus units, plus what was spent or given."""
    book, spent = K.Book(1, {'C': c['values'][0]}, **kw), 0.0
    for t, (a, b, m) in enumerate(zip(c['values'], c['values'][1:], c['mults']), 1):
        share = c['spend'].get(t, 0.0)
        g = b / a - 1.0
        ops = K.step_year(book, rate, 1.0, g, share, alpha_C=m, t=t)
        spent += sum(one(v) for kind, fl in ops if kind == 'growth' for v in fl.consumed.values())
        if c['sale'] and t == c['sale'][0]:
            sell(book, c['sale'][1])
    if c['dies']:
        unsell(book)
        K.step_death(book, rate, 1.0)
    return one(book.family_true()) + one(book.pen) + one(K.unit_value(book)) + spent


def present(c):
    """Today's system: capital gains tax on what is sold or spent (losses carried forward), none otherwise, none at death (the heir takes the value at death). Inheritance tax is in `inherited` below."""
    held_, cash, basis, losses = c['values'][0], 0.0, c['values'][0], 0.0
    for t, (a, b) in enumerate(zip(c['values'], c['values'][1:]), 1):
        held_ *= b / a
        share = c['spend'].get(t, 0.0) or (c['sale'][1] if c['sale'] and t == c['sale'][0] else 0.0)
        if share:
            proceeds, cost = share * held_, share * basis
            gain = proceeds - cost
            losses += max(-gain, 0.0)
            used = min(losses, max(gain - EXEMPT, 0.0))
            losses -= used
            held_, basis, cash = held_ - proceeds, basis - cost, cash + proceeds - CGT * max(gain - used - EXEMPT, 0.0)
    return held_ + cash


def inherited(estate, relief):
    """What the heir gets from `estate` today: inheritance tax on a single person's death, no spouse or charity; with `relief`, the whole holding is qualifying business property."""
    exempt = min(estate, BR_FULL) + BR_PART * max(estate - BR_FULL, 0.0) if relief else 0.0
    return estate - IHT * max(estate - exempt - NIL_BAND, 0.0)


def stock_tax(c):
    """An annual tax of STOCK on the value above the threshold, paid from the holding."""
    held_, out, sold = c['values'][0], 0.0, 0.0
    for t, (a, b) in enumerate(zip(c['values'], c['values'][1:]), 1):
        held_ *= b / a
        if c['sale'] and t == c['sale'][0]:
            sold, held_ = sold + c['sale'][1] * held_, held_ * (1.0 - c['sale'][1])
        s = c['spend'].get(t, 0.0)
        out, held_ = out + s * held_, held_ * (1.0 - s)
        due = STOCK * max(held_ + sold - ARGS[3], 0.0)
        held_ -= due
    return held_ + out + sold


def main():
    cols = list(COLUMNS) + ['today: CGT on sale', f'comparator: {STOCK:.0%} a year on wealth']
    head = ['case'] + cols
    rows = [[c['name'].replace('  ', '&nbsp;&nbsp;')] + [f'{wdt(c, fn, kw):.3g}' for fn, kw in COLUMNS.values()] + [f'{present(c):.3g}', f'{stock_tax(c):.3g}'] for c in CASES]
    out = ['# 510c hand cases', '', f'`hand.py`. **What the holder ends with, GBP m**: shares at the true price, plus units, plus what was spent or given. Higher is better for the holder. Tax in shares; W_min {ARGS[3]:.4f}.', '',
           '| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(r) + ' |' for r in rows]
    heads = list(COLUMNS) + ['today, no business relief', 'today, business relief']
    out += ['', '## Passed to the heir if the holder dies at the end, GBP m', '', 'WDT: the heir is taxed on the receipt. Today: no capital gains tax at death, then inheritance tax on the estate. Spent or given amounts are counted whole.', '',
            '| case | ' + ' | '.join(heads) + ' |', '|' + '---|' * (len(heads) + 1)]
    for c in (c for c in CASES if not c['dies']):
        out.append('| ' + ' | '.join([c['name'].replace('  ', '&nbsp;&nbsp;')] + [f'{wdt(dict(c, dies=True), fn, kw):.3g}' for fn, kw in COLUMNS.values()] + [f'{inherited(present(c), r):.3g}' for r in (False, True)]) + ' |')
    text = '\n'.join(out) + '\n'
    (Path(__file__).parent / 'hand.md').write_text(text)
    print(text)


if __name__ == '__main__':
    main()

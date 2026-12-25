"""
503c: what a rich line spends or gives away (levers `top_spending`, `top_gift`; measurement arms, no rule). Household arm only. Imports numpy and the standard library (R4).

  top_spending  {return: share, capital: %}  the top lines (D10b and the rich-list tiers) consume, each year, `return` of the year's holding gain (when positive) plus `capital` % of their wealth.
  top_gift      {share: %, to: n, every: 'once'|'yearly', wealth: millions}  each rich-list line gives `share` % of its wealth, in equal parts, to n recipients an adult who hold `wealth` at the start.
                Each donor line's recipients are a line of their own, carved out of an existing line (D8 below 1 million, else D10b): adults and total wealth are unchanged.
Both act on the year's closing class balances, before the assessment: the line's units are sold (or bought) by the household step's flow, so the kernel assesses the fall (a refund, capped by what was
paid) and the recipient's rise (tax) with no rule of its own. Pension is never spent or given.
"""
from dataclasses import replace

import numpy as np

CLASSES = ('property', 'net_financial', 'physical')                                  # the non-pension classes: what can be spent or given


def _num(x, low, high):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and low <= x <= high


def setting(levers):
    """None (both off) | dict(spend=(share, fraction) or None, gift=dict or None)."""
    s, g = levers.get('top_spending', 'off'), levers.get('top_gift', 'off')
    if s == 'off' and g == 'off':
        return None
    if s != 'off' and g != 'off':
        raise ValueError('top_spending and top_gift are measured one at a time')
    if s != 'off':
        if not isinstance(s, dict) or set(s) - {'return', 'capital'} or not (_num(s.get('return', 0), 0, 1) and _num(s.get('capital', 0), 0, 100)):
            raise ValueError(f'top_spending is off or {{return: 0 to 1, capital: percent}}: {s!r}')
        return dict(spend=(float(s.get('return', 0)), s.get('capital', 0) / 100.0), gift=None)
    if not (isinstance(g, dict) and set(g) == {'share', 'to', 'every', 'wealth'} and _num(g['share'], 0, 100) and isinstance(g['to'], int) and g['to'] >= 1 and g['every'] in ('once', 'yearly') and _num(g['wealth'], 0.001, 1e6)):
        raise ValueError(f"top_gift is off or {{share: percent, to: whole number, every: once or yearly, wealth: millions}}: {g!r}")
    return dict(spend=None, gift=dict(g, share=g['share'] / 100.0))


def split(base, x):
    """(base, plan). `plan` holds line positions: `top` the spenders; `pairs` (donor, recipient) of the gift. Off, or spending only: the base as it is."""
    if x is None:
        return base, None
    labels = [str(v) for v in base.labels]
    if x['gift'] is None:
        return base, dict(x, top=[i for i, v in enumerate(labels) if v == 'D10b' or v.startswith('RL')], pairs=[])
    g, donors = x['gift'], [i for i, v in enumerate(labels) if v.startswith('RL')]
    host = labels.index('D8' if g['wealth'] < 1.0 else 'D10b')
    order, adults = list(range(len(labels))), base.adults_k[donors] * g['to']
    order[host + 1:host + 1] = [host] * len(donors)                                    # the new lines sit after their host
    new = range(host + 1, host + 1 + len(donors))
    a, bn = base.adults_k[order].astype(float), base.wealth_bn[order].astype(float)
    a[list(new)], bn[list(new)] = adults, adults * g['wealth']
    a[host] -= adults.sum()
    bn[host] -= (adults * g['wealth']).sum()
    if a[host] <= 0 or bn[host] <= 0:
        raise ValueError(f"top_gift: line {labels[host]} cannot hold {adults.sum():.4g} thousand recipients holding {g['wealth']} million")
    wealth, take = bn / a, lambda v: v[order]
    k, adults_k = wealth / take(base.wealth), take(base.adults_k)
    pick = lambda t: tuple(t[i] for i in order)
    b = replace(base, labels=pick(base.labels), band=pick(base.band), adults_k=a, households_k=take(base.households_k) * a / adults_k, weights=take(base.weights) * a / adults_k, wealth=wealth, wealth_bn=bn,
                V0={r: take(v) * k for r, v in base.V0.items()}, income=take(base.income), liquid=take(base.liquid))
    moved = [i + len(donors) if i > host else i for i in donors]
    return b, dict(x, top=[], pairs=list(zip(moved, new)))


def move(q, plan, L, t):
    """The year `t`'s spending and gifts on the closing balances `q` (class -> (n,), line i % L). Returns (q1, net): `net` what each line gained (negative: spent or gave), per adult; `q['_gain']` is the year's holding gain."""
    gain = q.pop('_gain')
    q1, n = {k: np.array(v, float) for k, v in q.items()}, len(gain)
    net = np.zeros(n)
    line = np.arange(n) % L
    free = lambda: {k: np.maximum(q1[k], 0.0) for k in CLASSES}

    def pay(out):                                                                     # out >= 0, per line: pro rata to the positive non-pension balances, at most their sum
        w = free()
        tot = sum(w.values())
        out = np.minimum(out, tot)
        for k in CLASSES:
            q1[k] = q1[k] - out * w[k] / np.where(tot > 0, tot, 1.0)
        return out
    if plan['spend']:
        share, cap = plan['spend']
        wealth = sum(q1[k] for k in (*CLASSES, 'pension'))
        net = net - pay(np.where(np.isin(line, plan['top']), share * np.maximum(gain, 0.0) + cap * np.maximum(wealth, 0.0), 0.0))
    g = plan['gift']
    if g and (t == 1 or g['every'] == 'yearly'):
        donor = np.isin(line, [d for d, _ in plan['pairs']])
        given = pay(np.where(donor, g['share'] * np.maximum(sum(q1[k] for k in (*CLASSES, 'pension')), 0.0), 0.0))
        net = net - given
        for d, r in plan['pairs']:
            got = given[line == d] / g['to']                                          # path by path: the donor's line and its recipients' line of the same path
            w = {k: v[line == r] for k, v in free().items()}
            tot = sum(w.values())
            for k in CLASSES:
                q1[k][line == r] += got * np.where(tot > 0, w[k] / np.where(tot > 0, tot, 1.0), float(k == 'net_financial'))
            net[line == r] += got
    return q1, net


class _Transfers:
    """Over the arm's hook: the year's closing balances take the spending and gifts inside `pre` only (the untaxed and comparator paths are not changed)."""

    def pre(self, book, t, g):
        self._t = t
        try:
            return super().pre(book, t, g)
        finally:
            self._t = None

    def _year(self, q, inc, sav, acc, gn):
        q1, a = super()._year(q, inc, sav, acc, gn)
        if getattr(self, '_t', None) is None:
            return q1, a
        q1, net = move({**q1, '_gain': sum(np.asarray(gn[k]) * q[k] for k in CLASSES)}, self.plan, self.lines, self._t)
        return q1, {**a, 'S': a['S'] + net, 'dNW': a['dNW'] + net}


def hooked(ar, b, plan):
    """The arm `ar` whose hooks carry the plan; `ar` itself when off."""
    if plan is None:
        return ar
    if ar.name != 'household':
        raise ValueError('top_spending and top_gift need the household arm')
    make = ar.make

    def made():
        h = make()
        h.__class__ = type('Transfers' + type(h).__name__, (_Transfers, type(h)), {})
        h.plan, h.lines = plan, len(b.labels)
        return h
    return replace(ar, make=made)

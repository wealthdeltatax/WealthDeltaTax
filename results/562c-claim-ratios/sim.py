"""562c: one Route D holder (and, at a transfer, the recipient or heir) under a list of declaration strategies, on the kernel of model/model_v3/core. design.md has the definitions.
A line is strategy x path x draw; every draw is common to all strategies, so differences are paired. With the scenario DEFAULT and 543c's unit price it is 543c's ext.simulate (checks.py)."""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / '543c-declaration-envelope'))
import ext as E                                                        # noqa: E402  543c's check, paths and kernel settings (puts model/ on sys.path)
from model_v3.core import kernel as K                                  # noqa: E402

RATES = (0.0474, 0.0175, 0.0)
FUND = 0.0474                                                          # I-D1a: the unit price and the time charge
FIXED, HELPS, HTL, LASTWORD, SCHED = range(5)
NONE, RANDOM, LEAN = range(3)
DEFAULT = dict(T=30, size=10.0, rule='area', sigma=0.10, spread=None, m_entry=1.0, m=2.0, rho=0.3, hazard=0.02, life=False, new_age=0, look_new=False,
               persist=False, fee=0.02, end='sale', end_year=30, Q=0.0, heir_sells=True, scrutiny=False, window=1, unit_price='fund', seed=(E.rt.SEED, 543))


def strategy(name, e=1.0, l=None, k=0, kind=NONE, mode=FIXED, trig=0.0, any_fall=False, gift=1.0, sched=None):
    """e entry ratio, l later ratio, k years between declarations (0: none after entry), kind the spread, trig the adaptive trigger, gift the agreed figure over value."""
    return dict(name=name, e=e, l=e if l is None else l, k=k, kind=kind, mode=mode, trig=trig, any=any_fall, gift=gift, sched=sched)


def draws(p, npaths, reps):
    rng = np.random.default_rng(np.random.SeedSequence([*p['seed'], npaths]))
    look_u, call_u = (rng.random((p['T'], npaths, reps)) for _ in range(2))
    z = rng.standard_normal((npaths, reps)), rng.standard_normal((3, npaths, reps))
    own = np.random.default_rng(np.random.SeedSequence([E.rt.SEED, 562, npaths])).standard_normal((p['T'] + 1, npaths, reps))
    return dict(look_u=look_u, call_u=call_u, z=z, own=own)


class Side:
    """One person's book and what the check remembers about the figure standing."""

    def __init__(self, book, flows):
        n = book.n
        self.book, self.x, self.flows = book, book.R['D'], flows
        self.paid, self.refunded = book.paid.copy(), book.refunded.copy()
        self.at = np.zeros(n)                                          # year the standing figure was set
        self.declared = np.ones(n, bool)                               # the standing figure is a declaration, not an auction price
        self.called = np.zeros(n, bool)
        self.pend = np.zeros(n)                                        # window: an auction price not yet assessed (0: none)
        self.proven, self.acc, self.tprev = np.zeros(n), np.zeros(n), np.zeros(n)
        self.live = np.ones(n, bool)                                   # holds the asset


def simulate(strats, V, d, p):
    """strats: list of strategy(); V (T + 1, paths) true values from 1; d: draws(); p: scenario.
    Returns (money, count): money[name] (len(RATES), strategies, paths, reps) present values in GBP m; count: the check's tallies by strategy."""
    T, ns, np_, reps = p['T'], len(strats), V.shape[1], d['look_u'].shape[2]
    shape, n = (ns, np_, reps), ns * np_ * reps
    col = lambda key: np.repeat(np.array([s[key] for s in strats]), np_ * reps)
    e, l, k, kind, mode, trig, any_fall, gift = (col(c) for c in ('e', 'l', 'k', 'kind', 'mode', 'trig', 'any', 'gift'))
    sid = np.repeat(np.arange(ns), np_ * reps)
    tile = lambda a: np.broadcast_to(a, shape).reshape(-1).copy()
    values = np.stack([tile(p['size'] * V[t][None, :, None]) for t in range(T + 1)])
    rule = E.S1.RULES[p['rule']]
    sigma, window = p['sigma'], p['window']
    spread = p['sigma'] if p['spread'] is None else p['spread']
    look_u, call_u = d['look_u'], d['call_u']
    shared, each = d['z']
    err = shared * math.sqrt(p['rho']) + each * math.sqrt(1 - p['rho'])
    low, high, first = (tile(a[None]) for a in (err.min(axis=0), err.max(axis=0), err[0]))
    lean = tile(d['own'][0][None])

    def wrong(t):
        z = np.where(kind == RANDOM, tile(d['own'][t][None]), np.where(kind == LEAN, lean, 0.0))
        return np.exp(spread * z)

    years = p['end_year'] + 1 if p['end'] in ('death', 'gift') and p['end_year'] == T else T
    disc = np.array([(1 + r) ** -np.minimum(np.arange(years + 2), T + 1.0) for r in RATES])
    names = ('tax', 'refunds', 'fee_state', 'fee_owner', 'charge_yearly', 'charge_total', 'charge_half')
    money = {f'{a}{who}': np.zeros((len(RATES), n)) for a in names for who in ('', '_2')}      # _2: the recipient or heir
    count = {c: np.zeros(ns) for c in ('looks', 'flags', 'entry_flag', 'calls')}
    count.update(decl=np.zeros((ns, T + 2)), hit_decl=np.zeros((ns, T + 2)), first=np.zeros((ns, T + 2)), ever=np.zeros(ns))
    ever = np.zeros(n, bool)

    def put(name, who, amount, t):
        money[name + who] += disc[:, t, None] * amount

    def bank(side, t):
        """The year's tax and refunds since the last call, discounted."""
        b = side.book
        put('tax', side.flows, b.paid - side.paid, t)
        put('refunds', side.flows, b.refunded - side.refunded, t)
        side.paid, side.refunded = b.paid.copy(), b.refunded.copy()

    def assess(side):
        x = side.x
        x['dd'] = x['bp'].copy()
        K.assess(side.book, rule, 1.0)
        K.rebase(side.book)

    def correct(side, hit, found):
        """An auction price against the standing figure: up is taxed, down moves the basis and refunds nothing."""
        x = side.x
        x['Wp'] = x['Wp'] - x['f'] * np.where(hit & (x['dd'] > found), x['dd'] - found, 0.0)
        x['bp'] = np.where(hit, found, x['bp'])
        assess(side)

    def shortfall(side):
        """The tax the value of the day would add over the standing figure."""
        x, b = side.x, side.book
        rest = b.pen + K.unit_value(b)
        w_true, w_std = x['f'] * x['V'] + rest, x['f'] * np.where(side.pend > 0, side.pend, x['dd']) + rest
        due = K.area_tax(rule, 1.0, w_true, w_std)
        return np.asarray(rule(w_true)) * (w_true - w_std) if due is None else due

    def look(side, t, m, looked, idx):
        x = side.x
        fig = np.where(side.pend > 0, side.pend, x['dd'])
        there = (x['V'] > 0) & (fig > 0)                              # a holding the tax has used up has nothing to look at
        looked = looked & side.live & there
        u = np.log(np.where(there, x['V'], 1.0) / np.where(there, fig, 1.0)) / sigma
        if p['life']:
            hit = looked & ((u + low > m) | (-u - high > m))
        else:
            hit = looked & (tile(call_u[min(t, T - 1)][None]) < E.chance(u, m, p['rho']))
        flagged = ((u + first > m) | (-u - first > m)).astype(float) if p['life'] else E.flag_chance(u, m)
        add = lambda key, w: count[key].__iadd__(np.bincount(sid, w, ns))
        if t == 0:
            add('entry_flag', flagged * looked)
        else:
            add('looks', looked * 1.0)
            add('flags', flagged * looked)
            add('calls', hit * 1.0)
        if not hit.any():
            return hit
        found = x['V'].copy()
        gap = np.log(np.where(there, found, 1.0) / np.where(there, fig, 1.0))
        within = np.abs(gap) <= m * sigma
        put('fee_state', side.flows, np.where(hit & within, p['fee'], 0.0), idx)
        put('fee_owner', side.flows, np.where(hit & ~within, p['fee'], 0.0), idx)
        missed = hit & ~within & (found > fig)
        years_ = t - side.proven
        short = shortfall(side)
        yearly = np.maximum((1 + FUND) ** t * (side.acc + (short - side.tprev) * (1 + FUND) ** -t) - short, 0.0)
        before = side.book.paid.copy()
        if window == 1 or t % window == 0:
            bank(side, idx)
            correct(side, hit, found)
            due = side.book.paid - before
            bank(side, idx)
        else:
            due = short                                                # assessed at the window's end; the charge stops at the figure's date
            side.pend = np.where(hit, found, side.pend)
        put('charge_yearly', side.flows, np.where(missed, yearly, 0.0), idx)
        put('charge_total', side.flows, np.where(missed, due * ((1 + FUND) ** years_ - 1), 0.0), idx)
        put('charge_half', side.flows, np.where(missed, due * ((1 + FUND) ** (years_ / 2) - 1), 0.0), idx)
        np.add.at(count['hit_decl'], (sid[hit & side.declared], side.at[hit & side.declared].astype(int)), 1)
        new = hit & ~ever
        np.add.at(count['first'], (sid[new], t), 1)
        ever[hit] = True
        side.called[hit], side.declared[hit], side.at[hit], side.proven[hit] = True, False, t, t
        side.acc[hit], side.tprev[hit] = 0.0, 0.0
        return hit

    def declare(side, mask, ratio, t):
        """The lines in `mask` declare `ratio` x value (an array) now."""
        x = side.x
        mask = mask & side.live
        x['bp'] = np.where(mask, ratio * x['V'], x['bp'])
        side.book.t_reset = np.where(mask, float(t), side.book.t_reset)
        side.at[mask], side.declared[mask], side.pend[mask] = t, True, 0.0
        np.add.at(count['decl'], (sid[mask], t), 1)
        return mask

    def grow(side, t, g, idx):
        b = side.book
        if p['unit_price'] == 'fund':
            b.price, b.price_given = np.full(n, (1 + FUND) ** t), True
        K.step_year(b, rule, 1.0, g, 0.0, t=t)
        bank(side, idx)
        if window > 1 and t % window == 0 and (side.pend > 0).any():
            hit = side.pend > 0
            correct(side, hit, side.pend)
            side.pend = np.zeros(n)
            bank(side, idx)

    def looks_of_the_year(side, t, new, idx):
        age = t - side.at
        if p['new_age']:
            age = np.where(side.declared & (age == 0), p['new_age'], age)
        odds = np.minimum(1.0, p['hazard'] * age)
        if p['look_new']:
            odds = np.where(new, 1.0, odds)
        look(side, t, p['m'], tile(look_u[t][None]) < odds, idx)

    def age_acc(side, t):
        s = shortfall(side)
        side.acc += (s - side.tprev) * (1 + FUND) ** -t
        side.tprev = s

    def sell(side, t, idx):
        bank(side, idx)
        declare_to = side.live
        side.x['bp'] = np.where(declare_to, side.x['V'], side.x['bp'])
        side.pend[:] = 0.0
        side.book.t_reset = np.where(declare_to, float(t), side.book.t_reset)
        assess(side)
        bank(side, idx)

    book = K.Book(n, {'D': values[0]}, **E.KW)
    x = book.R['D']
    fig0 = e * wrong(0) * values[0]
    x['bp'], x['dd'], x['Wp'], x['ppu'] = (fig0.copy() for _ in range(4))       # the grandfathered opening, untaxed
    a = Side(book, '')
    np.add.at(count['decl'], (sid, 0), 1)
    look(a, 0, p['m_entry'], np.ones(n, bool), 0)                      # every opening figure is looked at
    age_acc(a, 0)
    fired = np.zeros(n, bool)
    rec = None
    end, ey = p['end'], T if p['end'] == 'sale' else p['end_year']
    for t in range(1, T + 1):
        if end in ('death', 'gift') and t > ey:                        # the recipient or heir holds: truthful, no new figure
            if rec is None:
                break
            grow(rec, t, values[t] / values[t - 1] - 1.0, t)
            if end == 'gift':
                grow(a, t, np.zeros(n), t)                             # the giver keeps only his units
            if t == T and p['heir_sells']:
                sell(rec, t, t)
            elif t < T:
                looks_of_the_year(rec, t, np.zeros(n, bool), t)
                age_acc(rec, t)
            continue
        grow(a, t, values[t] / values[t - 1] - 1.0, t)
        final = t == ey
        if final and end == 'sale':
            sell(a, t, t)
            break
        onw = t % window == 0
        every = np.maximum(k, window) if window > 1 else k
        fixed = ((mode == FIXED) | (mode == LASTWORD)) & (k > 0) & (t % np.maximum(every, 1) == 0) & (t < ey)
        honest_now = a.called & (not p['persist'])
        ratio = np.where(honest_now, 1.0, np.where(mode == LASTWORD, e, l) * wrong(t))
        helps = (mode == HELPS) & onw & (t < ey) & (x['V'] < (1 - trig) * np.where(a.pend > 0, a.pend, x['dd'])) & (any_fall | (K._room(book) > 1e-9))
        htl = (mode == HTL) & ~fired & ~a.called & onw & (t < ey) & np.where(trig == 0, x['V'] <= 0.9 * values[0], t == trig)
        fired |= htl
        last = (mode == LASTWORD) & final & (end == 'death')
        mask = fixed | helps | htl | last
        new_ratio = np.where(fixed, ratio, np.where(helps, 1.0, np.where(honest_now, 1.0, l)))
        for i in np.flatnonzero([s['sched'] is not None for s in strats]):     # hand cases: truthful on the listed years
            if t in strats[i]['sched']:
                mask = mask | (sid == i)
                new_ratio = np.where(sid == i, 1.0, new_ratio)
        new = declare(a, mask, new_ratio, t)
        if new.any():
            assess(a)
            bank(a, t)
        if not final:
            looks_of_the_year(a, t, new, t)
            age_acc(a, t)
        elif end == 'death':
            rec = die(a, p, n, rule, look, bank, t, T + 1 if t == T else t)        # at year T: dated T + 1, as 543c
        elif end == 'gift':
            rec = give(a, p, n, rule, gift, bank, t, T + 1 if t == T else t)
    if end in ('death', 'gift') and ey == T and p['heir_sells']:       # ended in the last year: the heir or recipient sells a year later at an unchanged value
        grow(rec, T + 1, np.zeros(n), T + 1)
        if end == 'gift':
            grow(a, T + 1, np.zeros(n), T + 1)
        sell(rec, T + 1, T + 1)
    count['ever'] = np.bincount(sid, ever * 1.0, ns)
    books = [a.book] + ([rec.book] if rec is not None and rec.book is not a.book else [])
    unpaid = sum(b.unpaid_B + b.unpaid_D for b in books)               # a bill larger than the holding: the kernel records it and collects nothing
    count['unpaid'] = np.bincount(sid, unpaid, ns)
    count['short'] = np.bincount(sid, (unpaid > 1e-6) * 1.0, ns)
    count['wealth'] = sum(b.family_true() + K.unit_value(b) for b in books).reshape(shape)      # by line, for paired differences
    out = {key: v.reshape((len(RATES),) + shape) for key, v in money.items()}
    assert all(np.isfinite(v).all() for v in out.values())
    return out, count


def die(a, p, n, rule, look, bank, t, idx):
    """K.step_death in two halves, so that the estate can be looked at and the heir can have wealth of his own (checks.py: equal to K.step_death at Q = 0).
    The estate is settled first; the heir is then taxed on what is left, at the final figure."""
    book, x = a.book, a.x
    K._set_floor(book, 1.0)
    waived = K._waived(book)
    if p['scrutiny']:
        look(a, t, p['m_entry'], waived, idx)
    fig = np.where(a.pend > 0, a.pend, x['bp'])
    a.pend[:] = 0.0
    x['dd'] = np.where(waived, fig, x['V'])                            # unreset: the death auction finds the value
    x['bp'] = x['dd'].copy()
    book.forcing = True
    K.assess(book, rule, 1.0, book.declared(), {'D': x['Wp'].copy()})
    book.forcing = False
    K.rebase(book)
    K.settle_D(book)
    bank(a, idx)
    zero = np.zeros(n)
    book.uo, book.EC, book.E_cash, book.cut = {'C': zero, 'Cv': zero.copy()}, zero.copy(), zero.copy(), zero.copy()
    if book.tr_R is not None:
        book.tr_R, book.tr_p, book.sold = np.zeros_like(book.tr_R), np.ones_like(book.tr_p), zero.copy()
    book.t_reset, book.Up, book.start = np.full(n, -np.inf), zero.copy(), None
    heir = Side(book, '_2')
    book.pen, book.penp = np.full(n, p['Q']), np.full(n, p['Q'])
    K.assess(book, rule, 1.0, book.declared(), {'D': zero.copy()})
    K.rebase(book)
    bank(heir, idx)
    heir.at[:], heir.proven[:], heir.declared[:] = t, t, False
    return heir


def give(a, p, n, rule, gift, bank, t, idx):
    """The giver's one net change (the asset gone) and the recipient's receipt at the agreed figure, each at his own assessment."""
    book, x = a.book, a.x
    value = x['f'] * x['V']
    K.assess(book, rule, 1.0, {'D': np.zeros(n)}, {'D': x['Wp'].copy()})
    x['f'] = np.zeros(n)
    K.rebase(book)
    bank(a, idx)
    a.live[:] = False
    rb = K.Book(n, {'D': value}, **E.KW)
    y = rb.R['D']
    rb.t, rb.pen, rb.penp = t, np.full(n, p['Q']), np.full(n, p['Q'])
    if p['unit_price'] == 'fund':
        rb.price, rb.price_given = np.full(n, (1 + FUND) ** t), True
    y['bp'] = gift * value
    y['dd'], y['Wp'], y['ppu'] = y['bp'].copy(), np.zeros(n), y['bp'].copy()
    rec = Side(rb, '_2')
    K.assess(rb, rule, 1.0)
    K.rebase(rb)
    bank(rec, idx)
    rec.at[:], rec.proven[:], rec.declared[:] = t, t, False
    return rec

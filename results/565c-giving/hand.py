"""565c S1, hand cases on the kernel (one holder, one line, one assessment at a time). ANALYSIS ONLY. No model run.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/565c-giving/hand.py > results/565c-giving/hand.md

Study schedule of 562c/563c, refunds as ruled (half units, cap at the lower value, refund floor 5.4), each holder's tax paid from their own net worth, GBP m.
A gift is a fall of the giver's record and a receipt by the recipient; a Route D item first gets the agreed figure (route-moves A14).
Not held: time, returns, death, liens, the recipient's other routes."""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / '563c-peak-rate'))
import holders as H                                                   # noqa: E402

RULES = H.RULES
NIL = 1e-9                                                            # a holder with nothing
PAID = {'ample': (10.0, 1000.0), 'floor binds': (10.0, H.W_MIN), 'cap binds': (1.0, 1000.0), 'nothing': (0.0, H.W_MIN)}      # (paid and not had back, the floor's start)


def walk(rule, start_worth, changes, paid=0.0, low=None):
    """One holder, cash in and out. `changes`: what each assessment's record does to net worth (before tax). Tax comes out of net worth (WDT 3.1: left out of the next change). Returns (net tax by assessment, net worth)."""
    nw = max(start_worth, NIL)
    book = H.K.Book(1, {'A': H.np.array([nw])}, refund_units=True, cap_shares='lower', unit_share=0.0, unit_start='low')
    book.E_cash, book.start = H.np.array([paid]), None if low is None else H.np.array([low])
    x, taxes = book.R['A'], []
    for t, d in enumerate(changes, 1):
        nw = max(nw + d, NIL)
        x['f'], x['s'], x['V'] = H.np.ones(1), H.np.array([1e15]) / nw, H.np.array([nw])
        x['dd'], book.t = x['V'].copy(), t
        was = float(book.paid[0] - book.refunded[0])
        H.K.assess(book, H.E.S1.RULES[rule], 1.0)
        taxes.append(float(book.paid[0] - book.refunded[0]) - was)
        nw = max(nw - taxes[-1], NIL)
        x['f'], x['V'] = H.np.ones(1), H.np.array([nw])
        x['dd'] = x['V'].copy()
        H.K.rebase(book)
    return taxes, nw


def gift(rule, other, basis, fig, kind, netted):
    """Giver's net tax (negative: refund) on a whole Route D item of basis `basis` given at figure `fig`, holding `other` besides."""
    paid, low = PAID[kind]
    changes = [-basis] if netted else [fig - basis, -fig]
    return sum(walk(rule, other + basis, changes, paid, low)[0])


def recipient(rule, fig, true):
    """Recipient with nothing: taxed on the figure; a later sale shows the whole item is worth `true`, so the record moves by true - fig (as route-moves 3.6; a part sold to pay the tax is not priced apart). Returns (on receipt, later)."""
    taxes = walk(rule, NIL, [fig, true - fig])[0]
    return taxes[0], taxes[1]


def main():
    out = ['# 565c S1: hand cases', '', f'Written by `hand.py`. Threshold GBP {H.W_MIN:g}m. Positive: paid to the fund; negative: refunded.', '',
           '## 1. Giver: does a high agreed figure help? (Route D item, basis 10, true value 10)', '',
           'Netted: reset and gift in one assessment. Split: the reset is assessed first, the gift at the next.', '']
    for netted in (True, False):
        out += [f"### {'netted' if netted else 'split'}", '', '| rule | other wealth | paid before | figure 5 | 10 | 14 | 30 |', '|---|---|---|---|---|---|---|']
        for rule in RULES:
            for other in (0.05, 10.0, 1000.0):
                for kind in PAID:
                    v = ' | '.join(f'{gift(rule, other, 10.0, f, kind, netted):.3f}' for f in (5.0, 10.0, 14.0, 30.0))
                    out.append(f'| {rule} | {other:g} | {kind} | {v} |')
        out.append('')
    out += ['## 2. Giver and recipient together (recipient has nothing; later sale at the true value 10)', '',
            'Giver with other wealth 10, split assessments. Total is the two people\'s net tax; lower is better for them.', '',
            '| rule | giver paid before | figure | giver | recipient on receipt | recipient later | total |', '|---|---|---|---|---|---|---|']
    for rule in RULES:
        for kind in ('ample', 'floor binds', 'nothing'):
            for f in (1.0, 5.0, 10.0, 14.0, 30.0):
                g, (on, late) = gift(rule, 10.0, 10.0, f, kind, False), recipient(rule, f, 10.0)
                out.append(f'| {rule} | {kind} | {f:g} | {g:.3f} | {on:.3f} | {late:.3f} | {g + on + late:.3f} |')
    out += ['', '## 3. One gift split (giver holds 10, paid before: ample; gives 5 in cash, in one assessment)', '',
            'Recipients are alike. "Rich" recipients already hold 100. Fund: giver plus all recipients. Top holder: the largest share of the money held by giver and recipients after the gift, before tax.', '',
            '| rule | recipients | each holds before | each receives | giver | recipients\' tax on receipt | net to fund | above threshold after, % | top holder, before / after % |', '|---|---|---|---|---|---|---|---|---|']
    for rule in RULES:
        g = sum(walk(rule, 10.0, [-5.0], *PAID['ample'])[0])
        for w0 in (0.0, 1.0, 100.0):
            for n in (1, 10, 100, 10000):
                got = 5.0 / n
                each = walk(rule, w0, [got])[0][0]
                total = 10.0 + n * w0
                top0, top1 = 100 * max(10.0, w0) / total, 100 * max(5.0, w0 + got) / total
                out.append(f"| {rule} | {n} | {w0:g} | {got:g} | {g:.3f} | {n * each:.3f} | {g + n * each:.3f} | {100 if w0 + got > H.W_MIN else 0} | {top0:.2f} / {top1:.2f} |")
    print('\n'.join(out))


if __name__ == '__main__':
    main()

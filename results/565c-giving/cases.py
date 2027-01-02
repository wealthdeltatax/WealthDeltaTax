"""565c S2 part 3: what the model's lines cannot hold, as one-holder cases on the kernel (hand.py's walk). ANALYSIS ONLY, no model run. GBP m; each holder's tax from their own net worth.
  NPY_DISABLE_CPU_FEATURES=X86_V4 python -I results/565c-giving/cases.py > results/565c-giving/cases.md

Not held: time between assessments beyond their order, returns, death timing, liens. "Paid before" is set, as in hand.md."""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import hand as h                                                      # noqa: E402

W, G = 10.0, 5.0                                                      # the giver's wealth and the gift
AMPLE = h.PAID['ample']


def giver(rule, changes):
    """The giver's net tax by assessment and net worth after."""
    return h.walk(rule, W, changes, *AMPLE)


def fresh(rule, has, changes):
    """A holder who held `has` (paid to get there from the threshold) and then sees `changes`: net tax by assessment and net worth."""
    low = h.H.W_MIN if has else None
    paid = h.walk(rule, h.H.W_MIN, [has - h.H.W_MIN], 0.0, low)[0][0] if has > h.H.W_MIN else 0.0
    return h.walk(rule, has, changes, paid, low)


def receipt(rule, has, got):
    return fresh(rule, has, [got])[0][0] if got else 0.0


def heir(rule, estate):
    return h.walk(rule, h.NIL, [estate])[0][0]


def row(*cells):
    return '| ' + ' | '.join(f'{c:.3f}' if isinstance(c, float) else str(c) for c in cells) + ' |'


def head(*names):
    return [row(*names), '|' + '---|' * len(names)]


def main():
    out = ['# 565c S2: recipients, charity and the refund (one-holder cases)', '', f'Written by `cases.py`. A giver holding {W:g} (paid before: ample) gives {G:g}. Positive: paid to the fund; negative: refunded. Threshold {h.H.W_MIN:g}.', '']
    out += ['## 1. Mixed recipients (half to rich holders of 100, half to holders of nothing)', '']
    out += head('rule', 'rich', 'nothing', 'giver', 'rich, tax on receipt', 'poor, tax on receipt', 'net to fund')
    for rule in h.RULES:
        g = giver(rule, [-G])[0][0]
        for nr, np_ in ((0, 1), (1, 0), (1, 1), (1, 100), (10, 10000)):
            rich = nr * receipt(rule, 100.0, (G / 2 if np_ else G) / nr) if nr else 0.0
            poor = np_ * receipt(rule, 0.0, (G / 2 if nr else G) / np_) if np_ else 0.0
            out.append(row(rule, nr, np_, g, rich, poor, g + rich + poor))
    out += ['', '## 2. Charity: one gift, four things the recipient does', '',
            'One unrelated controller. "Top rate": no one accepts the share, so the largest rate of the schedule applies to the rise and nothing is refunded, whatever is done with it.', '']
    out += head('rule', 'controller holds', 'what happens', 'giver', 'recipient, on receipt', 'recipient, later', 'net to fund')
    import numpy as np
    for rule in h.RULES:
        g = giver(rule, [-G])[0][0]
        top = float(np.asarray(h.H.E.S1.RULES[rule](np.array([1e9])), float)[0])
        for has in (0.0, 10.0):
            down = fresh(rule, has, [G, -G])[0]
            for what, on, later in (('spends within the year', 0.0, 0.0), ('accumulates', down[0], 0.0), ('accumulates, then spends down', down[0], down[1]), ('no one accepts: top rate', top * G, 0.0)):
                out.append(row(rule, f'{has:g}', what, g, on, later, g + on + later))
    out += ['', '## 3. The refund: kept, spent or given on', '',
            'After the gift (to a holder of nothing) the giver does one of three things with the refund, then dies; the heir holds nothing. Spending and giving are falls of the giver\'s record (the refund itself is left out of the change), so each can be refunded again.', '']
    out += head('rule', 'refund', 'what is done with it', 'gift: giver + recipient', 'giver, second assessment', 'second recipient', 'heir at death', 'net to fund', 'giver net worth at death')
    for rule in h.RULES:
        first, nw = giver(rule, [-G])
        refund = max(-first[0], 0.0)
        episode = first[0] + receipt(rule, 0.0, G)
        for what, changes, second in (('kept', [-G], 0.0), ('spent', [-G, -refund], 0.0), ('given on', [-G, -refund], receipt(rule, 0.0, refund))):
            taxes, left = giver(rule, changes)
            again = sum(taxes[1:])
            death = heir(rule, left)
            out.append(row(rule, refund, what, episode, again, second, death, episode + again + second + death, left))
    print('\n'.join(out))


if __name__ == '__main__':
    main()

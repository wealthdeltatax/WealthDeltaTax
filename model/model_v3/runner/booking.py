"""
booking.py -- the household hook's bookkeeping guards (model v3, brief 508c): the I1 check with its rounding repair, and the yearly cap of the liens at the threshold
=========================================================================================================
Layer 3.55: numpy only (no project import); functions of a `runner.arm.HouseholdHook` (`h`) and its kernel book.

`check` is I1: the book's family value is the class total net of the lien's unit part, and the kernel's pension is the pension balance net of the lien. A line it would refuse, off by no more than ROUND float spacings
of the largest amount the line held or moved in the year, is restated to the identity (the difference of large amounts carries their rounding); any other refusal raises.

`cap_lien` is WDT 3.6 for the liens as they grow (`settlement_floor` on): no lien takes net worth below the threshold, the rest is written off. Before it a lien was capped only when collected, at a death or the horizon.
"""
import numpy as np

ROUND = 1024.0                                  # float spacings of the year's largest amount: the eight failed cells of the first 508c core run needed at most 193


DUST = 8192.0                                   # float spacings of the lien: a class total this close to 0 is the rounding of PL - PK (brief 508c; the four cells needed 1, 7, 520 and 4,600)


def empty(N0, PL, PK):
    """The dead-line floor (127c, 241c): the class total `N0` is 0 within 1e-7 or within DUST spacings of the lien, whose two parts are differenced in it."""
    return np.abs(N0) <= np.maximum(1e-7, DUST * np.spacing(np.maximum(np.abs(PL), np.abs(PK))))


def moved(h, q, extra=0.0):
    """Keep, line by line, the largest amount held or moved this year: the classes, the lien's two parts and the payment `extra`, on the balances `q`."""
    h.big = np.maximum(getattr(h, 'big', 0.0), sum(np.abs(v) for v in q.values()) + np.abs(h.PL) + np.abs(h.PK) + np.abs(extra))


def gaps(h, book):
    """(family gap, its tolerance, pension gap, its tolerance, the class total net of the lien's unit part, the kernel pension's target)."""
    N = h._n(h.q) - (0.0 if h.c is not None else h.PL - h.PK)                                   # the family value is net of the lien's unit part
    mag = sum((np.abs(x['f']) * np.abs(x['V']) for x in getattr(book, 'R', {}).values()), 0.0)  # 449c: a sum of units times prices; a line wiped near zero can hold units of 1e8 to 1e13 that cancel to its pounds, and the sum carries their rounding
    lien = 0.0 if h.c is not None else 8.0 * np.spacing(np.maximum(np.abs(h.PL), np.abs(h.PK)))  # 508c: N holds PL - PK, so it carries their rounding
    tol = np.maximum(np.maximum(np.maximum(1e-7, 1e-12 * mag), lien), 1e-9 * np.maximum(np.abs(N), sum(np.abs(v) for v in h.q.values())))     # 295c: relative at a large balance
    if h.c is not None:
        return np.abs(book.family_true() - N), tol, 0.0, 0.0, N, 0.0
    want = h.q['pension'] - (h.PK - h.PG)
    ptol = np.maximum(np.maximum(1e-12, 1e-12 * np.abs(h.PK)), 1e-9 * np.abs(h.q['pension']))
    return np.abs(book.family_true() - N), tol, np.abs(book.pen - want), ptol, N, want


def check(h, book):
    fg, tol, pg, ptol, N, want = gaps(h, book)
    bad, pbad = fg > tol, pg > ptol
    if not (np.any(bad) or np.any(pbad)):
        return
    if h.c is None:                                                                              # 508c: restate what is rounding, and only on the lines refused
        moved(h, h.q)
        room, fam = ROUND * np.spacing(np.maximum(h.big, 1e-300)), book.family_true()
        a, b = bad & (fg <= room) & (fam != 0), pbad & (pg <= room)             # the total may be 0 or a little below it: a line with no classes left, its lien parts differing by a spacing (prices 0 or of the other sign, as `settle` leaves them)
        if np.any(a):
            h._scale(book, np.where(a, N / np.where(a, fam, 1.0), 1.0))
        if np.any(b):
            book.pen, book.penp = np.where(b, want, book.pen), book.penp + np.where(b, want - book.pen, 0.0)
        fg, tol, pg, ptol, _, _ = gaps(h, book)
        if not (np.any(fg > tol) or np.any(pg > ptol)):
            return
    raise ValueError("I1 fails: the book's family value is not the class total, or its pension is not the pension balance")


def cap_lien(h, book):
    """Write off what the liens take below the threshold (WDT 3.6, each year's assessment): the pension lien first, then the Route B lien, then the forced Route D lien. A later rise opens a new lien.
    Net worth: the classes, the pension and the fund units held, less the liens."""
    if not book.floor or book.floor_now is None or not (np.any(h.PL) or np.any(book.LB) or np.any(book.LD)):
        return
    over = h._n(h.q) + h.q['pension'] + book.U * book.price - book.floor_now                      # what the liens together may take
    cut = np.maximum(h.PL - np.maximum(over - book.LB - book.LD, 0.0), 0.0)
    if np.any(cut):
        h._cancel(h.q, cut, no_cash=True)                                                        # no money moves: the ledger shows it with the write-offs
        h.set_c, h.wo, book.written_off, h.capped = h.set_c - cut, h.wo + cut, book.written_off + cut, h.capped + cut
    cutB = np.maximum(book.LB - np.maximum(over, 0.0), 0.0)
    cutD = np.maximum(book.LD - np.maximum(over - (book.LB - cutB), 0.0), 0.0)
    if np.any(cutB) or np.any(cutD):                                                             # the last-declared balance falls with it: a write-off is no gain at the next assessment
        book.LB, book.LBp, book.LD, book.LDp = book.LB - cutB, book.LBp - cutB, book.LD - cutD, book.LDp - cutD
        book.written_off = book.written_off + cutB + cutD

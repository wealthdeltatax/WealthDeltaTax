"""Brief 425c: the tax assessed on the pension gain of a line with no units on any route (421c: charged to nothing) is carried as a lien when `pension_gain_lien` is on (kernel.assess hands it to cap_cb); off, every number is as before. Brief 433c: on is the default; `lien_netting` net (default) nets the lien from the pension, gross collects it the same way but leaves the assessment the gross pension."""
import numpy as np

from model_v3.core import kernel as K

RATE = lambda w: 0.4195 + 0.0 * w


def line(pg=False, units=0.0):
    """One line, pension 8.43 at the last assessment and 8.51 now (421c's traced D10 line), units f = `units` on every route."""
    book = K.Book(1, {'A': np.array([1.0])})
    for x in book.R.values():
        x['f'], x['Wp'], x['dd'] = np.full(1, units), np.full(1, units), np.ones(1)       # declared f x dd = Wp: no route moved
    book.pen, book.penp, book.pg_lien, seen = np.array([8.51]), np.array([8.43]), pg, []
    book.cap_cb = lambda b, ex: seen.append(np.array(ex, float))
    return book, seen


def test_the_421c_line_is_assessed_and_charged_to_nothing_when_off():
    book, seen = line()
    fl = K.assess(book, RATE, 1.0)
    assert np.isclose(fl.L[0], 0.4195 * 0.08, atol=1e-12) and not seen and book.state_cash[0] == 0.0 and float(book.paid[0]) == 0.0
    assert not any(float(np.sum(v)) for v in fl.credited.values()) and fl.income[0] == 0.0


def test_on_the_assessed_tax_goes_to_the_lien_callback_in_full():
    book, seen = line(pg=True)
    fl = K.assess(book, RATE, 1.0)
    assert len(seen) == 1 and np.isclose(seen[0][0], fl.L[0], atol=1e-15) and np.isclose(seen[0][0], 0.4195 * 0.08, atol=1e-12) and fl.income[0] == 0.0


def test_on_changes_nothing_for_a_line_that_holds_units_or_has_no_gain_or_no_callback():
    book, seen = line(pg=True, units=1.0)
    K.assess(book, RATE, 1.0)
    assert not sum(float(v.sum()) for v in seen)                                          # units carry the tax by value shares, as before
    book, seen = line(pg=True)
    book.pen = book.penp.copy()
    K.assess(book, RATE, 1.0)
    assert not seen                                                                      # nothing moved
    book, seen = line(pg=True)
    book.pen = np.array([8.35])
    K.assess(book, RATE, 1.0)
    assert not seen                                                                      # a loss: no refund, no lien (a refund never reduces a lien)
    book, seen = line(pg=True)
    book.cap_cb = None
    assert np.isclose(K.assess(book, RATE, 1.0).L[0], 0.4195 * 0.08, atol=1e-12)       # the legacy arm has no callback: as before


from model_v3.runner import arm, switches as sw                                         # noqa: E402

POS = dict(property=np.array([0.04]), net_financial=np.array([0.01]), physical=np.array([0.0]), pension=np.array([5.0]))
ST = dict(pos=POS, income=np.array([0.0]), sav=np.array([0.0]), acc=np.array([0.0]))
GAIN = dict(property=0.0, net_financial=0.0, physical=0.0, pension=0.2)


def household(pg, years=2, r_def=0.0, gross=False):
    ctx = type('C', (), {'pglien': True if pg else None, 'lnet': 'gross' if gross else None})()
    h = sw.pgl(ctx, arm.HouseholdHook)(ST, GAIN, 0.0)
    book = K.Book(1, {'A': np.array([0.05])}, r_def=r_def)
    for t in range(1, years + 1):
        K.step_year(book, lambda w: 0.5 + 0.0 * w, 1.0, np.zeros(1), 0.0, hook=h, t=t)
    return h, book


def test_the_lever_off_is_the_hook_itself_and_on_sets_the_book_flag():
    ctx = type('C', (), {'pglien': None})()
    assert sw.pgl(ctx, arm.HouseholdHook) is arm.HouseholdHook and sw.pension_gain_lien({'pension_gain_lien': 'off'}) is None and sw.pension_gain_lien({}) is True and sw.pension_gain_lien({'pension_gain_lien': 'on'}) is True
    assert household(True, 1)[1].pg_lien is True and household(False, 1)[1].pg_lien is False


def test_a_unit_free_line_in_a_household_run_is_charged_to_nothing_off_and_to_the_lien_on_and_the_ledger_ties():
    off, b0 = household(False)
    on, b1 = household(True)
    extra = on.PL[0] - off.PL[0]
    assert extra > 0.3                                                                          # year 2's pension gain, taxed at 0.5, is on the lien only when on
    for h in (off, on):
        assert abs(h.account()['residual'][0]) < 1e-9 and np.isclose(h.lien()['bal'][0], h.PL[0])   # the account and the ledger's balance close either way
    bal = on.PL[0]
    on.settle(b1)                                                                               # the horizon: the pension is drawn, nothing is left over a pension of 6+
    assert on.PL[0] == 0 and np.isclose(on.set_c[0] + on.set_p[0] + on.wo[0], bal, atol=1e-9)               # all of it is settled or written off
    assert abs(on.account()['residual'][0]) < 1e-9


def test_433c_on_is_the_default_and_net_the_default_netting():
    assert sw.pension_gain_lien({}) is True and sw.pension_gain_lien({'pension_gain_lien': 'off'}) is None
    assert sw.lien_netting({}) is None and sw.lien_netting({'lien_netting': 'net'}) is None and sw.lien_netting({'lien_netting': 'gross'}) == 'gross'
    try:
        sw.lien_netting({'lien_netting': 'both'})
    except ValueError:
        pass
    else:
        raise AssertionError('lien_netting must be net or gross')
    ctx = type('C', (), {'pglien': True, 'lnet': None})()
    assert sw.pgl(ctx, arm.HouseholdHook).ln_gross is False and arm.HouseholdHook.ln_gross is False


def test_net_and_gross_collect_the_same_lien_but_only_net_lowers_the_pension_the_assessment_reads():
    net, bn = household(True, 3)
    gross, bg = household(True, 3, gross=True)
    assert np.isclose(net.PL[0], gross.PL[0]) or gross.PL[0] > net.PL[0]                     # year 3's gain is assessed on a larger pension under gross, so gross collects at least as much
    assert np.all(net.PG == 0.0) and 0.0 < gross.PG[0] <= gross.PK[0] + 1e-12                  # the gross arm's part of PK is the tax of the years the line held no units; a route's cap excess is netted as before
    assert gross.PL[0] >= net.PL[0] and bg.pen[0] > bn.pen[0]                                 # gross: the kernel's pension is not reduced by the gain lien
    assert np.isclose(bg.pen[0], gross.q['pension'][0] - (gross.PK[0] - gross.PG[0]))        # ... it is the pension less the cap's part only
    assert np.isclose(bn.pen[0], net.q['pension'][0] - net.PK[0])
    for h in (net, gross):
        assert abs(h.account()['residual'][0]) < 1e-9 and np.isclose(h.lien()['bal'][0], h.PL[0])


def test_gross_settles_in_full_and_the_ties_hold():
    h, b = household(True, 3, gross=True)
    bal = h.PL[0]
    h.settle(b)
    assert h.PL[0] == 0 and h.PG[0] == 0 and h.PK[0] == 0 and np.isclose(h.set_c[0] + h.set_p[0] + h.wo[0], bal, atol=1e-9)
    assert abs(h.account()['residual'][0]) < 1e-9

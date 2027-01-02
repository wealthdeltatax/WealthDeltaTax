"""564c's hand case for the household side of a lost base, as arithmetic; the same figures are asserted in tests/model/model_v3/test_erosion_household.py. No model run.
  python -I results/564c-breaking-point/hand.py"""
held, there = 0.0, 0.0                                    # a line's units as walked (no loss), and the part of them that is still there
for year, issued, f, redeemed in ((1, 100.0, 0.8, 0.0), (2, 100.0, 0.5, 40.0)):
    phi = (there + f * issued) / (held + issued)
    out = phi * redeemed
    held, there = held + issued - redeemed, there + f * issued - out
    print(f'year {year}: issued {issued:g} at share {f:g} -> {f * issued:g}; share of the holding {phi:.2f}; redeemed {redeemed:g} -> {out:g}; held {there:g} of {held:g} walked')
assert abs(there - 104.0) < 1e-9

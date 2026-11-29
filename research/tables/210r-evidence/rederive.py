"""210r: re-derivations of the figures the notes marked `derived`, from the verified inputs only. Prints each result; exits 1 if a recomputed value differs from the note's value beyond its rounding.
Run from the repo root: python -I research/tables/210r-evidence/rederive.py"""
import statistics as st, sys
fails = []
KNOWN = {'(1+0.01)^50'}                                         # a difference found and reported in the note (section 6.2); the script does not fail on it
def chk(label, got, note, tol):
    ok = abs(got - note) <= tol
    print(f'{"ok  " if ok else "DIFF"} {label}: recomputed {got:.4f}, note {note}')
    if not ok and label not in KNOWN: fails.append(label)
def pct(a, b): return 100 * (b - a) / a
def step(a, b): return 100 * (a - b) / a                      # tax-cut step as a share of the preceding rate
# 6.1 rate steps (note OA-20261129-01)
for name, path, note in [('UK CT', [30, 28, 26, 24, 23, 21, 20, 19], [6.7, 7.1, 7.7, 4.2, 8.7, 4.8, 5.0]), ('Ireland', [32, 28, 24, 20, 16, 12.5], [12.5, 14.3, 16.7, 20.0, 21.9]),
                         ('Canada GST', [7, 6, 5], [14.3, 16.7]), ('Estonia', [24, 23, 22, 21, 20], [4.2, 4.3, 4.5, 4.8]), ('Japan', [34.62, 32.11, 29.97, 29.74], [7.25, 6.66, 0.77]),
                         ('North Carolina', [4.99, 4.75, 4.5, 4.25, 3.99], [4.8, 5.3, 5.6, 6.1])]:
    for i, n in enumerate(note): chk(f'{name} step {i + 1}', step(path[i], path[i + 1]), n, 0.051 if name != 'Japan' else 0.0051)
chk('UK CT total 30 to 19', step(30, 19), 36.7, 0.051); chk('UK NIC 12 to 10', step(12, 10), 16.7, 0.051); chk('UK NIC 12 to 8', step(12, 8), 33.3, 0.051)
chk('Class 4 9 to 6', step(9, 6), 33.3, 0.051); chk('Kansas top 6.45 to 4.6', step(6.45, 4.6), 28.7, 0.051); chk('Kansas top 4.6 to 5.7 (rise)', 100 * (5.7 - 4.6) / 4.6, 23.9, 0.051)
# 6.2 scenario multipliers (174r wealth-saving): (1 +- x)^50
for x, lo, hi in [(0.005, 0.78, 1.28), (0.01, 0.61, 1.65)]:
    chk(f'(1-{x})^50', (1 - x) ** 50, lo, 0.0051); chk(f'(1+{x})^50', (1 + x) ** 50, hi, 0.0051)
# 6.3 wealth-receipts link (note OA-20261129-09), arithmetic only: the levels were not read from the primary tables
chk('Spain assets 2011-2020', pct(263.1, 439.0), 66.9, 0.051); chk('Spain base', pct(250.3, 419.1), 67.4, 0.051); chk('Spain quota', pct(739.5, 1203.7), 62.8, 0.051)
chk('France base 2008-09', pct(987, 947), -4.1, 0.051); chk('France receipts 2008-09', pct(3.810, 3.266), -14.3, 0.051)
chk('France base 2009-10', pct(947, 1041), 9.9, 0.051); chk('France receipts 2009-10', pct(3.266, 3.617), 10.7, 0.051)
print('France 2008-09 ratio of the receipts fall to the base fall:', round(pct(3.810, 3.266) / pct(987, 947), 2), '(unrounded inputs; with the rounded -14.3 and -4.1 it is', round(14.3 / 4.1, 2), ')')
chk('Norway avg taxable wealth 2015-20', pct(887497, 1264503), 42.5, 0.051); chk('Norway 2015-21', pct(887497, 1394753), 57.2, 0.051); chk('Norway receipts 2016-20', pct(14.364, 16.150), 12.4, 0.051)
print('Norway: wealth tax receipts +12.4% against average taxable wealth +42.5% (a 2015-20 base and a 2016-20 receipts window: windows differ by one year, as the note says)')
# 3. SD of annual changes (sample, n-1) from the displayed shares and levels
def sd(xs): d = [b - a for a, b in zip(xs, xs[1:])]; return st.stdev(d)
chk('Norway wealth tax / mainland GDP SD (3-decimal shares)', sd([0.534, 0.563, 0.546, 0.554, 0.527]), 0.026, 0.0011)
print('  population SD of the same changes:', round(st.pstdev([b - a for a, b in zip([0.534, 0.563, 0.546, 0.554, 0.527], [0.563, 0.546, 0.554, 0.527])]), 4))
chk('Norway wealth-tax receipts 2019-20 change', pct(17.004, 16.150), -5.0, 0.051)
if fails: print('FAILED:', fails); sys.exit(1)
print('ok: all recomputed values match the notes at their stated precision, except the known (1+0.01)^50 = 1.6446 (note 1.65)')

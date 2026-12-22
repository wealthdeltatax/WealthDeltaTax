# 478c S2b: burden pair, x 30, three seeds, verification rate

Run 51016127949 (Actions, 20 parts, success; commit `code(478c): wip stage S2b driver [run]`), driver `s2b.py` (it loads S2's `measure.py`, unchanged), data `measure-s2b.csv`, tables `tables-s2b.md` (sections A to F), part hashes `run-s2b-sha256.txt`. Numerics pinned (X86_V4). Three seeds of 1,000 paths (run 11's), pooled, per seed beside. S3 is not started.

**Check before the run:** at 200 paths and seed 20261118 the driver gave S2's row in all 40 shared columns (to 2e-6); 40 paths in two chunks gave the same rows as in one.

## What it shows

1. **Three seeds of 1,000 paths do not change S2's zone.** Grandfathered, rich lines, business mix: 0.98 to 1.02 (ε 1%), 0.97 to 1.03 (2%), 0.92 to 1.09 (5%; 1.08 in situation b). The seeds agree to two decimals there. The widest seed spread at ε 2% is 0.1 in α, on an upper bound of the honest-open rich line (2.33 to 2.43). One S2 figure was noise: the honest-open rich upper bound at ε 1%, situation a, is 1.09, not 1.19 (register 1.10, not 1.19).
2. **The verification rate moves the honest-open upper bound, not the grandfathered rich zone.** Business, situation a, rich, ε 2%: grandfathered 0.97 to 1.03 or 1.04 at every rate 0 to 20%. Honest open, the upper bound is past the grid (5) at 0 and 2.5%, about 2.7 at 5%, 1.73 at 10%, 1.46 at 20%. The deciles go the other way (upper bound 2.82 at 0%, past 5 at 10%). No rate is chosen.
3. **Revenue over the verification rate.** 300-year PV at the safe rate, grandfathered, against honest at the same rate: within 0.98 to 1.02 for α up to 2 except at 0% (0.95, business, situation b, α 2). At α 5 it ranges from 0.81 (0%, situation b) to 1.02 (20%). The 30-year safe PV ranges more: 1.02 to 1.12 at α 0.1. Fund-rate 300-year PV: 0.95 to 1.08.
4. **The council acts at x 30, and it does not change the zone or the revenue ratio.** Proactive against unreactive, business: median year of the nine, honest, 230 against 301 (situation a) and 111 against 119 (b); paths that borrow 0% against 17.6% (a). Zone bounds and PV are the same to the printed digits. So S2's finding 4 is explained: at x 10 the council hardly acted; where it does, it moves the replacement calendar, not the WDT's receipts from declarations.
5. **x 30 against x 10.** Same zone and PV. The completion years differ (situation b: 111 against 198); in situation a more paths never complete (39.8% against 16.0%).
6. **Persistence** (business): one-shot and persistent stay close; the largest PV gap is at α 5 (fund rate 1.001 against 0.977, situation a).
7. **Burden pair** (table F). Cumulative over years 1 to 30, business, honest, median: deciles 3.7% of mean wealth and 5.6% of the change in net worth (a), 6.5% and 6.3% (b); rich lines 135% and 236% (a), 152% and 157% (b). Declaring at 0.5 raises the rich lines' burden (a: 169% and 297%), at 2 lowers it (117% and 207%).

## How to read the burden pair

Net WDT paid in the window (death and heirs' assessments in, refunds negative) over the window's mean start-of-year wealth, and over the window's change in net worth before the tax (473c's definitions, imported). Cumulative ratios, not yearly rates; a figure above 100% means the window's tax exceeds the mean wealth or the gain. These are the model's wealth lines weighted by adults, not individual payers. Where the change in net worth is not positive the per-income figure is missing (at most 7.0% of weight).

## Limits

- The verification, x 30 and x 10 comparison arms use 10 α points besides 1 (0.1, 0.5, 0.8, 0.9, 0.95, 1.05, 1.1, 1.25, 2, 5). Upper bounds between 1.25 and 5 are linear interpolations across wide gaps: section B's 5% column differs from section A's by up to 0.3.
- A zone bound is the first α at which the ratio leaves ε, walking out from 1. It does not say the ratio stays outside further out.
- Verification 0% means no yearly verification of Route C and no corrective auction of Route D in life; the settlement at death is as the runner has it (Route C not verified at death, S1 row 10).
- Verification arms: business and register mixes only; full_self at 5% only. Persistence: business only. No haircut, lien-off or x 10 unreactive rerun (S2 has them).

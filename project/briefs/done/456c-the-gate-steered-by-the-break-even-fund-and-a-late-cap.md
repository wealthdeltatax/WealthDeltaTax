# 456: The gate steered by the break-even fund, and a late cap (follow-up to 450c)

- **Status:** done; PR 268 merged and retired 2026-12-20; verdict: no arm beats the plain gate; G1 dropped, the gate stays; the late cap (G2) fails by year 300 and, in situation b, by year 100; a labelled arm only if the author accepts a year-100 criterion
- **Agent:** 4
- **Needs:** none
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-20
- **Depends on:** 450c (the verdict: no cap that follows the retired gap keeps the promise); 431c (the gate, `sustain_gate`); 436c (the break-even fund F*); OA-20261219-24 and -25
- **Read:** `results/450c-fund-gap-cap/report.md` and `verdict.md`; `results/450c-fund-gap-cap/tables.md` (Tables 1 to 6, the gate and cap 5 rows); `model-specs/refund-architecture.md` (the gate); `model-specs/lever-register.md` (gate, `fund_cap_gap` rows); `results/fund-rules/report.md` (F*)

## Why
450c found that a cap on the fund that follows the gap to what is already retired releases money before the retirement it must pay for, and the replacement promise fails on 99.8 to 100% of paths at every margin, switch and look-ahead tried. The uncapped fund at year 100 is about 225% of GDP against a break-even of about 206%: only about 9% above need in the median, so a cap has little to release. The existing gate passes all 18 cells (breach at most 1%, no unpaid refund, a Treasury draw on 0.2% of paths) and finishes the nine 52 years sooner. The author's instinct, that the break-even fund is a useful quantity for steering, may still hold on the low side (when to slow down) and on the high side only late (a cap after the nine are done). This brief tests those two narrower forms, and only those.

## The arms (one reference context: proactive council lag 1, N1, a and b apart, three seeds)
- **G0, the plain gate** as 450c ran it (the reference to beat).
- **G1, the gate steered by the break-even fund.** A step opens only if the fund after the step covers the break-even for the planned retirement after it: L >= (1 - tolerance) x F*(D after the step, T smoothed over k years, p causal), with F* as 450c built it (the same D, T, p, k). A persistent shortfall reinstates as the gate does. A switch `gate_basis` (`runway` is today; `break_even` is new); off is today byte for byte.
- **G2, a late cap.** The release in 450c's `fund_cap_gap`, but starting the year the nine are done (an event, not a calendar year: `fund_cap_gap_from` `nine`), with F* taken at the completed plan (the full planned D, the council's smoothed T), margin 0.25, 0.5, 1.0, released through `cap_release` as 450c.
- **G3, G1 and G2 together** (the band: the gate is the floor, the late cap the ceiling).

## Stages
- **S1 (read and design, no code), then stop for the guru.** A file `results/456c-gate-break-even/design.md`: (a) how the gate computes its sustainable envelope today and whether G1 is the same condition written another way (T + pF >= D); if it is the same inequality, say so with the algebra and the one place they differ (smoothing, tolerance, the step's commitment) and stop: the answer is "the gate already does it", and the brief ends there; (b) where F* enters the walk for G1; (c) what "the nine are done" is in the code for G2 (the year all nine taxes' replacement is complete, per path) and what happens on a path where it never happens (no cap); (d) the checks; (e) predictions with numbers from 450c's tables (the median surplus over F* at year 100 is about 9%; G2's release should be small in the median and large only in the upper tail; G1 should match or slightly improve G0's breach and speed).
- **S2 (build)** only what S1 says is new: `gate_basis`, the event start. Lever register rows (sorted), a ledger row for any new number, tests (off is a no-op to the digit; G1 reduces to G0 when the inequality is the same).
- **S3 (the study).** The reference cell first (a, pace x 34, fund return 4.74, three seeds, 1,000 paths): G0, G1, G2 at three margins, G3 at one margin (the best G2 margin); read. Then, if any arm is not clearly worse than G0, the 18 cells (a and b, pace x 10, 34, 70, fund return 3.5, 4.74, 5.5) for G0 and the arms not clearly worse. The folder is `results/456c-gate-break-even/`.
- **S4 (verdict for run 11).** One page: does any arm beat G0 on years saved on the nine, or on the Treasury draw, with breach at most 1% and no unpaid refund in all 18 cells; what G2 releases (the median and the 95th percentile of paths) so the author sees whether there is anything to release; the recommendation for 442c: a labelled arm, not in the base, or drop. Say plainly if the answer is "no gain".

## Measures (as 450c)
Breach by year 100 and by 300 (unmet replacement above 0.01% of GDP), unpaid refunds, the Treasury draw (share of paths and the 99th percentile), years saved on the nine against uncapped and against G0, never-nine share, the fund at years 20, 50, 100, 300 against F*, the share of paths with the fund above 2 x F* and the release in the upper tail, the council's reversal years, the gate's reinstatements. Ranges where the evidence gives no single margin; a and b never pooled.

## Out of scope
A cap that follows the retired gap (450c: dropped); a calibrated p from the joint downside; assessment windows (446c); changing the gate's own defaults.

## Done when
S1 says whether G1 is new; if it is, the study and the verdict are written, with the failure rate that remains stated; the verdict says whether to carry an arm in run 11.

## Added 2026-12-20 (OA-20261220-06, the gate note)
S4 also reports, for every late-cap arm: (a) after the nine are done the fund may still carry a positive break-even requirement (recurring net receipts can stay below the retired-tax commitment), so the cap keeps the floor plus its margin; (b) whether the cap causes a later gate reinstatement or a renewed shortfall (a breach or Treasury draw after the cap started). Never describe completion of the nine as proof that the rest of the fund is surplus.

## Guru rulings on the reference-cell report (2026-12-20)
1. **No S + L variant of G1 (no `gate_fund` value).** G1 with S + L is 1.05 to 1.10 times the gate's own envelope, so it is the gate again with a different cover; the cover 1.33 arm already shows it converging on g0 (1.0 year behind). The probe's explanation (the L-only envelope is below the gate's at years 5 to 20 because S, the refund reserve, is 24 to 131% of GDP there and L is 0 to 105) goes into the report as the cause, labelled "not tested as an arm". The reading of G1 is: break-even steering does not beat the plain gate; the gate stays.
2. **The late cap is not dismissed on the year-300 breach alone.** The author may use a year-100 criterion and drop an unrealistic fund size at 100 or 300 as a failure condition (442c R3), and g2 breaches 0.6 to 0.9% by year 100 against 34 to 37% by year 300. So the report must show every arm at **both horizons**: breach by year 100 and by 300; fund as a share of GDP and as a multiple of F* at years 30, 50, 100, 200, 300 (median, 5th, 95th percentile, and the share of paths above 1, 2, 3 times F*); years of release and the amount released by year 100; the reversal year. Do not describe the year-300 failure as the verdict until the year-100 table is beside it.
3. **Run the late cap in the 18 cells, not only the reference cell,** at margins 0.5 and 1.0 on g0 (G2) only (G3 on g1 is dominated: slower on the nine for the same cap). A second `[cells]` dispatch after run 50614039738 is read: arms uncapped, g0, g1_c133 (already running), then g2 at 0.5 and 1.0. If the reference-cell pattern holds in all 18 cells (year-100 breach at most 1%, year-300 breach about a third), the verdict says so in those words and the author decides the horizon. No guarded or smoothed cap variant now: a release rule that spends a share of the excess per year (the endowment-smoothing form in OA-20261220-07) and a stop on breach is named in the verdict as the next study if the author wants a year-300 answer, not built here.
4. **Everything else as planned:** one PR at the end; the timing-check at the end of S4; the S4 verdict also carries the 456c additions above (floor plus margin after the nine; later reinstatements or shortfall).

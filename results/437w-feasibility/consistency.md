# 437w consistency pass

Headline numbers from the claims ledger (`claims-ledger.csv`), side by side on their bases. Nothing here is a new run; every number is read from the file the ledger names. The ledger's `pack` column says "rebased (389c on)" for every post-389c study: none of those reports restates the pack vintage, so this is read from the date order of the briefs (389c merged before run 10), not from the report. Same-base pairs are expected to agree; different-base pairs are listed with the reason for the gap.

## Pairs that should agree, and do

| Quantity | Value A | Value B | Why they are comparable |
|---|---|---|---|
| Nine's median year, a x 34 uncapped | 224 (436c, C18 row `uncapped`) | 224 register mix (440c, C36); 224 (435c, `report.md` line 33) | same base: lag-1 council, lien on, N1, 3 x 1,000 paths. 440c's register cell reproduces 436c's stored base field for field (162 fields, 0 differ, C40) |
| Fund at year 100, a x 34 uncapped, % GDP | 225 (436c, C16) | 225 register mix (440c, C37) | same, as above |
| Share never completing the nine, a x 30 to 34 | 38.7% at x 30 (run 10, C04) | 39.4% at x 34 (436c table 2) | same base; neighbouring paces |
| Share never completing the nine, a x 10 | 14% (run 10, C04) | 14.3 / 14.7% (413c via digest, C41) | different councils and lien states, within 1 point |
| Six's median year at high pace | 21 at x 100 (run 10, C03) | 22 to 25 flat (digest, C43) | digest is run 9 / lien off; the floor and first-step timing are the same mechanism |
| Block at receipts 8% of GDP | 92 to 95% (434c, C26) | 93.4 UK-anchored and register (440c, C39) | 440c reads 434c's block (unreactive council, 200 paths, three seeds) |
| Rich List against the current system, with-business mix | 0.32 / 0.28 (428c) | 0.324 / 0.279 (440c, C51) | 440c reproduces 428c on that mix |
| Rich List within 5% of honest | alpha 0.92 to 1.08 (428c, C53) | same finer grid agrees (440c, `report.md` line 50) | 440c's own words: "consistent" |
| Breach by year 100 | at most 1.0% (run 10, C01) | 0.0 (436c uncapped a x 34, C18 context); at most 0.1% in 180 cells (440c, C38) | all proactive council, lien on |

## Pairs that differ, with the reason

| Quantity | Value A | Value B | Reason |
|---|---|---|---|
| Fund at year 100, a x 10 uncapped | 1,810% GDP (digest, C42) | 1,698% (436c, C17; 440c register mix 1,698 in the range 1,560 to 1,793) | digest: lien off, unreactive council, one seed, 1,000 paths, a base before 389c's rebase; 436c: lien on, lag-1 council, three seeds, rebased. Not a disagreement; do not compare across |
| Share never completing the nine, a, x 30 to 70 | 35.6 to 47.1% (run 9, in OA-20261217-02) | 22 to 39% (run 10, C04) | run 9 is lien off; run 10 lien on (433c). Direction is as expected from the lien's extra net receipts (OA-20261217-02: +32% in a). No paired lien-off run of the same cells is in the repository, so the size of the lien's share of the 8 to 13 point gap is not measured here |
| Breach year 300, situation b | at most 0.6% (run 10 arm C, C01) | at most 1.7% (440c, all self-declared mix, x 34, C38) | the all-self-declared mix is a bracket, 440c says so; the UK-anchored mixes' b figure is not separated in the headline row |
| Fund y100, a x 34, register vs bracket | 225 | 165 (all self-declared) | mix |
| Tax years 1 to 30, % GDP | 4.67 (a, register mix, 440c) | 11.3 to 13.4 (434c peak receipts on the household arm) | different quantities: 440c is the model's tax receipts in the first 30 years under the council's path; 434c is the steady-state peak at the best scale. Not comparable |
| Never-nine at low return, a x 34 vs x 10 | 55% at r 3.5 (436c, C22) | 57.6 / 59.2% at r 3.5 (413c via digest, C41) | different pace (x 34 against x 10); same order |

## Pairs that should agree and do not: stop and report

**1. 435c's breach by year 100, fund-free cells: the report and the S5 note disagree.**
- `results/435c-carries-the-nine/report.md` (finding 2): fund-free breach "0.0 to 2.6% by year 100".
- `results/435c-carries-the-nine/s5-report.md` (finding 1): "breach by year 100 is at most 1.2% in every cell, at every W and fund return (`cells.csv`, `fail100_pct`)".
- I recomputed from `cells.csv` (844 rows, three seeds a cell, mean over seeds): the largest seed-mean at year 100 is **2.63%** (b, x 34, W 4, R 0, the fund-free return) and 2.47 (b, W 3); the largest single seed is 2.9. With a fund (return other than 1.5704) the largest seed-mean is **1.10%**, which is the S5 sentence's figure. So S5's "every cell" holds for cells with a fund and does not hold for the fund-free cells, where 435c's own report gives 2.6.
- The difference does not change either claim (the breach is a late-horizon event, 0.0 to 0.5% having a first breach by year 100 in the trace cells; and all values are well under 5%). It is a wording error in S5 or a different cell set, not two measurements. Which of the two the papers should carry is a decision for the guru: this statement uses 2.6% (the larger, covers all cells) and flags the S5 sentence. 435c is merged: no file of it is changed by this brief.

## Other limits on comparing

- **Seed counts and paths differ:** run 10 and 436c, 440c honest cells use three seeds of 1,000 paths; 434c block and 440c block use 200 paths; 428c uses 999 paths a cell; digest figures use one seed. Sampling error is stated in each report, none of it is pooled here.
- **Councils differ:** run 10, 435c, 436c, 440c honest cells are the proactive council at lag 1; 428c and the block studies use the unreactive council.
- **Lien:** on in run 10, 435c, 436c, 440c; 428c reports both; the digest's pre-run-10 figures are lien off.
- **Pace x:** run 10 maps 5 to 100; 436c, 440c centre on 10, 34, 70; the digest on 10. Compare cells at the same x only.
- **434c is provisional** (receipts and fund-return mix not yet calibrated, per its own first line) and the block is being redefined as an outcome of the beneficiary envelope (443c and 444c). The block rows in the ledger carry that.
- **External figures** (C44 to C49, sovereign funds and infrastructure returns) are from OA-20261217-05 and -06 and were checked by 416r and ruled on in 454r: C44 is the range 3.81 to 3.86 (two GDP vintages named, applied 460r) and C47 is 2.3 points (corrected by 416r).

# 490g: what the fund is for, and whether it needs a size condition

Decision brief for the author. No runs, no model change. Model results under named scenarios, not forecasts.

## Author's rulings (2026-12-23)

1. **Two funds with different targets.** S guarantees refunds. L first tops up S if it falls short, then helps pay for tax replacement, directly and through its returns. Growing the fund without limit is not the goal, but meeting the goals might require it.
2. **Year 100** is the reference, as an arbitrary date. The size is read as an order of magnitude (the comparison given: Norway's fund at about 30 years, roughly 500% of GDP).
3. **Coverage and release are recorded before 488c** (brief 493c).
4. **No simple buffer rule releases money.** Money above the buffer today, and its compounded returns, may be needed later. Deciding what is truly spare is a technical problem that practitioners have solved elsewhere; take it from established practice.

These replace recommendation 4 and the questions in section 4 below. A large fund is not by itself a failure.

## Recommendation

1. **Treat the fund as a flow to pay with.** The test of the design is that the combined-funding condition holds, not that the fund is large or small.
2. **Put no size condition into the design that 488c confirms.** Report the fund to year 100 as a range and do not headline year 300.
3. **Report coverage before choosing a rule.** No run records the condition today. Add the records (section 2) before 488c dispatches, if the author accepts the extra build.
4. **If a boundary is wanted later, it is a payout above a buffer, after the taxes are retired, to government or households.** That is a new use and a new claim, so it needs the author's word and its own study. A simple late cap has already failed (section 3, c).

**Main alternative:** a late cap at F* (456c). It passes year 100 in situation a but fails year 300 everywhere tested, so it is not recommended.

## 1. What the runs show

### No policy in 486c stops the compounding
Median fund, % of GDP, mean of three seeds (486c, run 51052707731, commit 7b3867d; `results/486c-policies/rows.csv`, centre cells, report at 085a7ba0). "Unfinished" is the share of paths that have not retired all nine by year 300; "short" is the share short by more than 0.5% of GDP.

| scenario | policy | y100 | y300 | unfinished % | short % | retired P50 |
|---|---|---|---|---|---|---|
| a central (W0-a) | Fast T0 | 233 | 694 | 39.5 | 2.9 | 231 |
| a central | Fast T1 | 89 | 323 | 8.3 | 86.7 | 86 |
| a central | Fast T2 | 1,451 | 92,822 | 0.0 | 3.9 | 82 |
| a central | Light-75 T2 | 2,111 | 275,525 | 1.0 | 0.2 | 153 |
| X5 (stress, a) | Fast T2 | 595 | 4,590 | 5.9 | 1.2 | 162 |
| X5 | Light-75 T2 | 597 | 8,800 | 22.5 | 0.1 | 236 |
| b central (W0-b) | Fast T0 | 514 | 54,449 | 0.1 | 2.9 | 108 |
| b central | Fast T2 | 1,849 | 223,396 | 0.0 | 2.6 | 64 |
| b central | Light-75 T2 | 3,389 | 522,052 | 0.0 | 0.1 | 123 |

- The smaller funds (T0, T1) come with many unfinished plans (T0 in a) or frequent shortfall (T1). A smaller fund is not bought for free.
- The low tail also grows: Fast T2's 10th percentile at year 300 is 1,753% of GDP in a central and 701% under X5 (same source).
- Run 11 had already found this: at year 300 the median is 480 to 620% of GDP (a) and tens of thousands of percent (b) at paces from x 30 (442c; `results/442c-run11/report.md` section 3, d455ed48; base stage run 50654244055). Its report calls this compounding at 4.74% against slow growth, not a size anyone would hold.

### Release: not measured
486c ran Fast T1 and T2 with `fund_release` 0.25 and no release-off twin, so there is no with-and-without comparison. Fast against Light differs in more than the release.

`rows.csv` shows `release_changes` 0 in every cell. **This is a recording gap, not a finding.** The record counts only `cap_cut` and `rebate` (`model/model_v3/core/record.py:90`), while the council's release writes `release_cut` (`model/model_v3/core/council_policy.py:169`). Whether release fired in 486c is unknown.

By its code it cannot bound the fund anyway: Fast releases only while the nine are not all retired (`council_policy.py:138`).

### Fund against F*
486c records neither F* nor D nor T. The only proxy is `z_p50_y100`, the median of the fund over the T2 target, where the target is the larger of F* and ten years of D (`council_policy.py:81-95`).

| scenario, year 100 | Fast T2 | Light-75 T2 |
|---|---|---|
| a central | 1.57 | 2.14 |
| b central | 2.71 | 4.72 |
| W2 (return 3.5) | 0.58 | 0.60 |
| X5 | 0.31 | 0.31 |

(486c, run 51052707731, commit 7b3867d.) So "too large" is a central-case problem. In the weak scenarios the median fund is below target at year 100.

## 2. The combined-funding condition

`T_t + p_t F_t >= D_t`, per path and year.

| term | definition from the model's flows | in the code | recorded by runs? |
|---|---|---|---|
| D | revenue of the taxes already cut, paid in step 5; the completed-plan D for a destination test | `core/waterfall.py:257,267`; `full` at `council_policy.py:89` | in the fund record, not exported by 486c |
| T | receipts less refunds, `rec - ref` (taxes and levy) | `core/waterfall.py:250`; `core/fund_gap.py:59` | M1a and M1b only as years 91 to 100 means |
| F | spendable fund | S + L at `council_policy.py:76` | S + L as % of GDP percentiles only |
| p | median return less median GDP growth over 3 years, less running cost, floor 1% | `council_policy.py:86-88`; `fund_gap.py:69-70` | not by 486c |

Three points differ from the note's definition (OA-20261217-04):
- **F should be L, not S + L.** S is for refunds only (`core/waterfall.py:232`). The T2 target and the 450c cap count it.
- **T is gross of senior claims.** It does not deduct the top-up of S (`waterfall.py:243-246`) or repayment of the government backstop (`waterfall.py:312`). Cost is already in p and must not be deducted twice.
- **p is one median across paths**, so it is not a path-level rate, and the 1% floor decides it when growth is at or above the return.

**Extraction needed:** per path and year D, T net of S top-up and backstop repayment, L, and the path's p; then the share of paths covered at years 30, 100, 200 and 300. It is an output change only, but the numbers need a run.

**What exists:** 444c measured a near version, `T + (r - g) L >= D`: 78 to 80% of paths covered at year 100 with none of the nine's ramp added (rho 0), 67 to 73% at rho 1, and 76 to 83% at year 300 (return 4.74; `results/443c-beneficiary-envelope/report.md` section 3, 1c2dfd0e; run 50465009912, commit 6beeb58b). It is on an earlier design, so it says only that not breaching and being covered are different tests.

## 3. The options

| option | code needed | what it risks |
|---|---|---|
| (a) no size rule, report the range | none; coverage records | headline funds of hundreds or thousands of times GDP; readers take them as claims |
| (b) release above target into cuts | exists (`council_policy.py:159-170`); fix the record; a release-off twin | does nothing once all nine are retired; effect unmeasured |
| (c) cap at a multiple of F* | exists: `fund_cap_gap` (`core/fund_gap.py:14-31`) | breaks the replacement promise |
| (d) release above F* to government or households | partly exists: `rebate` returns money to payers (`core/waterfall.py:32`, `core/replacement.py:286`); government as recipient is new | new claim for the papers; the release may remove the buffer that later shocks need |

**(c) in figures.**
- A live cap from early years fails on 99.8 to 100% of paths in all 18 cells (450c, run 50543448779; `results/450c-fund-gap-cap/report.md`, 551be62d).
- A cap that starts after the nine are done breaches by year 100 on at most 1% in situation a but 1.7 to 6.1% in b at x 34 and 70, and by year 300 on 26 to 38% (a) and 86 to 95% (b) (456c, run 50615003157, commit 8f81355c; report at e10da209).
- Every breach follows the cap's start. In situation b the study did not isolate why.

**Why (d) is not ready.** It is close to (c)'s late cap: once no tax is left to cut, that cap's release already goes to the payers (`replacement.py:286`). A payout rule needs what 456c lacked: a share of the excess a year, not all of it, a stop on breach, and a floor (F* is zero whenever T covers D, so a bare multiple of F* would release the whole fund). The T2 target's floor of ten years of D is one candidate (`council_policy.py:89`).

## 4. Questions for the author

1. **Purpose.** Is the fund there to pay (coverage is the test), or is a stock itself an aim? Recommended: to pay.
2. **Horizon.** Is the design judged at year 100 or year 300? A late cap that passes one fails the other. Recommended: year 100 as the criterion, year 300 shown.
3. **Records before 488c.** Add coverage and the release record to 488c, at the cost of a small build before it dispatches? Recommended: yes.
4. **Excess.** May money above the buffer ever leave the fund, and to whom (government, households, lower WDT)? Recommended: leave open; if yes, brief the smoothed payout study after 488c.

## Limits
- No new runs; section 1's table is re-read from 486c's `rows.csv`, one central and one stress scenario for a, one scenario for b.
- 486c's run had no behavioural response; a large fund's effect on asset prices and returns is not modelled.
- 444c, 450c and 456c predate the council design and are not like for like with 486c.

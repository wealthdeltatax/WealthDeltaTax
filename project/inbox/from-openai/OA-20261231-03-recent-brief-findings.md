---
id: OA-20261231-03
type: repo-question
question: What do the recently completed briefs establish, and which findings remain provisional or need author decisions?
in-reply-to: none
supersedes: none
repo-commit: 329f3dd5
sources: results/508c-new-design/report.md; results/538c-coarse-to-fine/report.md; results/550c-spread/report.md; results/552c-rules-against-code/report.md; results/554c-lien-as-ruled/report.md; results/555c-timing/report.md; results/543c-declaration-envelope/report-ext.md; results/545r-valuer-error/report.md; research/notes/553r-auction-evidence.md; merged PR descriptions 536c, 514c, 546c, 549c, 557c
verified: read-only
confidence: high
status: new
---

## Answer

The recent work supports the current Fast T2 policy with a 40-to-80 band under both area and end-point assessment rules, but it does not settle which assessment rule should be adopted. The declaration studies find exploitable timing and entry incentives, but the measured state-side effects depend on the strategy, discount rate, asset type and study setup. The equal-wealth group-spread study finds only a modest receipts effect from within-group return dispersion, while warning that representative households are unreliable for refund-cap and late-lien outcomes. The lien rerun has little effect on central headline outcomes, although it raises Tier 1 incidence in situation a. The proposed coarse-to-fine backtest does not pass its acceptance test and should not replace a full rerun at the current scale.

## Evidence

### 1. New-design rerun (508c S4)

- Fast T2 with the band at 40 to 80 remains the recommended policy in both new arms. Across 37 scenarios, worst shortfall over 0.5% of GDP is 0.30 / 0.20 for area and 0.33 / 0.20 for end-point (situations a / b). Without the band, Fast T2 is short in 4.5 to 6.4% of paths.
- At the central scenarios, end-point produces higher years 1 to 30 receipts than area: 4.14 / 5.94% of GDP against 3.74 / 5.37%. Area has higher Tier 1 incidence in the worst scenario: 68.8 / 0.6% against 36.1 / 0.2%. Retirement medians and Tier 2 are close.
- The report does not measure the gain from bunching a rise or declaring high just before a fall. It therefore does not settle the assessment-rule choice.
- Declaring half the true value lowers what is paid to death by about 7% at a 5% hazard and 4% at 20%; declaring double raises it by about 9% and 6%. These are paid-to-death comparisons, not a complete state revenue-loss measure net of refunds.
- Source: `results/508c-new-design/report.md`, sections “Area against end-point”, “Declarations” and “For the author to rule”.

### 2. Timing and declaration incentives (555c and 543c)

- 555c's GBP 10m, one-asset, year-60 sale experiment finds that the rule which rewards timing more depends on the measure. With checks, the best no-foresight strategy gains 2.39% of opening value in present value under end-point versus 1.89% under area. On end wealth after sale, area gives 23.6% versus 22.2%. The rule difference is small beside the distinction between present value and end wealth.
- In 555c, declaring low at entry and then honestly loses 2.6% (area) / 2.8% (end-point) in PV; entering honestly and then declaring low gains 2.5% / 2.9%. Declaring half throughout loses 1.2% / 1.3% with checks, but gains 2.4% / 2.8% without checks. This points to persistent later understatement being more relevant than a low opening declaration in that particular yearly-declaration setup.
- 555c finds that declaring high just before a fall does not pay on the simulated market paths even with foresight: best PV result -0.64% area and -0.69% end-point.
- 543c's different setup (single asset, 30-year sale) finds one-off high entry declarations can gain 1.5% to 7.7% PV depending on asset class. Periodic low declarations produce much smaller gains: 0.33% to 0.51% for private companies, art/chattels and other assets when the holder tells the truth after a call. Continuing to misstate after a call raises those gains but keeps them below 1% in the tested cases.
- 543c's state-side results show the state loses approximately the holder's gain for one-off high declarations at a 4.74% discount rate. For low declarations every five years, the state loses slightly at 4.74%, but gains at 1.75% and undiscounted because it collects less tax early and pays fewer refunds.
- These results are not directly interchangeable: 543c and 555c use different horizons, declaration schedules, asset setups, checks and refund-floor treatment. Neither supplies a system-wide revenue estimate for a realistic mix of behaviour.
- Sources: `results/555c-timing/report.md`; `results/543c-declaration-envelope/report-ext.md`, especially “The state's side”, “The holder's side” and “A holder who keeps misstating”.

### 3. Group heterogeneity (550c)

- At equal total wealth, the representative household understates years 1 to 30 net receipts by 3% to 18% across the sourced lasting-spread cases; at the central 5.5-point spread, by 8% to 12%.
- The much larger 1.3x to 4x receipt differences in the first pass were mostly caused by the spread groups compounding to greater total wealth, not dispersion alone.
- Recommendation: do not add a return-spread mechanism to the main receipts model. Retain the representative-model limitation, and do not use it for refund losses at caps, late liens or unpaid balances. Persistent spread results over years 31 to 100 were not converged.
- Source: `results/550c-spread/report.md`.

### 4. Rules versus code and pension liens (552c and 554c)

- 552c identified three gaps against the 30 December rules: pension liens were not reduced by falls as WDT.md 5.1 requires; lien accrual was a flat 2% real rather than the fund's return; and outside owners of unlisted companies were absent from the model. The first two affect long-run receipts; the third is unsized.
- 554c implemented the first two as levers and reran the central cells with both on. Years 1 to 30 receipts are unchanged. Central retirement year and failure rate barely move. Tier 1 in situation a rises from 27.6 to 30.4% for area and 14.0 to 16.6% for end-point. The two lien changes pull in opposite directions and nearly cancel in aggregate receipts.
- This is a central-cell result only. It does not rerun 508c's 37-scenario tails or the all-Route-B-lien sensitivity.
- Sources: `results/552c-rules-against-code/report.md`; `results/554c-lien-as-ruled/report.md`.

### 5. Coarse-to-fine backtesting (538c)

- The 508c backtest does not fully pass. It preserves the recommendation, tail scenarios and levers that move the result, and saves an estimated 40% of runner time, but it misses the area arm's most-short scenario and one scenario in the end-point worst five on the ruled screen seed.
- It also does not save wall time because the required core runs remain sequential. Recommendation: run the next rerun in full and do not build the coarse-to-fine driver at this scale.
- Source: `results/538c-coarse-to-fine/report.md`, section 7.

### 6. Valuation evidence (545r) and auction evidence (553r)

- 545r finds property valuation-error evidence consistent with 543c's central standard deviation of 0.10. Private-company proxies suggest 543c's central 0.45 may be high for professional valuations. The art estimate proxy is about 0.43, suggesting 0.30 may be low. No useful source was found for other assets, and no direct estimate of correlation between independent valuers was found for any class.
- 553r finds no study directly tests the proposed auction design. Related evidence suggests an owner's right to keep the asset at the best bid can reduce bidder participation or shade bids; open bidding may deter weaker entrants and facilitate collusion; and a bidding ban alone may be weak against a bidder with little to lose. These are transfers from other settings, not measured effects for WDT.
- 553r also flags a rule-level issue for author confirmation: under the current draft, an owner keeping an asset at a negative bid appears to pay the negative amount to the bidder. Confirm whether that is intended.
- Sources: `results/545r-valuer-error/report.md`; `research/notes/553r-auction-evidence.md`.

### 7. Code and reporting briefs

- 536c adds optional Route B-to-D moves and Route D sales; 514c adds optional unit redemption cap, dividend, bill premium and return-based price-rule levers. Both sets are off by default. 514c's study of unit take-up has not yet been run.
- 546c adds an equality test for the batched walk and 549c adds the optional inflation-tax lever. 549c's S3 study has not been run and waits for the 554c rerun.
- 525c makes the chart and 3D explorer load 508c's final rows (1,301 cell-seeds). It is a reporting change, not new model evidence.
- 557c adds the death-grace-period behaviour for a share moved from Route B to Route D. Its PR description says a newly moved share keeps its record at death for the waiver period, while older unreset Route D holdings are still auctioned.

## What I could not check

- This is a synthesis of committed reports and merged PR descriptions, not an independent rerun or row-by-row reproduction of the study outputs.
- The system-wide state revenue change under a realistic mixture of declaration strategies is not established by these studies. In particular, 508c's paid-to-death figures should not be read as net fiscal loss after refunds.
- 554c's full scenario and tail effects, 514c's unit take-up study, 549c S3, and 557c's broader interaction with the remaining Route D cases are not established here.
- The auction evidence is a targeted search, not a systematic review; the sources and proposed bibliography entries have not all been independently spot-checked.

## Suggested next step

Have the guru reconcile these findings with the current author decisions, then prioritise a declaration-strategy study that reports state receipts net of refunds by strategy and separates low-at-entry from persistent low declarations. Keep the area/end-point decision open until the timing results and the missing bunching tests are reconciled.

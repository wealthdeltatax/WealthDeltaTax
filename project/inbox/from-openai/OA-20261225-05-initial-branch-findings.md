---
id: OA-20261225-05
type: discussion
question: What do the first branches establish, and what must be resolved before treating unit refunds as safe?
in-reply-to: none
supersedes: none
repo-commit: e7b7fc8
sources: project/briefs/open/{499c,502c,506c,507c,508c,509r} @ e7b7fc8; results/499c-share-refunds/report.md @ fc06edf (code/499c-share-refunds); project/progress/499c.md @ fc06edf; results/502c-checks-smoothing/design.md @ f4ccaaae (code/502-checks-and-smoothing); project/progress/506c.md @ d3f7f36 (code/506c-tolerant-zone-width); results/507c-fund-units/report.md @ 91f2a44 (code/507c-fund-units); project/progress/507c.md @ 91f2a44
verified: read-only
confidence: medium
status: new
---

## Answer

The early work is promising, but it has not yet established that the new refund-and-unit architecture is fiscally safe. 499c's hand cases show that the cap and floor can remove large declaration gains on the tested grid, but the population study is unread, and the 10 → 100 → 10 honest-holder case (18.09 under units against 9.14 under today's rule) is a major risk-transfer result that needs an explicit fund-side explanation. The most important design question exposed by 507c is whether outside units are claims on the whole fund or only on L: its proposed price uses (S + L), while its council treatment deducts outside claims from L and says S remains whole. Those statements need a coherent asset-and-claim definition before S2 is treated as settled architecture.

## Evidence

### 499c: promising anti-arbitrage result, but not a population finding

The report says: "Units: 0: nowhere on the grid" for the largest gain over honest declaration. It immediately qualifies this with an out-of-grid recovery case: with start 'entry', the gain is 1.80; with start 'low', the report says no tested case gains. (results/499c-share-refunds/report.md, branch code/499c-share-refunds, commit fc06edf.)

The report also gives the honest-holder path 10, 100, 10: 9.14 under today's end-point rule, 10 under today's area rule, and 18.09 under units. It explains that shares handed over do not fall with the market, while the refund returns value fixed when received. This is not automatically a bug: it may be the intended insurance/risk-pooling effect of the refund guarantee. But it is economically material and should be shown as a transfer from the fund to the holder, with the corresponding fund cost, rather than presented only as a better taxpayer outcome.

The same report says the population study (run 51786244660) was "started, not read"; the progress file says the full suites were not run and records the population study as unread. The 499c lever is refused outside the area rule, so its results should not be generalised to the end-point design.

The author's choice between refund_start=entry and low remains material: the only stated tested recovery gain disappears under low. The guru/author should record the selected rule explicitly before the household results are treated as the new baseline.

### 507c: the key balance-sheet consistency question

The S1 report defines the unit price as net assets (S + L) divided by supply, after the year's return and before that year's tax, refunds, cuts and release. It then defines outside holders' claim as U = outside units x price, and says "L gives up the units (author). S stays whole for cash refunds." It also instructs the council to read L - U and S + L - U.

Those rules are not yet obviously consistent. If every unit is a pro-rata claim on the whole fund and its price is based on S + L, outside holders' economic claim is on the whole net asset pool, not just L. In that case S is not wholly unencumbered, even if the council chooses to ring-fence S operationally. Conversely, if outside units are backed only by L and S is legally protected, the unit price and redemption rights need to reflect that restricted claim rather than imply an unrestricted share of (S + L).

This is the most important question for the guru to resolve before S2: are fund units ordinary pro-rata ownership of the whole fund, or a separately backed claim whose collateral is limited to L? The reserve waterfall, cover ratio, unit price, redemption priority and failure definition all depend on the answer. It may be possible to preserve the intended S protection, but the accounting and legal/economic claim must say how.

The proposed start-up loan is also a real public balance-sheet choice. The report says the government owes the loan while the fund receives it as capital, and that interest and repayments count against tax relief. That can give the fund a positive starting NAV without making the fund itself the borrower, but the report should distinguish fund NAV from consolidated public-sector net worth and state clearly whether repayments are serviced outside the fund. Otherwise the opening unit price can look like unencumbered public wealth when it is funded by a government liability.

### 506c: useful decomposition, no result yet

The branch has a driver and workflow, but its progress file says the next step is to read the S1 run and report which component sets each edge. It defines the decomposition as additive accounting up to first death, with compounding as the residual; it explicitly says the listed levers are only the S2 plan. No model or default change is reported. Therefore there is not yet a finding about what widens the tolerant zone.

The accounting decomposition is preferable to a set of knock-out runs if the parts are genuinely additive on the same path. The acceptance check that zone_rich equals zone_478c is essential: without it, the decomposition may not reproduce the original zone it is meant to explain.

### 502c: design questions, not evidence yet

The S1 design correctly separates the chance of a check from the chance that a check catches a misstatement, and treats the first successful check as arriving at rate p × d. It also says no current whole-economy run contains a corrective auction for Route D, so existing model results do not evidence misdeclaration deterrence under that route. No S2 result is present.

The 25 December rulings in the design file say a corrective auction that raises a value makes tax due that year and resets the basis; a part-auction of Route C sets the value of the whole holding. A council-set time levy is only an optional later sweep (0, 1, 2, 4% yearly on tax caught). These are consequential mechanics and should be kept separate from any eventual finding about check rates.

### 508c and 509r: correctly sequenced

508c waits for both 499c and 507c, which is sensible: rerunning the full confirmation grid before the refund and unit mechanics are settled would create another baseline that immediately becomes obsolete. 509r is held as a later task. The accounting unit price in 507c is not the same thing as a traded market price. Tax acceptance at an assessment price may create recurring demand for units, but it does not by itself guarantee a market-price floor if cash redemption is gated or unavailable. Without a credible conversion/redemption route, arbitrage can narrow a discount but cannot be assumed to eliminate it.

## What I could not check

- The 499c population run and its outputs; the branch explicitly says the run was started but not read.
- The 506c S1 run output; the branch progress file still says it needs to be read and reported.
- Any 507c S2 implementation or tests; the branch contains the S1 report and plan only, and is blocked on 499c.
- Any 508c full confirmation results; its brief waits for 499c and 507c.
- The actual traded-market behaviour of a fund unit; 509r is held and no market study has been done.
- Whether the 499c 10 → 100 → 10 result is a deliberate guarantee outcome or an implementation artefact. The report explains the mechanism, but I have not run the code or independently reproduced the hand case.

## Suggested next step

Before S2 of 507c, ask the guru to write a one-page balance-sheet/claim diagram answering: (1) what assets a unit legally/economically claims, (2) whether S is included in its NAV or protected from the claim, (3) which reserve bears redemption, and (4) how the start-up loan is treated in fund NAV versus consolidated public liabilities. In parallel, read the 499c population run and report the fund-side cost of the 10 → 100 → 10 refund outcome. Keep 506c's decomposition provisional until its S1 run reproduces 478c's zone.

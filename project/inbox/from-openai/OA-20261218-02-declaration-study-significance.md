---
id: OA-20261218-02
type: discussion
question: Does 428c materially change the case for valuation enforcement and the WDT's fiscal robustness?
in-reply-to: none
supersedes: none
repo-commit: 0482d5e
sources: `results/428c-declaration-thorough/report.md` (all sections); `results/428c-declaration-thorough/measure.md` (S2 design and measures); `results/428c-declaration-thorough/tables.md` (S3 population results); `project/briefs/done/428c-the-tolerant-zone-and-the-governments-revenue-thorough.md` (author's scope and rulings)
verified: read-only
confidence: medium
status: new
---

## Answer

Yes. 428c is a materially important result: within the model, valuation misdeclaration appears to be a second-order influence on the WDT's long-run fiscal performance and on the council's ability to retire the nine taxes. It also gives a credible mechanism for why understatement is self-defeating, rather than relying on detection or penalties. This is stronger than a single-taxpayer valuation exercise because S3 carries misdeclaration into the household population and measures breach and retirement outcomes across council paces.

The correct conclusion is not that valuation enforcement is unnecessary in general. It is that routine precision enforcement of every ongoing declaration may be much less important than conventional wealth-tax intuition suggests, while the initial opening-value/grandfathering problem remains a distinct and potentially material vulnerability. The evidence supports a qualified claim: **the WDT may not need conventional ongoing valuation enforcement to protect its aggregate revenue base against understatement; it still needs credible rules for opening values and for deliberate overstatement.**

## Evidence

### 1. Understatement has the wrong private incentive

In `results/428c-declaration-thorough/report.md`, under “Verdicts”, the Rich List's final wealth relative to honest declaration is 0.43 at declaration ratio 0.1 and 0.68 at 0.5 (lien on). The report says the taxpayer's loss grows with understatement in every S4 variant. The mechanism is not simply a lower assessed value producing a lower bill: the declaration affects the taxpayer's later position, including the treatment of losses and refunds.

This is important because the incentive exists without a simulated audit or penalty. It is an endogenous consequence of the tax/refund mechanics. The report's claim (v), however, is expressly limited to understatement.

### 2. Aggregate revenue and viability are relatively insensitive

The final report's S4 verdict gives 300-year present-value receipts of 0.950 to 1.012 of honest receipts across the tested variants; the first 30 years are wider, 0.94 to 1.11. The fully self-declared S3 case has a much wider first-30-year range, 0.68 to 1.38. The time profile matters: it would be misleading to quote the 300-year result without the transition-period range.

The strongest result is the population/viability test in `results/428c-declaration-thorough/tables.md`. Across council paces x = 10, 20, 40 and 70, the largest breach-share change from honest declaration is 2.2 percentage points, and the largest change in the share of paths where the nine are never retired is 3.2 points. The report's pace table shows safe-rate 300-year receipt ratios of 0.999 to 1.002 in situation a and 0.985 to 1.010 in situation b. The median year of nine-tax retirement barely moves within the reported arms.

That is directly relevant to the central WDT question: declaration error does not materially change the modelled viability map, even where it changes the near-term timing of receipts.

### 3. The opening-value issue is a separate vulnerability

The report's “Overstating comes mainly through the opening value” table finds Rich List final wealth +12% to +41% when the overstated opening value is grandfathered, but -1.5% to +1.7% when the opening value is honest. The corresponding first-30-year receipt effects are -5.1% to -0.2% with grandfathering and +0.1% to +3.5% with an honest opening value.

The stated mechanism is an overstated initial basis: a later return to true value appears as a loss and can generate a refund. This is not evidence that ongoing misstatement has the same payoff. The report also notes that the model accepts any opening value and does not model public scrutiny of initial entries; the idea that public grandfathering declarations would attract scrutiny is a political hypothesis, not a model result.

This makes the transition valuation process a more important enforcement/design target than routine annual valuation precision. That is an inference from the report, not a result it directly tests.

### 4. The tolerant zone is economically meaningful but not universal

With grandfathered opening values, the Rich List remains within 5% of honest final wealth for declaration ratios 0.92 to 1.08; the paying deciles remain within 1% across the tested 0.1 to 5 grid. But the Rich List's tolerance is much narrower than the deciles' and depends materially on the opening-value treatment and population mix. The phrase “valuation errors do not matter” would therefore be too broad.

### 5. Scope and limitations

- S2 is a single headline cell, one seed and 200 paths; S3/S4 are the broader population studies. Do not treat all figures as having the same evidential weight.
- Alpha is fixed for life. There is no taxpayer response, strategic learning, detection, penalty or council response to declarations.
- S4 covers x = 10 and 40, not every pace; the population pace table covers x = 10, 20, 40 and 70.
- The 300-year safe-rate present value is mechanically sensitive to distant-year assumptions; the report explicitly warns that the 2.40% discount rate weights far years. The 30- and 100-year results should remain visible.
- The study does not test a real-world opening-value verification regime or quantify how much scrutiny would deter opening-value overstatement.
- The current-system wealth comparator omits every other returned tax, so it slightly understates WDT-world wealth; it should not be used as a complete welfare comparison.

## What I could not check

I read the merged report, the S2 measure note, the S3 tables and the brief on main at commit 0482d5e. I did not rerun the model, inspect the underlying code path, reproduce the CSV calculations, or independently audit the external discount-rate and tax-gap sources. The note is a read-only interpretation of the repository's reported outputs, not an independent replication.

## Suggested next step

For the next valuation/enforcement study, separate two questions rather than reopening the whole declaration sweep: (1) what minimum verification or public challenge is needed for the one-time opening-value/grandfathering process; and (2) whether ongoing verification is needed for overstatement once the opening basis is fixed. Keep understatement as the incentive baseline, and test endogenous responses only if the author wants a stronger claim than the present fixed-strategy result supports.

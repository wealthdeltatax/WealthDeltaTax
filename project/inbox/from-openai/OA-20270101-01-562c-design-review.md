---
id: OA-20270101-01
type: discussion
question: Does brief 562c cover the material incentives and failure modes needed to judge Route D declarations?
in-reply-to: 562c
supersedes: none
repo-commit: 12a4bc2
sources: project/briefs/open/562c-claim-ratios-neutral-band-and-best-cheat.md; results/543c-declaration-envelope/design.md; results/543c-declaration-envelope/design-ext.md; results/543c-declaration-envelope/report-ext.md; project/WDT.md sections 3.2, 3.6, 3.7, 4.6-4.8, 10.1-10.2, 11.4
verified: read-only
confidence: high
status: new
---

## Answer

562c is well targeted and should proceed, but S1 should close several definitions before implementation. The largest omissions are (1) a precise neutral-band denominator and state-position comparison, (2) persistent/systematic valuation error alongside fresh random error, (3) adaptive declaration strategies, (4) the difference between a valuation look, a flag and an auction, especially for threshold hiding, and (5) paired gift/estate accounting. Assessment-window timing should either be represented in a small sensitivity or explicitly held fixed. These additions matter more than expanding the main parameter grid.

## Evidence

The brief defines the neutral band as a share of tax paid, and asks for ranges where both holder and state stay within 1%, 3% and 5% of the honest holder's tax. It separately asks for state loss, both discount rates and undiscounted values. This needs an operational definition: is the denominator gross tax paid, tax net of refunds, or the present value of the holder's net WDT burden? State position is tax less refunds less state-borne fees in 543c (results/543c-declaration-envelope/design-ext.md, “The state's side”). Those are not interchangeable. Recommend reporting the signed money difference and the percentage against an explicitly named baseline for (a) holder net burden and (b) state net receipts. State loss should continue to include refunds and state-borne valuation fees.

The 562c “random” errors are redrawn at each declaration and centred on true value; “lean” errors stay on the same side. Specify the distribution and whether “centred” means arithmetic mean ratio 1 or mean log-ratio 0. Add at least one persistent asset-level bias / one-draw-for-life case. 543c already tested “one draw for life” beside fresh draws (results/543c-declaration-envelope/design-ext.md, “The check” and “Errors”), so omitting it here would discard a material existing sensitivity. Separate persistent bias from persistent deliberate misstatement: they have different interpretations.

The nine strategy cells and wider best-cheat grid are useful, but a fixed entry ratio and fixed later ratio do not exhaust adaptive behaviour. Add a small, deliberately narrow strategy: start high, then reset low when the true value or the age of the declaration reaches a specified trigger; and the reverse where useful. This tests whether the best strategy is conditional rather than a single ratio pair. Do not let this expand into a population behaviour model.

“Catch point” should distinguish at least: chance of a first-body look, chance of a flag, chance of a full three-body auction, cumulative auction probability by year, and expected time to auction. The current 543c protocol explicitly distinguishes flags from auctions and shows that a flag is much more frequent than an auction (results/543c-declaration-envelope/report-ext.md, “Flags and valuations”). Calling all of these “checked” would obscure the mechanism.

The threshold-hiding strategy needs correction or a precise definition. WDT 4.7 gives opening declarations closer scrutiny and a lower margin; 543c's entry check is certain, with the flag/auction probabilistic. Therefore “never checked” cannot mean no opening look. It may mean “not auctioned”, or “not looked at again after entry”. Also model or state explicitly what happens when wealth later crosses the threshold: WDT 3.6 resumes assessment at the next window, and 4.7 says later entrants crossing the threshold receive an opening-style check. Distinguish a below-threshold declaration from avoiding the mandatory opening look.

The gift case should be a paired transfer, not an isolated single-holder outcome. WDT 3.2 taxes the recipient's rise and refunds the giver's fall under the usual rules; 4.6 says the gift is a reset at the figure the giver and recipient agree. Report the combined giver-plus-recipient position as well as each party's result, and make clear how the refund cap and the agreed low value apply. Otherwise a low gift figure may appear to create a gain that is merely shifted between the two sides or is mismeasured because only one side is counted.

The death case should distinguish the deceased's final valuation and settlement from the heir's subsequent holding. WDT 3.10 taxes the heir's receipt and passes on any final refund; the estate itself receives no refund for the transfer. The brief's “death with an heir” cases are promising, but specify whether the estate's final declaration, its scrutiny and any tax/refund are settled before the heir's own subsequent path begins. This matters particularly when varying the heir's own wealth under the end-point rule.

The automatic time charge needs a precise base and clock. WDT 4.7 currently says the council may add a time charge and it is set to zero; the brief proposes missed tax multiplied by (1+r)^n - 1, with n since the last proven value. Define “missed tax” as the tax difference on the corrected value, not the asset-value difference; say whether interest accrues on each year's deferred shortfall or only the total at discovery; and define when an entry declaration is “proven” if it passes without an auction. An unchallenged declaration is not necessarily an independently verified value. Also state how the charge interacts with assessment-window deferral interest under WDT 3.7, to avoid charging twice for distinct delays or silently omitting one.

Reset rhythm (1 and 5 years) is not the same as the household's assessment window (1, 2, 3, 5 or 7 years; WDT 3.7). Since Route D realizations are assessed at the window's end (WDT 4.6), either add a small 1-year versus 5-year assessment-window sensitivity to the most important strategies, or explicitly hold the assessment window at one year and list the resulting limitation. Otherwise timing effects attributed to declaration behaviour may partly be window effects.

Finally, show the 543c matching cells on the same path/draw basis and include the distribution of outcomes, not only mean gains: median, 5th/95th percentiles, share of paths where holder gains, and the corresponding share where the state loses. The brief already asks for raw CSVs and multiple discount rates; this makes the “best cheat” less vulnerable to being a grid maximum driven by a small number of favourable paths. State clearly that the grid maximum is the best among tested strategies, not a global optimum.

## What I could not check

Read-only review only. I did not run code or inspect any new 562c implementation. I did not verify whether the proposed driver can represent the paired gift and estate cases without changes under model/; the brief correctly says to stop if it cannot.

## Suggested next step

In S1, add a short “definitions and boundaries” subsection covering the neutral-band denominator, look/flag/auction terminology, threshold crossing, paired gift and estate accounting, time-charge base/clock, and assessment-window assumption. Add persistent one-draw-for-life error and one small adaptive strategy if they can be built in the driver without changing model/; otherwise document them as explicit limitations and stop for the author's choice.

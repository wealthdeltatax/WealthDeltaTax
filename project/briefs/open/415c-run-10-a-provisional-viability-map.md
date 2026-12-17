# 415: Run 10 (provisional): a viability map

- **Status:** hold; Held until refined (author, 2026-12-14): the author wants every open brief finished and 407c done before any of this starts. Staged after 407c. Nothing here is released until the guru says so. Provisional: the author expects more to be added before it is released.
- **Agent:** none
- **Needs:** 408c, 409c, 410c, 411c, 412c, 413c, 414w, 421c, 423c, 424c, 425c, 426c, 427c, 431c, 433c
- **Length:** 3
- **Asks:** none
- **Author/date:** K. Ogata with the guru, 2026-12-14
- **Depends on:** 392c; 399c; 400c; 408c to 413c; 425c; 426c; 431c; 433c
- **Read:** The reports of 408c to 413c; `results/headline/run9-report.md`; `project/next-phase.md`

## Goal
One full run of the viability map, on the levers and findings of the briefs before it. Provisional: axes and arms are the list below, and the author will add more before release. No rush (author, 2026-12-14).

## Design (provisional)
- Pace x to 100, with a few cells beyond (to about 150) so the upper end is implausible or a constant failure and shows the boundary of the investigation (author, 2026-12-15).
- Continuous wealth-growth axis 0.5 to 3% and fund-return axis 2.5 to 5.5%, with the size-dependent return (413c) as an option. **Added 2026-12-17 (author): the reverse hypothesis, how much private-wealth growth relative to GDP the WDT needs to be viable without the fund's return.** Extend the growth axis to about 6% (so the boundary at the low-return end lies inside the grid) and add a **fund-free cell**: the fund return equal to GDP growth (r - g = 0), labelled a counterfactual. Report beside every cell the growth the endowment identity says is required, wealth growth >= D / (rate x wealth / GDP) (rough guru figures, wealth about 3.7 times GDP: the six about 2.3% at a 90% rate and 4.2% at 50%; the nine about 9.3% and 17%: the agent computes them from the model's own wealth and rates), and the viable boundary on the growth by return grid (the required growth at each return). The expected reading, to be tested: the six are covered by the take at plausible growth, the nine are not at any plausible growth (the WDT alone raises at most 13.8 to 15.4% of GDP on the legacy arm, 430c), so the fund's return is needed for the nine.
- Proactive council (lag 1); rate only rises (399c); the 400c front schedule; levy size and threshold.
- The 409c two-phase council, the 410c required-tax reduction (assumed, with a zero arm), the 411c corporate burden arm as arms; the 412c top-up, the cover switch and the productivity effect are parked (`project/parked-levers.md`); the pension lien (425c, 433c) in every arm, **on by default since 2026-12-17**, with `lien_netting` net (default) and gross as a labelled arm (a council decision; gross collects about £16 to 35bn a year more and leaves the order of the findings unchanged, 433c S4). **The fund-size arm is replaced (2026-12-17):** 426c's rule as built fails the replacement promise at every commitment basis (99.9% of paths; `as_built`, `full`, `incremental`), so it is a reference cell at most, not an arm. The arms for the fund are 431c's: the replacement gate on the full prospective commitment (tolerance 1.00, 0.90, 0.75; retention m 0, 0.25, 0.5; commitment `step` or `completion`), with architecture A (fund-only), B (a repayable Treasury backstop) and C (the pooled waterfall) beside the ungated council. 431c found the three architectures nearly equal, so run them as one gated arm unless 427c finds a reason to separate them; the gate, not the architecture, decides.
- The two-phase council as a wide sweep: the cap `p2_f` 0.1 to 0.75, the switch year 5 to 60, the fast-phase pace x 20 to 100; coarse first (two seeds, 500 paths), then refined where it matters. How extreme is a council judgement; a wide sweep is a better start than none (author, 2026-12-15).
- Three seeds for every arm (author, 2026-12-15); the per-path council and shape outputs stored, so "which paths" can be answered (408c; author, 2026-12-15); the arms on the post-389c base (212 and 184 at the neutral cell), not the 268c counts.
- Axes ruled by the author (2026-12-15): add all of these as labelled arms: the threshold indexation switch (lever in 424c; GDP per head, as now, against asset values; both shown, labelled: which one is a council decision, not the model's), the 410c required-tax cut R (zero, 5, 10), the 411c corporate coupling, the 413c size-dependent return (z 0.2, 1, 5). The 409c two-phase arm is added when its sweep is read.
- Report breach, years to six, years to nine and payers, for each, with the predictions written before dispatch (the 392c pattern: predictions file, `[dry]`, then `[run]`, tolerance 1e-8 relative).

## The fund's size: the rules already built, and what run 10 does with them (guru and author, 2026-12-17)
The fund has no upper size by itself (returns above growth compound it: 336c). Four studies limited it by a rule: **336c and 391c, a cap on the fund** (`fund_cap` as a multiple of the target, or `fund_cap_gdp` as a multiple of GDP; the excess is released by `replace`, `replace_safe` or `rebate`; the cap is a further source of replacement on top of the council's pace, and a reversal year skips it); 360c and 361c traced and fixed the cap's cover floor; **426c, a fund-size rule from actuarial terms** (it failed: the rule releases early surplus and cannot rebuild, 99.9% of paths); **431c, the gate** (retention m 0, 0.25, 0.5: fund 4.5, 5.9, 8.4 times GDP at x 34, a smaller fund bought with more paths that never finish the nine). The cap is the one rule that limits the size directly and was run with the council (run 9, 391c: cap 5 times GDP is near the uncapped council, breach a 2.8% and 0.07% at x 20 and 30; cap 2 times breaks the council at x 10 and 20, a 96% and 47.8%, and not at x 30, 8.5%). **Run 10 adds `fund_cap_gdp` (3, 5, 10 times GDP, release `replace`) as a labelled arm on every pace in the grid, beside the gate arms and the uncapped fund**; it reports the fund as a multiple of GDP and of the asset base (listed equity about 40 times GDP, 413c), and whether the cap lowers the fund below the endowment identity (about 1.9 to 3.4 times GDP) without breaching. Which rule, if any, is the council's decision; the model shows each.

## The second reverse hypothesis: how much slower government spending must grow (author, 2026-12-17)
How much slower than GDP must the spending the nine taxes fund grow for the nine to be sustainable on WDT revenue alone? The 410c required-tax cut R lowers the receipts the WDT has to replace, so it is the same lever: **extend R from 0, 5, 10% to 0, 5, 10, 25, 50 and 75%, labelled a counterfactual** (a spending path is a political and practical question; the model measures the gap and does not judge it). First confirm that R applies cleanly to the nine on the household arm (410c's study was on the six; 412c parked R on the six). Report for each cell whether the WDT alone is sustainable, the share of D that the WDT's take covers, and the annual growth gap below GDP that the cut implies over 50 and 100 years, (1 - R) = (1 - s) to the power of the years (guru's rough figures: the WDT's take at the legacy arm's cap is 13.8 to 15.4% of GDP against the nine's 31.13%, so R is about 51 to 56% at the cap and about 75% at a mid rate; halving the nine's share over 50 years is s of about 1.4% a year, over 100 years about 0.7%; the agent computes them on the household arm). Read it beside the growth hypothesis: both ask how much of the nine the WDT can carry.

## Findings since 2026-12-14 that this design reads (guru, 2026-12-17; to be updated again when 428c and 427c are done)
- **The fund** (431c): the year-100 median is about 4 to 16 times GDP (2.0 to 32 cell by cell) at x 10 to 70, compounding, above the endowment identity (about 1.9 to 3.4 times GDP); the largest backstop claim is 0.19% of GDP; the gate waits instead of failing (at x 34 the six take a median 46 years, the nine are never replaced on 13% of paths). Report the fund as a multiple of GDP and of the asset base in every cell, not only breach.
- **The lien** (433c): on by default; receipts +32% at x 10, breach down 0 to 2 points; the lien stock reaches 28.7% of GDP (a) and 61.6% (b) by year 100.
- **Tolerant zone** (428c S2, provisional): understating is self-defeating for the richest; the zone is narrow for them and wide for the deciles; this is a separate population run (428c S3), not a run 10 axis.
- **The majority block** (430c, 434c): 430c is a legacy-arm cross-section; the block is rebuilt on the household arm in 434c and finally in 432c after run 10, from run 10's schedule and council reactions. Run 10 must therefore **store the final schedule's parameters and the council's reactions per cell** so 432c can read them.
- **A reading of base counts:** with the lien on, the neutral counts and the 423c cells are the lien-off numbers (212/2 a, 184/0 b; 15.1%, 0.5%); the lien-on reference is 433c S4 (`results/pension-lien-default/base-tables.md`); 427c reproduces both.

## Touches
`results/headline/` pattern (new `results/run10/`); a workflow caller named `415c run 10 viability map`.

## Stages and session budget
- S1: the design and predictions, ruled by the author. Checkpoint: pushed.
- S2: `[dry]`, then `[run]`. Checkpoint: report pushed.

## Acceptance criteria
Every arm has its prediction scored in the report; the map names where the model's conclusions hold and where they fail.

## Checks to run
`standard-checks`; the dry run; the full run on Actions.

## Out of scope
Papers; political and practical implementation.

## Open questions
None open on axes (ruled 2026-12-15); the threshold indexation switch needs a lever if none exists (check `threshold.py` first).

## Implementation notes
Progress and change reports: `project/progress/415c.md` (the agent's file, 407c).

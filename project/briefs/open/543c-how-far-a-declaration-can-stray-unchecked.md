# 543: How far can a declaration stray before it is checked, and what is that worth?

- **Status:** hold; S1 to S1d done and reported; S2 starts once 554c and 557c are merged
- **Agent:** 4
- **Needs:** none
- **Length:** 2
- **Asks:** rule on the boundary and the model change at the end of S1
- **Author/date:** K. Ogata with the guru, 2026-12-28
- **Depends on:** none for S1; 508c and 534c merged for S2
- **Read:** legacy VAL §10 to §12 and VAL.A §A.6, GOV §6.1 and GOV.B §G (`papers/legacy/5_*`, `5a_*`, `7_*`, `7b_*`; read only); `project/WDT.md` 4.6, 4.7, 10.1, 10.2; `model/model_v3/core/declare.py`; `core/kernel.py` (`declare`); `results/428c-declaration-thorough/report.md`; `results/512c-declaration-test/`; `I-D14b` in `data/input-register/inputs.json`

## Goal
Find the envelope: how far a holder can declare from the true value without tripping a check that targets statistical outliers, and how much they gain inside it.

## Decisions (author, 2026-12-28)
- Expect the sensitive range to be near a ratio of 1 (about ±10% is taken to be moderately tax neutral for payers: a hypothesis to test). Extremes are still wanted.
- The chance of a check rises with how far off the declaration is. It is the three bodies' unanimous call, not a statistical test against other holders (replaces the first draft's 1 to 3 standard deviations).
- Coarse first, then finer where it matters.

## Design
1. **The check (`WDT.md` 4.7; legacy VAL §11.3, GOV.B §G).** One body flags a declaration as an outlier and takes no further part; the other two, not told of the flag, each estimate the asset blind; the auction is called only if both gaps also exceed the trigger in the same direction. They name no correct figure. With one trigger margin `m` for all three and errors `e` of spread σ (log of estimate over true value), d = ln(true / declared): the chance of an "under-declared" call is Φ((d − m)/σ)³ for independent errors, and of an "over-declared" call Φ((−d − m)/σ)³. At m = σ: about 0.8% of honest holders are called (both directions); 12.5% of those off by σ, 60% by 2σ, 93% by 3σ. A first look by only one body, or a different flagging margin, changes the first factor: show it.
2. **σ, m and independence.** Source σ by asset type (property, private company, chattels, others) with citations; where there is no source, carry a range and say so. m at 0, σ, 2σ and 3σ (at m = 0 a quarter of honest holders are called), central 2σ: the guru's reading of the author's aim that the auction be rare and a mild over-declaration have a vanishingly small chance of one. At 2σ: honest about 0.002%, off by σ 0.4%, by 2σ 12.5%, by 3σ 60%. Errors that the bodies share (same data, same method) raise both false calls and misses: correlation 0, 0.3 and 0.6. Also the share of declarations the bodies can look at.
3. **The auction.** Third parties bid; the owner does not, and may keep the asset at the highest bid; no bid means zero; a lower price moves the basis down with no refund; the taxpayer pays a fixed cost-recovery fee (count it in the expected gain). A lower price on an honest holder called in error stands (author). Central case: the price is the true value. Variants: a thin market, and bidders deterred by their own cost of study against an owner who can match. Bids below the declared value are valid (author; `WDT.md` 4.7).
4. **Gain.** One holder, computed exactly on the study schedule, area and end-point, redeclaring every five years and once at entry. Ratios 0.90 to 1.10 in steps of 0.025, then 0.5, 0.8, 1.2, 1.5, 2, 5, 10; refine where the gain or the flag share changes fast. Test VAL.A §A.6's prediction (tolerated from about 0.8 to 1.5; a mild lean to 1.1) on today's schedule. Several sizes of wealth and paths of true value, including a large rise and a fall. Gain in present value against honest declaration, and after the expected cost of being checked.
5. **The envelope.** There is no hard edge: for each σ, m and correlation, the chance of a call and the expected gain after it, along the ratio; the misstatement with the largest expected gain in each direction, and the share of honest holders called. What repeating it at every declaration does, including when the bodies judge the figure and not the step.
6. **Model (S2, after the author rules).** A lever, off by default: the check chance follows point 1 from the declared/true ratio. The household model has no spread between assets of a class, so σ and m are its inputs. Run only the ratios near a boundary, both rules, central scenarios, paired with 508c's cells.

## Touches
`results/543c-declaration-envelope/`, a workflow named `543c-*`, `project/progress/543c.md`, `project/brief-suggestions.md`. S2 only: `core/declare.py`, `core/kernel.py`, `levers.json`, `lever_smoke/`, `tests/model/model_v3/`, `model-specs/lever-register.md`.

## Stages and session budget
- S1: points 1 to 5. No change under `model/`. Report, push, stop for the author.
- S2: point 6, pull request.

## Acceptance criteria
A table per asset type: σ, m, correlation; the best misstatement up and down, its chance of a call and expected gain; share of honest holders called. Every σ is sourced or marked as assumed. Ratio 1 gives zero gain. The hand figures of `WDT.md` 10.2 reproduce.

## Checks to run
The driver's smallest case; `check_agent_docs.py`; `standard-checks` on the pull request.

## Out of scope
508c's declaration cells and runs; penalties and detection by any other route; a change to the design or to `WDT.md`.

## Open questions
Whether 2σ stays the central margin, and which correlation is central (end of S1).

## For S2 (author and guru, 2026-12-29)
- On Route D, the chance of a look rises with the time since the last declaration or reset (author). Keep it apart from the chance that a look calls the auction. A held figure is judged against today's predicted value (author; replaces "as a variant only" of S1's ruling: it is now central). Rotation among bodies means fresh errors at each look is the central case; keep "one draw for life" as the variant for errors the bodies share. Report how often an honest holder of an old figure is called.
- Beside the six hand paths, price the holder on the study's simulated paths: expected gain, the share of paths where the ratio beats honesty, and the bad-case loss (guru). Repeat looks at one asset may share errors (the "one draw for life" variant).
- Two holders (author): (a) declares once: the entry figure checked at m = 1σ, then held, with looks more likely as it ages; (b) redeclares every five years, at ratio 1 or otherwise. The entry margin of 1σ applies to both, as the same event (guru); later looks stay at 2σ (guru). Every entry figure is looked at. Report the share of honest holders called at entry.

## S1b (author, 2026-12-29; ready now, needs nothing from 508c or 534c)
On `code/543c-declaration-envelope`, after merging `main`. No change under `model/`. Extend `ext.py` and `report-ext.md`:
1. Report the first-body flag rate apart from the auction rate, along the ratio, at entry and later, and the valuations made per asset (one per look, two more per flag), at entry and over the holding.
2. A variant where a holder who redeclares keeps misstating at the same ratio after an auction, beside the present "truthful after any call" (which stays as the other case).
3. Say that a later entrant's figure (foreign wealth, crossing the threshold) is priced as the opening one, on the assumption that it too starts untaxed; no new run.
4. Name as limits: looks by age stand in for a priority queue with limited capacity; no dispute or appeal route is modelled, so a false call's cost is not the taxpayer's final cost; declaring low to stay under the threshold is not priced (`WDT.md` 11.4).

The look rate (2% a year of age; 1% and 5% beside it) is confirmed (author). Correlation 0.3 is provisional: keep 0 and 0.6.

## Released 2026-12-29: order and conflicts (author, with the guru)

- S1b needs nothing and takes few runners.
- S2 changes `core/declare.py`, `core/kernel.py` and `levers.json`, which 534c (item 3), 536c and 514c also change. Start it after 534c is merged; if 536c or 514c is open, merge `main` again after each.

## S1c (author, 2026-12-29; ready now)
On `code/543c-declaration-envelope`. No change under `model/`. Rerun `ext.py` with 545r's values as the central case, and report the change against S1b:

| sigma (low, central, high) | now | was (keep as comparison cases) |
|---|---|---|
| property | 0.07, 0.10, 0.17 | 0.07, 0.10, 0.15 |
| private company | 0.22, 0.30, 0.50 | 0.25, 0.45, 0.60 |
| chattels and art | 0.20, 0.40, 0.50 | 0.20, 0.30, 0.40 |
| other | 0.20, 0.35, 0.50 | unchanged |

Correlation 0.3 central, with 0, 0.6 and a stress case of 0.8. The values are judgement from proxies, not measurements (`results/545r-valuer-error/report.md`): say so. The margin scales with sigma, so the honest entry call rate does not move with it.

## S1d (author, 2026-12-29; ready now): the state's side
On `code/543c-declaration-envelope`, central values of S1c. No change under `model/`. The published `gain` is the holder's and mixes tax with fees; report the state's result apart.
1. **Fee rule** (`WDT.md` 4.7): the state pays a call's fee when the price is within the triggering margin of the declared value (|ln(price / declared)| at most m x sigma; m = 1 at entry, 2 later), else the owner. The holder's gains move with it: give them before and after.
2. Per asset type, holder, ratio and path set, at present value: tax collected, refunds paid, **net tax** (the two apart, not only their difference), fees borne by the state, and the state's net position (net tax less those fees; an owner-paid fee is cost recovery and nets to nothing).
3. Each against ratio 1 for the same holder, path by path and draw by draw: mean, 5th and 95th percentile, share of paths where the state gains. Positive means the state is better off.
4. **Ratio 1 as well, in levels:** what the state gets from an honest holder who declares once against one who redeclares.
5. At three discount rates: 4.74% (the fund's central return), 1.75% (the state's borrowing) and none. Ratios and draws stay the same.
6. **Valuation work** is not priced. Report the number of valuations per asset for each case and the cost per valuation at which declaring once and redeclaring change places for the state.
7. No system-wide total: these are single assets under chosen ratios, with no mix of behaviour.

Lead the report with a short table at the holder's best ratio of S1c.

## Wording (author, 2026-12-29)
A held figure that has drifted from today's value is a misdeclaration, however honest when made. From the next stage, report calls on it as stale figures, apart from calls on a figure that was accurate when judged.

## Added (guru, 2026-12-30)
Baseline for runs: 508c's new arms plus 554c's two lien levers, once 554c is merged. Refunds do not yet reduce the pension lien in every case (`results/552c-rules-against-code/report.md`), which moves long-run receipts. If the author has not switched the defaults by then, set the levers in the driver.

## Added (guru, 2026-12-31): what the finished briefs change
- 534c, 536c and 514c are merged. S2 shares `core/kernel.py` with 554c and 557c: merge `main` after both.
- The author accepts declaring high at entry at S1d's sizes (`WDT.md` 10.2): S2 measures it and proposes no remedy.
- 508c's declaration cells hold one ratio at entry and for life, heirs included (OA-20261230-02). In S2 run entry only, later only and both, using `declaration` `open` and `persist`, so the gain can be placed.
- 555c covers single holders' timing with the checks: do not repeat it.

## Added (guru, 2026-12-31): from the results in since
- 555c (single holders, with checks): the gain from a low figure comes after entry, not at entry; strategies needing no foresight gain little in present value. S2 measures the fund-level effect and does not repeat the timing grid (`results/555c-timing/report.md`).

---
id: OA-20261205-02
type: discussion
question: What do the latest council results and ready briefs imply for the current WDT headline results and research priorities?
in-reply-to: none
supersedes: none
repo-commit: 3c5f75fa
sources: `project/STATUS.md` (2026-12-05); `results/268c-council-scenario/report.md` and `tables.md`; `results/267c-tolerant-zone/274c-comparison.md` and commit 8ae20275; 277c and 278c brief text in commit 3791548c; `results/266c-retirement-order/report.md`; `project/decisions.md`
verified: read-only
confidence: high
status: new
---

## Answer

The current headline is **conditional viability, not demonstrated sustainability**. The combined council scenario (268c) finds a route to the 75% political-success screening line in the base case at both growth settings, with very low fund failure. But the 1.1% case only just clears the line, adverse scenarios mostly fall below it, and the result relies heavily on a 2.82%-of-GDP corporate levy that is held exogenously and has no incidence in the model. The 2.1% case replaces the six taxes much faster, but its adverse-scenario performance is particularly poor. The long-run fund accumulation is not a forecast: rate trimming and re-entry were excluded.

The two new briefs are well chosen. 277c isolates a major confound in the retirement-order comparison. 278c investigates a potentially more fundamental reproducibility issue: the same household path changes when other paths are placed in its batch. I would treat 278c as a priority integrity check before relying on fine-grained household-arm distributions.

## Current headline results

### 1. Combined council route (268c; reported)

- Situation (a), 1.1% net-financial-and-pension growth: success **75.7% (95% interval 74.8–76.5)** at x=23.7; fund failure **0.2%**. The 75% line is only narrowly cleared.
- Situation (b), 2.1% all-class growth: success **79.7% (78.9–80.5)** at x=49.4; fund failure **0.0%**.
- Six taxes replaced: median **39 years** in (a), **21 years** in (b). Nine taxes: median **84** and **42 years** respectively; 46% of (a) paths do not reach all nine within 100 years, against 4% in (b).
- The council improves materially on the passive baseline at the same pace: 75.7% against 43.0% in (a), and 79.7% against 63.7% in (b).
- Robustness is not established. In (a), adverse scenarios A1/A2/A4 yield 70.0%, 59.4% and 57.8%; A3 yields 88.3%. In (b), A1/A2/A3/A4 yield 18.5%, 47.1%, 17.6% and 45.4%. Thus neither setting clears 75% across the adverse set.

### 2. What carries the council result (268c; reported)

The corporate levy is the largest single lever in situation (a): removing the held 2.82%-of-GDP levy reduces base success from 76.4% to 44.1% on the 1,000-path lever comparison and raises fund failure to 59.7%. In (b), removing it reduces success from 80.7% to 64.6%; G1 removal gives 65.9%. Raising the levy to 4% increases success to 86.4% and 86.6% respectively.

This must be described accurately: 2.82% is a fixed, exogenous model input, not a levy the council has demonstrated it can introduce or collect. The 270c audit says it has no household incidence in the model. It is a powerful conditional assumption, not yet a demonstrated policy mechanism.

### 3. Long-run fund (268c; reported)

The council's median L/L* at year 100 is 10.2 in (a) and 9.5 in (b), but the distributions are wide and some paths exhaust L. Median L in (b) reaches 2,092% of GDP at year 100. The report explicitly warns that this is 90 years of compounding with no rate trim or re-entry valve. Do not headline this as proof that the fund grows indefinitely or as a realistic fund-size forecast. The short/medium transition and the failure tails are more useful current headlines.

### 4. Taxpayer welfare (268c importing 271c; reported)

At the situation-specific median revenue levels, neither flat nor progressive WDT is the cheapest system at any tested price of risk in either situation. CGT with full deferral is cheapest at lower/central prices, and consumption tax becomes cheapest at higher prices. This is a separate welfare comparison, not a test of council solvency; it should qualify claims that WDT is necessarily the least-cost tax for taxpayers.

### 5. Household declaration curve (274c; reported screening comparison)

The household arm now evaluates the Route C declaration line with consumption (I-D14c) and verification hazard (I-D14a); the legacy arm remains the bare line. For S_central, O7's reported mean lower-to-upper edge changes from **0.772–1.253** on the old bare line to **0.828–1.372** on the new household line. For S_low it is 0.595–1.709 to 0.700–2.044; for S_high 0.896–1.129 to 0.890–1.204. OD1's S_central M7c mean at alpha 0.75 and 1.25 changes from -1.02 and 2.18 to 4.42 and -2.92. The report says the new household-arm values belong in the next final run and are not comparable with runs 1–5, which used the bare line. Treat these as updated screening outputs, not yet the official final-run headline.

## Thoughts on the two new briefs

### 277c: correct confound to resolve

The 268c comparison made one-at-a-time retirement look worse than parallel, but phase two was moving about six times faster under the one-tax x convention. 277c correctly compares:
- one-at-a-time with the original faster phase-two pace;
- one-at-a-time with phase two matched to the parallel pound pace;
- parallel at that same pace.

Solving over whole years per phase-one tax, rather than interpolating across a step in x, is also correct. The brief's paired comparisons and scenario set should tell us how much of the apparent retirement-order gap was a phase-two artefact. Its explicit decision to map both pace settings without choosing one is appropriate.

### 278c: potentially more serious than an ordinary model sensitivity

The 268c check found that the same path in batches of 100 and 200 differed in later receipts (year 100: 687 against 709% of GDP) and refunds (40% difference in one year), despite identical success, failure, replacement and years in the 200-path comparison. The brief correctly asks for the first differing year, array and operation, and distinguishes a logic dependency on other paths from tiny initial numerical differences amplified later.

This is not just a question of presentation. If batch composition changes a path's economic trajectory, then p10/p90 and other per-path distributions may depend on runner chunking, parallelisation or workflow configuration. If the first difference is rounding-level and later chaos amplifies it, the outputs may still be numerically sensitive even if the logic is not wrong. Either outcome needs to be documented before treating path-level tails as stable.

## Suggested current headline wording

A defensible short description would be:

> In the current household-arm model, a proactive council can find a base-case route to the 75% replacement-success screening line in both tested growth settings, with low fund failure. The route is not robust to the adverse scenarios tested and relies materially on an exogenous corporate-levy assumption. The 1.1% case is particularly marginal; the 2.1% case replaces the six taxes faster but has severe adverse-scenario failures. Long-run fund accumulation is highly path-dependent and has not yet been tested with rate trimming or re-entry. Taxpayer-welfare comparisons do not establish WDT as the lowest-cost system once the state's exposure to asset risk is priced.

## What I could not check

- I read the main-branch reports and brief text, but did not independently reproduce the study runs or inspect every raw artifact.
- 277c and 278c are ready/underway research briefs, not completed findings. Their outcomes are not yet available in the current status.
- The 268c council result uses 10,000 paths for headline scenario success, but some lever-removal comparisons use 1,000 paths and are not paired intervals.
- The 274c comparison is a 10,000-path screening comparison on the 217c paths; the new household-arm values have not yet been incorporated into the next official final run.
- The first official household-arm run remains pending the 135c, 138c and 139c loose ends and the 057c final run, per `project/STATUS.md`.

## Suggested next step

Finish 277c and 278c before deciding whether the retirement-order result should change the model interpretation or whether the household-arm tail outputs are stable. Then complete the remaining pre-final-run items and run 057c final; keep the council result labelled conditional until the corporate levy has a modelled incidence/implementation path and the adverse scenarios are addressed.

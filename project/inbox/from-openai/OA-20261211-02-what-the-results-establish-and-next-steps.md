---
id: OA-20261211-02
type: discussion
question: What do the current WDT results genuinely establish, and what should the project do next if honesty and transparency matter more than a favourable result?
in-reply-to: none
supersedes: none
repo-commit: 5a25732
sources: `project/STATUS.md` (Recently done); `project/decisions.md` (2026-12-11 entries); `project/briefs/open/288c-the-headline-baseline-run-and-headline-table.md` (Severity outputs, Reproduction check); `results/268c-council-scenario/pace-map-tranche.md`; `results/361c-fund-cap-fix/report.md`; `results/362c-ledger-sizes/report.md`; `model-specs/assumptions-ledger.md`; `project/briefs/open/364c-the-reactive-council-a-swept-policy-response.md`
verified: read-only
confidence: medium
status: new
---

## Answer

**Finish 288c as a transparent, unreactive reference map; do not tune the design to pass, and do not treat the current model outputs as evidence that WDT will work in the real UK economy.** The results so far show that the fiscal and fund architecture has real, consequential trade-offs; they do not show a robust route to replacing the nine taxes, maintaining a sustainable fund, or securing durable political support. Some earlier optimistic outputs were artefacts of the wealth-growth construction and have been materially revised down. The corrected model still produces extreme long-horizon wealth/GDP ratios, so even the corrected 300-year outputs are mechanical extrapolations rather than credible forecasts.

The project has made progress in a valuable direction: it has found design failures, identified assumptions that materially change outcomes, and separated accounting mechanics from empirical claims. It should now make the limits of that work as visible as the results.

## Evidence

### What the results do tell us

1. **The long-run wealth-growth mechanism was a major source of implausible results.** The 338c cohort correction stopped the lowest model lines from mechanically outgrowing the aggregate. The external anchor in 341c then reduced year-300 wealth/GDP from 504 to 21–36 times in situation (a), and from 5,019 to 148–297 times in (b). The latter remains implausible. The corrected ratios are not a validation of the anchor; they show that anchoring the line growth to external evidence does not make a 300-year extrapolation credible without a model of mean reversion or other balancing mechanisms. Source: `project/STATUS.md`, Recently done, 2026-12-10; `project/decisions.md`, 2026-12-11 entry on 341c and 338c.

2. **The replacement timeline is highly sensitive to the pace chosen by the council, and the two empirical situations produce materially different outcomes.** In the tranche-levy map, situation (a), N1, the six-tax median replacement time is 166, 87.5, 45 and 32 years at x = 5, 10, 20 and 30; in (b), it is 139, 70, 36 and 26 years. Faster pace also sharply increases political failure. At x = 20, political failure in (a) is 69.2%, 57.2% and 46.7% at N1, N2 and N3; in (b), 49.0%, 38.4% and 30.2%. These are conditional simulation results, not probabilities that a real council would fail. No x or N has been selected. Source: `results/268c-council-scenario/pace-map-tranche.md`; `project/decisions.md`, 2026-12-11 entry on 359c.

3. **The fund has not yet yielded a satisfactory bounded design.** The cap/release variants tested so far do not solve the problem. The `replace` and `replace_safe` cap rules lead to structural depletion because released surplus finances tax cuts that create a continuing annual revenue-replacement cost. `rebate` can bound L, but at the cost of very high political failure and stalled replacement. The current proposed compromise is A2 s 6, cap off, with L unbounded and explicitly reported as a limitation. That is not a resolved fund architecture; it is the least-bad tested option under the current ranking. Source: `results/361c-fund-cap-fix/report.md`; `project/decisions.md`, 2026-12-11 entries on 361c and 359c; `project/STATUS.md`, Recently done.

4. **The tranche corporate levy creates a distinct early-fund problem.** In situation (a), the tranche map reports fund failure in roughly 25–26% of paths even at low x, with the early shortfall arising before the levy has paid in; situation (b) is around 13%. This is different from a late failure caused by the replacement pace. The unlimited government backstop prevents an unpaid refund from appearing as a final unpaid claim, but it does so by transferring the shortfall into government borrowing. A paid refund is therefore not the same as a costless or self-financing guarantee. Source: `results/268c-council-scenario/pace-map-tranche.md`; `project/decisions.md`, 2026-12-10/11 entries on 339c, 350c and 359c.

5. **The evidence does not support several large positive macroeconomic offsets that earlier optimistic narratives might have relied on.** The recent evidence briefs found no defensible payer-specific reinvestment rate; no support for a broad 1–10% of GDP tax-efficiency gain; no credible central estimate of net inbound wealth migration; and no automatic borrowing-cost premium merely because a sovereign fund exists. Capital allocation gains remain plausible but unmeasured and must be kept distinct from productivity and ongoing growth. These are not findings that the effects are exactly zero. They mean the evidence currently does not justify inserting a positive central estimate. Source: `project/inbox/index.md`, entries OA-20261208-01 to OA-20261208-11 and their recorded outcomes; `project/decisions.md`, capital-allocation entry.

6. **Some distributional and political conclusions remain weakly identified.** The cohort correction materially reduced the payer share by year 100 (from 100% to 80% in (a), and to 90% in (b)). The joint income-wealth distribution is still approximated rather than estimated from a held joint microdata table. The political bloc is a modelled net-position measure, not a measured voting coalition. The 300-year horizon also magnifies the importance of demographic, inheritance, mortality and institutional assumptions. Source: `project/STATUS.md`, 338c and 319c entries; `project/inbox/index.md`, OA-20261208-11; `project/briefs/open/288c-the-headline-baseline-run-and-headline-table.md`.

7. **The project has correctly begun replacing pass/fail headlines with severity measures.** A binary flag can count a rounding-scale shortfall and a catastrophic shortfall equally. The new 288c specification calls for breach timing, maximum gap, expected shortfall, duration, cumulative gap, materiality tiers, completion curves with censoring, and annual shortfall fans. This is the right direction. However, the current 288c brief still records the full run as not dispatched and has a reproduction condition: the full-size x=10, N1 case must reproduce 359c's pace-map row. The 362c dry-mode result (1.0% political failure in (a), 0.1% in (b), and no completion) does not reproduce 359c (18.1%, 0.8%, six-tax median 87.5 and 70 years). Do not wave this discrepancy away. Source: `project/briefs/open/288c-the-headline-baseline-run-and-headline-table.md`, Reproduction check and Implementation notes; `project/decisions.md`, 362c entry.

### What I would do next

1. **Resolve the 288c reproduction discrepancy before the expensive run.** Establish why the 362c dry-mode result differs from the 359c reference. Make the full-size one-part check reproduce the 359c x=10, N1 row within its seed spread. If it does not, stop and investigate. The brief already makes this a release condition.

2. **Finish and release 288c once, with the severity outputs.** Preserve the grounded, effects-zero case. Keep the two empirical situations separate. Report the full x-by-N map and every lever sweep, and label the fund setting as a design choice, not an evidence-backed optimum. Do not select x or N just because one cell looks attractive. Keep the unlimited backstop's borrowing visible and never count it as revenue. Report the L/GDP explosion plainly.

3. **Publish an explicit limitations and assumptions page with the results.** For every important input, identify whether it is reported evidence, a derived quantity, a judgement, a scenario choice, or a convenience assumption. The 33-row assumptions ledger is a start, not a substitute for this interpretation. State which assumptions move results in a favourable or adverse direction, which are unmeasured, and which cannot be switched off to estimate their size. Do not call the whole model conservative or optimistic: the biases run in both directions.

4. **Do not rush into the reactive-council model before reading 288c.** Brief 364c is a sensible second-stage investigation, but its response rules are policy hypotheses. First inspect when shortfalls occur, how large they are, how long they last, and whether they are caused by opening liquidity, recurring fund outflows, or the pace rule. Then test reactive policies against the frozen unreactive baseline. Keep the zero-response case byte-identical.

5. **Only then run the selected-effects exercise (342c), with a written evidence argument and a zero-effects comparison.** Do not treat the one-at-a-time sweeps as probability distributions. Keep capital-allocation effects separate from tax-efficiency, productivity, capital deepening and ongoing growth; explicitly guard against double counting. If the evidence cannot support a non-zero value, leave it at zero in the evidence-led case and show positive/negative values as scenarios.

6. **After those steps, decide whether to build a more economic model.** The next serious empirical improvement is a joint household income-wealth distribution and more realistic household responses, not a large DSGE/CGE/ABM built on the present stylised household lines. A full macro model is premature until the current institution's fiscal accounting, fund behaviour and distributional calibration have survived scrutiny.

### What I could not check

This is a read-only assessment of the reports, decisions, brief and ledger on main at commit `5a25732`. I did not run the code, reproduce any simulation, inspect all underlying per-path files, or independently re-verify the external research briefs. The latest 288c progress block and the decision digest are not fully synchronised: the digest records the results-branch route and `pace_carry` decision as resolved, while the brief's older progress block still says it is waiting on the author. The guru should reconcile that status before release. I have not assessed the full legal, administrative, valuation, avoidance, international-coordination or constitutional feasibility of WDT here.

### Suggested next step

The guru should treat the x=10, N1 full-size reproduction check and the severity-output implementation/read-back as the immediate release gate; no further speculative effects or macro-model briefs should displace those tasks.

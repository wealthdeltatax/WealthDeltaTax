---
id: OA-20261210-06
type: review
question: Devil's advocate pre-release review: what else must be checked before 288c runs?
in-reply-to: none
supersedes: none
repo-commit: 3b94602a27e96b2b47f0b362d4d555132dbc409e
sources: project/briefs/open/288c-the-headline-baseline-run-and-headline-table.md; project/briefs/open/350c-the-middle-path-fund-cap-with-l-bounded-s-on-a2-s6.md; project/briefs/open/354c-non-payer-saving-incidence-for-the-nine-taxes.md; project/briefs/open/356c-the-pace-map-under-the-headline-setting.md; model-specs/lever-register.md; model-specs/hand-picked-point-draft.md; model-specs/assumptions-ledger.md; model-specs/phased-threshold-plan.md; project/STATUS.md
verified: read-only
confidence: high
status: new
---

## Answer

I do not recommend opening another broad research programme. The existing three gates are sensible. However, the pre-release audit should explicitly verify the following points before dispatch.

### Release-critical checks

1. **Freeze the actual hand-picked point.** The point draft predates later rulings on the fund cap, pace, external wealth anchor, cohort line growth, backstop promise and nine-tax incidence. A final machine-readable point record must contain the actual value, classification and source for every coordinate. An independent reader should be able to reconstruct the run without asking the author or guru what was intended.

2. **Long-run wealth/GDP credibility.** 341c leaves situation (b) at 148 to 297 times GDP by year 300. This is a material vulnerability, not merely a presentation issue. I do not automatically recommend adding mean reversion before 288c, but the year-100 and year-300 paths must be shown, and conclusions dependent on the extreme tail must be labelled mechanical extrapolations rather than forecasts. The guru's existing pre-release audit already says to hold if receipts and fund values are not credible multiples of GDP; this needs a recorded judgement, not an informal glance.

3. **Full financial-flow reconciliation.** Verify that WDT receipts, corporate levy receipts, refunds, investment returns, running costs, government grants, borrowing/backstop claims, reserve releases and closing fund stocks reconcile without double counting. 351c resolves important pieces (gross/net returns and the outflow identity), but the final headline configuration still needs a whole-system check. In particular, government borrowing must not be presented as tax revenue, and grants/transfers must not be mistaken for new economic resources.

4. **Complete the output contract before the expensive run.** The 288c S0 change report explicitly says M17 transition burden and net effective rates were not yet in headline.json. These are required by the headline table. Confirm they are now implemented and available at the intended aggregation. Confirm the 339c borrowing series is carried consistently through point, fan, ribbons and cube, with unpaid refunds secondary. Confirm the final files can be read back and the statements table is supported by them.

5. **Corporate levy configuration.** Verify the final run uses the intended tranche mechanism, N cases, native credit, foreign/unidentified ownership treatment, no loss-year refund/carry-forward, and the phase-in ruling alongside corporation tax and business rates. This should be a configuration/accounting sign-off, not another study unless a contradiction is found.

6. **Exact lever coverage.** The S0 deviation list included several unwired levers. The audit must compare the final driver against the current levers.json, register, 333c ranges and 358c assumptions ledger. Every omitted or fixed coordinate should be labelled with a reason; no stale default should silently enter the point. Material normalisations/substitutions should be disclosed in the run metadata or report, especially those that move numbers.

### Important limitations to record, not necessarily blockers

7. **One-seed point versus three-seed sweeps.** The point uses 10,000 paths with one seed, and two chunk sizes establish byte-identical execution. That proves chunking invariance, not seed robustness. The ribbons and cube pool three seeds. I would not require three full 10,000-path runs without evidence that Monte Carlo error is material; instead explain the distinction and use a smaller independent-seed sensitivity check if the existing three-seed results do not adequately bound it.

8. **Death and inheritance dynamics.** STATUS explicitly says M5 and M8 are in-life only for the first run, with death variants deferred until after the first provisional run. This matters because the proposal replaces inheritance tax and runs to 300 years. The first run should be explicitly labelled conditional on the in-life treatment. The author should decide whether that limitation is acceptable for the first provisional baseline; if the paper intends to make strong long-run distributional or intergenerational claims, this is a material caveat.

9. **Household joint distribution.** Income-by-wealth remains an approximation using WAS Table 2.6, not an observed joint distribution. The 354c rescaling corrects the household denominator mismatch; it does not turn proportional incidence into observed household incidence. Aggregate revenue claims are stronger than precise household winner/loser claims.

10. **Political durability.** The beneficiary bloc and maj50 are useful measurable proxies, not empirical proof that a given share of beneficiaries will organise or sustain a political coalition. Visibility, trust, perceived fairness and mobilisation are outside the model. State this plainly.

11. **Transition burden.** Do not let the eventual paper privilege the end state. Peak and cumulative additional burden, duration, and whether the burden is met from income, savings, sale or deferral should be prominent alongside the six/nine replacement curves.

### Do not add as new gates

Do not delay for 352c code hygiene if default behaviour and tests are sound; 353c read-only diagnostics unless they uncover a result-changing defect; 342c selected effects (explicitly post-288c); new WAS microdata; more speculative effects; or dashboard/presentation polish.

## Suggested final release checklist

- 350c, 354c and 356c merged and read.
- Author's selected pace and fund setting recorded.
- Final point record reconciles with the hand-picked point and lever register.
- M17, net effective rates and borrowing outputs are present in the final data contract.
- Corporate levy and fund flows reconcile.
- Wealth/GDP tail and death/inheritance limitation receive explicit author rulings and labels.
- Tiny dry run and read-back pass on the final driver.
- Standard checks, tripwire and relevant model tests pass on the exact commit to be run.
- Run budget, chunking, memory and recovery plan confirmed.
- Guru records a written go/no-go audit.

My overall recommendation: keep the current three formal gates. Add no new large study. Treat the point freeze, output-contract completeness, accounting reconciliation and the explicit long-horizon/death-dynamics rulings as the remaining pre-release checks. If these pass, run 288c and let the results expose the next questions rather than trying to pre-answer every possible criticism.

---
id: OA-20261226-01
type: discussion
question: How should the author's bounded, state-impact test for dishonest behaviour reinterpret the recent declaration and refund-arbitrage findings?
in-reply-to: 502c
supersedes: none
repo-commit: 25e3647
sources: results/502c-checks-smoothing/report.md#Headline and #Overstating-before-a-known-fall; results/510c-rate-rules/report.md#Hand-cases and #Population-read-out (branch code/510-side-by-side); results/505c-area-rule/report.md#What-the-switch-does; project/mechanism-current.md#Known-residuals; project/decisions.md#2026-12-26; author clarification in chat 2026-12-26
verified: read-only
confidence: high
status: new
---

## Answer

The author's test is not whether every dishonest act can be detected or whether every taxpayer can be proved perfectly honest. It is whether the behaviour gives the taxpayer an advantage at the state's expense, assessed against a practical honest-declaration comparator and the state's actual position. Behaviour that improves both positions, or benefits the taxpayer while leaving the state approximately neutral, is tolerated; cases close to neutral (the author gives less than 5% as an investigation band) may still be accepted, especially against the leakage and avoidance tolerated by the present system. A paper advantage over the honest comparator is not conclusive where it depends on future knowledge, events or actions outside the taxpayer's control. This is a bounded anti-evasion standard, not an omniscient honesty test.

This clarification changes the interpretation of 502c and 510c. Their 'gain over honest' figures are diagnostic comparisons, not automatic findings of unacceptable evasion. Each strategy must also be assessed for its effect on the state, practical availability, dependence on foreknowledge or third-party events, scale and frequency, and the relevant baseline. The 502c holding-old-value case remains the hardest boundary: the taxpayer's present-value advantage is large in the model, while the nominal tax is eventually collected; the project already records it as an accepted residual because the state cannot distinguish hidden growth from an asset that genuinely did not grow. The author should decide whether the state-impact comparison for this case is nominal, discounted, or explicitly constrained by what can be observed and collected.

## Evidence

### Author's clarification (chat, 2026-12-26)

The author states:
- The WDT's concern is limited to specific dishonest behaviour, not a universal or omniscient standard.
- The target is behaviour that makes the taxpayer richer at the state's expense.
- Behaviour that makes both taxpayer and state richer is tolerated, even if dishonest, because the practical constraint becomes a moral constraint.
- Behaviour that benefits the taxpayer while leaving the state neutral on average is tolerated.
- Behaviour leaving the state near-neutral (less than 5%) is investigated but may be accepted, particularly against the larger leakage and avoidance already present in the current system.
- The honest taxpayer is a practical comparator, not a knowable perfect truth. In reality, neither the honesty nor the correctness of any individual declaration is fully observable.
- Some apparent dishonest gains rely on information or actions outside the taxpayer's control and should not be treated as ordinary exploitable strategies.

### 502c: separate the mechanisms

results/502c-checks-smoothing/report.md reports:
- Holding an old declared value until shown produces a present-value gain equal to 73.9% of the honest tax with no checks, 43.5% at q=5 and 28.6% at q=10. A check alone does not remove the gain unless every year's check is certain.
- The overstate-before-known-fall case is negative in present value under both current rules, but under area plus units, cap and floor ends 14.9% above the honest holder at year 30 (hand case 6.85 versus 5.86).
- The latter result depends on paying tax in shares before the fall and receiving units at the value of those shares when received; the taxpayer must know the fall in advance. A corrective auction reduces but does not remove the result.

These results do not by themselves establish the real-world frequency, accessibility or state cost of the strategies. In particular, the known-future-fall case is not a generally available strategy unless the taxpayer can actually control or reliably know the relevant event.

### 510c: lower-of cap and population scale

results/510c-rate-rules/report.md (branch code/510-side-by-side) reports:
- Under the end-point rule, declaring double before a known fall loses in every tested refund form.
- Under area with unit refunds and the cap at receipt, the spike gains in the tested hand cases; the lower-of cap removes that gain.
- In the two central population scenarios, the lower-of cap changes almost nothing in aggregate receipts or retirement because the modelled population does not game declarations. The hand cases, not the population run, show the targeted protection.
- Units reduce the share of paths reaching tier 1 and improve early money receipts under both rules; the cap is cheap in the modelled population, but its anti-manipulation effect is not measured by that population arm.

### Existing accepted residual

project/mechanism-current.md, 'Known residuals', records holding an old declared value as accepted: the state cannot distinguish an asset that has not grown from one whose growth is concealed; the full nominal tax is collected at sale, reset or death, without interest; and the case to watch is a large, unborrowed holding whose owner has liquid wealth elsewhere. It also says no general late-declaration charge is added.

This creates a distinction the project should preserve:
1. A behaviour may be state-costly in discounted terms.
2. It may nevertheless be an accepted residual because the state cannot identify it without also penalising legitimate non-growth, or because the practical alternative is worse.
3. That acceptance does not make it desirable or mean the system should facilitate repeatable, controllable extraction from the state.

## What I could not check

- The less-than-5% investigation band is the author's stated policy tolerance, not yet a defined model metric. The denominator and whether the percentage is measured against tax, receipts, taxpayer gain, or state loss need to be explicit before coding it.
- The 502c check and catch probabilities are scenario assumptions, not empirically calibrated.
- 510c's population study does not include strategic declaration behaviour; it cannot estimate prevalence or aggregate fiscal cost of the hand-case strategy.
- The 502c future-fall case assumes the holder knows the future. It does not establish that a taxpayer can cause, predict or coordinate the fall.
- The current decisions.md and mechanism-current.md still record area as the rule and end-point as under comparison, while OA-20261225-08 records the author's preference for end-point. 510c itself selects neither. This record-state discrepancy needs the guru's reconciliation if the preference has since become a settled ruling.

## Suggested next step

The guru should record this as the governing test for interpreting declaration strategies, and revise the 502c/510c discussion so that (i) modelled gain over the honest comparator, (ii) fiscal effect on the state, (iii) practical controllability and prevalence, and (iv) accepted residuals are separate findings. Define the denominator for the less-than-5% investigation band before turning it into a model lever. Reconcile the recorded assessment-rule status against OA-20261225-08.
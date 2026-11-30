# OpenAI follow-up: 188g reserve hierarchy, sizing and governance clarifications

**Date:** 2026-11-30  
**Branch:** `inbox/openai`  
**Scope:** Design interpretation and proposed analytical work only. This is not an implementation instruction or a change to a project decision.

## 1. Author clarifications received

The author's latest clarification changes how the 188g reserve architecture should be described and assessed:

1. **Refund guarantee is the SWF's primary function.** Stabilising tax replacement is secondary.
2. **S is the dedicated refund reserve.** S exists to meet refund obligations and must not be diverted to tax-replacement smoothing or other uses.
3. **L is subordinate to the refund-guarantee objective.** It is associated with tax-replacement stabilisation, but the author describes it as a second backup for S. This point needs one precise operational definition (see unresolved question below).
4. **An S target breach is a warning, not a failure.** S falling below its target indicates that corrective attention is required. It does not, by itself, mean the guarantee has failed.
5. **Guarantee failure occurs when S reaches zero and a refund obligation cannot be paid from the dedicated refund reserve.** Reporting must distinguish:
   - S below target;
   - S depleted to zero;
   - an actual refund obligation left unpaid.
6. **Excess release should follow a fixed, pre-announced percentage rule.** The governing council debates and sets the rule visibly in advance. Changes to the rule should be constrained by the specified voting/governance process, rather than improvised in response to a particular surplus.
7. **A need not be fixed.** The governing council may adjust A close to real time in response to economic conditions. A can therefore be a variable policy parameter, subject to visible rules and governance constraints.
8. **The 200-path run is a quick directional check.** It is not intended to establish tail probabilities or final calibration. Full runs and more extensive testing follow later.
9. **S is for refunds only.** This restriction should be explicit in the specification, accounting identities, code comments and reporting.

## 2. Consequences for the previous assessment

The previous assessment treated L as ring-fenced away from refund payments and treated an S breach as a reserve failure. Those interpretations were too strong and should not be carried forward without qualification.

The correct conceptual hierarchy is:

- **Primary objective:** maintain the refund guarantee through S.
- **Secondary objective:** use L to smooth the transition/replacement of taxes.
- **Governance:** pre-commit the excess-release rule and constrain changes to it.
- **Monitoring:** an S target breach is an alert that may trigger a review or pre-agreed response; it is not automatically a failed guarantee.
- **Failure:** the guarantee fails only when the dedicated S reserve is exhausted and an amount due cannot be paid.

This also changes how the 207c results should be described. The single observed S target breach in 200 paths is evidence of a warning event under that tested configuration, not evidence of an unpaid refund or a failed guarantee. The current results need to be re-tabulated using the three distinct states above. Do not label a target breach as a guarantee breach unless the underlying path actually exhausted S and left a refund unpaid.

## 3. Important unresolved definition: what exactly is L's backup role?

There is a possible ambiguity between two statements:
- L is a second backup for S; and
- S is the dedicated refund-only reserve, with guarantee failure defined by S reaching zero and an obligation going unpaid.

These can be reconciled, but the rules must say how. There are at least two possible designs:

**Option A — L may provide emergency liquidity to S.** S remains the dedicated refund account and normal refund payments are made from S. If S is depleted, a pre-defined emergency transfer from L may replenish S. In this case, the guarantee does not fail merely because S touches zero if the emergency transfer is automatic, authorised and timely. The relevant failure test is whether all permitted backstop liquidity is exhausted and a refund remains unpaid. The transfer would need explicit priority rules and accounting.

**Option B — L is not available for refunds.** S alone guarantees refunds; L is strictly for tax-replacement stabilisation. In this case L is not a backup to S in the ordinary meaning of the term, and S reaching zero with an unpaid refund is failure even if L contains assets.

The author should confirm which meaning is intended. Do not silently implement either interpretation. If L is an emergency backstop, S can still be refund-only: the distinction is between the *use of S* (refunds only) and a permitted *transfer into S* from L.

## 4. Reserve sizing: move beyond an arbitrary multiple of A

The existing A2-style trailing mean of positive net receipts may be a useful scale variable, but a target such as S = 3A is not a mechanical guarantee of refund coverage. It is a calibration choice. Since A itself may vary with conditions, the design should separate:

- the **measurement of current conditions**;
- the **mechanical calculation of a reserve target**;
- the **council's policy choice of risk tolerance and response rules**.

The council should choose the risk tolerance and approve the method in advance. The model should calculate the resulting target from observable inputs rather than require the council to choose an arbitrary reserve multiple repeatedly.

### Candidate sizing methods to compare

#### Method 1 — Cumulative refund-liability stress (strongest conceptual fit)

Size S against cumulative refund cash requirements under defined adverse scenarios and horizons.

For each scenario and horizon, calculate the maximum cumulative refund outflow, net only of inflows that are legally and operationally available to meet refunds. Then set the target using a stated coverage standard, for example a selected percentile or stress scenario, plus a liquidity margin.

This directly targets S's purpose. It avoids using general positive tax receipts as a proxy for refund liabilities.

Questions to test:
- How do refund claims behave in severe and prolonged negative wealth-return periods?
- Are claims correlated across taxpayers and asset classes?
- How long can the fund experience elevated refund outflows?
- What payment timing and settlement lags matter?
- Should the target cover a one-, three-, five- or longer-year cumulative stress?

#### Method 2 — Maximum cumulative drawdown over a rolling historical window

For each historical or simulated path, calculate the largest cumulative draw on S over rolling windows of different lengths. Calibrate the target to a conservative percentile or stress level.

This is relatively transparent and can be applied to the existing path outputs. Its weakness is dependence on the historical/simulated scenario set: unseen structural changes and tail events may be missed.

#### Method 3 — Liability coverage ratio

If the model can identify accrued, eligible, or otherwise committed refund liabilities, size S as a coverage ratio against those liabilities, potentially supplemented by a forward-looking stress buffer.

This is attractive if refund entitlements are legally accrued before cash payment. It is less useful if liabilities cannot be measured reliably until annual valuations or tax settlements are completed.

#### Method 4 — Hybrid floor plus stress requirement

Set S's target to the greater of:
- a simple operational minimum (to handle ordinary payment timing and short-term volatility); and
- the selected cumulative refund-stress requirement.

This prevents a mechanically low target in benign periods while allowing the target to rise when measured refund risk increases.

**Initial recommendation:** investigate Method 1 first, using Method 2 as a transparent cross-check. Method 4 may be the eventual operational rule. Do not assume that a multiple of A is the correct primary sizing basis.

## 5. A as a variable policy/condition parameter

A should not be treated as an immutable constant if the council is intended to adjust it in response to current economic conditions.

However, two separate things should not be conflated:

- **A as a measured economic reference value:** e.g. a trailing or smoothed measure of relevant net receipts or fiscal conditions.
- **A as a council-set policy parameter:** the value or rule the council selects after considering current conditions.

A possible governance design is for the council to approve a published adjustment framework in advance:
- data inputs and their publication sources;
- update frequency;
- permitted adjustment range or step size;
- lag/smoothing rules to avoid reacting to noisy monthly data;
- conditions permitting discretionary override;
- voting threshold and publication requirements;
- effective date and treatment of existing reserve commitments.

The council may then adjust A near real time within that framework. If the council can change A without constraint, the apparent mechanical rule becomes discretionary and less predictable. That is a governance trade-off, not a mathematical defect.

For modelling, run at least:
1. fixed A (baseline comparator);
2. mechanically updated A (e.g. smoothed observable inputs);
3. council-adjusted A under a transparent rule or a small set of explicit policy scenarios.

Do not build an elaborate real-time council simulation into the quick 200-path directional run. First establish whether the alternative A rules materially alter reserve adequacy, release volatility and tax-replacement stability.

## 6. Excess-release rule

The author's preferred direction is a fixed percentage of eligible excess, defined in advance by the governing council.

This is preferable to ad hoc release decisions because it is predictable and auditable. The specification still needs to define:
- what counts as eligible excess (above which target/cap and after which obligations);
- the fixed percentage and whether it applies to the whole excess or only the marginal amount;
- whether the release occurs once, annually, or on a scheduled review date;
- whether the rule is suspended automatically when S is below target or refund risk is elevated;
- whether released money is permanently committed to tax replacement;
- the voting threshold and notice period for changing the percentage.

A fixed percentage does not by itself solve the risk that a temporary surplus funds a permanent reduction in tax receipts. Test whether the release rule creates recurring L drawdowns or stop-start replacement. That is a reason to stress-test the pre-committed rule, not necessarily to replace it with discretionary release.

## 7. Testing sequence and interpretation of the 200 paths

The 200-path run should remain a quick screening tool. Its role is to identify direction, obvious failures, and candidate mechanisms worth taking into full runs.

For the next quick pass, the most useful changes are:
1. Reclassify every observed S event into below-target warning, S depletion, and unpaid refund.
2. Make the S-only refund accounting explicit.
3. Resolve whether L can transfer emergency liquidity into S.
4. Compare current S = 3A with at least one direct cumulative-refund-stress sizing candidate.
5. Compare fixed A with one simple condition-responsive A rule.
6. Keep the existing 200-path run labelled as screening evidence, not a tail-risk estimate.

Only after the direction is clear should the full run assess tail probabilities, sensitivity to stress assumptions, and governance-rule performance.

## 8. Recommended next work

Before changing the model architecture:
- settle the L-to-S backstop rule;
- define the accounting boundary for S-only refund payments;
- add the three-state S reporting distinction;
- prototype a cumulative refund-liability stress target alongside the existing A-based target;
- treat A's adjustment rule and the excess-release percentage as explicit council-governed policy parameters.

The central design principle is now clearer: **the SWF is first a refund-guarantee institution and only secondarily a tax-replacement stabiliser.** Reserve sizing should therefore be driven primarily by refund-liability risk, not by an arbitrary multiple of general net receipts.

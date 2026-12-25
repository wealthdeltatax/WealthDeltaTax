---
id: OA-20261225-01
type: discussion
question: How should Route D resets and Route B liens be represented without confusing valuation declarations, crystallised tax and economic net worth?
in-reply-to: project/inbox/to-openai/20261224-01-deferred-bills-and-spikes.md
supersedes: none
repo-commit: 20d505e
sources: project/briefs/open/500c-deferred-bills-floor-charge-and-route-d.md (Decisions; Design); project/briefs/open/505c-area-rule-against-end-point-rule.md (Decisions); project/inbox/to-openai/20261224-01-deferred-bills-and-spikes.md (author's update); chat clarification 2026-12-25
verified: read-only
confidence: high
status: new
---

# Answer

The 500c description should be corrected conceptually before its mechanics are interpreted: Route D does **not** carry an unpaid WDT bill between ordinary declarations. It carries a last accepted/reset basis. Periodic self-valuations are surveillance inputs and do not crystallise tax. A voluntary soft reset (owner-declared new basis) or voluntary hard reset (auction-based price discovery, with the owner's right to retain the asset) crystallises the delta from the previous reset basis and makes the resulting bill payable immediately. Separately, the pension-gain lien is not a distinct lien architecture: it is a Route B lien applied to a pension, which is non-fungible but comparatively easy to value.

For Route B, the author's instinct that a genuine unpaid lien is an economic liability is defensible. I suggest separating **the WDT assessment base** from **economic net worth / settlement capacity**, rather than imposing a universal rule that WDT liabilities never count as debt. The assessment base should not be reduced by the WDT's own outstanding bill; economic net worth should recognise the enforceable Route B lien. Refunds should offset Route B liens before cash is paid. This is a design hypothesis for the guru to examine, not a ruling.

# Evidence

## 1. Route D: declaration is not crystallisation

The author's 25 December clarification establishes the following sequence:

- The owner self-values the asset every assessment cycle. The declaration may be checked as a statistical outlier, but does not itself create a tax bill.
- The system retains the last accepted basis, not a history of every interim declaration.
- A voluntary soft reset accepts the owner's declared value as the new basis and settles the delta from the last reset.
- A voluntary hard reset uses an auction to establish a new price basis; the owner retains the right to keep the asset, but accepts the auction price and the associated tax consequences.
- The reset bill is due immediately.

Illustration: last reset £10m; interim declarations £100m then £10m; no reset at £100m. At the later reset, the taxable delta is £10m minus £10m = zero. The £100m interim declaration may be a statistical anomaly and may attract valuation-body attention, but it is not itself a crystallised £90m gain or tax avoidance. A compulsory Harberger auction following an outlier investigation is explicitly outside the scope of this particular argument.

If the owner voluntarily resets at £100m, the £90m gain is crystallised and, on the author's illustrative schedule, produces a £60m bill due immediately. If the asset later proves to be worth £10m, a subsequent reset or sale is assessed against the £100m basis and the loss/refund rules apply. Under a compulsory auction, the author's two illustrative outcomes are: a genuine £100m buyer provides proceeds from which the £60m bill can be paid; or a £10m price allows the owner to sell at £10m or retain/rebase at £10m, with no delta from the previous £10m basis. These are author-provided illustrations, not model results.

This corrects the framing in the 24 December conversation note, which treated Route D as carrying a bill that accrued every window and was later reduced by refunds. That framing should not be used for Route D after the author's clarification.

## 2. Route B: the lien is a real liability

The author clarifies that the pension-gain lien is simply a Route B lien. The reason for the lien is liquidity/fungibility: the pension (like a house or other illiquid asset) cannot be partially sold to raise settlement cash, even though its value is assessable. The liability remains owed.

The proposed refund waterfall is:

1. Calculate the refund entitlement.
2. Apply it against outstanding Route B lien balances.
3. Reduce or extinguish those balances.
4. Pay any residual refund in cash or the otherwise applicable refund form.

Example: £100,000 Route B lien and £60,000 refund entitlement leaves a £40,000 lien and no cash refund. This avoids paying cash while retaining an equivalent claim against the same taxpayer. It is an accounting and settlement proposal; its effects on model state and timing need checking.

## 3. Why one net-worth variable may be doing two jobs

The current 500c brief says:

> "An unpaid WDT bill is left out of net worth: counting it causes needless oscillating payments. Other debts stay in. This covers the Route B lien, the Route D balance and the pension-gain lien."

It also asks for a floor so deferred settlement never takes net worth below the threshold, with the remainder written off and recorded.

The author's clarification changes the premise for Route D (there is no deferred balance there) and identifies the pension lien as Route B. It also challenges the blanket exclusion of Route B liens from net worth.

The 505c author decision says:

> "WDT payments and refunds are left out of the change in wealth (as the model does)."

These statements suggest two distinct concepts may need to be explicit:

- **Assessable wealth for WDT calculation:** assets less ordinary debts, but before deducting the taxpayer's own outstanding WDT lien. This prevents a WDT bill from reducing the base used to calculate subsequent WDT liabilities and creating a circular tax-on-tax feedback.
- **Economic net worth for accounting and settlement capacity:** assets less ordinary debts and enforceable unpaid Route B WDT liens. This recognises the genuine liability and can inform any threshold/floor or write-off rule.

On this framing, paying an already-recognised lien does not reduce economic net worth a second time: before payment, assets and the liability are both on the balance sheet; after payment, cash/assets and the liability both fall by the same amount. If the lien was excluded from the economic balance sheet, payment would appear to reduce net worth at the moment of settlement, which is the accounting inconsistency the author identifies.

This two-measure proposal needs care. The threshold floor and the point at which a lien must be written off must be defined against the correct measure. If recognising a lien itself takes economic net worth below the threshold, the model needs an explicit rule for whether the excess lien is immediately extinguished, capped, or only written off at settlement. Do not silently use the assessment base for this solvency question.

## 4. What this means for 500c

The brief's Route D balance and Route D deferral-charge work appear to be based on the earlier interpretation that a bill accrues each window and is settled at sale. That is inconsistent with the author's clarified reset architecture. Route D may still need a separate charge for the time between a voluntary reset and settlement only if the reset bill is not in fact due immediately; the author currently says it is due immediately, so that premise should be revisited rather than assumed.

The Route B lien work remains relevant, including:
- whether and when the lien grows;
- how a loss/refund offsets it;
- what happens on sale, death and horizon;
- whether the lien is recognised in economic net worth but excluded from the WDT assessment base;
- how the threshold floor and write-off interact with the lien.

The integrated marginal-rate proposal is a separate correction to the tax function. It makes a rise and fall across the same basis path symmetric; it does not determine whether an unpaid Route B lien is an accounting liability or how refunds are routed against it.

# What I could not check

- I read the relevant briefs and the author's discussion, but did not inspect the current kernel implementation line by line in this note.
- I did not run the hand cases or determine whether the current model has separate state variables that can represent assessable wealth and economic net worth.
- I did not verify the legal enforceability, priority or insolvency treatment of a Route B lien in any particular jurisdiction.
- The £60m bill is the author's illustrative figure from the reconstructed schedule, not a model output.

# Suggested next step

Revise 500c's scope before interpreting its results: remove the assumed Route D accrued balance and Route D deferral charge unless the author identifies a different post-reset payment deferral; treat the pension-gain lien as Route B; and ask the full agent to compare (a) the current blanket exclusion, (b) Route B lien included in both assessment and economic net worth, and (c) Route B lien excluded from the WDT assessment base but included in economic net worth, with refund-first lien offset and the threshold/write-off rule tested separately. Keep the Route D reset cases in 505c/500c only as tests of the clarified basis-and-crystallisation sequence, not as deferred-bill cases.

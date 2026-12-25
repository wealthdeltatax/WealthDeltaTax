---
id: OA-20261225-08
type: discussion
question: Why does the author now prefer to retain the end-point marginal-rate rule rather than switch to the integrated area rule?
in-reply-to: OA-20261225-07
supersedes: none
repo-commit: 32be4f7
sources: `results/505c-area-rule/report.md` (main, heading "What the switch does" and "For the author"); `project/inbox/from-openai/OA-20261225-07-502c-marginal-rate-position-and-refund-arbitrage.md` (inbox/openai branch; prior discussion)
verified: read-only
confidence: high
status: new
---

## Answer

The author now prefers to retain the **end-point marginal-rate rule**. This is a considered design preference, not a claim that the rule eliminates every possible declaration strategy. The decisive reasons are that it preserves the speed charge, gives taxpayers an incentive to declare regularly, avoids inventing an unknowable historical value path for difficult-to-value Route C assets, and accepts a small number of highly unusual manipulation cases as residual vulnerabilities rather than redesigning the general rule around them.

## Evidence

### 1. The end-point rule makes delayed declaration more expensive

Under the end-point rule, the marginal rate is read at the closing wealth value. If an asset moves from £5m to £15m without interim declarations, the accumulated increase is assessed at the marginal rate applicable at £15m. If the taxpayer declares regularly as the value rises, each increment is assessed at the lower end-point applicable to that smaller step.

The author therefore sees a direct incentive to declare regularly. The rule taxes rapid accumulation proportionately more heavily than the same accumulation declared in smaller increments. He regards this as a useful **speed charge**, not an accidental distortion to be removed.

This is also why the integrated area rule is not a neutral simplification. It averages the marginal rate over the change and removes some of the end-point rule's emphasis on the rate reached at the end of a large increase.

### 2. Route C is designed for assets whose true value is not reliably observable

Route C assets are, by definition, very difficult or potentially impossible to value accurately at each annual assessment. The author rejects the premise that WDT should reconstruct an assumed annual value path for such assets after a later sale or other realisation.

His position is that an unrealised gain which disappears before it can be reliably established is not a gain WDT should retrospectively tax. Nobody could know that the unrealised gain had occurred. For Route C, WDT instead taxes the change in declared value when it is realised or otherwise established. The relevant comparison is with what existing systems can assess, not with a hypothetical series of annual values that neither the owner nor the council could know.

This does not mean that all WDT assets are treated as realisation-tax assets. It is a practical valuation constraint specific to the route for assets where reliable annual market values are unavailable.

### 3. Residual dishonest strategies are accepted as bounded edge cases

The 502c investigation identified cases where dishonest declarations can outperform honest declaration, but the concerning examples depend on unusual sequences and implausibly large overstatement multipliers. The author does not regard these as evidence of a generally superior dishonest strategy.

The distinction he wants retained is between:
- a repeatable, accessible advantage from dishonesty, which would undermine the system and require attention; and
- a niche advantage requiring extreme manipulation and unusual circumstances, which may be an acceptable residual risk.

The author accepts that the latter may exist. The design objective is not to make every conceivable dishonest strategy mathematically impossible, but to avoid creating a clear and broadly exploitable advantage over honest declaration.

### 4. The area-rule investigation was useful, but did not change the preference

The 505c comparison shows that switching to the area rule has material consequences. With rates unchanged, the report finds lower receipts in years 1 to 30, changes in the mix between in-life and death/heir assessments, and a different refund and fund profile. Recalibration could narrow the early-receipt gap, but no single adjustment matches every time window, and the report does not select a recalibration.

These findings are useful evidence about the trade-off, not proof that one rule is universally superior. The author prefers the end-point rule because its speed charge and regular-declaration incentive are valuable design properties.

### 5. The investigations remain worthwhile

The author appreciates the investigations into declaration timing, overstatement, reversals, refunds and the area rule. They have exposed the mechanisms and identified where the rule has edge cases. The conclusion is not that those concerns were mistaken or that further checks are unnecessary. It is that the residual vulnerabilities do not outweigh the benefits the author sees in retaining the end-point rule.

## What I could not check

- This note records the author's stated design preference; it does not independently establish that every Route C valuation or declaration pathway behaves as described.
- The 502c manipulation results are narrow scenario tests, not estimates of how frequently such behaviour would occur in a real population.
- The 505c report compares the area and end-point rules under its stated model assumptions. It does not model behavioural responses to the incentive to declare regularly.
- No new code or model run was performed for this note.

## Suggested next step

The guru should treat the end-point marginal-rate rule as the author's preferred design direction when framing subsequent work. Keep the 502c edge cases visible as known residual risks, and ensure future comparisons distinguish between systematic advantages to dishonest declaration and niche strategies requiring implausible overstatement or unusual event sequences.

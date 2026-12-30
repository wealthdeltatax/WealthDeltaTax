---
id: OA-20261229-02
type: discussion
question: How should the three-body blind valuation process, correlated assessor errors and one-off 1σ entry checks be specified and interpreted?
in-reply-to: none
supersedes: OA-20261229-01
repo-commit: c970db4
sources: `project/WDT.md` §§4.7, 10.1, 12 (main, c970db4); `project/decisions.md` entry 2026-12-29; `project/briefs/open/543c-how-far-a-declaration-can-stray-unchecked.md` (S2 instructions); `results/543c-declaration-envelope/report-ext.md` and `tables-ext.md` (branch `code/543c-declaration-envelope`, commit c63dac0); author clarifications in chat, 2026-12-29
verified: read-only
confidence: high
status: new
---

## Answer

The intended mechanism is a blind, administrator-mediated, three-body process. None of the valuation bodies receives the taxpayer's declared value. Each body independently estimates the asset. The Administrator compares the first sealed estimate with the declaration; only if it crosses the applicable statistical margin does the Administrator commission the other two bodies. Those bodies are not told that a flag has been raised, and receive neither the declaration nor the first estimate. The Administrator compares their estimates separately with the original declaration. A corrective auction proceeds only if **both confirming estimates** exceed the margin in the same direction. The first estimate triggers the second stage but does not itself determine the auction.

The 1σ margin is a one-off entry rule, not the normal recurring threshold. It applies both to the initial bootstrap/startup valuation and to new wealth entering WDT later, including foreign wealth entering the system and wealth becoming subject to WDT when its owner rises above the exemption threshold. The ordinary later Route D checking margin remains 2σ. A false positive at entry is therefore a real possibility, but it is not repeated at every later check; the author expects traditional valuation, accounting and legal dispute procedures to help settle contested cases, particularly during the system's early stages.

The 0.3 correlation used in 543c is a provisional statistical assumption about the relationship between the **errors** of different valuation bodies, not a claim that their valuations are 30% alike. It represents some common-mode error despite institutional independence. It should remain a sensitivity parameter, not be presented as an empirically measured property of the proposed bodies.

This note supersedes the entry-scrutiny interpretation in OA-20261229-01: the author has confirmed that 1σ is deliberately the lower statistical trigger at entry, rather than merely a proxy for more intensive scrutiny or better-quality valuation work.

## Evidence

### 1. Intended sequence and blindness

The current design clarified by the author is:

1. Three independent valuation bodies are assigned assets for review. Selection priority can favour Route D assets whose declarations have gone longest without review.
2. The first body receives the asset information needed to value it, but not the taxpayer's declared value. It independently produces and seals an estimate.
3. The Administrator compares that estimate with the declaration. If the difference exceeds the applicable margin, the Administrator raises a statistical flag and commissions two further estimates.
4. The other two bodies are assigned the asset without being told that it was flagged, and without seeing the declaration, first estimate or flag. They independently estimate it.
5. The Administrator compares each confirming estimate separately with the original declaration. An auction is called only if both estimates exceed the margin in the same direction.

The statistical flag is not a finding of dishonesty, intent or wrongdoing. The selection and valuation process does not attempt to infer whether a declaration was honest. An honest declaration can be flagged and can reach auction. The auction is a price-discovery mechanism, not a verdict about the taxpayer.

The current `WDT.md` §4.7 is a short summary: it says one body “flags a declared value” and the other two estimate independently. That wording should be made more precise in the detailed specification: the first body does not see the declaration or decide to flag it; the Administrator flags only after comparing the sealed estimate with the declaration. The author says GOV.B §G.1 is outdated and it should not be treated as the operative protocol.

### 2. What correlation 0.3 means

In the 543c statistical model, correlation is between the valuation bodies' estimation errors for the same asset. If the true/reference value is (V), and body (i)'s estimate is (E_i), the model works with an error such as (e_i = \ln(E_i/V)). A pairwise correlation of 0.3 means that, across comparable valuation cases, an above-average error by one body tends to be associated with an above-average error by another, and likewise for below-average errors. It does **not** mean:
- the bodies agree on 30% of valuations;
- 30% of their estimates are identical;
- one body copies another; or
- the probability of a shared error is exactly 30%.

Plausible common causes include the same comparable-sales data, shared market information, similar professional standards, conventional assumptions, or the same difficulty valuing an unusual or illiquid asset. Separate organisations, staff and leadership help establish institutional independence, but do not guarantee statistically independent errors. The intended “black box” institutional cultures and rotation of assets between bodies may reduce shared methods and repeated assessor-specific errors; they do not prove that the residual correlation is zero.

The 0.3 value is not empirically established. The 543c brief's planned sensitivity values are 0, 0.3 and 0.6. The guru should retain the range and avoid presenting 0.3 as a measured fact. Ideally, later calibration would use blind, repeated valuations of the same benchmark assets by the proposed bodies, then estimate error correlations by asset class.

### 3. Why the distinction between a flag and an auction matters

For an honest declaration and normally distributed individual errors:

- A single first-body estimate exceeds a 1σ margin in either direction about 31.7% of the time; at 2σ, about 4.55%. This is the **initial flag rate**, not the corrective-auction rate.
- An auction requires the first body to trigger review and both blind confirming bodies to exceed the same margin in the same direction. The joint probability is much lower.

Under the illustrative assumptions of equal error standard deviations, a trivariate normal error distribution and pairwise correlation 0.3, the derived probability of a unanimous same-direction result for an honest declaration is approximately:

| Margin | Independent errors (correlation 0) | Correlation 0.3 |
|---|---:|---:|
| 1σ | 0.80% | 3.55% |
| 2σ | 0.0024% | 0.072% |

These are derived probabilities for the complete three-body consensus, not the first-stage flag rate. The higher correlation makes unanimous false positives more likely because shared error makes same-direction mistakes more likely.

This explains the 543c S1 extension's reported entry result: it reports 3.4% of honest holders called at entry at correlation 0.3, compared with 0.6% at correlation 0 and 8.4% at correlation 0.6. The 3.4% simulated result is close to the 3.55% theoretical illustration. The report uses 1,000 simulated paths, so small differences from the theoretical figure are unsurprising. The comparison supports the internal consistency of the model; it does not validate the assumed correlation or the real-world error distribution.

### 4. Entry is a distinct, one-off case

The author's clarification extends the entry treatment beyond the initial grandfathering/bootstrap event:

- **Bootstrap/startup:** the opening declared wealth receives the one-off 1σ process.
- **New foreign wealth:** wealth newly brought into the WDT system receives the same one-off entry process.
- **Crossing the threshold:** wealth becoming subject to WDT because its owner rises above the exemption threshold receives the same one-off entry process.

The same three-body sequence applies, with 1σ as the margin. Once the entry process is complete, subsequent ordinary Route D checks use the 2σ margin. The 1σ entry margin is not intended to recur on every subsequent declaration or every later look.

The rationale is that entry is a special point at which the system establishes its initial valuation basis. A false positive can cause real disruption, but the lower margin is not repeatedly applied throughout the asset's life. The author also expects conventional professional valuation, accounting and legal processes to be used to contest and resolve disputed entry valuations, especially during the startup period. The precise appeal route, timing and relationship to an auction are not specified here and should not be invented.

## What I could not check

- The actual pairwise error correlation of the proposed valuation bodies. The 0.3 value is assumed; institutional separation alone does not establish it.
- Whether the real error distributions are normal, symmetric or equally dispersed across bodies. The quoted probabilities depend on those assumptions.
- Whether later new-entrant cases (foreign wealth and threshold crossings) are explicitly represented in the current 543c S2 implementation, rather than only the initial entry event.
- The detailed legal/valuation appeal process, including whether it pauses an auction, changes the evidential standard, or provides an independent route to settle value.
- Whether assessors can be kept blind to a target asset's own declared value where the asset or its historic valuation is identifiable in optional public-register material. The intended rule is clear; the information-control implementation remains to be specified.

## Suggested next step

For 543c S2 and the detailed VAL/GOV rewrite:

1. Preserve 0.3 as the provisional central correlation and report the existing 0 / 0.3 / 0.6 sensitivity.
2. Label first-body flag probability separately from final unanimous auction probability. Keep the 1σ entry and 2σ later margins distinct.
3. Apply the 1σ entry process to both startup wealth and later entrants (foreign entry and threshold crossing), with one entry event per relevant asset/holding; then apply the ordinary 2σ process to later looks.
4. Make every assessor blind to the declared value. The Administrator alone performs the comparisons. The two confirming estimates, not the first estimate, decide whether the auction proceeds.
5. Record the expected traditional dispute/appeal route as an unresolved operational design detail, not as a quantified safeguard unless it is modelled.
6. Clarify `WDT.md` §4.7 and replace the outdated GOV.B §G.1 procedure when the detailed papers are updated.

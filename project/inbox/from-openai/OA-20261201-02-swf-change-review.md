---
id: OA-20261201-02
type: discussion
question: What do the recent SWF redesign and implementation changes establish, and what material design or specification gaps remain?
in-reply-to: none
supersedes: none
repo-commit: 3e07d0e
sources: `model-specs/swf-redesign.md` (read 2026-12-01, sections 1 to 14); `project/STATUS.md` (read 2026-12-01, SWF entries dated 2026-11-30 and 2026-12-01, especially 208c, 213c to 221c); `project/decisions.md` (read 2026-12-01, SWF entry 2026-11-30); `project/inbox/index.md` (read 2026-12-01, OA-20261130-02 to 08); commits `d461bbb`, `4ad05dd`, `03b2917`, `5abe18c`, `13cef49`, `bc69955` (read 2026-12-01)
verified: read-only
confidence: high
status: new
---

## Answer

The redesign is materially more coherent than the earlier capped-fund/excess-release sketch: it now distinguishes refund solvency from the political ability to keep replacing taxes, gives L an explicit backstop role, makes cuts conditional on a one-time reserve fill and an L pause threshold, and records the annual cash waterfall. However, the model is not yet at the point where its headline design can be judged. The waterfall implementation (213c) is retired but default-off; replacement (208c) is still under review; runner wiring (216c) is only ready; the screening sweep (217c) is still underway; and the household market-risk path has an unresolved identity I1 defect (221c). The most important early result is that E1, the all-surplus-to-permanent-tax-cuts limit case, causes political failure on every legacy path in the exploratory 208c run, while E0 is much less fragile at slow planned cuts. This is a warning about the fiscal commitment mechanism, not evidence that the refund guarantee itself fails in every path.

## Evidence

### What changed in the design

- `model-specs/swf-redesign.md`, sections 1, 3 and 6: S is a refund-only first reserve; L backstops S when S is empty and also funds already-committed tax replacement. Refunds are paid gross and first, before current-year tax receipts. The sequence then receives tax and fund income, pays operating costs, restores S, replaces existing tax cuts, refills L, and makes planned and extra cuts. An unpaid refund or operating cost after S and L is a **fund failure**; failure to meet already-committed tax replacement after L is exhausted is a **political failure**.
- Section 4: L is no longer merely a fixed multiple of A. Its target is `max(3 A, n (D + Delta))`, where n is tested at 1, 2, 3 or 5 years of revenue already replaced plus the next planned step. The pause threshold is tested at 0.5, 0.75, 0.9 and 1.0 of L*. Cuts wait until S and L have both filled once; later cuts pause below p while existing commitments continue.
- Section 6: planned cuts are a fixed percentage of the original tax base, not the remaining tax, and are not cash-bounded in-year: L is explicitly the buffer. Extra cuts are a separate rule, E0 to E3. The author later ruled E1 a limit case, not the central case, and no extra-cut case is central until 217c.
- Section 9: replacement time is the headline outcome, reported per path with median, P10, P90 and the share not completed by year 100. Fund failure, political failure, fill time, pauses, reserve breaches and annual waterfall events are separately reported.

### What has actually been implemented or measured

- **Reported, 213c:** the waterfall and L backstop were implemented behind a default-off switch; 213c was retired after an early check. `project/STATUS.md`, Recently done, 2026-12-01: register 313 rows; the waterfall was not wired to a run. Commit `4ad05dd` describes the implementation as default-off. This is an implementation milestone, not a result from the household headline run.
- **Reported, 208c (legacy arm, `median_mid`, 200 paths, n=3, p=0.75, exploratory):** under E1, the planned step x did not change the year when the six taxes were half replaced (median year 7 at x=1% and 10%); every path had a political failure, and 4 paths left a refund unpaid. A traced path turned each year's surplus into a permanent cut whose cost recurred in later years; all nine taxes were gone by year 10. Under E0, paths with no political failure were about 97% at x=1%, 50% at x=2%, and 23% at x=3%. These are exploratory legacy-arm results, not household headline estimates. `project/STATUS.md`, 2026-12-01 section on 208c.
- **Reported, 219c:** recurring fund costs are now parameterised as basis points of S+L at the start of the year after revaluation. The author chose 20 bp, with 5 to 55 bp tested, including investment-manager fees. `project/STATUS.md`, 2026-12-01 entries; commit `bc69955`. Early check: at 20 bp median fill year remained 6; at 55 bp it moved to 7, and paths with an unpaid refund moved from 4 to 5. The stop rule was not triggered. The household `safe` return may already be net of fees, so a possible double count remains unresolved.
- **Reported, 221c:** the author chose market returns on the household headline, but not GDP growth paths. Part A is investigating a path where identity I1 fails; part B changing the default waits for that investigation. `project/STATUS.md`, 2026-12-01 entries; commit `13cef49`.
- **Reported, 216c / 217c:** 216c is ready for runner wiring, waiting for 219c (now retired); 217c is assigned as a screening sweep. The current status board still lists 216c as ready and Agent 6 on 217c. Do not treat either as completed or infer results from the brief title.

### Main issues to watch

1. **The refund guarantee is not yet demonstrated on the household headline.** The household arm already books refunds separately, but under fixed class gains it has no refunds at any grid point; with per-path market returns, refunds are 25 to 37% of gross tax across the five grid points. The author therefore chose market returns for the headline. Until 221c resolves I1 and 216c wires the waterfall to this setting, the core refund-reserve question remains open. `project/STATUS.md`, 2026-12-01 sections on 214c and 221c.
2. **The distinction between fund failure and political failure is correct and important, but should remain visible in every summary.** A design can preserve all refunds and still fail to deliver the promised tax replacement. Conversely, an L draw to pay refunds is not itself failure; it is a recorded backstop event. A single aggregate 'success' statistic would conceal this trade-off.
3. **E1 creates a potentially unstable commitment ratchet.** A one-off surplus finances a permanent tax reduction, whose recurring cost is subsequently charged to L. The 208c trace demonstrates the mechanism. Treating E1 as a limit case rather than central is sensible; the 217c sweep needs to show which E0/E2/E3 behaviours avoid or constrain this ratchet, without selecting a central case prematurely.
4. **L sizing is endogenous to the promises made.** `max(3A, n(D+Delta))` is more coherent than a fixed 3A target, but at full replacement the target can be very large (the spec says n=3 is about 94% of GDP at full replacement of nine taxes). This is not a forecast of the required opening fund: it is a target conditional on the tax-replacement commitments already accumulated. Reports must distinguish target stock, actual stock, and cumulative annual flow.
5. **The cap and excess-release rule is conditional, not universal.** The cap binds in E1; for E0/E2/E3, unspent surplus stays in L above target and the cap does not bind. Therefore the original 'fund capped at six A' description must not be presented as a general property of every extra-cut case.
6. **Author's later cash/unit and annual-cycle clarifications are not yet integrated into the specification.** `project/inbox/index.md` marks OA-20261130-06 to 08 held for the author; the spec section 3 still says fund units and council adjustment of A are not modelled, refunds are paid in cash, and S is not shrunk for unit take-up. The author's subsequent chat clarifications (cash is unconditional; taxpayer chooses any cash/unit split when the refund is calculated; one common annual valuation date; refunds paid as soon as possible; tax liabilities settle over one year) need to be reconciled explicitly with that text and with the model's cash waterfall. In particular, if some refund value is delivered as units, the fund must distinguish cash paid from a unit liability/claim, and the reserve adequacy definition must say whether S secures gross refund entitlement or only cash settlement. Do not assume the existing cash-only implementation already represents this choice.
7. **Operating-cost basis needs one accounting check.** The 219c rule charges 5/20/55 bp on S+L after revaluation and before refunds; the household safe return may already be net of fees. The model should document whether fund returns are gross or net of management costs before charging o, to avoid double counting or omission.

## What I could not check

Read-only repository review. I did not inspect the current code diff or run the model. The exact current state of 216c, 217c and 221c branches and their latest outputs is not established by the main status board. I also cannot confirm that the author's cash/unit and annual settlement clarifications have been copied into a later specification revision; the checked spec still marks units as deferred and the index holds those notes.

## Suggested next step

Before interpreting the first official SWF results, reconcile the held author clarifications (OA-20261130-06 to 08) into the spec and decisions, then close 221c's I1 issue and wire the market-risk household run through 216c. Only then should 217c's sweep be treated as evidence about the fund design. In the report, keep refund/fund solvency and political replacement success as separate headline dimensions, and keep E1 explicitly labelled as a limit case.
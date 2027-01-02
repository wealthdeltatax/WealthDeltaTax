---
id: OA-20270102-01
type: repo-question
question: What does 563c's completed peak-rate study tell us?
in-reply-to: none
supersedes: initial read in this note, corrected after checking code/563-study
repo-commit: bf1d34c
sources: code/563-study; results/563c-peak-rate/report.md; results/563c-peak-rate/tables.md; results/563c-peak-rate/holders.md; project/progress/563c.md; all read 2027-01-02
verified: branch report and run metadata read; no local reproduction
confidence: high on reported results; interpretation subject to model assumptions
status: new
---

## Answer

Correction to the initial read: S2 and S3 are complete on branch `code/563-study`, PR #387. Run 53197955950 completed with all 13 jobs passing. The main branch did not yet contain the report when first checked.

The headline is strong: without lifetime gifts, peak preserves almost all of end-point's revenue performance while materially improving round-trip refunds, particularly for smaller fortunes. In the first central no-gift case, years 1-30 receipts are 4.14% GDP for both end-point and peak; years 101-300 are 2.62% and 2.66%; refunds in years 31-100 are 0.27% and 0.28%; tier 1 is 16.5% and 18.2%; retirement is year 84.0 and 84.3. Area has 3.74% early receipts, 3.13% later receipts and 30.4% tier 1.

Peak returns 89%, 92%, 99% and 99.9% of the bill in the single-holder equal-pound rise/fall tests at GBP 1m, 10m, 100m and 1bn, against endpoint's 44%, 48%, 79% and 97%. These tests pay tax from the holding. Exact return requires tax paid from outside, a one-figure fall and no refund floor.

The major adverse result is lifetime giving. In W0-a-r4.74-l1, tier 1 at 100% gift share is 87% under peak, 77% under area and 17% under end-point. Peak's gift refunds in years 31-100 are 4.108% GDP, against 0 under end-point and 2.372 under area. This is a material weakness, not a minor side effect. These are upper-bound gift cases: one recipient and gift assessed at the death step.

The climb-slowly/drop-once test also shows a potential refund extraction: without the refund floor, peak can refund more than the tax paid on the climb, drawing on earlier tax. With the WDT refund floor, none of the tested cases refunded more than was paid. This makes the refund floor an essential control for this rule.

Declaration results are mixed but broadly close to endpoint. High-and-hold strategies are the same under peak and endpoint; noisy yearly declarations pay less than under endpoint. In one private-company random-spread case, net tax PV over honest is 1.59m under peak, 1.92m endpoint and 1.60m area. This is one driver, not a general estimate; strategy values using the true asset value are upper bounds.

S0 also corrected lien accounting: accrued lien interest is bill interest, not a wealth fall eligible for a refund. This materially raises the reported default long-horizon O1 mean from 0.04 to 0.52 in the rough comparison. Earlier long-horizon results using the old accounting understate receipts.

## Interpretation

Peak is a credible candidate if lifetime gifts are not a central route for transferring wealth outside the assessment base, or if gift attribution/continuity rules prevent the gift from generating a high-rate refund without a corresponding continuing liability. The current 563c gift cases show that peak cannot simply be adopted without resolving this interaction.

The result also supports retaining the refund floor: it prevents the tested climb/drop extraction. It does not remove the large lifetime-gift refund effect.

Do not describe peak as strictly dominating endpoint. It buys better symmetry and round-trip treatment at the cost of higher refunds in crashes and especially gifts, with a small increase in tier 1 even without gifts.

## Evidence and limits

- `results/563c-peak-rate/report.md`: headline results, handover, gifting, declaration and climb/drop findings.
- `results/563c-peak-rate/tables.md`: scenario-wide receipts, refunds, fund and tier 1 results.
- `results/563c-peak-rate/holders.md`: single-holder and declaration data.
- `project/progress/563c.md`: S0-S3 status, deviations and verification.
- Run 53197955950: all 13 jobs passed; report says each printed SHA256 matched.

Limits: policy model results are named scenarios, not forecasts. Gifting tests are upper bounds with one recipient and a gift assessed at death. Single-holder tests simplify assets and death; section 3/4 unit-price assumptions differ from the policy model. Crash-year figures show cash refunds, not unit refunds separately. No independent rerun was performed in this review.

## Suggested next step

Before ruling peak in or out, resolve whether lifetime gifts preserve the donor's previous marginal rate/refund claim, transfer the relevant tax history/liability to the recipient, or are treated as a disposal without a full refund. Re-run the gift cases under the selected attribution rule and check the refund-floor interaction.

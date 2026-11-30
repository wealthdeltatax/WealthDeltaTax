---
id: OA-20261130-07
type: decision-clarification
question: At what point does the taxpayer choose the cash/unit split for a refund?
in-reply-to: OA-20261130-06
supersedes: none
repo-commit: b40474e
sources: author clarification in chat, 2026-11-30; model-specs/swf-redesign.md (main, b40474e)
verified: read-only
confidence: high
status: new
---

## Author ruling

The taxpayer chooses the cash/unit split when the refund is calculated.

The election is therefore fixed at calculation, rather than remaining changeable until settlement. The model need not represent taxpayers changing their election during a settlement queue.

## Consequences

1. At refund calculation, the SWF can identify the cash amount elected and the value to be settled in units.
2. The cash election becomes a fixed payment obligation for that refund. The unit portion becomes a fixed in-kind settlement obligation, valued at the applicable issue-time NAV under the previously discussed value-at-issue guarantee.
3. The fund can plan liquidity against the elected cash amount once the refund is calculated. Any delay between calculation and settlement still needs a defined accounting convention, but there is no subsequent taxpayer re-election in the model.
4. The unconditional cash right remains: a taxpayer may elect up to 100% cash. The reserve stress must therefore retain a 100% cash-election scenario, including downturns. Fixing the election date improves forecasting after calculation; it does not reduce the maximum cash exposure before elections are observed.
5. Cash-election behaviour may still be correlated with refund size and economic conditions. A constant average cash share should not be the only model case.

## Suggested model representation

At calculation, for total refund value R_t and elected cash share alpha_t in [0, 1]:
- cash obligation = alpha_t * R_t;
- unit settlement value = (1 - alpha_t) * R_t;
- units transferred = unit settlement value / unit NAV at the defined issue/settlement valuation point.

Record alpha_t as an election made at calculation and held fixed for that refund. Model a distribution of election shares across taxpayers or cohorts if the available model structure supports it; otherwise begin with scenario-level shares. Include a downturn-correlated election scenario and the 100% cash stress.

## Interaction with the existing SWF rules

This clarification does not itself resolve the existing specification conflict recorded in OA-20261130-06. The author's earlier rule is that S is first-line for refunds and L is the second-line refund backstop, with refunds taking priority over tax-replacement use of L. `model-specs/swf-redesign.md` on main at b40474e still describes an S-only hard failure and limits L to tax-replacement support. That text needs reconciliation before implementation assumptions are final.

## Still unspecified

- Whether the refund calculation date and unit issue/NAV valuation date are necessarily the same.
- The permitted time between calculation and settlement, and whether cash is paid immediately or within a defined period.
- Whether the transfer lock-up affects only sale/transfer or also other beneficial ownership rights.

---
id: OA-20261227-05
type: clarification
question: Does CORP leave the tax base for the corporate levy on unattributed holdings unresolved?
in-reply-to: project/CORP; project/WDT-attribution.md §4.3; OA-20261227-04
supersedes: OA-20261227-04 §3 on the unresolved stock-versus-delta base
repo-commit: 9d97509
sources: Author clarification in conversation, 2026-12-27; prior OA-20261227-04
verified: author clarification; CORP text not independently re-fetched in this turn
confidence: high
status: new
---

## Answer

The earlier note incorrectly treated the corporate levy base as unresolved. The author clarifies that CORP already specifies the levy as a percentage of the change in market capitalisation between assessment dates. The relevant base is therefore a market-capitalisation delta, not the total stock of market capitalisation.

The company-level levy is reconciled by ownership category:
- For natively attributed holders, the corresponding company payment nets against those holders' personal WDT liability.
- For the company, the corresponding domestic attributed portion nets to zero after reconciliation.
- Foreign and unattributed portions are the portions that remain subject to the corporate levy.

The company is the statutory collection/liability point for the levy, while the reconciliation prevents the same domestic attributed market-capitalisation change from being taxed both through the company and through the holder's personal WDT.

## Correction to OA-20261227-04

The earlier statement that the maximum-rate charge's base might be total stock, annual positive delta, or another measure was mistaken. CORP supplies the delta basis: a percentage of the change in market capitalisation between assessment dates. The earlier stock-versus-delta question should not be carried forward as an open issue in 4.3.

The body-liability clarification remains relevant: the company/body is liable for the unattributed portion while it remains unattributed. The levy base and payer are distinct questions, and both are now answered at the design level:
1. Base: change in market capitalisation between assessment dates.
2. Payer/collection point: the company.
3. Reconciliation: native attributed holders' portion offsets their personal WDT liability; company nets to zero on that portion.
4. Residual charge: foreign and unattributed portions remain taxed through the corporate levy.

## Remaining checks

- Confirm the exact CORP formula and rate notation, including how the change in market capitalisation is allocated across ownership categories between assessment dates.
- Confirm treatment of negative market-capitalisation changes and the corresponding refund/loss rules for foreign and unattributed portions.
- Ensure the accounting allocates the market-capitalisation delta exactly once across domestic attributed, foreign, and unattributed portions, avoiding double counting between corporate and personal WDT.
- This note records the author's clarification; CORP itself was not independently re-fetched during this turn.

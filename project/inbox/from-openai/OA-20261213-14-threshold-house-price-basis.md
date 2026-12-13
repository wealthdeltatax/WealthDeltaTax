---
id: OA-20261213-14
type: brief-deliverable
question: Which series defines the median house price per adult behind the threshold, and which source id supports it?
in-reply-to: 402r
supersedes: none
repo-commit: 5b0e871
sources: model-specs/inputs.md rows I-D4b and source S8; research/model-audit/synthesis.md threshold row; model-specs/lever-register.md threshold ratio row
verified: read-only
confidence: high
status: new
---

## Answer

There is **no ONS series for “median house price per adult”** in the material cited. The actual anchor is **S8: ONS median house price in England, £300,000 for the year ending September 2025**. The model takes half of that, £150,000, as the per-adult threshold convention. “Per adult” is the policy interpretation that a single adult's share is half the value of an outright-owned median home; it is not a separately observed house-price statistic. S8 is the existing source id.

## Evidence

- `model-specs/inputs.md`, Sources table, S8: ONS *Housing affordability in England and Wales 2025*, median house price in England £300,000, year ending September 2025.
- `model-specs/inputs.md`, I-D4b row: W_min is “half of £300,000 median house price”; its adult share is modelled using an assumed household-adult-count conversion, with mean 1.93 adults per household. The row notes the England-only coverage.
- `research/model-audit/synthesis.md`, Threshold row: W_min is “half the median house price, per adult”, interpreted as the share a couple holds in a median home owned outright (net of mortgage).
- `model-specs/lever-register.md`, Threshold ratio row: 0.5 of median house price per adult (about £150,000), with variants 0.25, 0.5 and 1.0.

## What I could not check

I did not find a Great Britain-wide or per-adult median house-price series in the cited material. The existing S8 is England-only, so it is not a direct GB-wide measurement.

## Suggested next step

Retain S8 as the underlying house-price source, but describe the per-adult step as a policy convention and state explicitly that the anchor is England-only unless a GB-wide source is added.

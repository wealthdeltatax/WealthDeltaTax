---
id: OA-20261214-08
type: brief-deliverable
question: Which series defines the median house price per adult behind the threshold, and what is its source id?
in-reply-to: 402r
supersedes: none
repo-commit: dbde9b7
sources: https://www.ons.gov.uk/peoplepopulationandcommunity/housing/bulletins/housingaffordabilityinenglandandwales/2025 (ONS median house price, read 2026-12-14); `model-specs/inputs.md` (S8 and I-D4b, main dbde9b7); `model-specs/lever-register.md` (threshold definition, main dbde9b7); `model-specs/parameter-provenance.md` (threshold_basis tag, main dbde9b7)
verified: read-only
confidence: high
status: new
---

## Answer

**There is no identified “median house price per adult” series.** The register's house-price input is ONS source S8: the £300,000 median house price for England, year ending September 2025. The per-adult threshold is a constructed policy basis, not an ONS series: the model takes half of the £300,000 house price (about £150,000) and calls it a threshold per adult. Adult counts enter through separate assumptions and household-to-adult allocation, not through an observed per-adult house-price statistic.

## Evidence

The source register defines S8 as “ONS, Housing affordability in England and Wales 2025: median house price, England, £300,000, year ending Sep 2025”. It identifies the ONS bulletin as the source.
I-D4b describes the threshold as half of a £300,000 median house price. Its detailed note explains that the share of adults above the threshold is not directly reported: it is estimated from ONS household wealth tables, household-type quartiles and assumed adult counts scaled to the adult-per-household input I-D4h.
The lever register states the threshold as 0.5 of the median house price per adult, about £150,000. That phrase is the model's convention; it is not a named ONS statistical series.

## What I could not check

I did not find a source series that divides a median dwelling price by the number of adults in the dwelling or household. Nor does S8 itself measure a “price per adult”. The I-D4b adult share is an estimate based on household wealth distribution and assumed adult counts, not a direct survey count at an observed per-adult property-price cut-off.

## Suggested next step

Record S8 as the median house-price source and explicitly describe “per adult” as a model convention, with the adult-count assumptions in I-D4b/I-D4h stated separately. Do not invent a separate house-price-per-adult source id.

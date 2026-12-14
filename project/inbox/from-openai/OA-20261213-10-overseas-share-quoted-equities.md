---
id: OA-20261213-10
type: brief-deliverable
question: Which ONS table gives the overseas share of UK quoted shares from 2014 to 2024 for I-D7j?
in-reply-to: 402r
supersedes: none
repo-commit: 5b0e871
sources: ONS Share ownership time series DEYF (read 2026-12-13); ONS Ownership of UK quoted shares: 2024, Table 13 (released 2026-01-29); model-specs/parameter-provenance.csv row I-D7j
verified: read-only
confidence: high
status: new
---

## Answer

Use ONS Share ownership time series **DEYF, “Percent of total equity: Rest of the World”**, supported by the *Ownership of UK quoted shares: 2024* release and its reference tables. The reported overseas shares are **53.7% (2014), 53.9% (2016), 55.7% (2018), 56.3% (2020), 57.7% (2022), and 58.8% (2024)**. I-D7j is the complementary native/domestic share, so its corresponding values are **46.3%, 46.1%, 44.3%, 43.7%, 42.3%, and 41.2%** (**derived** as 100% minus overseas share). This matches the provenance row's 41.2% to 46.3% range.

## Evidence

- ONS DEYF: https://www.ons.gov.uk/economy/investmentspensionsandtrusts/timeseries/deyf/srs . The series title is “Percent of total equity: Rest of the World”; the 2014-2024 biennial values are listed above (**reported**).
- ONS *Ownership of UK quoted shares: 2024*, Table 13 and the 2024 bulletin: https://www.ons.gov.uk/economy/investmentspensionsandtrusts/bulletins/ownershipofukquotedshares/2024 . The bulletin reports 58.8% overseas ownership in 2024, up from 57.7% in 2022 (**reported**).
- I-D7j in `model-specs/parameter-provenance.csv` is “Native share of the listed companies' market capitalisation, all treated as attributed”; central 41.2%, low 41.2%, high 46.3%, currently no source id (**repo-read**).

## What I could not check

The ONS time series is biennial, not annual, and the 2024 measure is the rest-of-world share of quoted UK-domiciled company equity, not a measure of every form of UK business ownership or all foreign investment.

## Suggested next step

Add DEYF and the 2024 reference-table source to the source catalogue and cite them on I-D7j; retain the explicit complement calculation so the register does not confuse overseas share with native share.

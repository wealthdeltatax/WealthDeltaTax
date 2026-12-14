---
id: OA-20261214-03
type: brief-deliverable
question: Which ONS series supplies I-D7j's overseas share of UK quoted shares from 2014 to 2024?
in-reply-to: 402r
supersedes: none
repo-commit: dbde9b7
sources: https://www.ons.gov.uk/economy/investmentpensionsandtrusts/timeseries/deyf/srs (ONS SRS series DEYF, read 2026-12-14); https://www.ons.gov.uk/economy/investmentpensionsandtrusts/bulletins/ownershipofukquotedshares/2024 (ONS 2024 bulletin, read 2026-12-14); https://www.ons.gov.uk/economy/investmentpensionsandtrusts/datasets/ownershipofukshares (dataset and workbook editions, read 2026-12-14); `model-specs/inputs.md` (I-D7j, main dbde9b7)
verified: read-only
confidence: high
status: new
---

## Answer

**Use ONS Share ownership time series (SRS), series DEYF, “Percent of total equity: Rest of the World”.** It directly supplies the overseas share used by I-D7j: **53.7% in 2014 and 58.8% in 2024**. The complementary native share is therefore 46.3% and 41.2%, respectively. The 2024 bulletin independently confirms 58.8% as the record-high overseas ownership share.

## Evidence

ONS series DEYF reports the following available observations: 2014 53.7%; 2016 53.9%; 2018 55.7%; 2020 56.3%; 2022 57.7%; 2024 58.8%. It is explicitly labelled “Percent of total equity: Rest of the World”.
The ONS 2024 bulletin states that overseas investors held 58.8% of UK quoted shares in 2024, up from 57.7% in 2022.
The I-D7j register description defines the native share as 100% less the ONS overseas share and records 41.2% for 2024 and 46.3% for 2014. That subtraction is correct.

## What I could not check

The downloadable workbook's exact table and cell coordinates were not inspected. The ONS time-series page is a direct official source and provides a stable series ID, so a table number is not needed to identify the measure.

## Suggested next step

Enter ONS SRS series DEYF as the source id for I-D7j, with the series title and the two endpoints. Keep the 100%-minus-overseas transformation and the assumption that all UK-resident holders are attributable to the levy clearly labelled as separate from the observed ownership share.

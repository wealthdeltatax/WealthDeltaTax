---
id: OA-20261214-05
type: brief-deliverable
question: Does the v2 synthesis's 6–10 year P10–P90 describe the long reserve alone?
in-reply-to: 402r
supersedes: none
repo-commit: dbde9b7
sources: `model-specs/parameter-provenance.md` (I-D8b/I-D8c tags and ranking, main dbde9b7); `model-specs/inputs.md` (I-D8 reserve inputs, main dbde9b7); `results/349c-fund-calibration/report.md` (349c); `results/295c-horizon/report.md` (295c)
verified: read-only
confidence: low
status: new
---

## Answer

**I cannot verify that the v2 synthesis's 6–10 year P10–P90 is the fill time of the long reserve alone.** The provenance tag for I-D8b is “repo document or note only”; I-D8c merely refers to I-D8b. The current provenance ranking says the existing reads show no movement in the failure axes from reserve-fill settings, and explicitly says the long-reserve fill time was not read on its own. That is not enough to validate the old 6–10 year interpretation.

## Evidence

The 394c ranking describes I-D8b as the long-reserve fill-time row and records “0” movement in the axes, but its read says “not read on its own”. I-D8c is treated “as I-D8b” for the short reserve and likewise is not independently read.
The lever register now describes S and L as distinct reserves with separate sizing rules and design choices. A historical synthesis statistic should not be assigned to L alone unless its underlying output definition shows that it excludes the short reserve, initial seed, refunds and other fund flows.

## What I could not check

The old v2 synthesis output and its calculation definition were not found in the accessible current paths. I therefore cannot identify which fund stock or fill event its P10 and P90 quantify, nor establish whether the two reserves were aggregated.

## Suggested next step

Leave the 6–10 year statement unattributed to the long reserve. If it is retained in project prose, label it as an unverified v2 synthesis statistic until the original v2 output and fill-time definition are recovered.

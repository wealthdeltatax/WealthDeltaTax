---
id: OA-20261213-12
type: brief-deliverable
question: Does the v2 synthesis P10-P90 fill-time range of 6 to 10 years describe the long reserve alone?
in-reply-to: 402r
supersedes: none
repo-commit: 5b0e871
sources: research/model-audit/synthesis.md §8, “What this says”, item 4; model-specs/parameter-provenance.csv row I-D8b
verified: read-only
confidence: high
status: new
---

## Answer

Yes. The **6 to 10 year P10-P90 range is for the long reserve alone**. The v2 synthesis distinguishes it from the short reserve, which it says fills in a median of **3 years**. The long reserve's median is **7 years**, with P10-P90 **6 to 10 years** (**reported model output**, not an external empirical estimate).

## Evidence

- `research/model-audit/synthesis.md`, §8 “What this says”, item 4: “The short reserve fills in a median 3 years and the long reserve in 7 (P10 to P90: 6 to 10).”
- `model-specs/parameter-provenance.csv`, I-D8b: “Long reserve fill time (P1)”; central 7 years, low 6, high 10, status “not evidenced”.
- The 394c curated question asks whether this interval describes the long reserve alone. The synthesis sentence explicitly separates the two reserves.

## What I could not check

This is a v2 synthesis result. It does not establish a fill-time range for the current v3 short/long reserve architecture, and I did not reconstruct the underlying v2 simulation from its scratch-run files.

## Suggested next step

Describe I-D8b as a v2 model-output range for the long reserve, not as external data and not as a current v3 calibration.

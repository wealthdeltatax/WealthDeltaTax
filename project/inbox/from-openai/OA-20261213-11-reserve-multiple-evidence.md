---
id: OA-20261213-11
type: brief-deliverable
question: Is the reserve multiple of three in RATES §6.1 empirically evidenced, and does it support current I-D8a?
in-reply-to: 402r
supersedes: none
repo-commit: 5b0e871
sources: papers/legacy/8_Rates_and_Revenue.md §6.1-6.2; research/model-audit/synthesis.md allocation row; model-specs/parameter-provenance.csv row I-D8a
verified: read-only
confidence: high
status: new
---

## Answer

No external empirical evidence is cited for the **3×** multiple in RATES §6.1. The paper explicitly says it is chosen to be achievable within a single political cycle and is a Governing Council parameter, not a fixed design constant. The paper also reports an SSM-derived working value of **2.77×** (**model-derived**, not an external observation). More importantly, the old RATES quantity is not the same as current I-D8a: RATES §6.1 sizes the SRR as a multiple of net annual WDT income, whereas the current provenance row defines 3× as a multiple of the trailing mean annual refund for each of the short and long reserves. RATES §6.1 therefore does not validate the current row's exact metric.

## Evidence

- `papers/legacy/8_Rates_and_Revenue.md`, §6.1: “The recommended Governing Council floor is 3×”; it says the figure is “chosen to be achievable within a single political cycle” and “is a Governing Council parameter ... not a fixed design constant.”
- The same paper's glossary (lines 100-103) calls 2.77× the “SSM-derived working value” and 3× the recommended council floor (**model-derived** versus **policy choice**).
- §6.2 uses a different 3×: the LRR floor is three years of government expenditure. It is not the same reserve unit as the SRR multiple.
- `model-specs/parameter-provenance.csv`, I-D8a: “Reserve target as a multiple of the trailing mean annual refund, each of the short and the long reserve”; value 3, low 3, high 3, status “not evidenced”.
- `research/model-audit/synthesis.md`, Allocation row: current design describes “short and long reserves, each 3 times the trailing mean annual refund”. This is a design convention, not a measured empirical ratio.

## What I could not check

I did not find a dataset estimating an optimal short- or long-reserve multiple from observed refund histories. The older 2.77× SSM result is tied to the earlier paper's model and reserve definition, not directly transferable to I-D8a.

## Suggested next step

Keep I-D8a labelled as a design assumption unless a current-architecture reserve-calibration study derives a range from refund-path data; do not cite RATES §6.1 as direct empirical support.

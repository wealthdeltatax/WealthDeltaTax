# 448: The nine taxes one by one: the beneficiary block by tax, and the corporation-tax incidence range

- **Status:** hold; assigned to agent 6 (the guru's choice 2026-12-19, the author may swap); starts when 444c merges; written from OA-20261219-11
- **Agent:** 6
- **Needs:** 444c
- **Length:** 3
- **Asks:** the guru: an OpenAI note on the corporation-tax incidence ranges (capital, labour, consumers; short and long run) is commissioned after the bibliography batches (447r B07), so S1 can quote it
- **Author/date:** K. Ogata with the guru, 2026-12-19
- **Depends on:** 443c, 444c; 354c (the incidence of the nine); OA-20261219-11
- **Read:** `project/inbox/from-openai/OA-20261219-11-nine-tax-incidence-decomposition.md` (copy on main after this brief); `results/beneficiary-envelope/definition.md` (incidence paragraph); `model/model_v3/core/burden.py` (`incidence`, `incidence_status`); `data/country-packs/GBR/household_incidence.csv`; `results/incidence-nine/report.md`; `results/beneficiary-envelope/report.md`

## Goal
The beneficiary block is a bundle: the six retired taxes plus the share rho of the last three. Corporation tax is the largest of the six in pounds (about 2,600 pounds a household a year before the common rescale) and **its incidence on households is an assumption, not data**: the pack has no corporation-tax decile shares, so both incidence methods fall back on gross income. Show what each tax contributes to the block, and how much the answer moves when the corporation-tax incidence is changed over a labelled range. A range wherever the evidence gives no single value.

## Decisions (author's standing rules, the guru)
- No central incidence is chosen for corporation tax. The gross-income fallback is kept as the existing convention, labelled "fallback", not "estimate". The cases are labelled switches. The ranges come from the OpenAI note (to be commissioned), cited with their evidence status; a case with no source is labelled judgement.
- Do not say a tax is the largest household burden from this study: it measures the receipt pool, the allocation and the block; it does not establish who bears the tax.
- The beneficiary test is a threshold comparison, so contributions do not add. Use leave-one-tax-out and an order-averaged (Shapley) decomposition, and say which is which.

## Design
1. **S1: the plan (read only), then stop for the guru.** The per-tax table (pounds a household, share of the nine, incidence method and evidence label with the source rows, decile distribution); the decomposition method (leave-one-out for nine taxes, a Shapley decomposition on a sample of orderings with its sampling error stated); the corporation-tax cases: **A fallback** (gross income), **B capital-heavy** (owners of capital, wealth-weighted), **C labour-heavy** (wages), **D mixed** (capital, labour and consumers with the shares swept); where feasible, domestic against foreign equity, pension exposure, wage income, consumption; short against long run. Predictions before any run.
2. **S2: the driver and tests** (the incidence cases as study-driver inputs, not model levers unless the guru rules otherwise; the fallback case reproduces 444c exactly).
3. **S3: the run and the report**: the matrix: for each case (a) the decile distribution of the corporation-tax pool, (b) the block share when corporation tax alone is retired, (c) the change in the nine-tax block; the per-tax contributions at 444c's reference cells (the council shape, level 8%, x 34, rho 0.4 and 1, a and b), at years 30 and 100, with the materiality cuts 0, 1,000, 2,500; predictions scored.

## Touches
`results/nine-taxes/` (driver, report, tables; workflow `448c nine taxes`); no model change.

## Stages and session budget
S1 (stop), S2, S3; each ends with a push.

## Acceptance criteria
The per-tax table and the decomposition with the method named; case A reproduces 444c; the cases labelled with their evidence status; the interpretation limit stated in the report; the predictions scored.

## Checks to run
`check_agent_docs.py`; `build_lane_plan.py --check`; the driver's tests.

## Out of scope
Choosing a corporation-tax incidence, a paper headline, tax-by-tax behavioural responses, political and practical implementation.

# 448: The nine taxes one by one: the beneficiary block by tax, and the corporation-tax incidence range

- **Status:** ready; assigned to agent 6 (the guru's choice 2026-12-19, the author may swap); 444c merged 2026-12-19; written from OA-20261219-11
- **Agent:** 6
- **Needs:** none
- **Length:** 3
- **Asks:** none (the OpenAI note on the ranges arrived: OA-20261219-22, copied to main)
- **Author/date:** K. Ogata with the guru, 2026-12-19
- **Depends on:** 443c, 444c; 354c (the incidence of the nine); OA-20261219-11
- **Read:** `project/inbox/from-openai/OA-20261219-22-web-research-corporation-tax-incidence.md` (the ranges and the sources); `project/inbox/from-openai/OA-20261219-11-nine-tax-incidence-decomposition.md` (copy on main after this brief); `results/beneficiary-envelope/definition.md` (incidence paragraph); `model/model_v3/core/burden.py` (`incidence`, `incidence_status`); `data/country-packs/GBR/household_incidence.csv`; `results/incidence-nine/report.md`; `results/beneficiary-envelope/report.md`

## Folder name (guru, 2026-12-19)
The results folder starts with the brief number: `results/448c-<name>/` (the branch's folder is renamed with `git mv` and its references fixed). New rule in `agent-code.md`.

## Goal
The beneficiary block is a bundle: the six retired taxes plus the share rho of the last three. Corporation tax is the largest of the six in pounds (about 2,600 pounds a household a year before the common rescale) and **its incidence on households is an assumption, not data**: the pack has no corporation-tax decile shares, so both incidence methods fall back on gross income. Show what each tax contributes to the block, and how much the answer moves when the corporation-tax incidence is changed over a labelled range. A range wherever the evidence gives no single value.

## Decisions (author's standing rules, the guru)
- No central incidence is chosen for corporation tax. The gross-income fallback is kept as the existing convention, labelled "fallback", not "estimate". The cases are labelled switches. The ranges come from the OpenAI note (to be commissioned), cited with their evidence status; a case with no source is labelled judgement.
- Do not say a tax is the largest household burden from this study: it measures the receipt pool, the allocation and the block; it does not establish who bears the tax.
- The beneficiary test is a threshold comparison, so contributions do not add. Use leave-one-tax-out and an order-averaged (Shapley) decomposition, and say which is which.

## The evidence for the cases (OA-20261219-22, read by the guru 2026-12-19; medium confidence; abstracts only for three papers)
- **No single UK split exists.** Ranges, kept apart by design and denominator, never added up to one split:
  - Workers: 30 to 70% in the more robust studies (OECD 2017 review, Table 4; not a UK estimate or an interval); the direct wage-bargaining channel in a nine-country panel including the UK, 63.7% short run and 49.3% long run (alternative 39%), which excludes price and capital effects; about one half in Germany (Fuest, Peichl, Siegloch 2018).
  - Capital: 100% under the closed-economy Harberger benchmark; falls as capital is mobile (open-economy models put it on labour); 25 to 55% in one multinational study (the balance of 45 to 75% labour).
  - Consumers: about one half in a US retail-price study; 64% in a German gas-station study (sector-specific); price responses of 0.3 to 0.4% to a one-point tax rise (not shares).
- **UK household ownership (the capital leg):** overseas beneficiaries hold 58.8% of UK quoted shares (ONS, end-2024), UK-resident individuals 11.6%, the ONS pension-fund sector 1.6% (a look-through estimate puts pension funds under 6% of the listed market in 2020); the richest 1% of households hold 39% of direct share wealth, the richest 20% by income 49% of private pension wealth (TUC summaries of ONS tables).
- **Current official practice:** the ONS tax-and-benefit analysis makes no attempt to apportion corporation tax to households; HMRC reports company-level liabilities; the Treasury excludes taxes whose pass-through it cannot robustly determine. So the model's gross-income allocation is **a model convention, not the official method**; say so in the report.
- **What it means for the cases (guru):** the cases are three legs with swept shares, not one parameter: capital (K), workers (L), consumers (C). Two additions the evidence demands. **(1) Leakage:** the part of the capital leg that falls on overseas owners (the ONS 58.8% of quoted shares is the reference, unquoted unknown) does not fall on any UK household, so retiring that part gives UK households no relief at all. The model today gives households the whole pool; add a **case E, foreign leakage** (the capital leg's UK-household share swept, 0.4 to 1 of it) and report how much of the corporation-tax relief is lost. **(2) The capital leg's distribution** is wealth-weighted (direct shares and pensions: concentrated), the workers' leg follows wages (income deciles), the consumers' leg follows expenditure (the held ONS decile tables), so cases B, C and D are not the same shape as A. Keep each source's geography, horizon and denominator next to its range; do not promote a study estimate to a UK-wide parameter; do not double-count a worker, consumer or foreign burden across the legs.
- The note's nine proposed references are **not** added to the bibliography; if wanted, they go in through 416r's bibliography process.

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

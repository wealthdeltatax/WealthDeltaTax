---
id: OA-20261212-13
type: brief-deliverable
question: What do a representative sample of the remaining wealth, returns and macro-data sources show when compared with their cited pages?
in-reply-to: 395r
supersedes: none
repo-commit: 6b9e59f
sources: https://ifs.org.uk/journals/uks-wealth-distribution-and-characteristics-high-wealth-households (read 2026-12-12); https://highpaycentre.org/sunday-times-rich-list-2026-our-reflections/ (read 2026-12-12); https://ideas.repec.org/p/ssb/dispap/912.html (read 2026-12-12); https://web.stanford.edu/~pista/FGMP.pdf (Table 3, PDF p. 132, read 2026-12-12); `literature/readable/data/rates/JSTdatasetR6.xlsx.md`
verified: read-only
confidence: medium
status: new
---

## Answer

The small remaining-source sample contains two clean matches, two further clean Rich List matches, one unresolved return-gradient discrepancy, and five macro-return values that cannot be checked from the truncated reading copy. This is not a full audit of every remaining source code. It establishes that the remaining sources are heterogeneous and should not be treated as one uniform evidence class.

## Evidence

Read 2026-12-12.

**Wealth top-tail and Rich List sample:**

| Parameter | Register | Cited source | Result |
|---|---:|---|---|
| I-D4d | 18% top 1% wealth share, central | Advani, Bangham and Leslie (2021) report an unadjusted top-1% share of 18%; adjusted estimate rises to 23% | Match, reported |
| I-D4e | 5% wealth missing from WAS, central | The paper says its central estimate of UK household wealth is 5% higher than the survey measure | Match, reported |
| I-D4f | £784bn | High Pay Centre's 19 May 2026 summary says the richest 350 individuals' combined wealth is £784bn | Match, reported |
| I-D4j | 350 entries | Same source explicitly refers to the richest 350 individuals | Match, reported |

The first two values are from the paper *The UK's wealth distribution and characteristics of high-wealth households*, published in Fiscal Studies (2021), not from the later 2025 paper also listed in the provenance text. The 2021 paper's adjusted estimate is 23% for the top 1%, while the unadjusted estimate is 18%. The register's low/central/high range needs to retain that distinction.

**Return-gradient sample:**

| Parameter | Register | Source comparison | Result |
|---|---:|---|---|
| I-W1a | 11 percentage points, P90-P10 average return gap | Fagereng et al.'s abstract describes an 18 percentage-point gross-return gap from P10 to P90, or 10 points net of tax. Table 3 reports net-worth before-tax P10 -3.08% and P90 11.09% (14.17-point gap), and after-tax P10 -2.83% and P90 10.67% (13.50-point gap). | Not an exact match; measure/sample definition unclear |

This is a Norway administrative-data study, not a UK estimate. The register cites a range of pages and explicitly says the final 43,000 characters were not read in the earlier source record. I have not resolved which paper definition yields 11 points. The figure should not be described as a directly reported universal return gradient until the exact table/definition is identified.

**Macrohistory data sample:**

The register assigns I-H6a to I-H6e the following values: UK real equity return mean 8.7% and standard deviation 22.2%; housing mean 6.4% and standard deviation 8.3%; government-bond mean 2.7%. The cited source is the Jordà-Schularick-Taylor Macrohistory Database Release 6, held as `data/rates/JSTdatasetR6.xlsx`.

The committed reading copy says the workbook has 2,718 rows but its conversion is capped at 300 rows. It begins with Australia 1870; the UK series needed for these five statistics is not available in the visible slice. These five values are therefore **not checked**, not matches. This is a named source that could not be fully opened through the committed reading copy.

## What I could not check

This note samples five remaining source rows plus the Rich List pair; it does not inspect every remaining source code. In particular, I did not re-read all S1-S43, SH2-SH10, ST1-ST9 and SW1-SW10 sources, nor all rows attributed to those sources. The JST source's UK rows and calculation window need a full read of the original workbook or a less-truncated reading copy.

## Suggested next step

Have the guru choose the remaining source clusters for a second pass, prioritising the return-gradient discrepancy and the JST series, then the ONS/HMRC income and tax-incidence sources. Do not treat this sample as satisfying the full remaining-source acceptance criterion.

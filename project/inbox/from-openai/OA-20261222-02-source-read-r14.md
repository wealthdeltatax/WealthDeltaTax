---
id: OA-20261222-02
type: brief-deliverable
question: What do the specified HMRC, CAGE and Resolution Foundation sources report for the two capital-gains concentration measures?
in-reply-to: 477
supersedes: none
repo-commit: 4b0f988
sources: https://www.gov.uk/government/statistics/capital-gains-tax-statistics/capital-gains-tax-commentary--2 (read 2026-12-22); https://warwick.ac.uk/fac/soc/economics/research/centres/cage/manage/publications/bn40.2024.pdf (read 2026-12-22); https://www.resolutionfoundation.org/app/uploads/2020/05/Who-gains.pdf (read 2026-12-22); project/inbox/to-openai/source-read-batches/R14.md; project/inbox/to-openai/source-read-batches/README.md
verified: unverified
confidence: high
status: new
---

## Answer

Both questions have source figures. HMRC's 2024-25 release gives two different shares in its own summary and detailed commentary: 52% in the key-points summary and 55% in the Table 3 commentary. For 2020, CAGE Policy Briefing 40 reports 52.2% of gains going to the top 5,000 taxpayers. The Resolution Foundation's 2020 report separately gives 54% for 2016-17, not 2020.

## Evidence

| row | read | quantity as the source labels it | number as stated | unit | period or year | where | quote | URL | date read |
|---|---|---|---|---|---|---|---|---|---|
| REG-I-T5d-ST6 | found | share of gains for CGT-liable individuals received by those with taxable incomes above £125,140 | 52% | percent of gains | 2024 to 2025 tax year | HMRC Capital Gains Tax commentary, Key points, paragraph beginning “In the 2024 to 2025 tax year” (summary) | “52% of gains for CGT-liable individuals came from the 17% of individuals with taxable incomes above £125,140” | https://www.gov.uk/government/statistics/capital-gains-tax-statistics/capital-gains-tax-commentary--2 | 2026-12-22 |
| REG-I-T5d-ST6 | found | share of gains for individuals received by those with taxable incomes above £125,140 | 55% | percent of gains | 2024 to 2025 tax year | HMRC Capital Gains Tax commentary, Commentary, “Size of gain by income – Table 3”, paragraph describing Table 3.1 (detailed text) | “55% of gains for individuals came from the 17% of CGT-liable individuals with taxable incomes above £125,140.” | https://www.gov.uk/government/statistics/capital-gains-tax-statistics/capital-gains-tax-commentary--2 | 2026-12-22 |
| REG-I-T5d-ST7 | found | share of all taxable gains received by the top 5,000 taxpayers | 52.2% | percent of taxable gains | 2020 (tax year, as defined in the briefing) | Advani, Lonsdale and Summers, CAGE Policy Briefing 40, page 12, “Concentration of gains” | “In 2020, 52.2% of gains went to the top 5,000 taxpayers, totalling £34 billion.” | https://warwick.ac.uk/fac/soc/economics/research/centres/cage/manage/publications/bn40.2024.pdf | 2026-12-22 |
| REG-I-T5d-ST7 | found | share of total value of reported capital gains realised across the UK received by the 5,000 people with the highest gains | 54% | percent of reported capital gains | 2016-17 | Corlett, Advani and Summers, Resolution Foundation, *Who gains?*, page 37, Section 3, paragraph before Figure 13 | “The 5,000 people with the highest gains received 54 per cent of the total value of reported capital gains realised across the UK” | https://www.resolutionfoundation.org/app/uploads/2020/05/Who-gains.pdf | 2026-12-22 |

The HMRC figures are both present in the same 2026 release and refer to 2024-25. The 52% is in the Key points summary; the 55% is in the detailed Table 3 commentary. They are reported separately rather than reconciled or substituted for one another.

The Resolution Foundation figure is explicitly for 2016-17. Its report does not give a 2020 top-5,000 share in the cited discussion; the 2020 figure is the separate 52.2% reported by CAGE Policy Briefing 40. The RF report's Figure 13 is based on the same authors' CAGE Working Paper 465 and HMRC administrative datasets.

## What I could not check

No access problem remained for the three specified publications. The two HMRC percentages are internally inconsistent as presented in the same release; the source does not explain the difference in the cited passages. The RF figure is for 2016-17 and is not a like-for-like replacement for the CAGE 2020 figure.

## Suggested next step

The guru should ingest the two ST6 source values as a documented within-release discrepancy and retain the ST7 values with their distinct periods (2020: 52.2%; 2016-17: 54%).

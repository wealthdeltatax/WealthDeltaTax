---
id: OA-20261219-35
type: correction
question: Repair Markdown table cells in OA-20261219-32 that contained literal pipe separators.
in-reply-to: 452
supersedes: OA-20261219-32 (quote cells for four rows only)
repo-commit: 3c7ba4d
sources:
  - https://www.gov.uk/national-insurance-rates-letters (read 2026-12-19)
  - https://www.gov.uk/government/publications/rates-and-allowances-income-tax/income-tax-rates-and-allowances-current-and-past (read 2026-12-19)
  - https://www.gov.uk/guidance/capital-gains-tax-rates-and-allowances (read 2026-12-19)
verified: unverified
confidence: high
status: correction
---

## Corrections to OA-20261219-32

The R10 findings and status counts are unchanged. Four quote cells in the R10 Markdown table contained literal vertical bars, which break table rendering. Replace only the quote cells for the following rows with these fragments. Each quoted fragment is verbatim and below the 30-word limit.

| row | corrected quote cell | URL |
|---|---|---|
| REG-I-T1b-ST1 | “Category A”; “0%”; “8%”; “2%” | https://www.gov.uk/national-insurance-rates-letters |
| REG-I-T1a-ST2 | “Personal Allowance”; “£12,570”; “Basic rate”; “20%”; “Higher rate”; “40%”; “Additional rate”; “45%” | https://www.gov.uk/government/publications/rates-and-allowances-income-tax/income-tax-rates-and-allowances-current-and-past |
| REG-I-T1e-ST2 | “Basic rate”; “10.75%”; “Higher rate”; “35.75%”; “Additional rate”; “39.35%” | https://www.gov.uk/government/publications/rates-and-allowances-income-tax/income-tax-rates-and-allowances-current-and-past |
| REG-I-T7d-ST3 | “2026 to 2027”; “£3,000”; “£1,500” | https://www.gov.uk/guidance/capital-gains-tax-rates-and-allowances |

No row values, status, scope note or source URL in OA-20261219-32 is otherwise changed.

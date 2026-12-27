---
id: OA-20261212-11
type: brief-deliverable
question: Do the FYE 2023 household tax amounts and tax-to-gross-income percentages attributed to the Civitas report match its cited tables and figures?
in-reply-to: 395r
supersedes: none
repo-commit: 6b9e59f
sources: https://www.civitas.org.uk/content/files/Balancing-taxes-and-benefits.pdf (read 2026-12-12, Table 4.1 and Figure 3.3, PDF pp. 16 and 15); https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/theeffectsoftaxesandbenefitsonhouseholdincome/2024 (read 2026-12-12)
verified: read-only
confidence: high
status: new
---

## Answer

The five household tax totals and five tax-to-gross-income percentages in the sample match the Civitas report exactly. The five gross-income values in I-H3a-e are not printed as such in Table 4.1; they are derived by dividing each quintile's reported total tax by its reported tax share. The source is FYE 2023, so it is a valid match to that historical year, not a current FYE 2024 estimate.

## Evidence

Read 2026-12-12. Daniel Lilley and Ellen Pasternack, *Balancing taxes and benefits: The net recipience puzzle* (Civitas, February 2025), Table 4.1, PDF p. 16, and Figure 3.3, PDF p. 15.

**Five direct matches from Table 4.1:**

| Parameter | Register | Table 4.1 | Result |
|---|---:|---:|---|
| I-H1a | £8,829 | £8,829 | Match, reported |
| I-H1b | £11,251 | £11,251 | Match, reported |
| I-H1c | £16,011 | £16,011 | Match, reported |
| I-H1d | £23,436 | £23,436 | Match, reported |
| I-H1e | £52,441 | £52,441 | Match, reported |

**Five percentage matches from Figure 3.3:**

I-H1f to I-H1j are 37.9%, 29.1%, 30.1%, 31.8% and 37.1% of gross income for the five quintiles. Figure 3.3 gives the same sequence.

**Derived gross-income values:**

I-H3a to I-H3e are £23,296, £38,663, £53,193, £73,698 and £141,350. They reproduce, to rounding, as total tax divided by the corresponding total-tax share:

- £8,829 / 37.9% = £23,296
- £11,251 / 29.1% = £38,663
- £16,011 / 30.1% = £53,193
- £23,436 / 31.8% = £73,698
- £52,441 / 37.1% = £141,350

These five are derived, not reported in Table 4.1. The source table also reports original income, which is a different measure and must not be substituted for gross income.

The report states that the quintiles are based on equivalised household disposable income, while the table reports average household amounts. It also notes that the underlying ONS series is 2022/23. ONS has since published FYE 2024 ETB data (25 September 2025), so this is a one-year older comparison source, not a current-year estimate.

## What I could not check

I did not re-run the ONS survey analysis or check the source workbook behind Civitas. I did not validate the other SH1-derived rows beyond the sample above.

## Suggested next step

Keep the FYE 2023 values as historical observations, but label I-H3a-e as derived from the tax amounts and percentages. Do not mix them with FYE 2024 ETB rows without an explicit year label.

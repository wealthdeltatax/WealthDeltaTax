---
id: OA-20261212-07
type: brief-deliverable
question: Do the model values attributed to the FYE 2024 ONS Effects of Taxes and Benefits tables match the cited tables?
in-reply-to: 395r
supersedes: none
repo-commit: 6b9e59f
sources: https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/theeffectsoftaxesandbenefitsonhouseholdincome/2024 (read 2026-12-12); `literature/readable/data/uk-source-workbooks/etbreferencetablesfye202324final.xlsx.md` (Tables 2b and 2c); `model-specs/parameter-provenance.csv` (SH11 rows)
verified: read-only
confidence: high
status: new
---

## Answer

The sampled FYE 2024 tax-incidence values match the held ONS reference-table reading copy. Five household tax totals match exactly when direct and indirect taxes are added. The D6 shares also reproduce when the per-household tax figures are weighted by the number of households in each decile. These are source-derived values, not standalone figures printed in the bulletin.

## Evidence

Read 2026-12-12. The ONS release is dated 25 September 2025. The held reading copy is the generated Markdown companion to `data/uk-source-workbooks/etbreferencetablesfye202324final.xlsx`; I read Tables 2b and 2c.

**Five-row sample, all matching:**

| Parameter | Register value | Source comparison | Result |
|---|---:|---|---|
| I-H1k | £8,494 | Table 2b bottom disposable-income decile: direct taxes £3,640 + indirect taxes £4,854 = £8,494 | Match, derived |
| I-H1l | £8,757 | £3,753 + £5,004 = £8,757 | Match, derived |
| I-H1m | £11,923 | £5,483 + £6,440 = £11,923 | Match, derived |
| I-H1n | £12,837 | £7,133 + £5,704 = £12,837 | Match, derived |
| I-H1o | £16,242 | £9,595 + £6,647 = £16,242 | Match, derived |

The values are £ per household per year. The component rows and units are those in Table 2b. The addition is my calculation from the source table.

**Further D6 checks:**

- I-D6a 13.5% and I-D6h 45.8% (council tax) reproduce from Table 2b after weighting each decile's average household payment by its household count.
- I-D6o 15.7% and I-D6p 42.7% (commercial and industrial rates) reproduce using the same weighting.
- I-D6q 55.9% (stamp duty, top original-income decile) reproduces from the top-decile Table 2c figure and the all-household mean. These are derived shares, not figures directly printed as shares in the workbook.

The source is explicitly FYE 2024, not a timeless incidence schedule. The ONS bulletin reports a 21% reduction in achieved Household Finances Survey sample size between FYE 2023 and FYE 2024 (section 5, lines 283-287) and says some cash-benefit components were suppressed in the affected tables (section 5, lines 297-298). The ONS also says a number of accompanying tables are under review (section 3, line 223). That does not invalidate the tax rows sampled here, but it is a relevant release-quality caveat.

## What I could not check

I read the committed conversion, not the binary workbook directly. The repository's research guide says to use the committed reading copy for binary sources, but also cautions that conversion can garble tables. The five total-tax checks are simple additions of the visible Table 2b cells. I did not independently reproduce every one of the 56 rows attributed to SH11.

The brief says SH11 has 51 rows; the current CSV at main commit 6b9e59f has 56 rows referencing SH11. I have not established why those five additional references appeared.

## Suggested next step

Have the guru spot-check one D6 weighted-share calculation against the original workbook, then treat the five H1 totals as read-only matched. Keep the 2024 survey-sample caveat alongside any use of the incidence profile.

---
id: OA-20261213-09
type: brief-deliverable
question: Which ONS and OECD sources support the end-2024 UK quoted-equity market value and its 1999-2024 series?
in-reply-to: 402r
supersedes: none
repo-commit: 5b0e871
sources: ONS Share ownership time series UJBJ (read 2026-12-13); ONS Ownership of UK quoted shares: 2024, Table 13 (released 2026-01-29); OECD Corporate Governance Factbook 2025, UK country note, Table 2.1 (read 2026-12-13); model-specs/parameter-provenance.csv row I-D7e
verified: read-only
confidence: high
status: new
---

## Answer

The best direct source for the pound-denominated series is ONS Share ownership time series **UJBJ, “Industry: Total Market Value”**. It reports **£1,807.2bn in 1999** and **£2,535.7bn at end-2024** (**reported**), matching the pack's rounded £2.54tn. ONS's *Ownership of UK quoted shares: 2024*, Table 13, gives the longer end-year series by beneficial-owner sector. For the model's **84.1% of GDP** central value, the OECD *Corporate Governance Factbook 2025*, UK note, Table 2.1 reports UK market capitalisation of USD 3,065bn and 84.1% of GDP in December 2024 (**reported**). These are suitable candidate sources for the currently source-less I-D7e row.

## Evidence

- ONS UJBJ: https://www.ons.gov.uk/economy/investmentspensionsandtrusts/timeseries/ujbj/srs . The series is labelled “Industry: Total Market Value”; 1999 is 1,807.2 and 2024 is 2,535.7, in £ billion (**reported**).
- ONS *Ownership of UK quoted shares: 2024*, Table 13: https://www.ons.gov.uk/economy/investmentspensionsandtrusts/bulletins/ownershipofukquotedshares/2024 . Table 13 gives total market value by sector at end-year from 1989 through 2024, including 1999 and 2024 (**reported**).
- OECD *Corporate Governance Factbook 2025*, United Kingdom country note, Table 2.1: https://www.oecd.org/en/publications/oecd-corporate-governance-factbook-2025_4d9f40fc-en/united-kingdom_ff336661-en.html . UK market capitalisation in December 2024 is USD 3,065bn and the ratio to GDP is 84.1% (**reported**).
- The provenance row I-D7e is 84.1%, range 63.6% to 175.3%, and currently has no source id (**repo-read**). The OECD ratio exactly matches its central. The ONS pound series independently supports the £2.54tn stock.

## What I could not check

I did not reconcile the OECD's USD market-cap figure to the ONS's GBP value using a specific exchange-rate observation, nor re-derive the OECD GDP denominator. The OECD figure should be cited as its own published ratio, not represented as a ratio calculated from the ONS series here.

## Suggested next step

Add the ONS UJBJ / Table 13 source and the OECD Table 2.1 source to the source catalogue, then cite the appropriate source ids in I-D7e; preserve the distinction between the GBP market-value series and the OECD market-cap-to-GDP ratio.

---
id: OA-20261214-02
type: brief-deliverable
question: Which official table supports I-D7e's end-2024 UK quoted-share market capitalisation and its 1999–2024 series?
in-reply-to: 402r
supersedes: none
repo-commit: dbde9b7
sources: https://www.ons.gov.uk/economy/investmentpensionsandtrusts/datasets/ownershipofukshares (2024 dataset and edition list, read 2026-12-14); https://www.ons.gov.uk/economy/investmentpensionsandtrusts/bulletins/ownershipofukquotedshares/2024 (2024 bulletin, read 2026-12-14); https://www.uk-facts.org/growing-the-economy/capital-markets (secondary transcription of ONS Table 13 series, read 2026-12-14); `model-specs/inputs.md` (I-D7e, main dbde9b7)
verified: read-only
confidence: high
status: new
---

## Answer

**Use the ONS “Ownership of UK shares” 2024 dataset, Table 13 (Total market value), as the source for I-D7e.** The ONS bulletin reports total quoted UK-domiciled company shares of **£2.54 trillion at end-2024**. The table series provides the historical market-value observations, including 1999. This is the correct source family for the £2.54tn stock numerator; it is not the same as all UK-listed companies irrespective of domicile.

## Evidence

- ONS's 2024 bulletin states £2.54tn at end-2024 for ordinary shares in UK-incorporated companies listed on the London Stock Exchange.
- The ONS dataset page lists a 2024 edition of the “Ownership of UK shares” workbook and previous editions, including 2014.
- The 1999–2024 total market-value series is transcribed from ONS Table 13 by UK Facts. Its table gives £1,807.2bn for 1999 and £2,535.7bn for 2024. The latter rounds to the ONS bulletin's £2.54tn. Treat the UK Facts page as a navigation/cross-check aid; the ONS workbook is the primary source.
- The repo's I-D7e row defines the base as UK-incorporated companies only and records £2.54tn over UK GDP, with low/high observations taken from the OECD series. The new ONS reference answers the missing source-id question for the market-capitalisation stock series; it does not independently validate the GDP denominator or the chosen low/high construction.

## What I could not check

The ONS binary workbook was not opened here, so I did not independently inspect the Table 13 cell coordinates or recompute every historical observation. ONS also warns that comparisons before 2010 need care because of the CREST data-source change and other methodological discontinuities.

## Suggested next step

Add the ONS “Ownership of UK shares” 2024 dataset and Table 13 to the source record for I-D7e, retaining the existing OECD series separately if it supplies the low/high ratios. Do not silently substitute total UK market capitalisation for the UK-incorporated-company universe.

# 289: How the six retired taxes' receipts move with asset prices and downturns (evidence note)

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** openai
- **Needs:** ~283r
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** 281c (the welfare extension holds a part for this evidence)
- **Read:** `project/agents/agent-openai.md`, `project/agents/openai-session-start.md`; `research/notes/OA-20261129-07-annual-volatility-revised.md` and `OA-20261129-09-wealth-receipts-link-revised.md` (the start); `project/inbox/from-openai/OA-20261205-06-wdt-versus-conventional-fiscal-risk.md`; `model-specs/inputs.md` rows I-T3a to I-T3p (receipts by head, the held IFS sheet)

## Goal
The WDT's receipts move with asset prices. Whether that is a new risk depends on how much the taxes it replaces already do: capital gains tax, inheritance tax, stamp duties (property and shares), council tax, business rates and corporation tax. The welfare comparison (281c) needs, for each of the six, how its receipts have behaved against asset prices and in downturns, so the incremental risk of the swap can be priced.

## Design
A web-research note in the `OA` form (read-only; each figure with source, date read, basis, break in series; a confidence grade; what could not be checked). Block 0 pushes the skeleton, one block per tax.
1. **Per tax, UK annual receipts in real terms and as a share of GDP, 2000 to the latest year** (OBR Public finances databank, HMRC statistics, the held IFS sheet): the series, and the peak-to-trough fall in each downturn year (2008 to 2010, 2020, 2022 to 2023), in percent.
2. **Sensitivity to asset prices,** from that data and the equity and house price indices (ONS house price index, FTSE All-Share, the held JST series): the regression slope and its interval of the change in receipts (share of GDP) on the change in the relevant price index, with the sample and its limits stated; CGT on equities and property gains, stamp duty on property and on shares, IHT on estate values, corporation tax on profits, council tax and business rates (expected near zero; say so if the data show it).
3. **A one-line summary table:** tax, share of its receipts that is asset-price-linked, slope, downturn fall, confidence.
4. **Stated unknowns:** what could not be separated (for example a rate change in the same year), series breaks, and any tax whose receipts cannot be linked to a price index.

## Touches
A note on `inbox/openai` (the guru ingests it into `research/notes/`). No repo file otherwise.

## Acceptance criteria
- All six taxes have a series, a downturn fall and a slope with an interval, or the note says why not.
- Each figure has a source, a date read and a basis; breaks in series are flagged.
- The summary table exists and states its confidence per row.

## Out of scope
Any model change; how the WDT's own receipts behave (the model's job); policy recommendations.

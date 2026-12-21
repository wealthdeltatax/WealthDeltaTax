# 283: Evidence for the corporate levy: listed-equity base, who holds it, the levy rate, and what companies pay in tax (evidence note)

- **Status:** done (retired, in `done/`); the Status line was left at `ready` and corrected 2026-12-21 by the guru on the audit findings (418c parts A and B)
- **Agent:** openai
- **Needs:** none
- **Length:** 1
- **Author/date:** K. Ogata with the guru, 2026-12-05
- **Depends on:** none (284c is the model side; this is the evidence)
- **Read:** `project/agents/agent-openai.md` and `project/agents/openai-session-start.md`; `papers/legacy/6_Corporate_Architecture.md` (abstract, §1, the glossary, §9.5 calibration register); `model-specs/inputs.md` rows I-D7a to I-D7d; `results/corporate-levy/treatment.md`; `research/notes/OA-20261202-03-uk-wealth-gdp-evidence.md` (the form and the confidence grades to match)

## Goal
The model's corporate levy is a constant 2.82% of GDP taken from v2. The author wants it rebuilt as paper 6's collection device (levy on the listed companies' market-capitalisation gain; native shareholders credited against their own WDT; loss years nothing), and tied to a P10 to P90 range of the levy rate. This note supplies the numbers that rebuild needs, and the effective rate companies pay today, which is the size the levy is judged against.

## Design
A web-research note in the `OA` form (read-only; each figure with source, date read, basis, break in series; a confidence grade; what could not be checked listed). Cap about 12 figures. Block 0 pushes the note skeleton with every section marked pending before any source is opened; each later block fills one section.
1. **Listed equity base.** UK-listed companies' domestic market capitalisation over GDP: latest year and 1995 to latest range, with two sources (for example the London Stock Exchange or the World Federation of Exchanges, and the ONS balance sheet's quoted-shares liability of UK corporations). Low, central, high.
2. **Who holds it.** ONS "Ownership of UK quoted shares": shares of the value held by the rest of the world, UK insurance companies and pension funds, individuals, other financial institutions, public sector and charities; latest year and the last ten years. Then, as a labelled judgement and not a statistic: which part sits inside the UK household base (direct holdings, and UK pension and insurance holdings that belong to households), and which outside it (rest of the world, corporate and public holders). Low, central, high for the outside share.
3. **The levy rate.** What paper 6 sets for the provisional rate (at least the entry-level rate, tau_0; the higher unresolved rate, tau_h) and its calibration register; the range the paper allows. If the paper gives none, say so.
4. **Effective rate paid by companies.** From HMRC's Corporation Tax statistics (latest and the last five editions): liabilities, taxable profits after reliefs and before reliefs if published, the capital allowances and group relief totals, the share of companies with no liability and the share of liabilities from the largest, and any effective rate HMRC, the OBR, the IFS or the OECD publishes (effective average and marginal rates). Give the ratio liabilities over trading profits (the guru's calculation from the 2026 edition is 87.9 / 454.9 = 19.3%, to be checked) and receipts over gross operating surplus of private non-financial and financial corporations, each with its basis. State the difference between the statutory 25% and 19% and what is actually paid, and why (allowances, reliefs, losses, small profits).
5. **Corporate profits as a share of GDP:** gross operating surplus of private non-financial corporations, and of financial corporations, over GDP, latest and ten-year range.
6. **Stated unknowns:** the share of UK listed market capitalisation that is a dual-listed or foreign-domiciled company's, and buybacks and issuance (paper 6 settles their treatment); list what the sources do not give.

## Touches
A note on `inbox/openai` (the guru ingests it into `research/notes/`). No repo file otherwise.

## Acceptance criteria
- Every figure has a source, a date read and a basis; breaks in series are flagged.
- Items 1, 2, 4 and 5 each give a low, a central and a high, or say why not.
- The effective-rate item shows its arithmetic and says which measure is closest to "what a company pays per pound of profit".
- What could not be checked is listed.

## Out of scope
Any model change; any recommendation on the levy design; the market sensitivity of the six retired taxes (289r).

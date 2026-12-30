# 543c S1: choices

No model change. `run.py` prices one holder at a time on the kernel; `tables.py` lays the chance of a call over those cells. Workflow `543c-declaration-envelope.yml`.

## The holder
- Route D, study schedule (4% entry, 90% ceiling), threshold index 1, horizon 30 years, rules as ruled (units, lower-of cap), as 512c.
- Opening value 0.5, 10 or 100 (GBP m), declared at `ratio x true`, grandfathered untaxed.
- **Two strategies**, the reading of "redeclaring every five years and once at entry": (a) soft reset at `ratio x true` in years 5, 10, 15, 20, 25; (b) the entry figure only, then held. Each is compared with ratio 1 in the same strategy.
- Ends: sale at the true price in year 30, or death then (heir sells a year later).
- Paths (listed, not weighted): flat, doubling, 10 times, fall to 0.3, 3 times and back, volatile. `run.py` `PATHS`.
- Ratios 0.5 to 1.6 by 0.025, and 0.1, 0.25, 0.4, 1.75, 2, 3, 5, 7.5, 10.

## The check
- A look happens when a figure is declared (entry and each soft reset). Variant: the held figure of (b) is also looked at every five years.
- Each body's log estimate errs by a normal with spread sigma, correlation rho between the three; margin m for all three; the flagging body uses the same m (varied). Both directions. Independent draws at each look (variant: one draw for the asset's life).
- After a call: auction at `price x true`; a higher price is assessed, a lower one moves the basis down with no refund; fee paid; the holder declares truly afterwards. The owner keeps the asset.

## sigma (sd of log estimate over true value)
Sources are read through the web fetch tool's summaries, not checked against the originals. None measures a valuation body's error on a held asset.

| type | low, central, high | basis |
|---|---|---|
| property | 0.07, 0.10, 0.15 | MSCI, Valuation and Sale Price Comparison 2025: UK commercial mean absolute difference 7.4% in 2025, 7.4 to 13.9% over 2000 to 2025 (x 1.25 for a normal sd: 0.09 to 0.17). Giacoletti, Idiosyncratic Risk in Housing Markets: transaction noise 0.08 to 0.14 (California homes). Low is assumed. |
| private company | 0.25, 0.45, 0.60 | Lie and Lie, multiples valuation of listed US firms: log error interquartile range 0.61 (EV/EBITDA) to 0.69 (P/E), so sd about 0.45 to 0.5 (/1.349). A proxy; low and high are assumed. |
| chattels and art | 0.20, 0.30, 0.40 | **Assumed.** Nearest figure: Korteweg, Kraussl and Verwijmeren, idiosyncratic return sd 0.199 for paintings (period not stated; a return spread, not an appraisal error). |
| other | 0.20, 0.35, 0.50 | **Assumed.** |

- MSCI: https://www.msci.com/downloads/documents/indexes/real-assets/real-estate-methodology-documents/index-and-methodology-review/Valuation-and-Sale-Price_Comparison-2025.pdf
- Giacoletti: https://www.stern.nyu.edu/sites/default/files/assets/documents/MarcoGiacolettiJMP-1.pdf
- Lie and Lie: https://www.biz.uiowa.edu/faculty/elie/valbymult.pdf
- Korteweg and others: https://www.aeaweb.org/conference/2016/retrieve.php?pdfid=20561&tk=KtNiTaab

## Assumed, no source
- m at 0, 1, 2, 3 sigma (brief); rho 0, 0.3, 0.6 (brief).
- Fee GBP 20k a call (0 and 100k beside it).
- Price over true value 1; thin market 0.9; deterred bidders 0.8.
- Share of declarations the bodies can look at: 100%; 25% and 5% beside it.

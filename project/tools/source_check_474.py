#!/usr/bin/env python3 -I
"""474r: the R13 reader note (OA-20261220-16) into the ledger, the OECD2025 bibliography correction, the H3f evidence.

    python3 -I project/tools/source_check_474.py     # idempotent; rows carry the [474r] tag

Opens no web page. The ledger is a CRLF file: csv.writer is used with newline="" so the line ending is kept (rule 14).
The register is not edited: I-H3f waits for the author; T5d and T6l are routed to a source hunt.
"""
import csv, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import source_check as sc

LEDGER = sc.OUT / "ledger.csv"
TAG, NOTE, DATE = "[474r]", "OA-20261220-16", "2026-12-21"
BY = "source_check_474.py (agent 5)"
CAV = "reader note %s (read 2026-12-20; unverified; not hashed; the reader is not the note's author)" % NOTE
GOV = "https://www.gov.uk/government/statistics/capital-gains-tax-statistics/capital-gains-tax-commentary--2"
ROWS = {
    "REG-I-T5a-ST6": ("verified-by-reader", "found: %s: HMRC CGT commentary, Holding periods, Table 7, 2023 to 2024; quote: “The median average holding period is between one and 2 years for listed shares”; bands listed 1 to 2 (listed), 2 to 3 (unlisted), 10 to 15 (residential), 15 to 20 (agricultural, commercial, industrial); these are the register's bands, the 2.5 and 12.5 to 17.5 are the register's own midpoints; %s" % (CAV, GOV)),
    "REG-I-T5d-ST6": ("source-not-found", "[item-absent] not-found: %s: the HMRC commentary has no 2020 top-5,000 share; the 52%% in its headline is the 2024-25 gains of people above the additional-rate threshold, not a substitute (no record found is evidence, not proof). Routed to a source hunt for the real publication (results/416r-source-check/source-hunt-474r.md); %s" % (CAV, GOV)),
    "REG-I-T6l-ST6": ("source-not-found", "[item-absent] not-found: %s: the CGT commentary has no figure for accrued gains sheltered by business relief at death; it is a CGT publication (no record found is evidence, not proof). Routed to a source hunt (inheritance-tax side); the register already says 'not found' for this row; %s" % (CAV, GOV)),
    "REG-I-T7e-ST3": ("verified-by-reader", "found: %s: GOV.UK, Tax when you sell your home, Private Residence Relief; quote: “You do not pay Capital Gains Tax when you sell (or ‘dispose of’) your home if all of the following apply:”; the rule is on that page, not on the rates page the register cites (locator error: cite https://www.gov.uk/tax-sell-home); https://www.gov.uk/tax-sell-home" % CAV),
    "REG-I-H5e-SH9": ("mismatch", "[found-not-supportive] %s: the abstract and landing page name the Frisch additive-preferences approach as one of four methods and give the pooled best guess 1.5; they print no separate Frisch coefficient, so 1.553 is neither confirmed nor contradicted by this read (the register cites pp. 24 to 28 of the PDF, last 13,689 characters not read); the pooled 1.5 is not the Frisch value; https://www.lse.ac.uk/granthaminstitute/publication/non-identical-quadruplets-four-new-estimates-of-the-elasticity-of-marginal-utility-for-the-uk-working-paper-121/"),
    "REG-I-T1e-ST2": ("judgement", "[definition-or-vintage] ambiguous: %s: GOV.UK, Income Tax rates and allowances, 2026 to 2027: income tax 20%%, 40%%, 45%%; dividends 10.75%%, 35.75%%, 39.35%%; no schedule is labelled investment income. The register row mixes the two: low 10.75 (dividends, basic), central 35.75 (dividends, higher) and 40 (savings and other, higher), high 39.35 (dividends, additional) and 45 (savings, additional); every number in the row is on the page, but one row carries two schedules and omits savings at the basic rate (20); the author may split it (dividend row, savings row); https://www.gov.uk/government/publications/rates-and-allowances-income-tax/income-tax-rates-and-allowances-current-and-past" % CAV),
    "BIB-OECD2025": ("verified-by-reader", "record-differs: %s: the record is Hourani and Perret, Taxing capital gains: Country experiences and challenges, OECD Taxation Working Papers No. 72, OECD Publishing, Paris, 26 February 2025, DOI 10.1787/9e33bd2b-en; the held entry's title, series and URL (5f4b6a8d) are wrong; entry corrected in references.bib (474r, the guru approves); https://www.oecd.org/en/publications/taxing-capital-gains_9e33bd2b-en.html" % CAV),
}
H3F = ("[474r] HELD (author). Re-read 2026-12-21 by agent 5 on the ONS Main points page (WebFetch summary, not hashed): all four figures are published and each belongs to one measure: "
       "mean equivalised ORIGINAL income, richest fifth £116,600, poorest fifth £9,600; equivalised DISPOSABLE income, richest fifth £85,600, poorest fifth £15,200; mean equivalised FINAL income £85,100 and £25,700. "
       "The register row already holds disposable 15,200 and 85,600 and original 116,600, so the 460r hold was right (do not write 9,600 and 116,600 as the disposable pair) but nothing is missing: the row's three cells mix measures (low poorest disposable, central richest disposable, high richest original). Recommendation in report section 13; https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/theeffectsoftaxesandbenefitsonhouseholdincome/2024")


def main():
    with open(LEDGER, newline="", encoding="utf-8") as f:
        rd = csv.DictReader(f); rows = list(rd)
    byid = {r["id"]: r for r in rows}
    n = 0
    for i, (st, ev) in ROWS.items():
        r = byid[i]
        if r["evidence"].startswith(TAG):
            continue
        r["evidence"] = ("%s %s | earlier: %s" % (TAG, ev, r["evidence"]))[:1900]
        r["status"], r["checked_by"], r["checked_on"] = st, BY, DATE
        n += 1
    r = byid["REG-I-H3f-SH2"]
    if not r["evidence"].startswith(TAG):
        r["evidence"] = (H3F + " | earlier: " + r["evidence"])[:1900]; r["checked_by"], r["checked_on"] = BY, DATE; n += 1
    with open(LEDGER, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, sc.COLS); w.writeheader(); w.writerows(rows)
    print(n, "rows changed")


if __name__ == "__main__":
    main()

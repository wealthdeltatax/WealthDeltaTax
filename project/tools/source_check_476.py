#!/usr/bin/env python3 -I
"""476r: the I-H3f split (I-H3f1 poorest fifth, I-H3f2 richest fifth) and the I-T6l gap in the ledger.

    python3 -I project/tools/source_check_476.py     # idempotent; rows carry the [476r] tag

Opens no web page. The ONS Main points page cannot be fetched from the shell, so the figures are reader-labelled, not hashed.
The ledger is CRLF; csv with newline="" keeps it (rule 14).
"""
import csv, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import source_check as sc

LEDGER = sc.OUT / "ledger.csv"
TAG, DATE, BY = "[476r]", "2026-12-21", "source_check_476.py (agent 5)"
URL = "https://www.ons.gov.uk/peoplepopulationandcommunity/personalandhouseholdfinances/incomeandwealth/bulletins/theeffectsoftaxesandbenefitsonhouseholdincome/2024"
HOW = "agent 5 re-read 2026-12-21 (WebFetch summary of the ONS Main points page, not stored or hashed; the page could not be fetched from the shell)"
NEW = {
    "REG-I-H3f1-SH2": ("I-H3f1", "Equivalised household income, poorest fifth, FYE 2024: original, disposable and final (016g M-5)", 15200,
                       "mean equivalised, poorest fifth: original £9,600 (low), disposable £15,200 (central), final £25,700 (high). Quotes: “5.6 times larger than the poorest fifth (£15,200)” (disposable); “12.2 times larger than the poorest fifth (£9,600)” (original); “…final incomes for the richest fifth and poorest fifth were £85,100 and £25,700 respectively”"),
    "REG-I-H3f2-SH2": ("I-H3f2", "Equivalised household income, richest fifth, FYE 2024: final, disposable and original (016g M-5)", 85600,
                       "mean equivalised, richest fifth: final £85,100 (low), disposable £85,600 (central), original £116,600 (high). Quotes: “After cash benefits and direct taxes, this reduced to £85,600 for the richest fifth” (disposable); “The richest fifth had a mean equivalised household income before taxes and benefits of £116,600” (original); final as above. The page does not call the disposable and final figures a mean; it calls the original figures one"),
}


def main():
    with open(LEDGER, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    n = 0
    k = next((i for i, r in enumerate(rows) if r["id"] == "REG-I-H3f-SH2"), None)
    if k is not None:
        old = rows.pop(k)
        for j, (i, (rid, claim, val, ev)) in enumerate(NEW.items()):
            r = dict(old)
            r.update(id=i, where="data/input-register/inputs.json#" + rid, claim=f"{rid}: {claim}", value=str(val), locator="Main points",
                     status="verified-by-reader", method="web-only", checked_by=BY, checked_on=DATE,
                     evidence=f"{TAG} split from I-H3f (author, 476r); {HOW}: {ev}; {URL} | the 460r and 474r hold is lifted: no figure was missing, the old row mixed measures | earlier: {old['evidence'][:600]}")
            rows.insert(k + j, r); n += 1
    for r in rows:
        if r["id"] == "REG-I-T6l-ST6" and TAG not in r["evidence"][:8]:
            r["evidence"] = f"{TAG} GAP (author, 476r): business relief is an inheritance-tax relief and does not enter capital gains tax (gains are forgiven at death, I-T7f), so no CGT publication carries this figure; the label source-not-found stays; no reader batch, not to be chased again | earlier: {r['evidence']}"[:1900]
            r["checked_by"], r["checked_on"] = BY, DATE; n += 1
    with open(LEDGER, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, sc.COLS); w.writeheader(); w.writerows(rows)
    print(n, "rows changed;", len(rows), "rows")


if __name__ == "__main__":
    main()

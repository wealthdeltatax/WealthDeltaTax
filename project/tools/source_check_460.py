"""460r: apply the author's rulings (454r), the 458r apply-without-author table and the agent-held rows to the ledger.

Reads research/source-check/ledger.csv, edits named rows, writes it back. Idempotent: a row already carrying the 460r tag is left as it is.
The register, the bibliography and the statement were edited by hand in the same brief; this tool makes the ledger agree with them.

  python3 -I project/tools/source_check_460.py
"""
import csv, datetime, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import source_check as sc          # noqa: E402
import source_check_453 as m453    # noqa: E402

ROOT, OUT = sc.ROOT, sc.OUT
TODAY = datetime.date.today().isoformat()
TAG = "[460r]"
BY = "source_check_460.py (agent 5)"
rows = list(csv.DictReader(open(OUT / "ledger.csv")))
byid = {r["id"]: r for r in rows}
log = []


URLS = {"OA-C44": "https://www.nbim.no/en/news-and-insights/reports/2025/annual-report-2025/web-report-annual-report-2025/", "REG-I-T1d-ST4": "https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/earningsandworkinghours/bulletins/annualsurveyofhoursandearnings/2026"}


def setr(i, status=None, evidence=None, value=None, url=None, **kw):
    r = byid[i]
    if r["evidence"].startswith(TAG):
        return
    if status:
        r["status"] = status
    if value is not None:
        r["value"] = str(value)
    for k, v in kw.items():
        r[k] = v
    ev = f"{TAG} {evidence} | earlier: {r['evidence']}"[:1500]
    if r["status"] == "verified-by-reader" and "http" not in ev:
        ev += " | url: " + (url or re.search(r"https?://\S+", r["source"] + " " + r["where"]).group(0) if (url or re.search(r"https?://\S+", r["source"] + " " + r["where"])) else URLS.get(i, ""))
    r["evidence"] = ev
    r["checked_by"], r["checked_on"] = BY, TODAY
    log.append((i, r["status"]))


R = "ruled by the author (454r), applied 460r"
# ---- the register rows the author ruled on (value, range and label now in model-specs/inputs.md)
setr("REG-I-M5m-S28", "verified-by-reader", f"{R}: register range 15 to 16; the 16 is the party's 2024 budget paper (Investing in Hope, p. 3), read by the reader; 15 is the figure first entered", value=15)
setr("REG-I-M8a-S31", "verified-by-reader", f"{R}: low 8 labelled as the Resolution Foundation package (share CGT aligned with dividend tax, property gains taxed like wages, gains indexed), before behaviour, 2029-30")
setr("REG-I-M8a-S32", "verified-by-reader", f"{R}: high 12 is the static maximum (Advani, Hughson, Summers; all taxable gains at income-tax rates, static, no year stated); the central 10 stays only as a midpoint marker, not a source figure")
setr("REG-I-M8b-S31", "verified-by-reader", f"{R}: range 2 to 2.3; low 2 is the Resolution Foundation, high 2.3 the IFS")
setr("REG-I-M8g-S31", "verified-by-reader", f"{R}: both horizons shown, -4 at five years and -10 long run, each labelled")
setr("REG-I-D7d-S43", "verified-by-reader", f"{R}: register central and high 101.5, latest HMRC bulletin (Business Taxes, Figure 4 commentary: 'receipts in 2025 to 2026 are £101.5 billion'; read by the reader, OA-20261219-09); the BDO 100.4 is an earlier vintage; S43 source row rewritten", value=101.5,
     source="HMRC, Tax receipts and National Insurance contributions for the UK, Business Taxes, Figure 4 commentary (latest bulletin; vintage named in the register)")
setr("REG-I-W1a-SW1", "verified-by-reader", f"{R}: range 11 to 18; 18 = Norwegian 10th-90th percentile gap, unconditional (p. 139, Figure 5); 11 = before-tax gap controlling for risk and demographics (p. 156, Table 9); the after-tax 10 (p. 141) is outside the range")
setr("REG-I-W1b-SW1", None, f"{R}: 4.5 kept, labelled derived and low confidence; $1 in 2004 became $2.4 (top 0.1%) and $1.5 (75th percentile) by 2015 (p. 164, Figure 12 text), annualised 8.3% and 3.8%; the source prints no annual gap")
setr("REG-I-W5c-SW4", "verified-by-reader", f"{R}: range 16.5% to 18% with 23% as the stress case (the share if the estimated missing top wealth is captured, Resolution Foundation, Before the fall)", value=16.5)
for i in ("REG-I-T1d-ST4", "REG-I-T1d-ST1", "REG-I-T1d-ST2"):
    if i in byid:
        setr(i, "verified-by-reader" if i.endswith("ST4") else None,
             f"{R}: April 2026 median; recipe ASHE median weekly 811.20 x 52 = 42,182.40; income tax 20% x (42,182.40 - 12,570) = 5,922.48; employee NICs 8% x 29,612.40 = 2,368.99; total 8,291.47 = 19.66% of gross. 811.20 is a reader figure, not a held cell",
             value=19.66, recipe="(0.20*(811.20*52-12570)+0.08*(811.20*52-12570))/(811.20*52)*100 = 19.657")
setr("REG-I-H3f-SH2", None, "HELD, not applied: the ruling's £9,600 and £116,600 are original income, not disposable income (brief 460r, open point 3)")
# M8b-S30 locator and S33 removal
r = byid["REG-I-M8b-S30"]
if m453.pdf_has(r, r"2\.3 billion", 142):
    setr("REG-I-M8b-S30", "verified-number", "locator PDF p. 142 (chapter p. 20), '2.3 billion' on that page of the held file; register range 2 to 2.3", locator="PDF p. 142")
setr("REG-I-M8b-S33", None, "S33 is no longer cited by I-M8b (the register row now cites S31 and S30 only; the slides sentence is dropped, author ruling 454r); the row stays so the ledger and the 462r classification agree")
# ---- 458r apply-without-author
r = byid["REG-I-D4d-S6"]
if m453.pdf_has(r, r"between 14\.4% and 16\.5%", 3):
    setr("REG-I-D4d-S6", "verified-number", "S6 attributes the low 14.4 only ('between 14.4% and 16.5%', held file p. 3); the central 18.0 is attributed to S5 p. 29", value=14.4, locator="PDF p. 3")
r = byid["REG-I-M5p-S29"]
setr("REG-I-M5p-S29", "verified-by-reader", "reader quote (OA-20261219-07, the R06 row next to it): 'wealth after mortgages and other debt above GBP 500,000 per individual'; quote re-attached to M5p, which cites GBP 500,000 per individual")
for n in range(1, 11):
    i = f"REG-I-H2a{n}-SN3"
    if i in byid:
        import source_check_run as run
        st, ev = run.check_internal(byid[i])
        byid[i]["status"], byid[i]["evidence"], byid[i]["checked_on"], byid[i]["checked_by"] = st, f"{TAG} {ev}", TODAY, BY
        log.append((i, st))
# ---- OpenAI-statement rows
setr("OA-C44", "verified-by-reader", f"{R}: range 3.81 to 3.86 x GDP; 21,268bn (NBIM) over 5,584.944bn = 3.808, over 5,511.3bn (OECD Economic Surveys: Norway 2026, total GDP, read in OA-20261220-01) = 3.859; the statement quotes the range and names both vintages", value="3.81 to 3.86",
     recipe="21268/5584.944 = 3.808; 21268/5511.3 = 3.859")
setr("OA-C47", "judgement", f"{R}: value set to 2.33; arithmetic 1000^(1/300)-1 = 2.33% a year; the statement already says about 2.3%; no held file, so not derived-verified", value=2.33, recipe="1000**(1/300)-1 = 0.02333")
setr("OA-WEB-calpers-size", "judgement", f"{R}: use $650.5bn (30 June 2026, draft report); 600.2 (31 Dec 2025) kept only as an earlier dated point; chosen on reader prose, no verbatim quote, not promoted", value=650.5)
setr("OA-WEB-calpers-10y", "judgement", f"{R}: show both, labelled: 8.6% fund time-weighted ten-year, 8.3% policy benchmark; chosen on reader prose, no verbatim quote, not promoted", value=8.6)
# ---- agent-held rows (held files only)
r = byid["REG-I-M5a-S24"]
if m453.pdf_has(r, r"equal to 2% of their wealth", 2):
    setr("REG-I-M5a-S24", "verified-number", "held file p. 2: 'a minimum amount of tax annually, equal to 2% of their wealth' (re-tested on the cited page)")
r = byid["REG-I-M5c-S24"]
if m453.pdf_has(r, r"\$200-\$250 billion per year", 2):
    setr("REG-I-M5c-S24", "derived-verified", "held file p. 2: '$200-$250 billion per year'; 225 is the midpoint", recipe="(200+250)/2 = 225 (p. 2, repeated pp. 6, 15, 24)")
for i in ("REG-I-D6f-S23", "REG-I-D6m-S23", "REG-I-D6n-S23"):
    setr(i, "judgement", "the register marks this a derived allocation (J) from S1 Table 2.6; S23 is cited as 'bulletin only' for context and prints no figure for it, so no source figure is missing. Recipe is the S1 allocation (see the S1 row)")
setr("REG-I-D9e-S2", None, "S2 Table 5.12 prints the aggregates the register note uses: net financial wealth 1,915bn and gross 2,061bn (Round 8), gross 7.6% higher (2061/1915 = 1.0762); it does not print the 6.6 share, which is the S1 Table 2.2 recipe (derived-verified on D9e-S1)", recipe="2061/1915-1 = 0.0762")
setr("REG-I-D10a-S16", None, "re-tested on the full held text (61 pages): 30.4 does not occur; the nearest cell is -30.45 (p. 32, 'Elastic=0 x Delta Tax'), so 30.4 is a truncation of a different specification, not confirmed")
setr("REG-I-D10b-S16", None, "re-tested on the full held text (61 pages): 24.2 does not occur; no recipe found in held text")
setr("REG-I-M8d-S38", None, "re-tested on the full held text (136 pages): 0.71 does not occur; no recipe found")
setr("OA-REPO-share-b-B145-z0.2", None, "stored cell re-read: median share at year 300 is 0.154348 = 15.4%; the note's 15.5 is a rounding error in the note, not a different run; 2.7 and 6.4 agree", recipe="results/413c-fund-return-asset-base/summary_b_unreactive_base.json cell B0 145 g 2.5% z 0.2, share.median['300'] = 0.154348")
# ---- bibliography rows: the entry now carries the record the reader found
KEYS = ("Weisbach2000 GarbintiEtAl2026 Hasen2017 ICMIF2020 ResolutionFoundation2020 Shaviro2021 TaxWatch2025 UBS2025 "
        "BollEtAl2026 FungWright2003 IacononoSmedsvik2024 ResolutionFoundation2026 Simons1938 WeylZhang2022 Wilson1980 McKinseyGWW2026 VDem2026 "
        "JakobsenEtAl2020 JordaEtAl2019 KlevenEtAl2024 Shakow1986 Vickrey1939 Ross2004 SaezZucman2022 LusardiEtAl2011").split()
bib = {k: f for k, _, f in sc.bib_entries()}
for k in KEYS:
    i = f"BIB-{k}"
    if i in byid:
        setr(i, "verified-by-reader", f"bib entry corrected to the reader's record ({R}; 458r/462r table); year now {bib[k].get('year', '?')}; the key is unchanged", value=bib[k].get("year", byid[i]["value"]))
setr("BIB-Gangl2015a", None, "merged: the former key Gangl2015b is this work (author ruling 454r, applied 460r)")
if "BIB-Gangl2015b" in byid:
    rows.remove(byid.pop("BIB-Gangl2015b")); log.append(("BIB-Gangl2015b", "removed (merged)"))
for i in [x for x in byid if x.startswith("CIT-Gangl2015b__")]:
    new = i.replace("Gangl2015b", "Gangl2015a")
    if new in byid:
        rows.remove(byid.pop(i)); log.append((i, "removed (merged)"))
    else:
        byid[i]["id"] = new; byid[i]["source_id"] = "Gangl2015a"; byid[new] = byid.pop(i); setr(new, None, f"row renamed from {i}: the key Gangl2015b is merged into Gangl2015a (author ruling 454r)"); log.append((i, f"renamed {new}"))
setr("BIB-DiasEtAl2025", None, "arXiv id corrected to 2511.01823 in the entry; authors not yet compared with the record, so the row stays open")
for k, msg in (("EuropeanCommission2026", "entry names Volume 2 (case studies); Volume 1 is a separate record"),
               ("LondonoVelezAvilaMahecha2025", "year 2025 stands (ruled 454r)"), ("HMRC2025a", "record found (462r)")):
    if f"BIB-{k}" in byid:
        setr(f"BIB-{k}", None, msg + f" ({R})")
# ---- paper rows of the changed keys: the old papers still carry the old record
for r in rows:
    if r["type"] == "paper-citation" and r["source_id"] in KEYS + ["Gangl2015a"] and not r["evidence"].startswith(TAG) and r["status"] == "mismatch":
        pass
for k in ("GarbintiEtAl2026", "KlevenEtAl2024"):
    i = f"CIT-{k}__FAL"
    if i in byid and byid[i]["status"] == "mismatch":
        setr(i, None, "the bib year now follows the ruling; the old paper text still carries the old year, so it differs until the paper is rebuilt (not an error in the paper's own citation)")
for i in ("CIT-NAO2025__FAL", "CIT-GuvenonEtAl2023__FAL", "CIT-NorwayRevBudget2020__FAL", "CIT-IMF2021Norway__FAL", "CIT-DalleLucheEtAl2026__FAL"):
    if i in byid:
        setr(i, None, "checker limit kept: organisation or name-form citation; the checker looks for surname + year and the text uses another form of the name")
with open(OUT / "ledger.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, sc.COLS); w.writeheader(); w.writerows(rows)
print(len(log), "rows changed;", len(rows), "rows")

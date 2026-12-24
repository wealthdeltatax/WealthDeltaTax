"""416r S1b/S2b: the claims of OA-20261215-01 and the 413c B0 recovery, added to the ledger.

  python3 -I project/tools/source_check_oa.py     (idempotent: rows with ids OA- and B0- are rebuilt)

Repo-evidence claims are checked mechanically against the files they cite. Web claims are listed, not-checked.
"""
import csv, json, re, sys, datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import source_check as sc

ROOT, OUT = sc.ROOT, sc.OUT
NOTE = "project/inbox/from-openai/OA-20261215-01-fund-return-size-and-asset-base-evidence.md"
TODAY = datetime.date.today().isoformat()
BY = "source_check_oa.py (agent 5)"
note = (ROOT / NOTE).read_text()


def row(id, where, claim, value, unit, source, locator, held, method, status, evidence, rank="unranked"):
    return dict(id=id, type="oa-claim", where=where, claim=claim, value=value, unit=unit, source_id="OA-20261215-01", source=source,
                locator=locator, held_file=held, method=method, made_by="OpenAI note OA-20261215-01 (read-only, 2026-12-15)", date_read="2026-12-15",
                dep_rank=rank, status=status, evidence=evidence, checked_by=BY if status != "not-checked" else "", checked_on=TODAY if status != "not-checked" else "")


rows = []
# 1. web figures in the note: listed, not checked (the host is not reachable from this session)
WEB = [
    ("ons-hh-net-worth", "UK household net worth 2025", "10.8", "£tn", "ONS national balance sheet 2025 (preliminary 2026 release)", "https://www.ons.gov.uk/economy/nationalaccounts/uksectoraccounts/bulletins/thenationalbalancesheetandcapitalstockspreliminaryestimatesuk/2026/previous/"),
    ("ons-total-net-worth", "UK total economy net worth 2025", "13.3", "£tn", "ONS national balance sheet 2025", "https://www.ons.gov.uk/economy/nationalaccounts/uksectoraccounts/bulletins/nationalbalancesheet/2025"),
    ("ons-hh-fin-assets", "Household gross financial assets 2025, series NITF", "6639471", "£m", "ONS series NITF (UKEA, 30 Sep 2026)", "https://www.ons.gov.uk/economy/grossdomesticproductgdp/timeseries/nitf/ukea"),
    ("sifma-equity", "Global equity market capitalisation 2025", "157.8", "US$tn", "SIFMA Capital Markets Fact Book 2026", "https://www.sifma.org/research/reports/fact-book"),
    ("sifma-bonds", "Global fixed-income securities outstanding 2025", "160.7", "US$tn", "SIFMA Capital Markets Fact Book 2026", "https://www.sifma.org/research/reports/fact-book"),
    ("msci-re", "Professionally managed global real estate 2025", "13.5", "US$tn", "MSCI real estate market size 2026", "https://www.msci.com/research-and-insights/paper/real-estate-market-size"),
    ("gpfg-size", "GPFG value end-2025", "21268", "NOK bn", "NBIM annual report 2025", "https://www.nbim.no/en/news-and-insights/reports/2025/annual-report-2025/web-report-annual-report-2025/"),
    ("gpfg-real-return", "GPFG net real return since 1998", "4.3", "% a year", "NBIM annual report 2025", "https://www.nbim.no/en/news-and-insights/reports/2025/annual-report-2025/web-report-annual-report-2025/"),
    ("gpfg-listed-share", "GPFG owns on average about 1.5% of all listed companies (30 June 2026)", "1.5", "%", "NBIM investment areas page", "https://www.nbim.no/en/investments/investment-areas/"),
    ("gpfg-cost", "GPFG management costs 2013-2025", "0.05", "% of AUM", "NBIM annual report 2025", "https://www.nbim.no/en/news-and-insights/reports/2025/annual-report-2025/web-report-annual-report-2025/"),
    ("gpif-size", "GPIF assets end FY2024", "249782", "JPY bn", "GPIF annual report FY2024", "https://www.gpif.go.jp/en/performance/annual_report_fiscal_year_2024.pdf"),
    ("gpif-rate", "GPIF annual rate since FY2001", "4.20", "%", "GPIF annual report FY2024", "https://www.gpif.go.jp/en/performance/annual_report_fiscal_year_2024.pdf"),
    ("calpers-size", "CalPERS assets 31 Dec 2025", "600.2", "US$bn", "CalPERS trust level review Dec 2025", "https://www.calpers.ca.gov/documents/calpers-trust-level-review-as-of-december-31-2025/download"),
    ("calpers-10y", "CalPERS 10-year total return", "8.3", "%", "CalPERS trust level review Dec 2025", "https://www.calpers.ca.gov/documents/calpers-trust-level-review-as-of-december-31-2025/download"),
    ("temasek-size", "Temasek net portfolio value 31 Mar 2025", "434", "S$bn", "Temasek review 2025", "https://www.temasek.com.sg/en/news-and-resources/news-room/news/2025/temasek-net-portfolio-value-grows-to-record-high-of-434-billion"),
    ("futurefund-size", "Future Fund assets 30 Jun 2026", "289.7", "A$bn", "Future Fund year in review FY26", "https://yearinreviewfy26.futurefund.gov.au/annual-performance.html"),
    ("futurefund-10y", "Future Fund 10-year return", "9.0", "%", "Future Fund year in review FY26", "https://yearinreviewfy26.futurefund.gov.au/annual-performance.html"),
    ("dyck-pomorski", "Largest DB pension plans outperform the smallest by 43-50 bp a year", "43-50", "bp a year", "Dyck and Pomorski (2011) Is Bigger Better? Size and Performance in Pension Plan Management", "https://www.aqr.com/Insights/Research/Working-Paper/Is-Bigger-Better-Size-and-Performance-in-Pension-Plan-Management"),
    ("dutch-cost", "A pension fund ten times larger has 7.67 bp lower annual investment costs", "7.67", "bp", "Dutch pension fund cost study (2016)", "https://www.sciencedirect.com/science/article/pii/S0261560616300274"),
    ("chen-2004", "Active mutual fund returns decline with fund size (Chen, Hong, Huang, Kubik 2004)", "", "", "Chen et al. (2004) Does Fund Size Erode Mutual Fund Performance? AER", "https://pubs.aeaweb.org/doi/abs/10.1257/0002828043052277"),
    ("crowding", "Crowding: 6 bp (active ownership 1% of assets) vs 29 bp (5%) lower next-quarter return per one SD", "6 / 29", "bp", "International mutual fund crowding study, Review of Finance 24(3) 677", "https://academic.oup.com/rof/article/24/3/677/5540328"),
]
for k, c, v, u, s, url in WEB:
    rows.append(row(f"OA-WEB-{k}", NOTE, c, v, u, f"{s} <{url}>", "", "", "web-only", "not-checked",
                    "source not held; this session cannot read the host verbatim (shell 403, WebFetch gives a model summary)"))

# 2. repo evidence the note cites: checked against the files
rep = (ROOT / "results/413c-fund-return-asset-base/report.md").read_text()
run = (ROOT / "results/413c-fund-return-asset-base/run.py").read_text()
quote = "The fund's share s = fund / base lowers the mean return by (r0 - g) x (1 - (1 - s)^(1/z))."
ok = quote in rep.replace("`", "")
rows.append(row("OA-REPO-formula-quote", NOTE, f'413c report quotes: "{quote}"', "", "", "results/413c-fund-return-asset-base/report.md", "Against the asset base",
                "results/413c-fund-return-asset-base/report.md", "local-file", "verified-quote" if ok else "mismatch", "string found in report.md line 27" if ok else "string not found"))
for lab, s in (("one-seed", "One seed."), ("not-crossed", "The asset-base block was not crossed with the return or wealth axes.")):
    ok = s in rep
    rows.append(row(f"OA-REPO-{lab}", NOTE, f'413c report says: "{s}"', "", "", "results/413c-fund-return-asset-base/report.md", "Read with care",
                    "results/413c-fund-return-asset-base/report.md", "local-file", "verified-quote" if ok else "mismatch", "string found" if ok else "string not found"))
for name, pat, want in (("bases", r"BASES = \(([^)]*)\)", "40.0, 81.0, 145.0"), ("growth", r"GROWTH = \(([^)]*)\)", "0.0157, 0.025, 0.030"), ("elast", r"ELAST = \(([^)]*)\)", "0.2, 1.0, 5.0")):
    got = re.search(pat, run).group(1)
    rows.append(row(f"OA-REPO-grid-{name}", NOTE, f"run.py {name} grid is ({want})", want, "", "results/413c-fund-return-asset-base/run.py", "", "results/413c-fund-return-asset-base/run.py",
                    "local-file", "verified-number" if got == want else "mismatch", f"run.py has ({got})"))
# 3. the 18 + 18 table cells: median fund share at years 50/100/300 (percent) from the stored summaries
TAB = {"a": {40: ["6.1 / 10.3 / 4.4", "6.6 / 15.0 / 40.1", "6.8 / 16.9 / 78.3"], 81: ["3.2 / 6.3 / 8.8", "3.3 / 8.0 / 35.8", "3.4 / 8.5 / 67.4"], 145: ["1.8 / 4.0 / 9.8", "1.9 / 4.6 / 30.6", "1.9 / 4.8 / 53.7"]},
       "b": {40: ["8.9 / 15.4 / 15.0", "10.0 / 24.4 / 56.5", "10.3 / 29.1 / 96.8"], 81: ["4.7 / 9.7 / 15.8", "5.0 / 13.5 / 51.5", "5.1 / 14.8 / 91.0"], 145: ["2.7 / 6.4 / 15.5", "2.8 / 7.9 / 45.2", "2.9 / 8.4 / 79.2"]}}
for sit, tb in TAB.items():
    S = json.load(open(ROOT / f"results/413c-fund-return-asset-base/summary_{sit}_unreactive_base.json"))
    for b, cells in tb.items():
        for z, claimed in zip((0.2, 1.0, 5.0), cells):
            m = [c for c in S["cells"] if c.get("B0") == b and c.get("z") == z and abs(c.get("g", 0) - 0.025) < 1e-9]
            got = " / ".join(f"{100 * m[0]['share']['median'][y]:.1f}" for y in ("50", "100", "300")) if m else "no cell"
            rows.append(row(f"OA-REPO-share-{sit}-B{b}-z{z:g}", NOTE, f"situation {sit}, B0 {b}, z {z:g}, g 2.5%: median fund share % at years 50/100/300 = {claimed}", claimed, "% of base",
                            f"results/413c-fund-return-asset-base/summary_{sit}_unreactive_base.json", "cells", f"results/413c-fund-return-asset-base/summary_{sit}_unreactive_base.json", "data-file",
                            "verified-number" if got == claimed else "mismatch", f"stored cell gives {got}"))
# 4. B0: 40, 81, 145 recovered from model-specs/returns-method.md 12.1 (inputs: SIFMA 2025, McKinsey, IMF WEO Oct 2026)
GDPW, UKSH = 118.5, 4.26 / 128.0
for b, name, tn in ((40, "listed equity", 157.8), (81, "listed equity and bonds", 318.5), (145, "household wealth, 23 economies (McKinsey)", 570.0)):
    calc = tn / GDPW / UKSH
    ok = round(calc) == b
    rows.append(row(f"B0-{b}", "model-specs/returns-method.md#12.1", f"413c B0 = {b} UK GDPs is {name}: US${tn}tn / world GDP US${GDPW}tn (2025) / UK share of world GDP {100 * UKSH:.2f}% (4.26 / 128.0, 2026)", str(b), "UK GDPs",
                    "model-specs/returns-method.md 12.1 (SIFMA 2026; McKinsey Global Institute 2026; IMF WEO Oct 2026; UK GDP from a secondary page)", "", "model-specs/returns-method.md", "local-file",
                    "verified-number" if ok else "mismatch", f"{tn} / {GDPW} / {UKSH:.4f} = {calc:.1f}, rounds to {round(calc)}; the inputs themselves are not checked (web-only rows), and the asset values are 2025 while the UK share is 2026"))
# 5. C44 to C49 of results/437w-feasibility/claims-ledger.csv (OpenAI's own notes: read by agent 5)
import math
c47 = (1000 ** (1 / 300) - 1) * 100
for cid, claim, val, st, ev in (
        ("C44", "Norway GPFG end-2025 = 3.81 x GDP (NOK 21,268bn over 5,584.944bn)", "3.81", "not-checked", "numerator 21,268bn read (OA-WEB-gpfg-size); GDP denominator 5,584.944bn not read; 21,268 / 5,584.944 = 3.808, so the ratio follows from the stated inputs"),
        ("C45", "Kuwait KIA end-2025: 6.40 x GDP (US$1,002bn; 640.3%)", "6.40", "verified-by-reader", "agent 5 read 2026-12-19 via WebFetch (model-extracted quote, not stored or hashed): IMF Kuwait staff report 2026 (1kwtea2026001), p. 6 para 6: KIA assets under management 'estimated to have surged to 640 percent of GDP at end-2025, from 605 percent at end-2024'; url: https://www.imf.org/-/media/files/publications/cr/2026/english/1kwtea2026001-source-pdf.pdf. The page prints 640, not 640.3, and no US$1,002bn figure (so 640.3 and the dollar amount are the note's own derivation). A Semafor article (US$1.2tn, 7.6 x GDP) has a wider scope and is not a match"),
        ("C46", "2012 sovereign funds (WTO table D.7): UAE 2.09x, Singapore 1.46x, Kuwait 1.62x, Norway 1.22x", "2.09", "verified-by-reader", "agent 5 read 2026-12-19 via WebFetch (model-extracted, not stored or hashed): WTO World Trade Report 2014, Table D.7 'Assets held by sovereign wealth funds (SWFs), 2012', p. 158, 'Assets (% of GDP)': UAE 209.3, Singapore 146.4, Kuwait 161.5, Norway 122.2; url: https://www.wto.org/english/res_e/booksp_e/world_trade_report14_e.pdf. All four match the note after rounding (Kuwait 1.615 to 1.62)"),
        ("C47", "1,000 x GDP in 300 years needs net return over growth by about 0.77 points a year (derived: 1,000^(1/300)-1)", "0.77", "mismatch", f"arithmetic: 1,000^(1/300) - 1 = {c47:.2f}% a year (ln 1,000 / 300 = 2.30), not 0.77. The note's own formula gives 2.33 points. Cited in results/437w-feasibility/statement.md line 42"),
        ("C48", "Return envelope: mature regulated infrastructure equity 3 to 6% real; broad unlisted portfolio 4 to 8% real", "3-6; 4-8", "not-checked", "judgement by the note: the envelopes are drawn from several sources (World Bank Infrastructure Monitor 2024 pp. 76, 80-84; IEA WEI 2024 pp. 27-28), not one printed figure; the sources were not opened"),
        ("C49", "Ofgem allowed equity returns 2024-25: 5.20% real transmission; 5.59% distribution", "5.20; 5.59", "not-checked", "the Ofgem RIIO-2 regulatory performance data 2025 page states no allowed equity returns; the figures would be in its XLSX file, which cannot be read from here, and the note cites a 'UK regulatory-data summary', not Ofgem; attach the XLSX to check")):
    rows.append(row(f"OA-{cid}", "results/437w-feasibility/claims-ledger.csv", claim, val, "", "results/437w-feasibility/claims-ledger.csv (from OA-20261217-05, -06)", "", "", "local-file" if cid == "C47" else "web-only", st, ev))
# agent 5's own reads of OA-20261215-01's web figures (WebFetch, model-extracted quotes, not stored or hashed)
rd = OUT / "notes" / "OA01-agent5-read.csv"
if rd.exists():
    got = {x["id"]: x for x in csv.DictReader(open(rd))}
    for r in rows:
        x = got.get(r["id"])
        if x:
            r["status"] = x["status"]
            r["evidence"] = f"agent 5 read {TODAY} via WebFetch (model-extracted quote, not stored or hashed; the reader is not the note's author): {x['evidence']}; url: {x['url']}"
            r["checked_by"] = BY; r["checked_on"] = TODAY
led = [r for r in csv.DictReader(open(OUT / "ledger.csv")) if not r["id"].startswith(("OA-", "B0-"))]
with open(OUT / "ledger.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, sc.COLS); w.writeheader(); w.writerows(led + rows)
import collections
print(len(rows), collections.Counter(r["status"] for r in rows))
for r in rows:
    if r["status"] == "mismatch": print(r["id"], r["evidence"])

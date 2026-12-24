#!/usr/bin/env python3 -I
"""458r: classify every open ledger row, label retrieval failures, bib identity vs claim fit.

Reads research/source-check/ledger.csv (+ register, internal.json, held papers). Writes
results/416r-source-check/{classification,apply-without-author,bib-identity-fit}-458r.* and a report
section. `apply` also prefixes a [label] on the evidence of the 89 retrieval rows (status unchanged).
Nothing is edited in the register, references.bib or a paper. No web access.

    python3 -I project/tools/source_check_458.py build   # tables + report section (idempotent)
    python3 -I project/tools/source_check_458.py apply   # evidence labels into the ledger (idempotent)
"""
import csv, json, re, sys, collections, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
LEDGER = ROOT / "research/source-check/ledger.csv"
OUT = ROOT / "results/416r-source-check"
OPEN = ("mismatch", "judgement", "not-checked", "source-not-found", "source-unreachable")
LABELS = ("source-absent", "retrieval-failed", "extraction-failed", "item-absent",
          "found-not-supportive", "judgement", "derived")
CLASSES = ("locator-error", "rounding", "definition-or-vintage", "derived-value", "judgement",
           "substantive", "checker-limit", "paper-version", "retrieval")
ROUTES = ("454r", "457r", "459r", "460r", "agent-held", "none")
AUTHOR_CLASSES = ("definition-or-vintage", "substantive")


def load():
    with open(LEDGER, newline="", encoding="utf-8") as f:
        rd = csv.DictReader(f)
        return rd.fieldnames, list(rd)


def short(i):
    return i.replace("REG-I-", "")


# ---- step 1: retrieval-failure labels (89 rows: 6 unreachable, 13 not-found, 70 not-checked) -----
LAB = {}
for k in "H7a-SH8 H7b-SH8 H7c-SH8 H7d-SH8".split():
    LAB[k] = ("retrieval-failed", "ONS dataset landing page opened; the XLSX workbook with the cross-tabulation was not fetched")
LAB.update({
    "BIB-HMTreasury2023": ("retrieval-failed", "GOV.UK statistics URL gave an internal error; no alternative page found"),
    "BIB-OSullivan1998": ("retrieval-failed", "DOI resolver and Taylor & Francis page gave an internal error (OA-20261220-04)"),
    "BIB-AviYonahMazzoni2019": ("source-absent", "exact title and author search found no Columbia Tax Review record (two searches; not proof)"),
    "BIB-OECD2025": ("source-absent", "no record for the held title; the held URL id 5f4b6a8d fails; a record with id 9e33bd2b exists under another title (WP 72)"),
    "M8b-S33": ("item-absent", "IFS CGT reform page/PDF opened; no 2029-30 figure for this item (2.3 is in S30, PDF p.142)"),
    "D11d-S41": ("source-absent", "the register records no source for S41 (unused input)"),
    "W3b-SW2": ("retrieval-failed", "NBER WP 26588 abstract only; the top-1% numbers are in the PDF, not read"),
    "T1d-ST1": ("retrieval-failed", "Deloitte rates PDF not opened"),
    "T1d-ST2": ("item-absent", "GOV.UK income-tax page prints bands, not a combined median-wage burden"),
    "T1d-ST4": ("found-not-supportive", "ONS ASHE release prints median weekly earnings £811.20, not a combined tax and NIC burden"),
    "T1e-ST1": ("retrieval-failed", "Deloitte PDF not opened"),
    "T1e-ST2": ("item-absent", "GOV.UK page main table is ordinary income bands, not the complete rate table"),
    "T5d-ST6": ("item-absent", "HMRC CGT commentary opened; Table 7 is asset and holding-period material, not this share"),
    "T6l-ST6": ("item-absent", "HMRC CGT commentary opened; accessible sections do not state this share"),
    "H4b-ST1": ("retrieval-failed", "Deloitte PDF not opened; the quantity is derived"),
    "H5e-SH9": ("retrieval-failed", "LSE paper: abstract only; the requested figure is in the PDF"),
    "D4g-S12": ("derived", "reader found the numerator 10.8tn; the register ratio 3.6 needs a GDP denominator and a vintage"),
    "M6e-S21": ("found-not-supportive", "HMRC commentary s4.4 prints separate bands (12% and 19%), the register holds one figure for the combined band"),
    "M6g-S21": ("found-not-supportive", "HMRC commentary s4.4 prints 23% and 18% for two bands, the register holds one figure"),
    "M8e-S39": ("retrieval-failed", "Onward report not opened; no revenue table exposed"),
    "D11d-S42": ("judgement", "register has no central value; a rule, not a number (no prescribed rate)"),
    "T1a-ST1": ("retrieval-failed", "Deloitte PDF not opened"),
    "T1a-ST2": ("extraction-failed", "the note check failed: the figure's digits are not in the quote"),
    "T1b-ST1": ("retrieval-failed", "the reader read HMRC Budget 2026 annex A, not the cited Deloitte PDF"),
    "T5a-ST6": ("extraction-failed", "the note check failed: the figure's digits are not in the quote"),
    "T5b-ST6": ("judgement", "register has no central value (null); nothing to compare"),
    "T5c-ST7": ("retrieval-failed", "CAGE Policy Briefing 40 PDF/table not opened"),
    "T5d-ST7": ("retrieval-failed", "CAGE Policy Briefing 40 PDF/table not opened"),
    "T6k-ST8": ("judgement", "register has no central value (null); reader found 103,315 (agrees with central and high)"),
    "T7e-ST3": ("retrieval-failed", "the reader read gov.uk Private Residence Relief, not the cited CGT rates page"),
    "T7f-ST7": ("retrieval-failed", "the reader read gov.uk HS282, not the cited CAGE Policy Briefing 40"),
    "H3f-SH2": ("judgement", "register has no central value (null); nothing to compare"),
    "H3g-SH4": ("judgement", "register has no central value (null); reader found 39,200"),
    "OA-WEB-ons-hh-net-worth": ("extraction-failed", "read by WebFetch, quote model-extracted, not stored or hashed"),
    "OA-WEB-ons-total-net-worth": ("extraction-failed", "read by WebFetch, quote model-extracted, not stored or hashed"),
    "OA-WEB-msci-re": ("extraction-failed", "read by WebFetch, quote model-extracted, not stored or hashed"),
    "OA-WEB-chen-2004": ("extraction-failed", "read by WebFetch, quote model-extracted, not stored or hashed"),
    "OA-WEB-crowding": ("extraction-failed", "read by WebFetch, quote model-extracted, not stored or hashed"),
    "OA-C44": ("derived", "the ratio follows from 21,268 / 5,584.944 = 3.808; the denominator was not read"),
    "OA-C49": ("retrieval-failed", "Ofgem RIIO-2 page states no allowed equity returns; the XLSX was not opened"),
})


def label_for(r):
    k = short(r["id"])
    if k in LAB:
        return LAB[k]
    if r["type"] == "paper-citation" and r["status"] == "not-checked":
        return ("extraction-failed", "papers/legacy text exists; the checker found no paper entry for this id (FAL/GOVA missing from internal_papers)")
    raise KeyError(k)


# ---- step 2: classification ------------------------------------------------------------------
# value: (class, basis, confidence, ruling, route)
OVR = {}


def o(ids, *v):
    for i in ids.split():
        OVR[i] = v


o("H2a1-SN3 H2a2-SN3 H2a3-SN3 H2a4-SN3 H2a5-SN3 H2a6-SN3 H2a7-SN3 H2a8-SN3 H2a9-SN3 H2a10-SN3",
  "locator-error", "SN3 text is stale: inputs.md line 395 gives 52.4% / 91.5% / 1.78", "high",
  "update the SN3 source description to the figures in inputs.md line 395", "460r")
o("D4d-S6", "locator-error", "S6 supports the low 14.4 (PDF pp.2-3); the central 18.0 is S5 p.29 (verified there)", "high",
  "attribute the central to S5 p.29 and keep S6 for the low", "460r")
o("M8b-S30", "locator-error", "2.3 is printed in the held IFS Green Budget 2025, PDF pp.126, 142, 157, not the cited pages 5, 19, 20, 25, 29", "high",
  "correct the locator to PDF p.142", "460r")
o("M8b-S33", "locator-error", "2.3 is in S30 (p.142); S33 has no such item", "medium", "cite S30 for 2.3 and drop or replace S33", "459r")
o("M5p-S29", "locator-error", "the reader's answers are offset one row: 'GBP 500,000 per individual' belongs to M5p (register 500 GBP k)", "high",
  "re-attach the reader's quote to M5p; it supports 500", "460r")
o("M5o-S29", "locator-error", "reader batch offset: M5o (5%) was never read", "medium", "re-ask the reader for the 5% rate", "459r")
o("M5a-S24", "checker-limit", "G20 report p.2 prints 'equal to 2% of their wealth'; the checker missed it", "high",
  "annotation only: status to verified-number once the p.2 text is hashed", "agent-held")
o("M5c-S24", "derived-value", "midpoint of '$200-$250 billion per year' printed on pp.2 and 6 of the G20 report", "high",
  "annotation only: record the midpoint recipe", "agent-held")
o("M5n-S30", "judgement", "10 is not printed; the '10' hits are paragraph numbers; p.147 prints 33bn (the register high)", "medium",
  "keep as judgement; central is the author's", "none")
o("M5e-S26", "rounding", "reader 10.4 vs register 10.41; the held TippetZucman2026 PDF prints 10.41", "medium",
  "cite the held Tippet and Zucman PDF (Table 1) for 10.41", "459r")
o("M5m-S28", "definition-or-vintage", "reader 'around 16bn' vs register 15 (Green Party, estimate in the 2024 budget paper)", "medium",
  "author chooses 15 or 16 and the edition of the paper", "454r")
o("M8a-S31", "definition-or-vintage", "reader 8bn (RF, 2029-30, before behaviour) vs register 10", "medium", "author chooses the figure and its scenario", "454r")
o("M8a-S32", "definition-or-vintage", "reader 'up to 12bn' static estimate vs register 10", "medium", "author chooses static maximum or the 10", "454r")
o("M8b-S31", "definition-or-vintage", "reader 2bn (RF) vs register 2.3 (IFS)", "medium", "two sources, two estimates; author chooses", "454r")
o("M8g-S31", "definition-or-vintage", "reader: cost around 4bn after five years, 10bn long run; register -4", "medium",
  "author chooses horizon; sign convention fits the five-year figure", "454r")
o("D7d-S43", "definition-or-vintage", "reader 101.5 vs register 100.4 (HMRC cash receipts, 2025-26); a revised or later vintage", "medium",
  "author chooses the vintage", "454r")
o("W1a-SW1", "definition-or-vintage", "reader 18 pp (Fagereng et al., abstract) vs register range 10/11/18; 11 is not the 18", "medium",
  "author states which measure the central 11 is", "454r")
o("W4f-SW10", "rounding", "reader 0.3 (abstract) vs register 0.31 (Table 2)", "medium", "keep 0.31 after reading Table 2", "459r")
o("W5c-SW4", "definition-or-vintage", "reader 18% (23% if missing top wealth is captured) vs register 16.5", "medium",
  "author chooses the definition of top wealth", "454r")
o("W5d-SW5", "locator-error", "S6 p.16 prints 52.4; 52.5 occurs nowhere; the table image is unread", "medium", "read Table 3 on p.28 before ruling", "459r")
o("D10a-S16 D10b-S16", "checker-limit", "the check searched only the cited years on the first 3 pages, not the figure", "high",
  "re-test the figure on the full held text", "agent-held")
o("D4a-S4", "derived-value", "S4 does not print 6.14; it derives from S1 and S3 (derived-verified elsewhere)", "high",
  "annotation only: cite S1 and S3 for the ratio", "none")
o("D4g-S12", "derived-value", "numerator 10.8tn vs ratio 3.6: needs a GDP denominator and vintage", "medium",
  "compute the ratio from the held GDP series", "459r")
o("M6e-S21 M6g-S21", "derived-value", "source prints separate bands; the register holds one figure for the combined band", "medium",
  "weight the band figures by band counts, then the author confirms the definition", "459r")
o("H4a-ST10", "rounding", "103.0/5,523 = 1.865 vs register 1.87; the HMRC operand is not held", "medium",
  "keep 1.87; confirm the unrounded operand", "459r")
o("D6f-S23 D6m-S23 D6n-S23", "derived-value", "the number is not in S23's held text; the row for S1 shows the same value as a derived share", "low",
  "attach the Table 2.x recipe; check whether S23 is the right source", "agent-held")
o("PACK-pack.GBR.source/jst_r6.json", "locator-error", "the pack file is not listed in manifest.json (confirmed)", "medium",
  "add the file to the manifest (a code change)", "none")
o("OA-WEB-calpers-size", "definition-or-vintage", "reader $650.5bn at 30 Jun 2026; the note's 600.2 is a 31 Dec 2025 figure", "medium",
  "author chooses the date", "454r")
o("OA-WEB-calpers-10y", "definition-or-vintage", "reader: 10-year time-weighted return 8.6; the note says 8.3", "medium",
  "author chooses the horizon and measure", "454r")
o("OA-REPO-share-b-B145-z0.2", "rounding", "stored cell gives 15.4, the note 15.5", "medium", "recheck the stored cell", "agent-held")
o("OA-C48", "judgement", "no source prints the real-return ranges; the note's own envelope", "high", "keep as judgement", "none")
o("OA-C47", "substantive", "1,000^(1/300) - 1 = 2.33% a year, not 0.77; cited at results/437w-feasibility/statement.md line 42", "high",
  "correct the number; the author owns the statement", "454r")
o("OA-C44", "definition-or-vintage", "21,268/5,584.9 = 3.808; with the 5,511.3 denominator 3.86", "medium", "author chooses the GDP vintage", "454r")
o("OA-C49", "retrieval", "the figures sit in the Ofgem XLSX, not opened", "high", "open the XLSX", "459r")
o("T1b-ST1 T7e-ST3 T7f-ST7", "retrieval", "the reader read a different page from the one cited", "high", "read the cited page", "459r")
o("T1d-ST4", "definition-or-vintage", "register 19.4 used the 40,911 median; ASHE April 2026 median 811.20 weekly gives about 19.7", "low",
  "author chooses the earnings vintage", "454r")
o("D11d-S41", "retrieval", "the register records no source for S41", "high", "author supplies the source or retires the row", "457r")
o("H3f-SH2", "definition-or-vintage", "the range mixes disposable and original income bases", "medium", "author states the basis", "454r")
o("H3g-SH4", "checker-limit", "reader 39,200 agrees; the register has a null central", "high", "annotation only", "none")
o("T6k-ST8", "checker-limit", "central and high agree with 103,315; the low 34,575 is unread", "high", "read the low", "459r")
o("T5b-ST6", "checker-limit", "null central; reader found 77%, 61%, 14%, 20%", "high", "annotation only", "none")
o("D11d-S42", "judgement", "no prescribed rate; a rule, not a number", "high", "keep as judgement", "none")
o("W1b-SW1", "substantive", "reader: 75th percentile 1.5, top 0.1% 2.4 per $1; the register 4.5 derives from other figures and falls outside", "medium",
  "author states the derivation", "454r")
o("D4b-S1 D4c-S1", "derived-value", "52.4 and 91.5 are not table cells in S1; they are printed in S6 p.16 and used in inputs.md line 395", "medium",
  "cite S6 p.16 or attach the recipe", "459r")


def reg_flags():
    d = json.load(open(ROOT / "data/input-register/inputs.json"))
    return {x["id"]: bool(x.get("judgement")) for x in d["inputs"]}


FLAG = reg_flags()


def inp(r):
    m = re.match(r"REG-(I-\w+?)-(S[A-Z]?\d+|S\w+)$", r["id"])
    return m.group(1) if m else ""


def papers_years(r):
    """Paper-citation helper: years printed near the surname in the legacy text."""
    m = re.search(r" in (\S+\.md) \(papers/legacy", r["evidence"])
    key = r["source_id"]
    sur = re.match(r"[A-Z][a-z]+(?:[A-Z][a-z]+)?", key)
    if not m or not sur:
        return []
    p = ROOT / "papers/legacy" / m.group(1)
    if not p.exists():
        return []
    txt = p.read_text(errors="ignore")
    yrs = set()
    for ln in txt.splitlines():
        if sur.group(0) in ln:
            yrs.update(re.findall(r"\b(?:19|20)\d\d[a-z]?\b", ln))
    return sorted(yrs)


def classify(r):
    k = short(r["id"])
    ev = r["evidence"]
    if k in OVR:
        c, b, cf, ru, rt = OVR[k]
        return c, b, cf, ru, rt
    if r["type"] == "paper-citation":
        if r["status"] == "not-checked":
            return ("checker-limit", "FAL/GOVA missing from internal_papers; the legacy text exists (22_Falsification_Hypotheses.md, 7a_...)",
                    "high", "map the two ids and re-run the paper check", "agent-held")
        if "surname does not occur" in ev:
            return ("paper-version", "the legacy text has no mention; the current paper versions are not in the repo", "medium",
                    "the author supplies the current paper text, or the row stays open", "457r")
        yrs = papers_years(r)
        cited = re.search(r"(\d{4})", r["source_id"])
        cited = cited.group(1) if cited else ""
        other = [y for y in yrs if y[:4] != cited]
        if other:
            return ("locator-error", "surname occurs with another year (%s) in the legacy text; cited %s" % (", ".join(other), cited), "medium",
                    "correct the year in the paper or the key", "460r")
        return ("checker-limit", "surname occurs in the legacy text with no year (name-only or institution mention)", "medium",
                "accept the name-only mention or add the year in the paper", "460r")
    if r["type"] == "bib-entry":
        c, b, cf, ru, rt = BIBCLASS.get(r["source_id"], ("locator-error", "reader names a difference", "medium", "see bib-identity-fit", "459r"))
        return c, b, cf, ru, rt
    if r["type"] == "register-source":
        if "stale source description" in ev:
            raise KeyError(k)
        if "reproduces, but" in ev or "does not reproduce" in ev or "recipe" in ev[:25]:
            if "does not reproduce" in ev:
                return ("rounding", "recipe gives a value that differs in the last digit", "medium", "see ruling", "459r")
            if re.search(r"not held|not in a held|not in the held|not among|not a row of the held", ev):
                return ("derived-value", "the recipe reproduces the value; an operand is not in a held file", "high",
                        "record the recipe; retrieve the operand", "459r")
            if "(J)" in ev or "judgement" in ev:
                return ("judgement", "the recipe reproduces the value from the register's own judgement parameters", "high",
                        "keep as judgement; no ruling needed", "none")
            return ("derived-value", "the recipe reproduces the value from held operands", "high",
                    "annotation only: record the recipe", "agent-held")
        if "a value derived from cells would show this too" in ev:
            if FLAG.get(inp(r)):
                return ("judgement", "register marks the input (J); no table cell equals it", "medium", "keep as judgement", "none")
            return ("derived-value", "no table cell equals it; likely derived from cells", "low", "write the recipe from the held table", "agent-held")
        if "register marks" in ev or "register value derives" in ev:
            return ("judgement", "the register marks the input a judgement or derivation", "high", "keep as judgement", "none")
        if "reader said not-found" in ev:
            return ("derived-value", "reader found nothing; the value is derived", "medium", "keep as judgement; attach a recipe where operands are held", "none")
        if "reader said ambiguous" in ev:
            return ("derived-value", "reader ambiguous on a derived value", "medium", "keep as judgement", "none")
        if "not printed in" in ev or "derives it as" in ev:
            return ("derived-value", "the figure is not printed in the source; the register derives it from operands not held", "high",
                    "record the derivation; retrieve the operands", "459r")
        if "not found in the held file" in ev or "not on the cited pages" in ev or "not on the first" in ev:
            return ("derived-value", "the number is not in the held text; likely derived or printed elsewhere", "low",
                    "locate the figure or attach a recipe", "agent-held")
        if "reader figure" in ev:
            return ("definition-or-vintage", "reader's figure differs from the register", "low", "author chooses", "454r")
    if r["status"] in ("not-checked", "source-not-found", "source-unreachable"):
        lab, tried = label_for(r)
        cls = {"extraction-failed": "checker-limit", "judgement": "judgement", "derived": "derived-value"}.get(lab, "retrieval")
        route = {"source-absent": "457r", "judgement": "none"}.get(lab, "459r")
        return (cls, tried, "high" if cls == "retrieval" else "medium", "settle by reading the named page, file or cell" if route == "459r" else "see label", route)
    raise KeyError(k + " " + ev[:80])


# ---- step 3: bibliography identity and claim fit ---------------------------------------------
# key: (section, identity verdict, identity detail, fit verdict, fit detail, route, apply)
NINE = "ICMIF2020 Zelenak2021 Gangl2015b Harberger1965 Hasen2017 ResolutionFoundation2020 Weisbach2000 EuropeanCommission2026 Shaviro2021".split()
BIB = {}


def b(keys, sec, iv, idet, fv, fdet, route, apply="no"):
    for k in keys.split():
        BIB[k] = (sec, iv, idet, fv, fdet, route, apply)


A_IDET = "the held DOI or URL resolves to another work; the intended work exists by title"
A_FIT = "title and subject fit the citing topic; the work was not read"
for k in "DiasEtAl2025 JakobsenEtAl2020 JordaEtAl2019 KlevenEtAl2024 LondonoVelezAvilaMahecha2025 LusardiEtAl2011 Ross2004 SaezZucman2022 Shakow1986 Vickrey1939".split():
    b(k, "A", "wrong-identifier", A_IDET, "unchecked", A_FIT, "459r")
b("Auerbach1991", "B", "same-work", "AER 81(1) 167-178 (1991); the URL is the 1988 NBER WP", "unchecked", "subject fits; sentence not read", "460r", "no")
b("BollEtAl2026", "B", "same-work", "NBER w35218: first author Jasper, not Jonas", "unchecked", "subject fits; sentence not read", "460r", "yes")
b("Dahl1985", "B", "same-work", "year 1985 or 1986 unresolved (paperback may be 1986)", "unchecked", "sentence not read", "454r")
b("EuropeanCommission2026", "B", "same-work-other-volume", "the record is Volume 2 (case studies), 7 corporate and 21 named authors, ISBN 978-92-68-38939-3", "fits-in-kind", "wealth-taxation topic fits; the H4 comparison not checked", "459r")
b("Fishkin2009", "B", "same-work", "print edition 2009 (the OUP online date 2011 is not the edition)", "unchecked", "sentence not read", "none")
b("FungWright2003", "B", "same-work", "Fung and Wright are editors; Verso is the publisher", "unchecked", "sentence not read", "460r", "yes")
b("GarbintiEtAl2026", "B", "same-work", "NBER w31333: issue date June 2023, revision May 2026", "unchecked", "sentence not read", "454r")
b("HMRC2025a", "B", "same-work", "the URL opens the annual-report landing page, not the executive summary", "unchecked", "sentence not read", "459r")
b("Hasen2017", "B", "wrong-publication-and-author",
  "the held literature PDF is David Hasen, 'Accretion-Based Progressive Wealth Taxation', Florida Tax Review 20 (2017); the entry is Richard Hasen's Plutocrats United (Yale UP)",
  "fits", "the papers' sentences (progressive accretion wealth tax, Part III.A.1, the Shaviro-Bankman-Weisbach counter-argument) describe David Hasen's article; this supersedes 455r 'doubtful'", "454r")
b("IVSC2022", "B", "same-publication-other-edition", "the current page shows the 2024 edition; the entry names 2022", "unchecked", "sentence not read", "454r")
b("IacononoSmedsvik2024", "B", "same-work", "SSRN 4991833: co-author is Bård Smedsvik", "unchecked", "sentence not read", "460r", "yes")
b("Levi1988", "B", "same-work", "first edition 1988 (the UC Press page shows the 1989 printing)", "unchecked", "sentence not read", "none")
b("McKinseyGWW2026", "B", "same-work", "the URL is 'Household wealth watch' which links the report; the report has its own page", "unchecked", "sentence not read", "460r", "yes")
b("ResolutionFoundation2020", "B", "same-work", "authors Advani, Bangham and Leslie; page dated 3 Jan 2021 (PDF under /2020/12/)", "not-assessable", "no in-text citation in papers/legacy", "454r")
b("ResolutionFoundation2026", "B", "same-work", "'The OBR: 15 years on', authors Curtice, Smith and Stone, 19 Feb 2026", "unchecked", "sentence not read", "460r", "yes")
b("Shaviro2021", "B", "no-record", "no Shaviro article with this title; 'Taxing Gains at Death' is Zelenak (1993)", "does-not-fit", "the title belongs to another author and year", "454r")
b("Simons1938", "B", "same-work", "subtitle 'the definition of income as a problem of fiscal policy' omitted", "unchecked", "sentence not read", "460r", "yes")
b("TaxWatch2025", "B", "same-work-other-edition", "'State of Tax Administration 2024' dated 10 Oct 2024; a 2025 report also exists", "unchecked", "sentence not read", "454r")
b("Tsebelis2002", "B", "same-work", "Princeton UP; Russell Sage Foundation co-publisher not confirmed", "unchecked", "sentence not read", "460r")
b("UBS2025", "B", "same-work-other-edition", "the URL shows the 2026 report; no 2025 edition on the page", "unchecked", "sentence not read", "454r")
b("VDem2026", "B", "same-work", "v16, March 2026, DOI 10.23696/vdemds26; authors are the dataset's individual authors", "unchecked", "sentence not read", "460r", "yes")
b("Weisbach2000", "B", "same-work", "'A Partial Mark-to-Market Tax System', 53 Tax L. Rev. 95 (1999); key becomes Weisbach1999", "fits", "title fits the citing sentence", "460r")
b("WeylZhang2022", "B", "same-work", "AEJ Policy 14(3), title 'Depreciating Licenses' (no 'and Market Power')", "unchecked", "sentence not read", "460r", "yes")
b("Wilson1980", "B", "same-work", "Wilson is the editor of The Politics of Regulation (Basic Books 1980)", "unchecked", "sentence not read", "460r", "yes")
b("AviYonahMazzoni2019", "C", "unresolved-no-record", "no record in two searches (not proof)", "unchecked", "not read", "459r")
b("Gangl2015b", "C", "duplicate-of-Gangl2015a", "the matching real work is Gangl et al. 2015, New Ideas in Psychology 37, 13-23 (already Gangl2015a)", "not-confirmed", "'corporate taxpayers' is not in the title; the real paper is about taxpayers in general", "454r")
b("Harberger1965", "C", "same-work-details-open", "chapter exists; container and page range 110-144 unverified", "fits", "origin of the self-assessment mechanism", "459r")
b("HMTreasury2023", "D", "unresolved", "page did not open; no gov.uk page of that name found", "unchecked", "not read", "459r")
b("IAIS2017", "D", "unresolved", "landing page not opened; ICP versions differ by year (2017 single principle, 2018, 2024)", "unchecked", "not read", "459r")
b("ICMIF2020", "D", "same-publisher-other-title", "the PDF is 'A practical guide to understanding mutual insurance' (Edition 1), no printed date", "fits-in-kind", "a Governance chapter exists; 'standard practice globally' not checked", "454r")
b("IMF2021Norway", "D", "same-work-other-url", "IMF record 50199 (2021/06/08) holds the title; the held URL id differs", "unchecked", "not read", "459r")
b("NorwayRevBudget2020", "D", "same-work-other-url", "the ministry pages exist under other ids", "unchecked", "not read", "459r")
b("OECD2025", "D", "same-work-other-title", "OECD Taxation Working Paper No. 72, doi 10.1787/9e33bd2b-en; author and date differ between reads", "unchecked", "the 14-of-38 exit-tax count not checked", "459r")
b("OSullivan1998", "D", "unresolved-probable", "Service Industries Journal 18(4) 145-161 carries 'Ownership and Governance in the Insurance Industry'; title and DOI differ from the entry", "unchecked", "not read", "459r")
b("Zelenak2021", "D", "same-work", "'The Deductibility of Capital Losses in a Mark-to-Market Regime', 172 Tax Notes 1965-1972 (Duke CV)", "fits-in-kind", "the recommendation against refunds, on political grounds, is paywalled and unchecked", "459r")

BIBCLASS = {}
for k, v in BIB.items():
    sec, iv, idet, fv, fdet, route, apply = v
    cls = "locator-error"
    if iv in ("same-publication-other-edition", "same-work-other-edition", "unresolved") or k in ("Dahl1985", "GarbintiEtAl2026"):
        cls = "definition-or-vintage"
    if iv in ("wrong-publication-and-author", "no-record", "duplicate-of-Gangl2015a"):
        cls = "substantive"
    if route == "454r" and cls not in AUTHOR_CLASSES:
        cls = "definition-or-vintage"
    conf = "high" if apply == "yes" else "medium"
    BIBCLASS[k] = (cls, idet, conf, ("apply the correction" if apply == "yes" else "see bib-identity-fit-458r.csv"), route if route != "none" else "none")


# ---- build -------------------------------------------------------------------------------------
def build():
    fields, rows = load()
    op = [r for r in rows if r["status"] in OPEN]
    OUT.mkdir(parents=True, exist_ok=True)
    out = []
    for r in op:
        k = short(r["id"])
        if "stale source description" in r["evidence"]:
            cls, basis, conf, ruling, route = OVR[k]
        else:
            cls, basis, conf, ruling, route = classify(r)
        lab = ""
        if r["status"] in ("not-checked", "source-not-found", "source-unreachable"):
            lab = label_for(r)[0]
        apply = "yes" if (cls in ("locator-error", "rounding") and conf == "high" and route == "460r") else "no"
        if r["type"] == "bib-entry" and BIB.get(r["source_id"], ("", "", "", "", "", "", "no"))[6] == "yes":
            apply = "yes"
        out.append(dict(id=r["id"], type=r["type"], status_now=r["status"], key=r["claim"][:90], value=r["value"],
                        retrieval_label=lab, cls=cls, basis=basis, confidence=conf, proposed_ruling=ruling,
                        route=route, apply_without_author=apply))
    with open(OUT / "classification-458r.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    ap = [x for x in out if x["apply_without_author"] == "yes"]
    with open(OUT / "apply-without-author-458r.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["id", "cls", "basis", "proposed_ruling"])
        w.writeheader()
        for x in ap:
            w.writerow({k: x[k] for k in ("id", "cls", "basis", "proposed_ruling")})
    flagged = sorted(BIB)
    with open(OUT / "bib-identity-fit-458r.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["key", "section", "in_the_nine", "identity_verdict", "identity_detail", "claim_fit_verdict", "claim_fit_detail", "route", "apply_without_author"])
        for k in flagged:
            sec, iv, idet, fv, fdet, route, apply = BIB[k]
            w.writerow([k, sec, "yes" if k in NINE else "", iv, idet, fv, fdet, route, apply])
    section(out, ap)
    return out


def section(out, ap):
    cc = collections.Counter(x["cls"] for x in out)
    rc = collections.Counter(x["route"] for x in out)
    lc = collections.Counter(x["retrieval_label"] for x in out if x["retrieval_label"])
    n = len(out)
    t = ["## 10. 458r: classification of every open row", "",
         "Source: `results/416r-source-check/classification-458r.csv` (%d rows: 197 mismatch, 78 judgement, 70 not-checked, 13 source-not-found, 6 source-unreachable), built by `project/tools/source_check_458.py` from the ledger and the held files only. No web page was opened (459r). Nothing in the register, `references.bib` or a paper was edited (460r)." % n, "",
         "**Retrieval labels** (evidence vocabulary; the status is unchanged; the label is the first word of the ledger evidence): " + ", ".join("%s %d" % kv for kv in sorted(lc.items())) + ". Rows with no label are mismatch or judgement rows.", "",
         "**Class counts.**", "", "| class | rows |", "|---|---|"]
    for c in CLASSES:
        if cc[c]:
            t.append("| %s | %d |" % (c, cc[c]))
    t += ["", "Six classes come from the brief. Three are added because the rows do not fit it: `checker-limit` (the checker missed what the source prints, or has no mapping), `paper-version` (the current paper text is not in the repo, only `papers/legacy`), and `retrieval` (the row is not yet read). Confidence is high, medium or low, and is on every row.", "",
          "**Routes.**", "", "| route | rows |", "|---|---|"]
    for r_ in ROUTES:
        t.append("| %s | %d |" % (r_, rc[r_]))
    t += ["", "Route `agent-held` is work for this agent on held files (recipes, mapping fix, re-test). Route `none` is an accepted judgement or an annotation that needs no decision.", ""]

    def lst(title, rows, cols):
        t.append("**%s** (%d rows)." % (title, len(rows)))
        t.append("")
        t.append("| row | class | basis |")
        t.append("|---|---|---|")
        for x in rows:
            t.append("| %s | %s | %s |" % (short(x["id"]), x["cls"], x["basis"][:110].replace("|", "/")))
        t.append("")

    a454 = [x for x in out if x["route"] == "454r"]
    t.append("### 454r: the author's list (definition, vintage and substantive choices only)")
    t.append("")
    t.append("%d rows. Classes: %s." % (len(a454), ", ".join("%s %d" % kv for kv in collections.Counter(x["cls"] for x in a454).items())))
    t.append("")
    t.append("| row | class | choice |")
    t.append("|---|---|---|")
    for x in a454:
        t.append("| %s | %s | %s |" % (short(x["id"]), x["cls"], x["proposed_ruling"][:90].replace("|", "/")))
    t.append("")
    a457 = [x for x in out if x["route"] == "457r"]
    t.append("### 457r: files only the author can give")
    t.append("")
    t.append("%d rows: %d paper rows (the current paper text, `paper-version`) and the rows below." % (len(a457), sum(1 for x in a457 if x["cls"] == "paper-version")))
    t.append("")
    for x in a457:
        if x["cls"] != "paper-version":
            t.append("- %s: %s" % (short(x["id"]), x["proposed_ruling"]))
    t.append("")
    a459 = [x for x in out if x["route"] == "459r"]
    t.append("### 459r: retrieval another route can settle")
    t.append("")
    t.append("%d rows; each needs a page, PDF, workbook or operand that was not read. Classes: %s." % (len(a459), ", ".join("%s %d" % kv for kv in collections.Counter(x["cls"] for x in a459).items())))
    t.append("")
    t.append("Row ids: " + ", ".join(short(x["id"]) for x in a459) + ".")
    t.append("")
    t.append("### 460r: apply without the author")
    t.append("")
    t.append("`apply-without-author-458r.csv` (%d rows). Only locator and rounding rows at high confidence, and reader-and-agent-confirmed bibliographic field corrections (a name, a title, an editor, a URL). No definition, vintage or substantive row is in it." % len(ap))
    t.append("")
    t.append("| row | class | ruling |")
    t.append("|---|---|---|")
    for x in ap:
        t.append("| %s | %s | %s |" % (short(x["id"]), x["cls"], x["proposed_ruling"][:90].replace("|", "/")))
    t.append("")
    t.append("### Bibliographic identity apart from claim fit")
    t.append("")
    t.append("`bib-identity-fit-458r.csv` has 45 keys (the nine corrected entries are among them) with two verdicts: which publication the record identifies, then whether that publication supports the citing sentence. Claim fit is `unchecked` where the work or the sentence was not read; this table never calls an unread work a fit.")
    t.append("")
    t.append("- **Hasen2017**: identity is wrong (the entry is Richard Hasen's *Plutocrats United*); the held PDF is David Hasen's *Accretion-Based Progressive Wealth Taxation*, Florida Tax Review 20 (2017), and the papers' sentences describe it, so claim fit is yes for that article. This replaces the 455r verdict 'doubtful'.")
    t.append("- **Shaviro2021**: no such Shaviro article; the title is Zelenak (1993). Identity fails and the sentence does not fit.")
    t.append("- **Weisbach2000**: same work as 'A Partial Mark-to-Market Tax System', 53 Tax L. Rev. 95 (1999); the title fits.")
    t.append("- **Zelenak2021**: the same article, volume 172, pp.1965-1972; fit in kind, the recommendation unchecked (paywall).")
    t.append("")
    t.append("### Group E (T1b, T7e, T7f, H3f, D11d-S41, T6k, H3g)")
    t.append("")
    t.append("| row | class | route | what settles it |")
    t.append("|---|---|---|---|")
    for k in "T1b-ST1 T7e-ST3 T7f-ST7 H3f-SH2 D11d-S41 T6k-ST8 H3g-SH4".split():
        x = [y for y in out if short(y["id"]) == "REG-I-" + k or short(y["id"]) == k][0]
        t.append("| %s | %s | %s | %s |" % (k, x["cls"], x["route"], x["proposed_ruling"]))
    t.append("")
    t.append("The tables hold the classes as proposals. A guru ruling on a row is the ruling; nothing here is applied.")
    t.append("")
    text = "\n".join(t)
    rp = OUT / "report.md"
    cur = rp.read_text()
    i = cur.find("\n## 10. 458r")
    if i >= 0:
        cur = cur[:i].rstrip("\n") + "\n"
    rp.write_text(cur.rstrip("\n") + "\n\n" + text)


def apply():
    fields, rows = load()
    n = 0
    for r in rows:
        if r["status"] in ("not-checked", "source-not-found", "source-unreachable"):
            lab, tried = label_for(r)
            if r["evidence"].startswith("[" + lab + "]"):
                continue
            r["evidence"] = "[%s] tried: %s | %s" % (lab, tried, r["evidence"])
            n += 1
    with open(LEDGER, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    print("labelled", n)


if __name__ == "__main__":
    {"build": build, "apply": apply}[sys.argv[1]]()

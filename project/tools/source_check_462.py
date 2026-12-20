#!/usr/bin/env python3 -I
"""462r: R12-C claim rows, classification successor to 458r, bibliography corrections table, report section 11.

    python3 -I project/tools/source_check_462.py claims    # R12-C (OA-20261220-10) into the ledger (idempotent)
    python3 -I project/tools/source_check_462.py build     # classification-462r.csv, apply table (two parts), section 11
    python3 -I project/tools/source_check_462.py apply     # evidence labels for the rows R12 opened (idempotent)

Reads the ledger and the 458r tool's tables only. No web page is opened. The register, references.bib and the papers
are not edited (460r).
"""
import csv, sys, pathlib, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import source_check_458 as m

ROOT, OUT, LEDGER = m.ROOT, m.OUT, m.LEDGER
DATE = "2026-12-20"
NOTE = "OA-20261220-10"

# ---- R12-C: six claim rows (not register rows; the note is prose with a quote table) -------------------
CL = {
    "OA-WEB-ons-hh-net-worth": ("verified-by-reader", "ONS 2026 preliminary national balance sheet, key points and Figure 4: £10.8tn in 2025; quote: “The household sector's net worth is estimated to be £10.8 trillion in 2025”; url: https://www.ons.gov.uk/economy/nationalaccounts/uksectoraccounts/bulletins/thenationalbalancesheetandcapitalstockspreliminaryestimatesuk/2026; equals the ledger value 10.8"),
    "OA-WEB-msci-re": ("verified-by-reader", "MSCI Real Estate Market Size, 3 Aug 2026: USD 13.5tn market size in 2025; quote: “Global commercial property managed by institutional investors for the purpose of investment returns rose to USD 13.5 trillion in 2025”; url: https://www.msci.com/research-and-insights/paper/real-estate-market-size; the row claims the market size (13.5), which this prints; the R12 batch asked for a return series, which the page does not give (8.5% is expansion, not a return)"),
    "OA-WEB-ons-total-net-worth": ("source-not-found", "ONS 2025 national balance sheet: the first-estimate and latest-revised all-sector values were not both retrieved (no record found is evidence, not proof); url: https://www.ons.gov.uk/economy/nationalaccounts/uksectoraccounts/bulletins/nationalbalancesheet/2025"),
    "OA-WEB-chen-2004": ("source-not-found", "AEA landing page only; the regression table and the coefficient per unit of log fund size were not retrieved (no record found is evidence, not proof); url: https://pubs.aeaweb.org/doi/abs/10.1257/0002828043052277"),
    "OA-WEB-crowding": ("source-not-found", "Review of Finance 24(3) 677 landing page and a search for a 2024 JBF candidate: the 6 bp and 29 bp pair and its table were not located (no record found is evidence, not proof); url: https://academic.oup.com/rof/article/24/3/677/5540328"),
    "OA-C49": (None, "reader did not open the Ofgem RIIO-2 workbook or annual report (not-opened); no workbook URL confirmed"),
}
WHO = "reader note %s (2026-12-20; prose note, in-reply-to 459; the reader is not the note's author; unverified; no quote is stored or hashed beyond the table above)" % NOTE


def claims():
    fields, rows = m.load()
    n = 0
    for r in rows:
        if r["id"] in CL and NOTE not in r["evidence"]:
            st, ev = CL[r["id"]]
            if st:
                r["status"] = st
            r["evidence"] = "%s: %s | earlier: %s" % (WHO, ev, r["evidence"])
            r["checked_by"], r["checked_on"] = "source_check_462.py (agent 4)", DATE
            n += 1
    write(fields, rows)
    print("claims updated", n)


def write(fields, rows):
    with open(LEDGER, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


# ---- dispositions of the rows R12 touched --------------------------------------------------------------
# id: (class, label, disposition, why)   disposition: confirmed | author-file (457r) | public-page | corrected (bib identifier)
D = {}


def d(ids, cls, lab, disp, why):
    for i in ids.split():
        D[i] = (cls, lab, disp, why)


R = "REG-I-"
d("D4b-S1 D4c-S1 T2c-ST10 T2e-ST10 T5f-ST10 T6m-ST10", "judgement", "judgement", "confirmed",
  "the register marks the value a derived judgement; the reader could not open the held workbook, the expected answer; the 453r recipe stands")
d("H4a-ST10", "derived-value", "derived", "confirmed", "the recipe 103.0/5,523 = 1.865 against 1.87 is a rounding of an operand not held; the reader could not open the held workbook; the 453r recipe stands")
d("M5e-S26", "rounding", "judgement", "confirmed", "the reader's 10 is the source's own 'around £10bn'; the held PDF prints 10.41")
d("W4f-SW10", "rounding", "judgement", "confirmed", "the reader's 0.3 is the abstract's rounding of 0.31 (Table 2); the note check failed only on the missing period field")
d("T1a-ST1 T1a-ST2 T1b-ST1", "judgement", "judgement", "confirmed",
  "the reader read the cited page and found the value (personal allowance 12,570; 20% on 12,571 to 50,270; 8% primary NIC on 242.01 to 967); the register holds no single central to compare")
d("T1e-ST1 T7f-ST7", "checker-limit", "extraction-failed", "confirmed",
  "the reader found the figure; the note checker rejects the row because the period field is empty; no author action")
d("T1d-ST1 T1d-ST2 H4b-ST1", "derived-value", "derived", "confirmed",
  "the page prints bands and rates, not the combined burden; the register value is derived (453r recipe, T1d recomputed 19.4 from ASHE 40,911); consistent with the 454r ruling on T1d-ST4")
d("M8b-S33", "locator-error", "item-absent", "confirmed", "R11 and R12 both find no 2.3 item in the IFS slides; 2.3 is in S30 (PDF p.142); cite S30 and drop S33 (460r)")
d("T1e-ST2 T7e-ST3", "retrieval", "item-absent", "public-page",
  "the reader opened a neighbouring GOV.UK page; the rate or rule is on another GOV.UK page, which is public")
d("T5a-ST6 T5d-ST6 T6l-ST6", "retrieval", "retrieval-failed", "public-page", "the reader did not open the HMRC CGT statistics commentary (a public HTML page)")
d("H5e-SH9", "retrieval", "retrieval-failed", "public-page", "the reader did not open the Groom and Maddison working paper (public PDF)")
d("M6e-S21 M6g-S21", "derived-value", "found-not-supportive", "author-file",
  "the source prints separate estate bands (19% for £1.5m to £2m; 23% and 18% above £7.5m); the register's single figure needs the estate counts by band, a statistics table no reader has opened")
d("M6m-S1", "derived-value", "derived", "author-file", "the ONS landing page prints no receipts-to-wealth ratio; the ratio is derived from tables not opened (operand not in a held file)")
d("M8e-S39 M8e-S30", "derived-value", "found-not-supportive", "author-file",
  "neither the Onward report nor the IFS Green Budget prints the combined receipts total 56.7; it is derived from receipts tables not held")
d("M5o-S29", "derived-value", "found-not-supportive", "author-file",
  "the LSE summary prints the totals (£260bn over five years, £80bn at £2m) but not the 5% rate; the design table behind S29 is not in what the reader could open")
d("W3b-SW2", "retrieval", "retrieval-failed", "author-file", "the NBER WP 26588 PDF returned an internal error to the R12 reader; R11 read the abstract only")
d("W5d-SW5", "locator-error", "item-absent", "author-file", "S6 p.16 prints 52.4 (income-yielding wealth); 52.5 for total wealth is in the Table 3 image no reader can read")
d("T5c-ST7 T5d-ST7", "retrieval", "item-absent", "author-file", "CAGE Policy Briefing 40 pp.5 and 10 to 13 opened; the no-gain-in-ten-years measure is not on them; the briefing's table or PDF is needed")
d("T6k-ST8", "retrieval", "retrieval-failed", "author-file", "HMRC Annual Savings Statistics, September 2026: the tables were not opened; the low 34,575 is unread")
d("T3g-ST12 T3o-ST12 T3p-ST12", "derived-value", "retrieval-failed", "author-file", "OBR October 2026 supplementary Tables A.3 and A.5 (workbook) not opened by the reader; the recipe's operand is not in a held file")
d("H7a-SH8 H7b-SH8 H7c-SH8 H7d-SH8", "retrieval", "retrieval-failed", "author-file", "the ONS cross-tabulation is in an XLSX workbook; R11 and R12 readers opened only the landing and article pages")
d("D4g-S12", "derived-value", "derived", "author-file",
  "the reader confirmed the numerator (10.8tn, R12-C verified); the ratio needs the ONS GDP denominator and its vintage, which no held file has")
d("BIB-AviYonahMazzoni2019", "locator-error", "source-absent", "author-file", "no record in R11 or R12; the held entry's author supplies the article or its record")
d("BIB-Harberger1965", "locator-error", "source-absent", "author-file", "no catalogue record in R11 or R12 for the chapter; the container and the pages 110 to 144 need the author's copy of the book")
d("BIB-HMTreasury2023", "retrieval", "retrieval-failed", "author-file", "the GOV.UK statistics page did not open in R11 or R12; the supplementary tables file is needed")
d("BIB-Zelenak2021", "retrieval", "retrieval-failed", "author-file", "Tax Notes, paywalled; the recommendation against refunds needs the author's copy")
d("BIB-OSullivan1998", "retrieval", "retrieval-failed", "author-file", "R12 did not open the DOI or the record; the record found elsewhere carries another title; the author's copy settles it")
d("BIB-OECD2025", "retrieval", "retrieval-failed", "public-page", "the reader did not open the OECD record; OECD Taxation Working Paper No. 72 (doi 10.1787/9e33bd2b-en) exists under another title")
d("OA-WEB-ons-total-net-worth", "retrieval", "retrieval-failed", "author-file", "the ONS first-estimate and latest-revised all-sector tables were not retrieved (workbooks)")
d("OA-WEB-chen-2004", "retrieval", "retrieval-failed", "author-file", "the full AER article (regression table) was not retrieved; the author's copy is needed")
d("OA-WEB-crowding", "retrieval", "retrieval-failed", "author-file", "the Review of Finance article (or a 2024 JBF paper) with the 6 and 29 bp was not located; the author names the paper or supplies it")
d("OA-C49", "retrieval", "retrieval-failed", "author-file", "the Ofgem RIIO-2 regulatory performance workbook (XLSX) was not opened by R11, R12 or this agent")
EIGHT = "JakobsenEtAl2020 JordaEtAl2019 KlevenEtAl2024 Shakow1986 Vickrey1939 Ross2004 SaezZucman2022 LusardiEtAl2011".split()
for k in EIGHT:
    D["BIB-" + k] = ("locator-error", "", "corrected", "identifier corrected from the reader's record URL (bib-corrections-462r.md)")
D["BIB-DiasEtAl2025"] = ("locator-error", "", "confirmed", "held arXiv id resolves to another work; the intended work is arXiv:2511.01823 (title search; left to 460r)")
D["BIB-EuropeanCommission2026"] = ("locator-error", "", "confirmed", "two records exist (Volume I and Volume II); 460r cites both or names the volume")
D["BIB-LondonoVelezAvilaMahecha2025"] = ("locator-error", "", "confirmed", "authors and title match; online-first 12 July 2024, final volume 2025; the held year 2025 stands")
D["BIB-HMRC2025a"] = ("locator-error", "", "confirmed", "the reader found the record (Annual Report and Accounts 2024 to 2025: Executive summary)")

OPENST = m.OPEN


def patch():
    for k, (cls, lab, disp, why) in D.items():
        key = k if k.startswith("BIB-") or k.startswith("OA-") else R + k
        sk = m.short(key)
        if lab:
            m.LAB[sk] = (lab, why)
        route = {"confirmed": "none", "author-file": "457r", "public-page": "none", "corrected": "460r"}[disp]
        if k in ("M8b-S33",):
            route = "460r"
        m.OVR[sk] = (cls, why, "high" if disp in ("confirmed", "corrected") else "medium", why, route)


def key_of(k):
    return k if k.startswith(("BIB-", "OA-")) else R + k


def build():
    patch()
    fields, rows = m.load()
    old = {c["id"]: c for c in csv.DictReader(open(OUT / "classification-458r.csv", encoding="utf-8"))}
    out = []
    for r in rows:
        if r["status"] not in OPENST:
            continue
        i = r["id"]
        sk = m.short(i)
        touched = any(key_of(k) == i for k in D)
        cls, basis, conf, ruling, route = m.classify(r)
        lab = m.label_for(r)[0] if r["status"] in ("not-checked", "source-not-found", "source-unreachable") else ""
        disp = ""
        for k, v in D.items():
            if key_of(k) == i:
                disp = v[2]
        if route == "459r":
            raise SystemExit("459r row left: " + i)
        if route == "454r":
            route, disp = "none", "ruled-454r"
        apply = "yes" if (cls in ("locator-error", "rounding") and conf == "high" and route == "460r") else "no"
        if r["type"] == "bib-entry" and i.replace("BIB-", "") in m.BIB and m.BIB[i.replace("BIB-", "")][6] == "yes":
            apply = "yes"
        if disp == "corrected":
            apply = "yes"
        elif disp == "confirmed" and r["type"] == "bib-entry":
            apply = "no"
        out.append(dict(id=i, type=r["type"], status_now=r["status"], key=r["claim"][:90], value=r["value"], retrieval_label=lab,
                        cls=cls, basis=basis, confidence=conf, proposed_ruling=ruling, route=route, apply_without_author=apply,
                        r12="yes" if touched else "", disposition=disp, was_route_459r="yes" if old.get(i, {}).get("route") == "459r" else "",
                        cited_source=r["source"][:120]))
    with open(OUT / "classification-462r.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    # apply table: two parts
    old_ap = list(csv.DictReader(open(OUT / "apply-without-author-458r.csv", encoding="utf-8")))
    part1 = [x for x in old_ap if x.get("part", "458r") == "458r"]
    ids1 = {x["id"] for x in part1}
    bibc = {c["key"]: c for c in csv.DictReader(open(OUT / "bib-corrections-462r.csv", encoding="utf-8"))} if (OUT / "bib-corrections-462r.csv").exists() else {}
    with open(OUT / "apply-without-author-458r.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["part", "id", "cls", "basis", "proposed_ruling"], lineterminator="\n")
        w.writeheader()
        for x in part1:
            w.writerow({"part": "458r", **{k: x[k] for k in ("id", "cls", "basis", "proposed_ruling")}})
        for x in out:
            if x["disposition"] == "corrected" and x["id"] not in ids1:
                w.writerow({"part": "462r", "id": x["id"], "cls": "locator-error", "basis": bibc.get(x["id"], {}).get("held_to_found", x["basis"]),
                            "proposed_ruling": "apply the identifier correction (bib-corrections-462r.md)"})
    return out


def apply():
    patch()
    fields, rows = m.load()
    n = 0
    for r in rows:
        if r["status"] in ("not-checked", "source-not-found", "source-unreachable") and any(key_of(k) == r["id"] for k in D):
            lab, tried = m.label_for(r)
            if r["evidence"].startswith("[" + lab + "]"):
                continue
            if r["evidence"].startswith("["):
                r["evidence"] = r["evidence"].split(" | ", 1)[-1]
            r["evidence"] = "[%s] tried: %s | %s" % (lab, tried, r["evidence"])
            n += 1
    write(fields, rows)
    print("labelled", n)




def section(out):
    fields, rows = m.load()
    L = {r["id"]: r for r in rows}
    st = collections.Counter(r["status"] for r in rows)
    hashed = st["verified-quote"] + st["verified-number"]
    cc = collections.Counter(x["cls"] for x in out)
    rc = collections.Counter(x["route"] for x in out)
    dc = collections.Counter(x["disposition"] for x in out if x["disposition"])
    was = [x for x in out if x["was_route_459r"]]
    settled = [i for i, c in m_old_459().items() if L[i]["status"] not in OPENST]
    r12 = collections.Counter()
    for fn in ("R12-check.csv", "B12-check.csv"):
        for x in csv.DictReader(open(ROOT / "research/source-check/notes" / fn, encoding="utf-8")):
            r12[(fn[:3], L[x["row"]]["status"])] += 1
    t = ["## 11. 462r: R12 ingested; routes refreshed", "",
         "R12 is the third reader round (notes OA-20261220-08 to -11; -11 corrects -08 for T1b-ST1 and T7f-ST7). It is unified in `project/inbox/reader-results/R12.csv` (43 register rows) and `B12.csv` (18 bibliography entries), run through the note checker (header rule widened in S1, tests in `tests/project/test_source_check_note_header.py`), and written to the ledger; the six R12-C claim rows are written by `source_check_462.py claims` (a prose note, nothing promoted). No web page was opened. Nothing in the register, `references.bib` or the papers was edited (460r).", "",
         "**Ledger after R12 (990 rows, recomputed by `source_check.py report` and by `source_check_462.py build`).**", "",
         "| line | rows |", "|---|---|",
         "| hashed (verified-quote + verified-number) | %d |" % hashed,
         "| reader (verified-by-reader, apart) | %d |" % st["verified-by-reader"],
         "| derived-verified (apart) | %d |" % st["derived-verified"],
         "| judgement (apart) | %d |" % st["judgement"],
         "| mismatch | %d |" % st["mismatch"],
         "| source-unreachable / source-not-found | %d / %d |" % (st["source-unreachable"], st["source-not-found"]),
         "| not-checked | %d |" % st["not-checked"], "",
         "Before R12 (section 9, 453r): hashed 323, reader 204, derived-verified 98, judgement 77, mismatch 197, unreachable 6, not-found 12, not-checked 73.", "",
         "**What R12 did to its rows.** Register rows (R12-A, 43): " + ", ".join("%s %d" % (k[1], v) for k, v in sorted(r12.items()) if k[0] == "R12") + ". Bibliography entries (R12-B, 18): " + ", ".join("%s %d" % (k[1], v) for k, v in sorted(r12.items()) if k[0] == "B12") + ". R12-C (6 claim rows): verified-by-reader 2 (ONS household net worth 10.8tn in 2025; MSCI market size 13.5tn, which the row claims, though the batch asked for a return series), source-not-found 3 (ONS all-sector total, Chen coefficient, crowding pair), not-checked 1 (Ofgem, not opened).", "",
         "**The 67 rows of route 459r.** None is left on 459r. Outcome of each:", ""]
    o = collections.Counter()
    for i in m_old_459():
        x = next((y for y in out if y["id"] == i), None)
        if x is None:
            o["settled (status left the open set)"] += 1
        else:
            o[{"confirmed": "confirmed (no further action; evidence recorded)", "corrected": "confirmed (identifier correction, 460r applies)",
               "author-file": "still open, route 457r (a file only the author has)", "public-page": "still open, a public page (no author file)"}.get(x["disposition"], x["disposition"] or "other")] += 1
    t += ["| outcome | rows |", "|---|---|"] + ["| %s | %d |" % kv for kv in sorted(o.items())] + [""]
    t += ["**Open rows after R12 (%d).** Classes: %s. Routes: %s." % (len(out), ", ".join("%s %d" % kv for kv in sorted(cc.items())), ", ".join("%s %d" % kv for kv in sorted(rc.items()))),
          "The 23 rows the author ruled in `rulings-454r.md` are marked `ruled-454r` and their route is `none`; R12 touched none of them (T1d-ST1 and T1d-ST2 share the input of the ruled T1d-ST4 and agree with its recompute: the pages print rates, not a combined burden). So no new evidence on a ruled row, and no new question for the author.", "",
          "### 454r", "", "Nothing. All 23 author choices are ruled; R12 raises none.", "",
          "### 457r: files only the author can give", ""]
    a = [x for x in out if x["disposition"] == "author-file"]
    t += ["%d rows from R12 (register, bibliography and claim rows), plus the 45 paper rows (the current paper text) and D11d-S41 (the register records no source)." % len(a), "",
          "| row | exact file (the cited source) | why |", "|---|---|---|"]
    for x in a:
        k = x["id"].replace("REG-I-", "")
        why = next((v[3] for kk, v in D.items() if key_of(kk) == x["id"]), "")
        t.append("| %s | %s | %s |" % (k, x["cited_source"].replace("|", "/").replace("\n", " "), why.replace("|", "/")))
    p = [x for x in out if x["disposition"] == "public-page"]
    t += ["", "### A public page, no author file", "",
          "%d rows name a public page the readers did not open or opened beside the right one. They need a reader, or nothing; that is for the guru and the author to decide from this list (a fourth round is not started here)." % len(p), "",
          "| row | page | why |", "|---|---|---|"]
    for x in p:
        why = next((v[3] for kk, v in D.items() if key_of(kk) == x["id"]), "")
        t.append("| %s | %s | %s |" % (x["id"].replace("REG-I-", ""), x["cited_source"].replace("|", "/"), why.replace("|", "/")))
    t += ["", "### 460r: apply without the author", "",
          "`apply-without-author-458r.csv` is now a two-part table (column `part`): 22 rows from 458r and 8 from 462r, the identifier corrections in `bib-corrections-462r.md` (Jakobsen, Jorda, Kleven, Shakow, Vickrey, Ross, Saez and Zucman, Lusardi). Dias, European Commission 2026 (two volumes) and the other confirmed bibliography rows go to 460r without the apply flag.", ""]
    rp = OUT / "report.md"
    cur = rp.read_text()
    i = cur.find("\n## 11. 462r")
    if i >= 0:
        cur = cur[:i].rstrip("\n") + "\n"
    rp.write_text(cur.rstrip("\n") + "\n\n" + "\n".join(t) + "\n")


def m_old_459():
    return {c["id"]: c for c in csv.DictReader(open(OUT / "classification-458r.csv", encoding="utf-8")) if c["route"] == "459r"}


def full():
    out = build()
    section(out)
    print(len(out), "open rows")


if __name__ == "__main__":
    {"claims": claims, "build": full, "apply": apply}[sys.argv[1]]()

"""453r step 7: build the unified reader tables R10.csv and B08.csv from OA-20261219-32 to -35 (format: project/inbox/reader-results/README.md).

  python3 -I project/tools/source_check_unify.py

Reader cells are copied unchanged. A correction note supplies only the cells it names (-35: quote cells of four R10 rows; -34: URL of four B08
rows); the row's note_id is then the correction note and `supersedes` the earlier one. Nothing here fetches a source or edits a note.
"""
import csv, re, subprocess, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FROM = ROOT / "project/inbox/from-openai"
OUT = ROOT / "project/inbox/reader-results"
REG = {x["id"]: x for x in json.load(open(ROOT / "data/input-register/inputs.json"))["inputs"]}
REGID = {"I-H3f": "I-H3f1"}   # 476r: I-H3f was split; the reader rows of R09 to R11 name the old id
RCOLS = ["batch", "row", "source_id", "input_id", "read", "quantity_label", "number_stated", "unit", "period", "where", "quote", "url", "date_read",
         "note_id", "note_blob", "supersedes", "register_row_is_judgement", "chart_label_read", "flags"]
BCOLS = ["batch", "row", "read", "identifier_found", "title", "authors", "year", "venue", "differs", "url", "date_read", "note_id", "note_blob", "supersedes", "flags"]


def note(n):
    f = next(FROM.glob(f"OA-20261219-{n}-*.md"))
    blob = subprocess.run(["git", "hash-object", str(f)], capture_output=True, text=True, cwd=ROOT).stdout.strip()[:10]
    return f, f.read_text(), f"OA-20261219-{n}", blob


def table(text, first):
    """Rows of the markdown table whose first cell starts with `first`; a row with literal pipes keeps the extras in the middle cell."""
    out = []
    for ln in text.splitlines():
        if ln.startswith("| " + first):
            c = [x for x in ln.strip().strip("|").split(" | ")]
            c = [x.strip() for x in c]
            out.append(c)
    return out


def fit(c, n_head, n_tail):
    return c[:n_head] + [" | ".join(c[n_head:len(c) - n_tail])] + c[len(c) - n_tail:] if len(c) > n_head + n_tail + 1 else c


def r10():
    _, t32, id32, b32 = note("32")
    _, t35, id35, b35 = note("35")
    fixes = {c[0]: c for c in table(t35, "REG-")}
    rows = []
    for c in table(t32, "REG-"):
        c = fit(c, 7, 2)
        rid = c[0]
        m = re.match(r"REG-(I-[A-Z]\d+[a-z0-9]*)-(S\w+)$", rid)
        rec = dict(batch="R10", row=rid, source_id=m.group(2), input_id=m.group(1), read=c[1], quantity_label=c[2], number_stated=c[3], unit=c[4], period=c[5],
                   where=c[6], quote=c[7], url=c[8], date_read=c[9], note_id=id32, note_blob=b32, supersedes="")
        if rid in fixes:
            rec.update(quote=fixes[rid][1], note_id=id35, note_blob=b35, supersedes=id32)
        rec["register_row_is_judgement"] = "yes" if REG[REGID.get(rec["input_id"], rec["input_id"])]["judgement"] else "no"
        rec["chart_label_read"] = "yes" if re.fullmatch(r"[“\"]?[\d.,%£$ ]+[”\"]?", rec["quote"]) else "no"
        rec["flags"] = "judgement" if rec["register_row_is_judgement"] == "yes" else ""
        rows.append(rec)
    return rows


def b08():
    _, t33, id33, b33 = note("33")
    _, t34, id34, b34 = note("34")
    fixes = {c[0]: c for c in table(t34, "BIB-")}
    rows = []
    for c in table(t33, "BIB-"):
        c = fit(c, 3, 3)
        rec = dict(batch="B08", row=c[0], read=c[1], identifier_found="", title="", authors="", year="", venue="", differs="", url=c[4], date_read=c[5], note_id=id33, note_blob=b33, supersedes="", flags="")
        if c[1] == "record-found":
            rec["title"] = c[2]
        else:
            rec["differs"] = c[2]
        if c[0] in fixes:
            rec.update(url=fixes[c[0]][1], note_id=id34, note_blob=b34, supersedes=id33)
        rows.append(rec)
    return rows


def table_cells(text, first, n, quote_at):
    """Rows whose first cell starts with `first`, split on every pipe so that empty cells survive; a row with extra pipes keeps them in the cell at `quote_at`."""
    out = []
    for ln in text.splitlines():
        if ln.startswith("| " + first):
            c = [x.strip() for x in ln.strip()[1:-1].split("|")]
            if len(c) > n:
                k = len(c) - n
                c = c[:quote_at] + [" | ".join(c[quote_at:quote_at + k + 1])] + c[quote_at + k + 1:]
            out.append(c)
    return out


def note_oa(nid):
    """A note of 2026-12-20 (455r), by its full id, e.g. OA-20261220-01."""
    f = next(FROM.glob(f"{nid}-*.md"))
    blob = subprocess.run(["git", "hash-object", str(f)], capture_output=True, text=True, cwd=ROOT).stdout.strip()[:10]
    return f, f.read_text(), nid, blob


def r11():
    """455r: R11 from OA-20261220-01 (35 register rows, groups A to E; group F is claims, not register rows, and is not unified).
    OA-20261220-03 corrects only the opening count and names no row cell, so no row changes and every row keeps -01 as its note."""
    _, t1, id1, b1 = note_oa("OA-20261220-01")
    rows = []
    for c in table_cells(t1, "REG-", 10, 7):
        rid = c[0]
        m = re.match(r"REG-(I-[A-Z]\d+[a-z0-9]*)-(S\w+)$", rid)
        rec = dict(batch="R11", row=rid, source_id=m.group(2), input_id=m.group(1), read=c[1], quantity_label=c[2], number_stated=c[3], unit=c[4], period=c[5],
                   where=c[6], quote=c[7], url=c[8], date_read=c[9], note_id=id1, note_blob=b1, supersedes="")
        rec["register_row_is_judgement"] = "yes" if REG[REGID.get(rec["input_id"], rec["input_id"])]["judgement"] else "no"
        rec["chart_label_read"] = "yes" if re.fullmatch(r"[“\"]?[\d.,%£$ ]+[”\"]?", rec["quote"]) else "no"
        rec["flags"] = "judgement" if rec["register_row_is_judgement"] == "yes" else ""
        rows.append(rec)
    return rows


def b09():
    """455r: B09 from OA-20261220-02; OA-20261220-04 reclassifies BIB-OSullivan1998 to unreachable (the DOI and publisher record did not open;
    the project's own listing is not an external record). Only the cells -04 names are replaced: read, differs; the title, authors, year and venue
    cells stay as -02 gave them and are flagged as read from the project's own listing."""
    _, t2, id2, b2 = note_oa("OA-20261220-02")
    _, t4, id4, b4 = note_oa("OA-20261220-04")
    rows = []
    for c in table_cells(t2, "BIB-", 10, 7):
        rec = dict(batch="B09", row=c[0], read=c[1], identifier_found=c[2], title=c[3], authors=c[4], year=c[5], venue=c[6], differs=c[7], url=c[8], date_read=c[9],
                   note_id=id2, note_blob=b2, supersedes="", flags="")
        if c[0] == "BIB-OSullivan1998":
            rec.update(read="unreachable", note_id=id4, note_blob=b4, supersedes=id2, flags="record-cells-from-project-listing",
                       differs="Reclassified in OA-20261220-04: the DOI resolver returned an internal error in the web reader and the publisher record did not open; the WDT public reference listing (https://wealthdeltatax.org/lr-b.html) is not an independent record.")
        rows.append(rec)
    return rows


def pipe_cells(text, first, n):
    """462r: rows of a note table whose first cell starts with `first`, with `n` cells; a quote that holds literal pipes (the cell before the last)
    is rejoined, and an empty cell survives."""
    out = []
    for ln in text.splitlines():
        if ln.startswith("| " + first):
            c = [x.strip() for x in ln.strip()[1:-1].split("|")]
            if len(c) > n:
                c = c[:n - 2] + [" | ".join(c[n - 2:len(c) - 1])] + c[-1:]
            out.append(c)
    return out


# 462r: OA-20261220-08 (R12-A) gives the number, unit, period and locator in ONE cell, and a quote and a URL. The unified table needs them apart, so
# the cells below are split from the reader's own words (nothing added): (number_stated, unit, period). `where` is the reader's whole cell for every
# row. Where the reader gave no period, `period` stays blank (the README: a blank is never filled), the row is flagged `blank:period` and the
# checker fails it, as for every earlier batch; a rule row has unit "rule" (the reader's own word) and flag `rule-row`. Only the figure the
# quote shows is `number_stated`, so the digit test can run.
R12_SPLIT = {
    "REG-I-D4g-S12": ("10.8", "£ trillion, household net worth", "2025"),
    "REG-I-M5e-S26": ("10", "£bn per year", "every year"),
    "REG-I-M6g-S21": ("23%; 18%", "% by estate band (£7.5m–£10m; above £10m)", "2023–24"),
    "REG-I-W4f-SW10": ("0.308", "coefficient (rank-rank, summary)", ""),
    "REG-I-T1a-ST1": ("12,570", "£ (personal allowance)", "2026/27"),
    "REG-I-T1a-ST2": ("20%; £12,571 to £50,270", "% and £ (basic-rate band)", "2026–27"),
    "REG-I-T1e-ST1": ("39.35%", "% (dividend income rate)", ""),
    "REG-I-T5d-ST7": ("50–55%", "% of total gains (top 5,000)", "1997–2020"),
    "REG-I-T1b-ST1": ("8%", "% employee Class 1 primary NIC, weekly earnings £242.01–£967", "2026/27"),
    "REG-I-T7f-ST7": ("Rule: accrued gains forgiven on death", "rule", ""),
}
# a URL cell that says "same ... / ... above" is resolved to the URL the same note gives for that source (flag `url-resolved-from-note`)
R12_URL_FROM = {"same HMRC IHT commentary": "REG-I-M6e-S21", "Deloitte PDF above": "REG-I-T1a-ST1", "CAGE PDF above": "REG-I-T5c-ST7"}


def r12():
    """462r: R12-A from OA-20261220-08 (43 register rows). OA-20261220-11 corrects the count and two rows (REG-I-T1b-ST1: not-opened to found;
    REG-I-T7f-ST7: the quote now from CAGE 40 p.5); it names every cell of those two rows, so they take its note id and `supersedes` -08."""
    _, t8, id8, b8 = note_oa("OA-20261220-08")
    _, t11, id11, b11 = note_oa("OA-20261220-11")
    fixes = {c[0]: c for c in pipe_cells(t11, "REG-", 6)}      # row | corrected read | number / unit / period | where | quote | URL
    cells = {c[0]: c for c in pipe_cells(t8, "REG-", 5)}       # row | read | quantity / locator | quote | URL
    rows = []
    for rid, c in cells.items():
        m = re.match(r"REG-(I-[A-Z]\d+[a-z0-9]*)-(S\w+)$", rid)
        read, qty, quote, url = c[1], c[2], c[3], c[4]
        rec = dict(batch="R12", row=rid, source_id=m.group(2), input_id=m.group(1), read=read, quantity_label=qty, number_stated="", unit="", period="",
                   where=qty, quote=quote, url=url, date_read="2026-12-20", note_id=id8, note_blob=b8, supersedes="")
        flags = []
        if rid in fixes:
            f = fixes[rid]
            rec.update(read=f[1], quantity_label=f[2], where=f[3], quote=f[4], url=f[5], note_id=id11, note_blob=b11, supersedes=id8)
        if rec["read"] == "found":
            rec["number_stated"], rec["unit"], rec["period"] = R12_SPLIT[rid]
            flags.append("cells-split-by-unify")
            if not rec["period"]:
                flags.append("blank:period")                       # the reader gave no period; never filled (README), the checker fails the row
            if rec["unit"] == "rule":
                flags.append("rule-row")
        rec["register_row_is_judgement"] = "yes" if REG[REGID.get(rec["input_id"], rec["input_id"])]["judgement"] else "no"
        rec["chart_label_read"] = "yes" if re.fullmatch(r"[“\"]?[\d.,%£$ ]+[”\"]?", rec["quote"]) else "no"
        if rec["register_row_is_judgement"] == "yes":
            flags.append("judgement")
        rec["flags"] = ";".join(flags)
        rows.append(rec)
    for rec in rows:                                              # resolve "above" URLs once every row is read
        if rec["url"] in R12_URL_FROM:
            rec["url"] = next(r["url"] for r in rows if r["row"] == R12_URL_FROM[rec["url"]])
            rec["flags"] = ";".join(x for x in (rec["flags"], "url-resolved-from-note") if x)
    return rows


def b12():
    """462r: R12-B from OA-20261220-09 (18 bibliography entries). The note's cell "title; authors; year; venue" is split on its semicolons when it
    has four parts; for a row with no record the cell and the note's difference cell are both kept in `differs`. A record-found row whose
    difference cell only says it matches keeps `differs` empty (HMRC2025a; the remark goes to `flags`)."""
    _, t9, id9, b9 = note_oa("OA-20261220-09")
    rows = []
    for c in pipe_cells(t9, "BIB-", 6):                          # row | read | identifier found | title / authors / year / venue | difference | record URL
        rid, read, ident, rec_cell, diff, url = c
        parts = [x.strip() for x in rec_cell.split(";")]
        t, a, y, v = parts if len(parts) == 4 else ("", "", "", "")
        flags = []
        if read in ("record-found", "record-differs"):
            if len(parts) != 4:
                t = rec_cell
        else:
            diff = " ".join(x for x in (rec_cell, diff) if x)
        if read == "record-found" and re.match(r"matches", diff, re.I):
            flags.append("reader-remark: " + diff)
            diff = ""
        rows.append(dict(batch="R12", row=rid, read=read, identifier_found=ident, title=t, authors=a, year=y, venue=v, differs=diff, url=url,
                         date_read="2026-12-20", note_id=id9, note_blob=b9, supersedes="", flags=";".join(flags)))
    return rows


if __name__ == "__main__":
    for name, rows, cols in (("R10", r10(), RCOLS), ("B08", b08(), BCOLS), ("R11", r11(), RCOLS), ("B09", b09(), BCOLS), ("R12", r12(), RCOLS), ("B12", b12(), BCOLS)):
        with open(OUT / f"{name}.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, cols); w.writeheader(); w.writerows(rows)
        import collections
        print(name, len(rows), dict(collections.Counter(r["read"] for r in rows)))

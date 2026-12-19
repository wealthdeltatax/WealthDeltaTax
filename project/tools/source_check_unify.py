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
        rec["register_row_is_judgement"] = "yes" if REG[rec["input_id"]]["judgement"] else "no"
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
        rec["register_row_is_judgement"] = "yes" if REG[rec["input_id"]]["judgement"] else "no"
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


if __name__ == "__main__":
    for name, rows, cols in (("R10", r10(), RCOLS), ("B08", b08(), BCOLS), ("R11", r11(), RCOLS), ("B09", b09(), BCOLS)):
        with open(OUT / f"{name}.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, cols); w.writeheader(); w.writerows(rows)
        import collections
        print(name, len(rows), dict(collections.Counter(r["read"] for r in rows)))

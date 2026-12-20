"""416r/447r: check a reader batch (unified csv in project/inbox/reader-results/) and write the result into the ledger.

  python3 -I project/tools/source_check_notes.py project/inbox/reader-results/R01.csv [--dry]

Design 4 and 4a of brief 447r. Order of tests per row: note header; the row occurs once in its batch file; a `found` row
has figure, unit, period, locator, quote, URL, date; the figure's digits occur in the quote; the quote is at most 30 words;
no 'recalled' or 'from memory'. A row that fails stays `not-checked` with the reason. A row that passes:
  judgement row (register J)  -> not-checked "judgement (J)", figure compared with the register range, recomputed where it derives from other rows
  chart-label row             -> not-checked, pending agent 5's own read of the figure
  figure equals the register  -> verified-by-reader; different -> mismatch
  not-found -> source-not-found; unreachable -> source-unreachable; paywalled -> source-paywalled; ambiguous / not-opened -> not-checked
Nothing here fetches a source.
"""
import csv, json, re, sys, datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import source_check as sc

ROOT, OUT = sc.ROOT, sc.OUT
TODAY = datetime.date.today().isoformat()
BY = "source_check_notes.py (agent 5)"
REG = {x["id"]: x for x in json.load(open(ROOT / "data/input-register/inputs.json"))["inputs"]}
MAP = {"not-found": "source-not-found", "unreachable": "source-unreachable", "paywalled": "source-paywalled",
       "ambiguous": "not-checked", "not-opened": "not-checked", "not-answered": "not-checked"}


def nums(s):
    out = []
    for m in re.finditer(r"(\d[\d,]*\.?\d*)", s or ""):
        try:
            out.append(float(m.group(1).replace(",", "")))
        except ValueError:
            pass
    return out


def decimals(v):
    s = repr(v)
    return len(s.split(".")[1]) if "." in s and not s.endswith(".0") else 0


def quote_words(q):
    segs = re.findall(r"[“\"]([^”\"]*)[”\"]", q)
    return sum(len(s.split()) for s in segs) if segs else len(q.split())


def note_exists(nid):
    """An existing note of the OpenAI reader, by its id (OA-YYYYMMDD-NN), in project/inbox/from-openai."""
    return bool(list((ROOT / "project/inbox/from-openai").glob(f"{nid}-*.md")))


def header_problem(head, exists=lambda p: (ROOT / p).exists(), note_exists=note_exists):
    """Why a note header fails the provenance rule, or "" (453r ruling 2, widened by 455r ruling 1 and by 462r). Accepted: a brief-deliverable,
    correction or source-check note whose in-reply-to is a reading brief (447, 452, 455 or 459, with or without the r), an existing to-openai
    message file, or the note that its supersedes names, given as the id (OA-YYYYMMDD-NN) or as that note's file name (462r: -11 replies to
    `OA-20261220-08-source-read-r12-a.md` and supersedes `OA-20261220-08 for the count and rows ...`). A message file or a note needs a
    supersedes that begins with an existing note id; a note reply must name that same note. The quote, locator, URL and date tests are
    elsewhere and unchanged."""
    f = {m.group(1): m.group(2).strip() for m in re.finditer(r"^([\w-]+):[ \t]*(.*)$", head, re.M)}
    if f.get("type") not in ("brief-deliverable", "correction", "source-check"):
        return "note header: type is not brief-deliverable, correction or source-check"
    irt, sup = f.get("in-reply-to", ""), f.get("supersedes", "")
    sup_id = re.match(r"OA-\d{8}-\d+", sup)
    if not re.fullmatch(r"(447|452|455|459)r?", irt):
        bad_irt = "note header: in-reply-to is not a reading brief, an existing to-openai message file or the note its supersedes names"
        if irt.startswith("project/inbox/to-openai/"):
            if not (irt.endswith(".md") and exists(irt)):
                return bad_irt
        else:
            irt_id = re.match(r"(OA-\d{8}-\d+)(?:-[\w.\-]+\.md)?$", irt)      # the note's id, or its file name
            if not (irt_id and sup_id and sup_id.group(0) == irt_id.group(1)):
                return bad_irt
        if not sup_id:
            return "note header: in-reply-to is a message or a note, so supersedes must name the earlier note"
        if not note_exists(sup_id.group(0)):
            return "note header: supersedes does not begin with an existing note id"
    if f.get("verified") != "unverified":
        return "note header: verified is not unverified"
    if not f.get("confidence"):
        return "note header: no confidence"
    return ""


def note_header(note_id):
    fs = list((ROOT / "project/inbox/from-openai").glob(f"{note_id}-*.md"))
    if not fs:
        return f"note {note_id} not found in project/inbox/from-openai"
    return header_problem(fs[0].read_text().split("---")[1])


def batch_rows(batch, prefix=None):
    """The row ids of a batch file; `prefix` (REG or BIB) keeps one kind, for a batch file that holds both (R12, 462r)."""
    t = (ROOT / f"project/inbox/to-openai/source-read-batches/{batch}.md").read_text()
    return [r for r in re.findall(r"^\| ((?:REG|BIB)-[\w.\-]+) \|", t, re.M) if prefix is None or r.startswith(prefix + "-")]


def recompute(rid):
    """Judgement rows that derive from other register rows (formulas as the register states them)."""
    c = lambda k: REG[k]["central"]
    m = re.match(r"REG-I-H3([b-e])-SH1", rid)
    if m:
        i = "bcde".index(m.group(1))
        tax, pct = c("I-H1" + "bcde"[i]), c("I-H1" + "ghij"[i])
        v = tax / (pct / 100)
        want = c("I-H3" + m.group(1))
        return f"recomputed from I-H1{'bcde'[i]} / (I-H1{'ghij'[i]}/100) = {v:.0f}; register {want}: {'matches' if round(v) == want else 'does not match'}"
    if rid == "REG-I-H4d-SH1":
        v = c("I-H4c") / 100 * c("I-H3e") / 2135600 * 100
        return f"recomputed from I-H4c x I-H3e over 2,135,600 (the mean net wealth the register cites, ONS FYE 2016-18, not checked) = {v:.2f}% a year; register {c('I-H4d')}: {'matches' if round(v, 2) == c('I-H4d') else 'does not match'}"
    return ""


def check(rows):
    led = {r["id"]: r for r in csv.DictReader(open(OUT / "ledger.csv"))}
    res = []
    hdr = {n: note_header(n) for n in {r["note_id"] for r in rows}}
    for batch in {r["batch"] for r in rows}:
        want = batch_rows(batch, "REG")
        got = [r["row"] for r in rows if r["batch"] == batch]
        for w in want:
            if got.count(w) != 1:
                raise SystemExit(f"{batch}: row {w} occurs {got.count(w)} times in the unified table")
        extra = set(got) - set(want)
        if extra:
            raise SystemExit(f"{batch}: rows not in the batch file: {sorted(extra)}")
    for r in rows:
        rid = r["row"]; L = led[rid]; reg = REG[r["input_id"]]; ev = ""; st = "not-checked"; why = ""
        rd = r["read"]
        loc = f"locator: {r['where']}; quote: {r['quote']}; url: {r['url']}; read {r['date_read']} in {r['note_id']}"
        if hdr[r["note_id"]]:
            why = hdr[r["note_id"]]
        elif rd == "found":
            miss = [k for k in ("number_stated", "unit", "period", "where", "quote", "url", "date_read") if not r[k].strip()]
            q = r["quote"].replace(",", "")
            digits = [re.sub(r"\D", "", x) for x in re.findall(r"\d[\d,]*\.?\d*", r["number_stated"].replace(",", ""))]
            if miss:
                why = f"found row lacks {miss}"
            elif not all(d and d in re.sub(r"[^\d]", "", q) for d in digits):
                why = "the figure's digits do not occur in the quote"
            elif quote_words(r["quote"]) > 30:
                why = f"quote has {quote_words(r['quote'])} words (more than 30)"
            elif re.search(r"recalled|from memory", r["quote"] + r["where"], re.I):
                why = "row says recalled or from memory"
        if why:
            st, ev = "not-checked", f"note check failed: {why}"
        elif rd == "found":
            vals = nums(r["number_stated"])
            if reg["central"] is None:
                st = "not-checked"
                ev = f"register has no single central value (null), nothing to compare: reader found {r['number_stated']} ({r['unit']}, {r['period']}); {loc}"
                res.append((rid, st, ev, r)); continue
            cen = float(reg["central"]); d = decimals(cen)
            hit = any(round(v, d) == round(cen, d) for v in vals)
            lo, hi = reg["low"], reg["high"]
            inside = lo is not None and hi is not None and any(lo - 1e-9 <= v <= hi + 1e-9 for v in vals)
            if reg["judgement"] or r["register_row_is_judgement"] == "yes":
                st = "judgement"
                ev = f"judgement (J): the register value derives from other figures. Reader found {r['number_stated']} ({r['unit']}), {'inside' if inside else 'outside'} the register range {lo} to {hi} (central {reg['central']}); {loc}"
            elif r["chart_label_read"] == "yes":
                st = "not-checked"
                ev = f"chart-label read, not promoted on the reader's word: needs agent 5's own read. Reader: {r['number_stated']}, {'equals' if hit else 'differs from'} the register {reg['central']}; {loc}"
            elif hit:
                st, ev = "verified-by-reader", f"reader figure {r['number_stated']} ({r['unit']}, {r['period']}) equals the register {reg['central']} after its rounding; {loc}"
            else:
                st, ev = "mismatch", f"reader figure {r['number_stated']} ({r['unit']}, {r['period']}) differs from the register {reg['central']}; {loc}"
        else:
            st = MAP[rd]
            if reg["judgement"] or r["register_row_is_judgement"] == "yes":
                st, ev = "judgement", f"judgement (J): reader said {rd}, the expected answer for a derived value; {r['where']}"
            else:
                ev = f"reader {rd} in {r['note_id']} ({r['date_read']}): {r['where']}; {r['quote'][:160]}"
                if rd == "not-found":
                    ev += " (no record found is evidence, not proof)"
        if (reg["judgement"] or r["register_row_is_judgement"] == "yes"):
            rc = recompute(rid)
            if rc:
                ev += " | " + rc
        res.append((rid, st, ev, r))
    return led, res


def check_bib(rows):
    """B batches: the reader compares the record with the entry. record-found with nothing to report = verified-by-reader;
    any difference named = mismatch; no record = source-not-found; unreachable = source-unreachable."""
    led = {r["id"]: r for r in csv.DictReader(open(OUT / "ledger.csv"))}
    hdr = {n: note_header(n) for n in {r["note_id"] for r in rows}}
    for batch in {r["batch"] for r in rows}:
        want, got = batch_rows(batch, "BIB"), [r["row"] for r in rows if r["batch"] == batch]
        bad = [w for w in want if got.count(w) != 1] + sorted(set(got) - set(want))
        if bad:
            raise SystemExit(f"{batch}: row ids not matching the batch file: {bad[:5]}")
    res = []
    for r in rows:
        src = f"identifier: {r['identifier_found'] or 'none'}; record: {r['title'][:120]} ({r['authors'][:80]}, {r['year']}, {r['venue'][:80]}); url: {r['url']}; read {r['date_read']} in {r['note_id']}"
        if hdr[r["note_id"]]:
            st, ev = "not-checked", f"note check failed: {hdr[r['note_id']]}"
        elif r["read"] == "record-found" and not r["differs"].strip():
            st, ev = "verified-by-reader", f"record found and matches the entry; {src}"
        elif r["read"] in ("record-found", "record-differs"):
            st, ev = "mismatch", f"reader names a difference: {r['differs']} | {src}"
        elif r["read"] == "no-record-found":
            st, ev = "source-not-found", f"no record found (evidence, not proof): {r['differs']} | {src}"
        elif r["read"] == "unreachable":
            st, ev = "source-unreachable", f"unreachable: {r['differs']} | {src}"
        else:
            st, ev = "not-checked", f"reader said {r['read']}; {r['differs']}"
        res.append((r["row"], st, ev, r))
    return led, res


# 455r ruling 2: three cautions on R11 rows. Each replaces what the generic checks would say; the reader's cells are untouched.
CAUTIONS = {
    # (a) the reader read a page other than the one the register cites: the row stays not-checked with that reason, never verified
    "REG-I-T1b-ST1": ("not-checked", "other-page: the reader read the HMRC Budget 2026 annex A (employee Class 1 rates), not the cited Deloitte PDF (ST1), which it did not open; the figure is not confirmed at the cited source"),
    "REG-I-T7e-ST3": ("not-checked", "other-page: the reader read gov.uk Private Residence Relief guidance, not the cited gov.uk CGT rates and allowances page (ST3); a rule, no figure; not confirmed at the cited source"),
    "REG-I-T7f-ST7": ("not-checked", "other-page: the reader read gov.uk HS282 (death), not the cited CAGE Policy Briefing 40 (ST7); a rule, no figure; not confirmed at the cited source"),
    # (b) a ratio against a figure in pounds trillion: a unit difference, not a mismatch; left open for 454r
    "REG-I-D4g-S12": ("not-checked", "unit-differs: the register holds a ratio (3.6, household net worth over GDP); the reader found the numerator, GBP 10.8 trillion (ONS preliminary 2025), which is in a different unit; not a mismatch; the ratio needs the GDP denominator; left open for 454r"),
    # (c) the reader's quote gives two subgroup figures: only the non-entrepreneur one (7.4) matches the register
    "REG-I-W4e-SW1": ("verified-by-reader", "subgroup-only: the reader's quote 'Moving to top 10% in 2015 20.8% 7.4%' (Fagereng et al., online appendix Table OA.5) gives 20.8% for entrepreneurs and 7.4% for non-entrepreneurs; the register's 7 matches the subgroup figure 7.4 only, not the population figure, which the reader did not give"),
}


CAUTIONS_R12 = {
    # 462r: the same ruling as (b) for the same quantity, read again in R12 (OA-20261220-08): the numerator, not the ratio; left open for the classification
    "REG-I-D4g-S12": ("not-checked", "unit-differs: the register holds a ratio (3.6, household net worth over GDP); the reader found the numerator, GBP 10.8 trillion (ONS preliminary 2025, second read), which is in a different unit; not a mismatch; the ratio needs the GDP denominator and its vintage (462r classification)"),
}
BATCH_CAUTIONS = {"R11": CAUTIONS, "R12": CAUTIONS_R12}


def apply_cautions(rid, st, ev, r):
    table = BATCH_CAUTIONS.get(r.get("batch"), {})
    if rid in table:
        cst, cev = table[rid]
        return cst, f"{cev} | reader {r['read']} in {r['note_id']} ({r['date_read']}): {r['where']}; {r['quote'][:240]}; {r['url']}"
    return st, ev


if __name__ == "__main__":
    path = Path(sys.argv[1])
    rows = list(csv.DictReader(open(path)))
    led, res = (check_bib if "identifier_found" in rows[0] else check)(rows)
    import collections
    group = collections.Counter()
    res = [(rid, *apply_cautions(rid, st, ev, r)[:2], r) for rid, st, ev, r in res]
    for i, (rid, st, ev, r) in enumerate(res):
        old = led[rid]["status"]
        if old in ("verified-quote", "verified-number") and st in ("verified-by-reader", "not-checked", "source-not-found", "source-unreachable"):
            led[rid]["evidence"] += f" | reader ({st}): {ev[:400]}"   # never downgrade a hashed verification
            continue
        if old in ("verified-quote", "verified-number") and st == "mismatch":
            ev = f"CONFLICT: local check said {old} ({led[rid]['evidence'][:200]}); reader says: {ev}"
        led[rid].update(status=st, evidence=ev[:1500], checked_by=BY, checked_on=TODAY, made_by=led[rid]["made_by"])
        g = "judgement (J)" if ev.startswith("judgement") else "chart-label pending" if ev.startswith("chart-label") else st
        group[g] += 1
    rrs = [OUT / "notes" / f"{path.stem}-reread.csv"] + ([OUT / "notes" / "B-reread.csv"] if path.stem.startswith("B") else [])
    for rr in rrs:
      if rr.exists():                                 # agent 5's own re-reads (sample and chart-label rows)
        for x in csv.DictReader(open(rr)):
            for rid, st, ev, r in res:
                if rid == x["row"]:
                    if x["kind"] == "chart" and x["outcome"] == "agrees" and led[rid]["evidence"].startswith("chart-label"):
                        led[rid]["status"] = "verified-by-reader"     # label read by agent 5 too; both reads are summaries, never hashed
                        led[rid]["evidence"] = led[rid]["evidence"] + f" | url {r.get('url','')}; both reads are text summaries"
                    led[rid]["evidence"] += f" | agent 5 re-read {x['date']} ({x['kind']}, WebFetch summary, not stored or hashed): {x['outcome']}: {x['detail']}"
    print(path.name, dict(group))
    if "--dry" not in sys.argv:
        with open(OUT / "ledger.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, sc.COLS); w.writeheader(); w.writerows(led.values())
        (OUT / "notes").mkdir(exist_ok=True)
        with open(OUT / "notes" / f"{path.stem}-check.csv", "w", newline="") as fh:
            w = csv.writer(fh); w.writerow(["row", "status", "evidence"]); [w.writerow([a, b, c[:600]]) for a, b, c, _ in res]
        for rid, st, ev, r in res:
            print(rid, st, "|", ev[:130])

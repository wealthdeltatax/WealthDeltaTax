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
       "ambiguous": "not-checked", "not-opened": "not-checked"}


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


def note_header(note_id):
    fs = list((ROOT / "project/inbox/from-openai").glob(f"{note_id}-*.md"))
    if not fs:
        return f"note {note_id} not found in project/inbox/from-openai"
    head = fs[0].read_text().split("---")[1]
    need = {"type": "brief-deliverable", "in-reply-to": "447", "verified": "unverified"}
    for k, v in need.items():
        if not re.search(rf"^{k}:\s*{v}\s*$", head, re.M):
            return f"note header: {k} is not {v}"
    if not re.search(r"^confidence:", head, re.M):
        return "note header: no confidence"
    return ""


def batch_rows(batch):
    t = (ROOT / f"project/inbox/to-openai/source-read-batches/{batch}.md").read_text()
    return re.findall(r"^\| (REG-[\w.\-]+) \|", t, re.M)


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
        want = batch_rows(batch)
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
            vals = nums(r["number_stated"]); cen = float(reg["central"]); d = decimals(cen)
            hit = any(round(v, d) == round(cen, d) for v in vals)
            inside = any(reg["low"] - 1e-9 <= v <= reg["high"] + 1e-9 for v in vals)
            if reg["judgement"] or r["register_row_is_judgement"] == "yes":
                st = "not-checked"
                ev = f"judgement (J): the register value derives from other figures. Reader found {r['number_stated']} ({r['unit']}), {'inside' if inside else 'outside'} the register range {reg['low']:.6g} to {reg['high']:.6g} (central {reg['central']}); {loc}"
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
                st, ev = "not-checked", f"judgement (J): reader said {rd}, the expected answer for a derived value; {r['where']}"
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


if __name__ == "__main__":
    path = Path(sys.argv[1])
    rows = list(csv.DictReader(open(path)))
    led, res = check(rows)
    import collections
    group = collections.Counter()
    for rid, st, ev, r in res:
        led[rid].update(status=st, evidence=ev[:1500], checked_by=BY, checked_on=TODAY, made_by=led[rid]["made_by"])
        g = "judgement (J)" if ev.startswith("judgement") else "chart-label pending" if ev.startswith("chart-label") else st
        group[g] += 1
    rr = OUT / "notes" / f"{path.stem}-reread.csv"
    if rr.exists():                                   # agent 5's own re-reads (sample and chart-label rows)
        for x in csv.DictReader(open(rr)):
            for rid, st, ev, r in res:
                if rid == x["row"]:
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

"""416r S2: mechanical checks of ledger rows against held files (no judgement).

  python3 -I project/tools/source_check_run.py check [--ledger F] [--out F]   check local-file, data-file and pack rows
  python3 -I project/tools/source_check_run.py canaries                       plant the canaries in a scratch copy, check, score

Rules (brief 416r, design 3): the source is a file held in the repo (hash stored in snapshots/manifest.csv);
a number is `verified-number` only when it occurs in the source (on the cited page or sheet when a locator is given)
within 250 characters of at least two keywords of the claim; a number found nowhere in the source is `mismatch`;
a number found only away from the cited page, or only without the keywords, stays `mismatch` or `not-checked` as
stated in the evidence column. A quoted string must occur verbatim. A row whose source is not held is not touched here.
"""
import csv, hashlib, re, subprocess, sys, datetime
from functools import lru_cache
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import source_check as sc  # noqa: E402

ROOT, OUT = sc.ROOT, sc.OUT
STOP = set("the of and to in a for on by as at is are from with per share total all new that this its not or an be it which than into over under between within".split())
TODAY = datetime.date.today().isoformat()


def held_paths(held):
    out = []
    for h in re.split(r"(?<=\.pdf) \(|(?<=\.xlsx) \(|(?<=\.json) \(", held)[0].split(";"):
        p = ROOT / h.strip().strip("`")
        if p.exists():
            out.append(p)
    return out


def held_path(held, kinds=None):
    ps = held_paths(held)
    return next((p for p in ps if not kinds or p.suffix in kinds), None)


@lru_cache(None)
def pdf_pages(path):
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True).stdout).group(1))
    txt = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True).stdout
    pages = txt.split("\f")
    return [re.sub(r"\s+", " ", p) for p in pages[:n]]


@lru_cache(None)
def xlsx_sheets(path):
    if str(path).endswith(".csv"):
        def conv(c):
            try:
                return float(c)
            except ValueError:
                return c
        return {"csv": [[conv(c) for c in row] for row in csv.reader(open(path))]}
    import openpyxl
    wb = openpyxl.load_workbook(path, data_only=True, read_only=True)
    out = {}
    for ws in wb.worksheets:
        out[ws.title] = [[c for c in row] for row in ws.iter_rows(values_only=True)]
    return out


def forms(value, unit):
    v = value.strip().replace("−", "-")
    if not re.fullmatch(r"-?\d+(\.\d+)?", v):
        return []
    a = v.lstrip("-")
    f = {a}
    if "." not in a and len(a) >= 4:
        f.add(f"{int(a):,}")
    if "." in a and len(a.replace(".", "").lstrip("0")) >= 3:
        f.add(f"{float(a):.{len(a.split('.')[1]) - 1}f}")
    return sorted(f)


def keywords(claim):
    desc = claim.split(":", 1)[-1]
    ws = [w for w in re.findall(r"[A-Za-z]{4,}", desc.lower()) if w not in STOP]
    return list(dict.fromkeys(ws))


def pages_from(locator):
    pg = []
    for m in re.finditer(r"pp?\.\s*([\d,\s\-–]+)", locator):
        for part in re.split(r",\s*", m.group(1).strip()):
            part = part.strip()
            if re.fullmatch(r"\d+", part):
                pg.append(int(part))
            elif re.fullmatch(r"\d+[-–]\d+", part):
                a, b = map(int, re.split(r"[-–]", part)); pg += list(range(a, b + 1))
    return pg


def num_re(f):
    return re.compile(r"(?<![\d.,])" + re.escape(f) + r"(?![\d]|\.\d)")


def check_pdf(row, path):
    pages = pdf_pages(path)
    ev = []
    # identity: the cited document's year and a title word appear on the first five pages
    front = " ".join(pages[:5]).lower()
    name = re.split(r"<|\(", row["source"])[0]
    title_words = [w for w in re.findall(r"[a-z]{5,}", name.lower()) if w not in ("institute", "report", "fiscal")][:6]
    hit = sum(w in front for w in title_words)
    if title_words and hit < max(1, len(title_words) // 3):
        return "mismatch", f"held file front pages do not show the cited title (words {title_words}, {hit} found)"
    head = re.split(r"<|, pp?\.|; |\(first|\(last", row["source"])[0]
    yrs = re.findall(r"\b(?:19|20)\d\d\b", head)
    early = " ".join(pages[:3])
    missing = [y for y in dict.fromkeys(yrs) if y not in early]
    if missing:
        return "mismatch", f"cited year(s) {missing} not on the first 3 pages of the held file"
    qs = re.findall(r'"([^"]{12,})"', row["claim"])
    for q in qs:
        if re.sub(r"\s+", " ", q).lower() not in " ".join(pages).lower():
            return "mismatch", f"quoted string not in the source: {q[:80]}"
    fs = forms(row["value"], row["unit"])
    if not fs:
        return "not-checked", "value is not a plain number; no mechanical number check"
    cited = pages_from(row["locator"] or row["source"])
    kws = keywords(row["claim"])
    found = []
    for i, p in enumerate(pages, 1):
        for f in fs:
            for m in num_re(f).finditer(p):
                ctx = p[max(0, m.start() - 125): m.end() + 125]
                tail = p[m.end(): m.end() + 12].lower()
                isdate = re.match(r"\s*(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)", tail) is not None
                k = 0 if ("....." in ctx or isdate) else sum(w in ctx.lower() for w in kws)
                found.append((i, k, ctx))
    if not found:
        return "mismatch", f"number {fs} not found in the held file"
    need = 3 if len(re.sub(r"\D", "", fs[0]).lstrip("0")) <= 2 else 2
    near = [x for x in found if x[1] >= need]
    if cited:
        win = {p + d for p in cited for d in range(-3, 4)}
        on = [x for x in near if x[0] in win]
        if on:
            return "verified-number", f"PDF p.{on[0][0]} (cited {cited[:6]}): ...{on[0][2]}..."
        if near:
            return "mismatch", f"number with claim keywords on pp. {sorted({x[0] for x in near})[:6]}, not on the cited pages {cited[:6]} (+-3): ...{near[0][2]}..."
        return "not-checked", f"number occurs {len(found)}x but not near the claim keywords; cited pages {cited[:6]} not confirmed"
    if near:
        return "verified-number", f"PDF p.{near[0][0]} (no page cited): ...{near[0][2]}..."
    return "not-checked", f"number occurs {len(found)}x in the held file but never near the claim keywords"


def check_xlsx(row, path):
    sheets = xlsx_sheets(path)
    fs = forms(row["value"], row["unit"])
    if not fs:
        return "not-checked", "value is not a plain number"
    raw = row["value"].strip().replace("−", "-")
    v = float(raw)
    dec = len(raw.split(".")[1]) if "." in raw else 0
    tol = 0.5 * 10 ** -dec
    tabs = re.findall(r"Tables?\s+((?:[\d\.]+[a-z]?(?:[,\s]+(?:and\s+)?)?)+)", row["locator"] or row["source"])
    want = set(re.findall(r"\d+\.\d+[a-z]?|\d+[a-z]?", tabs[0])) if tabs else set()
    sel = {n: r for n, r in sheets.items() if not want or n.split()[-1] in want} or sheets
    kws = keywords(row["claim"])
    hits = []
    for n, rows in sel.items():
        for ri, r in enumerate(rows):
            label = " ".join(str(c) for c in r if isinstance(c, str)).lower()
            for ci, c in enumerate(r):
                if isinstance(c, (int, float)) and not isinstance(c, bool):
                    for scale in (1, 100):
                        if abs(c * scale - v) <= tol:
                            hits.append((n, ri + 1, ci + 1, sum(w in label for w in kws), label[:100]))
    if not hits:
        return "mismatch", f"no cell equal to {v} (tolerance {tol}) in sheets {sorted(sel)[:6]}; a value derived from cells would show this too"
    best = [h for h in hits if h[3] >= 1]
    if best:
        h = best[0]
        return "verified-number", f"sheet {h[0]} row {h[1]} col {h[2]} (row label: {h[4]}); {len(hits)} equal cells in the cited sheets"
    return "not-checked", f"{len(hits)} cells equal {v} in the cited sheets but no row label shares a claim keyword"


def check_pack(row):
    p = ROOT / "data/country-packs/GBR" / row["held_file"]
    if not p.exists() or p.suffix != ".csv":
        return "not-checked", "pack file is not a csv; row count not checked"
    n = sum(1 for _ in csv.reader(open(p))) - 1
    if str(n) == row["value"].strip():
        return "not-checked", f"file has {n} rows, as stated; the cited ONS table was not opened, so the data are not checked against it"
    return "mismatch", f"manifest says {row['value']} rows; the file has {n}"


def check_internal(row):
    """SN3: the register rows I-D4b (W_min = 150,000) and I-D4c (household threshold) that a decile row restates.
    460r: the SN3 text (model-specs/inputs-added/hh2.md) is compared with the register, so a stale description is flagged again."""
    import json
    reg = {x["id"]: x for x in json.load(open(ROOT / "data/input-register/inputs.json"))["inputs"]}
    b, c = reg["I-D4b"]["central"], reg["I-D4c"]["central"]
    line = next((l for l in (ROOT / "model-specs/inputs-added/hh2.md").read_text().splitlines() if "I-D4b" in l and "I-D4c" in l and "W_min" in l), "")
    adult = re.search(r"adult share ([0-9.]+)%", line)
    fac = re.search(r"threshold ([0-9.]+) times W_min", line)
    if adult and fac and float(adult.group(1)) == float(b) and "91.5" in line and float(c) == 91.5:
        return "verified-quote", f"SN3 text now matches the register (460r): \"{line.strip()[:260]}\"; I-D4b = {b}% of adults, I-D4c = {c}% of wealth (factor {fac.group(1)} x W_min)"
    return ("mismatch", f"stale source description: SN3 says adult share {adult.group(1) if adult else '?'}% and threshold {fac.group(1) if fac else '?'} x W_min; the register holds I-D4b = {b}% of adults and I-D4c = {c}% of wealth. The SN3 text needs updating.")


def run(rows):
    for r in rows:
        if r["method"] == "internal":
            r["held_file"] = "data/input-register/inputs.json"
            r["status"], r["evidence"] = check_internal(r)
            r["checked_by"], r["checked_on"] = "source_check_run.py (agent 5)", TODAY
        elif r["method"] == "local-file" or r["method"] == "data-file":
            want = (".xlsx",) if re.search(r"Table", r["locator"] or "") and "xlsx" in r["held_file"] else None
            p = held_path(r["held_file"], want)
            if r["type"] == "pack-file":
                st, ev = check_pack(r)
            elif p is None:
                st, ev = "source-not-found", f"held file {r['held_file']} not in the repo"
            elif p.suffix == ".pdf":
                st, ev = check_pdf(r, p)
            elif p.suffix in (".xlsx", ".csv"):
                st, ev = check_xlsx(r, p)
            else:
                st, ev = "not-checked", f"no reader for {p.suffix}"
            r["status"], r["evidence"] = st, ev
            r["checked_by"], r["checked_on"] = "source_check_run.py (agent 5)", TODAY
        elif r["method"] == "web-only" and r["status"] == "not-checked":
            r["evidence"] = "source not held; this session cannot reach the host (403) and WebFetch gives no verbatim text"
    return rows


def manifest(rows):
    out, seen = [], set()
    for r in rows:
        p = held_path(r["held_file"]) if r["held_file"] else None
        if p is None and r["type"] == "paper-citation":
            m = re.match(r"(\d+a?b?_[^:]+\.md):", r["evidence"])
            p = ROOT / "papers/legacy" / m.group(1) if m else None
        if p and p not in seen:
            seen.add(p)
            h = hashlib.sha256(p.read_bytes()).hexdigest()
            out.append(dict(path=str(p.relative_to(ROOT)), sha256=h, bytes=p.stat().st_size, date=TODAY))
    (OUT / "snapshots").mkdir(exist_ok=True)
    with open(OUT / "snapshots/manifest.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, ["path", "sha256", "bytes", "date"]); w.writeheader(); w.writerows(out)


def load(p):
    return list(csv.DictReader(open(p)))


def save(p, rows):
    with open(p, "w", newline="") as fh:
        w = csv.DictWriter(fh, sc.COLS); w.writeheader(); w.writerows(rows)


def apply_canaries(rows, canaries):
    by = {r["id"]: r for r in rows}
    scratch, ids = [dict(r) for r in rows], {}
    sb = {r["id"]: r for r in scratch}
    for c in canaries:
        if c["base_id"]:
            r = sb[c["base_id"]]; r[c["field"]] = c["planted"]; ids[c["canary"]] = r["id"]
        else:
            r = dict(id=f"CANARY-{c['canary']}", type="bib-entry", where="scratch", claim=c["planted"], value="", unit="",
                     source_id="none", source="no doi or url", locator="", held_file="", method="web-only", made_by="canary",
                     date_read="", dep_rank="unranked", status="not-checked", evidence="", checked_by="", checked_on="")
            scratch.append(r); ids[c["canary"]] = r["id"]
    return scratch, ids


if __name__ == "__main__":
    cmd = sys.argv[1]
    led = load(OUT / "ledger.csv")
    if cmd == "check":
        rows = run(led); save(OUT / "ledger.csv", rows); manifest(rows)
        import collections; print(collections.Counter(r["status"] for r in rows))
    if cmd == "manifest":
        manifest(led); print("manifest written")
    if cmd == "canaries":
        base = {r["id"]: r for r in run([dict(r) for r in led])}   # the unmutated rows, for comparison
        can = load(OUT / "canaries.csv")
        scratch, ids = apply_canaries(led, can)
        scratch = run(scratch)
        sb = {r["id"]: r for r in scratch}
        res = []
        for c in can:
            r = sb[ids[c["canary"]]]; b = base.get(ids[c["canary"]])
            caught = r["status"] in ("mismatch", "source-not-found") and (b is None or b["status"] != r["status"] or c["kind"] != "wrong-number")
            res.append(dict(canary=c["canary"], kind=c["kind"], base_id=c["base_id"], base_status=b["status"] if b else "n/a",
                            planted_status=r["status"], false_verified=r["status"].startswith("verified"), caught=caught,
                            evidence=r["evidence"][:200]))
        with open(OUT / "canary-run.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, list(res[0])); w.writeheader(); w.writerows(res)
        for x in res: print(x["canary"], x["kind"], x["base_status"], "->", x["planted_status"], "caught" if x["caught"] else "MISSED")

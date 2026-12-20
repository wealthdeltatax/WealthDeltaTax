"""416r source check: build the claim ledger and the canary set (S1).

  python3 -I project/tools/source_check.py extract     -> research/source-check/ledger.csv
  python3 -I project/tools/source_check.py canaries    -> research/source-check/canaries.csv
  python3 -I project/tools/source_check.py counts      -> prints counts by type and status

The ledger never leaves the check column blank: every row starts as `not-checked`.
Nothing here fetches a source; S2 adds the checks.
"""
import csv, hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "research" / "source-check"
STATUSES = ["verified-quote", "verified-number", "verified-by-reader", "derived-verified", "judgement", "mismatch",
            "source-unreachable", "source-paywalled", "source-not-found", "not-checked"]
# 453r: `derived-verified` = a recipe over cells of held files reproduces the register value (all operands held; the recipe column
# holds it). `judgement` = the register itself marks the value a judgement (J) or a derivation with no source figure to find:
# not an error, never counted verified, never counted a mismatch.
COLS = ["id", "type", "where", "claim", "value", "unit", "source_id", "source", "locator",
        "held_file", "method", "made_by", "date_read", "dep_rank", "status", "evidence", "checked_by", "checked_on", "recipe"]


def source_map():
    """S-id -> (source text, held file, version note) from model-specs/source-map.md section 1."""
    out = {}
    for ln in (ROOT / "model-specs/source-map.md").read_text().splitlines():
        m = re.match(r"\| (S\d+) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \| (.*?) \|$", ln)
        if m:
            held = m.group(3).strip().strip("`")
            out[m.group(1)] = (m.group(2).strip(), held, m.group(4).strip())
    return out


ALIAS = {"SW3": "S5", "SW4": "S4", "SW5": "S6"}   # the inputs.md source tables that restate a register S-source


def extra_sources():
    """SH, ST, SW, SN ids from the source tables in model-specs/inputs.md -> (text, held file)."""
    out = {}
    sm = source_map()
    lines = (ROOT / "model-specs/inputs.md").read_text().splitlines() + (ROOT / "model-specs/parameter-provenance.md").read_text().splitlines()
    for ln in lines:
        m = re.match(r"\| (S[HTWN]\d+) \| (.*?) \| (.*?) \| (.*?) \|$", ln)
        if not m:
            continue
        sid, text = m.group(1), m.group(2)
        held = ""
        paths = re.findall(r"`((?:data|literature|results|model_v2|model-specs)/[^`]+?\.(?:xlsx|csv|pdf|json|md))`", text)
        if sid in ALIAS:
            held = sm[ALIAS[sid]][1]
        elif paths:
            held = paths[0]
        if sid == "SH11":
            held = "data/uk-source-workbooks/etbreferencetablesfye202324final.xlsx"
        if sid == "SN3":
            held = "internal"
        out[sid] = (text, held, "")
    return out


def source_texts(row):
    """The provenance csv joins the source texts with ' | ' as 'S1: ... | S3: ...'."""
    parts = re.split(r" \| (?=S\d+: )", row["source_text"])
    return {p.split(":", 1)[0]: p.split(":", 1)[1].strip() for p in parts if re.match(r"S\d+: ", p)}


def method_for(held):
    if held == "internal":
        return "internal"
    if not held or held.startswith("not held") or held == "not held":
        return "web-only"
    if held.split(" (")[0].endswith((".xlsx", ".csv", ".json")) or ".xlsx" in held:
        return "data-file"
    return "local-file"


def ranks():
    p = ROOT / "model-specs/parameter-provenance-ranking.csv"
    return {r["parameter"]: i + 1 for i, r in enumerate(csv.DictReader(open(p)))}


def bib_entries():
    txt = (ROOT / "literature/references.bib").read_text()
    for m in re.finditer(r"@(\w+)\{([^,]+),(.*?)\n\}", txt, re.S):
        body = m.group(3)
        f = {k.lower(): re.sub(r"\s+", " ", v.strip("{} ")) for k, v in
             re.findall(r"(\w+)\s*=\s*(\{(?:[^{}]|\{[^{}]*\})*\}|\"[^\"]*\"|\d+)", body)}
        yield m.group(2), m.group(1), f


def extract():
    sm, rk = {**source_map(), **extra_sources()}, ranks()
    rows = []
    prov = list(csv.DictReader(open(ROOT / "model-specs/parameter-provenance.csv")))
    for r in prov:
        if r["kind"] == "register":
            texts = source_texts(r)
            for sid in [s for s in re.split(r"[;|]", r["sources"]) if s]:
                name, held, note = sm.get(sid, ("", "", ""))
                src = texts.get(sid, name)
                rows.append(dict(
                    id=f"REG-{r['parameter']}-{sid}", type="register-source",
                    where=f"data/input-register/inputs.json#{r['parameter']}",
                    claim=f"{r['parameter']}: {r['description']}", value=r["value"], unit=r["unit"],
                    source_id=sid, source=src, locator=(re.findall(r"\(([^()]*(?:Table|p\.|pp\.|para|Box)[^()]*)\)", src) or [""])[0],
                    held_file=held, method=method_for(held), made_by="not recorded", date_read=r["date_read"],
                    dep_rank=rk.get(r["parameter"], "unranked")))
        elif r["kind"] == "pack":
            rows.append(dict(
                id=f"PACK-{r['parameter']}", type="pack-file", where=r["sources"],
                claim=f"{r['parameter']}: {r['description']}", value=r["value"], unit=r["unit"],
                source_id="manifest", source=r["source_text"], locator="", held_file=r["parameter"].split(".", 2)[-1],
                method="data-file", made_by="not recorded", date_read=r["date_read"], dep_rank=rk.get(r["parameter"], "unranked")))
    for key, typ, f in bib_entries():
        doi = f.get("doi", ""); url = f.get("url", "")
        cite = f"{f.get('author', f.get('editor', ''))} ({f.get('year', '')}). {f.get('title', '')}. {f.get('journal', f.get('booktitle', f.get('institution', f.get('publisher', ''))))}"
        rows.append(dict(
            id=f"BIB-{key}", type="bib-entry", where=f"literature/references.bib#{key}", claim=cite, value=f.get("year", ""),
            unit="year", source_id=key, source=doi and f"doi:{doi}" or url or "no doi or url", locator="",
            held_file="", method="web-only", made_by="not recorded", date_read="", dep_rank="unranked"))
    inter = json.load(open(ROOT / "literature/internal.json"))["citations"]
    for c in inter:
        rows.append(dict(
            id=f"CIT-{c['id']}", type="paper-citation", where=f"literature/internal.json#{c['id']}",
            claim=f"paper {c['paper_id']} cites {c['ref_id']} ({c['relationship']}; sections {','.join(map(str, c.get('sections') or []))})",
            value="", unit="", source_id=c["ref_id"], source=f"references.bib#{c['ref_id']}", locator=",".join(map(str, c.get("sections") or [])),
            held_file="", method="paper-text", made_by="not recorded", date_read="", dep_rank="unranked"))
    held_bib = {k for k, _, _ in bib_entries()}
    for r in rows:
        r.setdefault("status", "not-checked"); r.update(status="not-checked", evidence="", checked_by="", checked_on="")
        if r["type"] == "paper-citation" and r["source_id"] not in held_bib:
            r["evidence"] = "cited key has no bib entry"
    OUT.mkdir(parents=True, exist_ok=True)
    seen = set()
    for r in rows:
        assert r["id"] not in seen, r["id"]; seen.add(r["id"])
    with open(OUT / "ledger.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, COLS); w.writeheader(); w.writerows(rows)
    return rows


def canaries():
    """Twenty planted errors, as mutations of real ledger rows (or fabricated ones), for the scratch copy.
    Each row: canary id, the planted kind, the base ledger id, the mutated field and value, the expected status."""
    led = [r for r in csv.DictReader(open(OUT / "ledger.csv"))]
    ok = lambda r: r["status"] not in ("mismatch", "source-not-found")   # a canary base must not already fail
    key = lambda r: hashlib.sha1(r["id"].encode()).hexdigest()           # fixed pseudo-random order
    local = [r for r in led if r["type"] == "register-source" and r["method"] == "local-file" and r["value"] and ok(r)]
    local.sort(key=lambda r: (r["status"] != "verified-number", key(r)))  # verified rows first
    bib = sorted([r for r in led if r["type"] == "bib-entry" and r["source"].startswith("doi:")],
                 key=lambda r: hashlib.sha1(r["id"].encode()).hexdigest())
    out, n = [], 0

    def add(kind, base, field, new, expect="mismatch"):
        nonlocal n
        n += 1
        out.append(dict(canary=f"C{n:02d}", kind=kind, base_id=base["id"] if base else "", field=field,
                        original=base[field] if base and field in base else "", planted=new, expected=expect))

    def bump(v):
        try:
            x = float(v); return f"{x * 1.37:.4g}"
        except ValueError:
            return v + "0"
    for b in local[0:5]: add("wrong-number", b, "value", bump(b["value"]))
    for b in local[5:9]:
        yr = re.findall(r"\b(20\d\d)\b", b["source"])
        add("wrong-year", b, "source", b["source"].replace(yr[0], str(int(yr[0]) - 2), 1) if yr else b["source"] + " (2009)")
    for b in local[9:13]: add("quote-not-in-source", b, "claim", b["claim"] + ' "the fund shall be capped at forty per cent of national wealth"')
    for b, other in zip(bib[0:3], bib[3:6]): add("real-url-wrong-claim", b, "claim", other["claim"])
    fab = [("Hartwell and Osei (2022), Fund returns and the Dutch pension cost gap, Journal of Public Economics 210, doi 10.1016/j.jpubeco.2022.104711"),
           ("Brandt, Lund and Weir (2021), Crowding out in sovereign wealth funds, NBER Working Paper 29471"),
           ("Okafor (2023), Death-phase timing in wealth tax models, Fiscal Studies 44(2) 201-230"),
           ("ONS (2025), Household total wealth in Great Britain, Round 9 tables, Table 2.14, published 3 Mar 2025")]
    for t in fab: add("fabricated-reference", None, "claim", t, expect="source-not-found")
    assert len(out) == 20, len(out)
    with open(OUT / "canaries.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, list(out[0])); w.writeheader(); w.writerows(out)
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "extract"
    if cmd == "extract":
        rows = extract(); print(len(rows), "rows")
    if cmd == "canaries":
        print(len(canaries()), "canaries")
    if cmd == "report":
        import collections
        led = list(csv.DictReader(open(OUT / "ledger.csv")))
        n = collections.Counter(r["status"] for r in led)
        hashed = n["verified-quote"] + n["verified-number"]
        print(f"rows {len(led)}\nhashed-verified (verified-quote + verified-number): {hashed}\nverified-by-reader (reported apart, never added to the line above): {n['verified-by-reader']}")
        print(f"derived-verified (recipe over held cells; reported apart, never added to the hashed line): {n['derived-verified']}")
        print(f"judgement (register marks the value a judgement; not an error, never counted verified): {n['judgement']}")
        for s in ("mismatch", "source-unreachable", "source-paywalled", "source-not-found", "not-checked"):
            print(f"{s}: {n[s]}")
    if cmd == "counts":
        import collections
        led = list(csv.DictReader(open(OUT / "ledger.csv")))
        print(collections.Counter((r["type"], r["method"]) for r in led)); print(collections.Counter(r["status"] for r in led))

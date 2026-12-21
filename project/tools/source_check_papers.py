"""416r: paper-citation rows. For each (paper, reference) the author surname and year must occur together in the paper text.
Status verified-quote with the context when found, mismatch when the paper text has no such citation, not-checked when the
paper text is not in the repo. Reads papers/legacy only; the papers are not changed.

  python3 -I project/tools/source_check_papers.py
"""
import csv, json, re, sys, datetime, collections
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import source_check as sc

ROOT, OUT = sc.ROOT, sc.OUT
TODAY = datetime.date.today().isoformat()
I = json.load(open(ROOT / "literature/internal.json"))
bib = {k: f for k, _, f in sc.bib_entries()}


def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"[{}\\'`\"]", "", s))


def deacc(s):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


files = {p.name: deacc(norm(p.read_text())) for p in (ROOT / "papers/legacy").glob("*.md")}
tmap = {}
for p in I["internal_papers"]:
    t = deacc(p["title"]).split(":", 1)[-1].strip().lower()
    for fn, txt in files.items():
        if t[:40] and t[:40] in txt[:1500].lower():
            tmap.setdefault(p["id"].replace(".", ""), []).append(fn)
for p in I["internal_papers"]:                      # papers whose title is not on the first page of any file
    k = p["id"].replace(".", "")
    if k not in tmap:
        for fn in files:
            if k.lower() in fn.lower() or (k == "FAL" and "Falsification" in fn):
                tmap.setdefault(k, []).append(fn)
# 460r mapping fix: FAL and GOVA are not in internal_papers, but their legacy texts exist (the 48 checker-limit rows of 462r)
for k, fn in (("FAL", "22_Falsification_Hypotheses.md"), ("GOVA", "7a_WDT_Constitutional_Governance_Intellectual_Appendix.md")):
    if fn in files:
        tmap.setdefault(k, [fn])
ONLY = set(sys.argv[1:])                            # optional ledger ids: check only these rows (460r)
rows = list(csv.DictReader(open(OUT / "ledger.csv")))
res = collections.Counter()
for r in rows:
    if r["type"] != "paper-citation" or (ONLY and r["id"] not in ONLY):
        continue
    paper = r["claim"].split()[1].replace(".", "")
    ref = r["source_id"]
    f = bib.get(ref)
    fns = tmap.get(paper)
    if not f:
        st, ev = "mismatch", "reference key has no entry in references.bib"
    elif not fns:
        st, ev = "not-checked", f"no paper text in papers/legacy matched paper {paper}"
    else:
        auth = deacc(norm(f.get("author", f.get("editor", f.get("organization", ""))))).split(" and ")[0]
        sur = auth.split(",")[0].strip() if "," in auth else auth.split()[-1]
        yr = f.get("year", "")
        txt = " ".join(files[x] for x in fns)
        pat = re.compile(re.escape(sur) + r"[^.]{0,120}?" + re.escape(yr[:4]), re.S)
        m = pat.search(txt)
        if m:
            st, ev = "verified-quote", f"{fns[0]}: ...{txt[max(0, m.start() - 40): m.end() + 40]}..."
        else:
            alt = re.search(re.escape(sur), txt)
            st, ev = "mismatch", f"no '{sur} ... {yr}' in {fns[0]} (papers/legacy; the current paper versions are not in the repo)" + ("; the surname occurs without that year" if alt else "; the surname does not occur")
    r.update(status=st, evidence=ev[:400], checked_by="source_check_papers.py (agent 5)", checked_on=TODAY)
    res[st] += 1
with open(OUT / "ledger.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, sc.COLS); w.writeheader(); w.writerows(rows)
print(res, {k: v for k, v in tmap.items()})

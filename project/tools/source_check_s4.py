"""416r S4: rank the not-verified ledger rows by how much the model leans on them; write results/416r-source-check/.

  python3 -I project/tools/source_check_s4.py

Dependence order: (1) the row's tier in 394c's ranking (model-specs/parameter-provenance-ranking.csv) when the input is in it;
(2) otherwise the number of times the input id (or the bib key) is named in results/**/*.md, spec/, model-specs/inputs.md and
project/decisions.md (a proxy: 394c ranked only 72 rows, none of them a mismatched register input). Paper citations rank last
(the old papers are read-only)."""
import csv, re, subprocess, collections, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "416r-source-check"; OUT.mkdir(parents=True, exist_ok=True)
K = {x["parameter"]: x for x in csv.DictReader(open(ROOT / "model-specs/parameter-provenance-ranking.csv"))}
P = {x["parameter"]: x for x in csv.DictReader(open(ROOT / "model-specs/parameter-provenance.csv"))}
L = list(csv.DictReader(open(ROOT / "research/source-check/ledger.csv")))
def grep(pat, paths):
    r = subprocess.run(["grep", "-rhoE", pat, *paths, "--include=*.md"], capture_output=True, text=True, cwd=ROOT).stdout.split()
    return collections.Counter(r)
ref_ids = grep(r"\bI-[A-Z][0-9]+[a-z]*\b", ["results", "spec", "model-specs/inputs.md", "project/decisions.md"])
ref_keys = grep(r"\b[A-Z][A-Za-z]+(19|20)[0-9]{2}[a-z]?\b", ["results", "spec", "model-specs", "project/decisions.md"])
def dep(x):
    if x["type"] == "register-source":
        i = re.match(r"REG-(I-[A-Za-z0-9]+)-", x["id"]).group(1)
        if i in K: return (0, K[i]["tier"], ref_ids[i])
        return (1, "unranked in 394c", ref_ids[i])
    if x["type"] == "bib-entry": return (2, "bib key", ref_keys[x["id"][4:]])
    if x["type"] == "paper-citation": return (3, "old paper (read only)", 0)
    return (1, "other", 0)
def row(x):
    g = dep(x); i = re.match(r"REG-(I-[A-Za-z0-9]+)-", x["id"])
    return dict(id=x["id"], type=x["type"], status=x["status"], dep_group=g[0], dep_basis=g[1], mentions=g[2],
                provenance_status=P[i.group(1)]["status"] if i and i.group(1) in P else "", claim=x["claim"][:160], value=x["value"], unit=x["unit"],
                source_id=x["source_id"], method=x["method"], made_by=x["made_by"], evidence=x["evidence"][:400])
COLS = list(row(L[0]))
def write(name, rows):
    rows.sort(key=lambda r: (r["dep_group"], -int(r["mentions"]), r["id"]))
    with open(OUT / name, "w", newline="") as fh:
        w = csv.DictWriter(fh, COLS); w.writeheader(); w.writerows(rows)
    return rows
bad = [row(x) for x in L if x["status"] in ("mismatch", "source-unreachable", "source-not-found", "source-paywalled")]
nc = [row(x) for x in L if x["status"] == "not-checked"]
der = [row(x) for x in L if x["status"] == "mismatch" and x["type"] == "register-source" and "derive" in x["evidence"]]
for n, r in (("mismatches-ranked.csv", bad), ("not-checked-ranked.csv", nc), ("derived-value-mismatches.csv", der)): write(n, r)
cnt = collections.Counter(x["status"] for x in L)
print(len(bad), len(nc), len(der), dict(cnt))

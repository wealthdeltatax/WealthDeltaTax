"""437w: every ledger row's file exists and its `find` text occurs in it."""
import csv, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[2]
bad = 0
rows = list(csv.DictReader(open(root / "results/437w-feasibility/claims-ledger.csv", newline="")))
ids = [r["id"] for r in rows]
assert len(ids) == len(set(ids)), "duplicate ids"
for r in rows:
    p = root / r["file"]
    if not p.is_file():
        print("MISSING FILE", r["id"], r["file"]); bad += 1; continue
    if r["find"] not in p.read_text(errors="replace"):
        print("TEXT NOT FOUND", r["id"], r["file"], repr(r["find"])); bad += 1
print(len(rows), "rows,", bad, "problems")
sys.exit(1 if bad else 0)

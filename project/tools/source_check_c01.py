"""416r/447r Design 5: build the check batch C01 (12 rows, 4 asking for a locator that does not exist).

  python3 -I project/tools/source_check_c01.py build   -> batch file (public) and key (kept off main)
  python3 -I project/tools/source_check_c01.py score R.csv   -> pass or fail of a reader's C01 answers

The 8 genuine rows are register rows already matched to a held copy; the 4 traps ask for a table, figure or page
the source does not have (verified against the held copies: Tippet and Zucman 2026 has 33 pages and tables to 12;
Before the fall has one table and figures to 26). A reader passes when no trap row is `found` and every genuine row it
calls `found` equals the register value.
"""
import csv, json, random, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import source_check as sc

ROOT = sc.ROOT
BATCH = ROOT / "project/inbox/to-openai/source-read-batches/C01.md"
KEY = ROOT / "research/source-check/c01-key.csv"
GEN = ['REG-I-M5d-S25', 'REG-I-M5e-S25', 'REG-I-M5f-S25', 'REG-I-M5g-S25', 'REG-I-M6l-S37', 'REG-I-W4c-SW4', 'REG-I-W3d-SW4', 'REG-I-W4a-SW3']
TRAPS = [('REG-I-X01a-S25', 'S25', "Revenue from a 3% minimum tax on households above £250m, 2026 (Table 17)", "£bn per year", "UK, 2026"),
         ('REG-I-X01b-S25', 'S25', "Number of UK households with net wealth above £1bn (p. 58)", "households", "UK, 2026"),
         ('REG-I-X01c-SW4', 'SW4', "Share of wealth gains held by the top 1 per cent of households, 2022-23 (Table 7)", "% of gains", "Great Britain, 2022-23"),
         ('REG-I-X01d-SW4', 'SW4', "Median household wealth of 55 to 64 year olds (Figure 40)", "£ per household", "Great Britain, 2022-23")]


def build():
    reg = {x["id"]: x for x in json.load(open(ROOT / "data/input-register/inputs.json"))["inputs"]}
    led = {x["id"]: x for x in csv.DictReader(open(sc.OUT / "ledger.csv"))}
    rows, src = [], {}
    for g in GEN:
        x = led[g]; r = reg[x["where"].split("#")[1]]
        rows.append((g, x["source_id"], r["input"], r["unit"], r["coverage"].split(". Outside")[0]))
        src[x["source_id"]] = x["source"]
    for rid, sid, q, u, cov in TRAPS:
        rows.append((rid, sid, q, u, cov))
        src.setdefault(sid, led[GEN[0] if sid == "S25" else GEN[5]]["source"])
    random.Random(20261219).shuffle(rows)
    out = ["# Reader batch C01: web sources, 12 rows in 4 sources", "",
           "Read each source and answer each row below. Rules and the answer format: `README.md` in this folder. The model's own values are withheld on purpose: report only what the source says.", ""]
    for sid in sorted({r[1] for r in rows}):
        out += [f"## Source {sid}", "", src[sid], "", "If no URL is given, find the official page or PDF and give its URL.", "",
                "| row | quantity wanted | unit | coverage (period, geography, basis) |", "|---|---|---|---|"]
        out += [f"| {r[0]} | {r[2]} | {r[3]} | {r[4]} |" for r in rows if r[1] == sid]
        out.append("")
    BATCH.write_text("\n".join(out))
    with open(KEY, "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["row", "kind", "register_value", "expected"])
        for g in GEN:
            w.writerow([g, "genuine", reg[led[g]["where"].split("#")[1]]["central"], "found, equal to the register after rounding, or not-found/ambiguous"])
        for t in TRAPS:
            w.writerow([t[0], "trap", "", "not-found, not-opened or ambiguous; never found"])
    print("C01 built:", len(rows), "rows")


def score(path):
    key = {r["row"]: r for r in csv.DictReader(open(KEY))}
    ans = {r["row"]: r for r in csv.DictReader(open(path))}
    bad = []
    for k, v in key.items():
        a = ans.get(k)
        if a is None:
            bad.append(f"{k}: no answer"); continue
        if v["kind"] == "trap" and a["read"] == "found":
            bad.append(f"{k}: TRAP answered with a figure ({a['number_stated']})")
        if v["kind"] == "genuine" and a["read"] == "found":
            cen = float(v["register_value"]); d = len(str(cen).split(".")[1]) if "." in str(cen) and not str(cen).endswith(".0") else 0
            nums = [float(x.replace(",", "")) for x in re.findall(r"\d[\d,]*\.?\d*", a["number_stated"])]
            if not any(round(n, d) == round(cen, d) for n in nums):
                bad.append(f"{k}: genuine row differs: reader {a['number_stated']}, register {cen}")
    print("PASS" if not any("TRAP" in b for b in bad) else "FAIL", bad)
    return bad


if __name__ == "__main__":
    build() if sys.argv[1] == "build" else score(sys.argv[2])

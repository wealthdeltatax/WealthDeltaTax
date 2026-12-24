"""460r: the ruled rows agree across the register, the provenance table, the ledger and the statement; the bibliography carries the ruled records."""
import csv, json, pathlib, re

R = pathlib.Path(__file__).resolve().parents[2]
RULED = {  # register id: (low, central, high) after the author's rulings (454r); I-H3f is held and not here
    "I-M5m": (15, 15, 16), "I-M8a": (8, 10, 12), "I-M8b": (2.0, 2.3, 2.3), "I-M8g": (-10, -4, -4), "I-D7d": (96.6, 101.5, 101.5),
    "I-W1a": (11, 11, 18), "I-W1b": (4.5, 4.5, 4.5), "I-W5c": (16.5, 16.5, 18.0), "I-T1d": (19.3, 19.66, 19.7),
}


def test_ruled_rows_in_register_provenance_and_ledger():
    reg = {x["id"]: x for x in json.load(open(R / "data/input-register/inputs.json"))["inputs"]}
    prov = {r["parameter"]: r for r in csv.DictReader(open(R / "model-specs/parameter-provenance.csv", newline="", encoding="utf-8"))}
    led = list(csv.DictReader(open(R / "research/source-check/ledger.csv", newline="", encoding="utf-8")))
    for i, (lo, c, hi) in RULED.items():
        assert (reg[i]["low"], reg[i]["central"], reg[i]["high"]) == (lo, c, hi), i
        assert float(prov[i]["value"]) == c and float(prov[i]["low"]) == lo and float(prov[i]["high"]) == hi, i
        assert any(r["id"].startswith(f"REG-{i}-") and r["evidence"].startswith("[460r]") for r in led), i


def test_h3f_is_split():
    reg = {x["id"]: x for x in json.load(open(R / "data/input-register/inputs.json"))["inputs"]}
    assert "I-H3f" not in reg                                         # split in 476r
    assert (reg["I-H3f1"]["low"], reg["I-H3f1"]["central"], reg["I-H3f1"]["high"]) == (9600, 15200, 25700)
    assert (reg["I-H3f2"]["low"], reg["I-H3f2"]["central"], reg["I-H3f2"]["high"]) == (85100, 85600, 116600)


def test_statement_quotes_the_c44_range_and_c47():
    t = (R / "results/437w-feasibility/statement.md").read_text()
    assert "3.81 to 3.86" in t and "5,584.944" in t and "5,511.3" in t and "about 2.3%" in t
    led = {r["id"]: r for r in csv.DictReader(open(R / "research/source-check/ledger.csv", newline="", encoding="utf-8"))}
    assert led["OA-C44"]["value"] == "3.81 to 3.86" and led["OA-C47"]["value"] == "2.33"
    assert led["OA-WEB-calpers-size"]["value"] == "650.5" and led["OA-WEB-calpers-10y"]["value"] == "8.6"


def test_bibliography_ruled_records():
    t = (R / "literature/references.bib").read_text()
    assert "@article{Gangl2015b" not in t and "Gangl2015b" not in json.dumps(json.load(open(R / "literature/internal.json"))["internal_papers"])
    for k in ("Hasen2017", "Shaviro2021"):
        assert re.search(r"@article\{%s,.*?\n\}\n" % k, t, re.S)
    assert "Accretion-Based Progressive Wealth Taxation" in t and "Taxing Gains at Death" in t
    assert "qjz032" in t and "qjz012" in t and "10.1086/255390" in t and "2511.01823" in t

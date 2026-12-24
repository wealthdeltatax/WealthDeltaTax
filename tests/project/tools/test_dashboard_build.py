"""results/230c-dashboard/build.py (brief 373c): the page is one static file built from committed csv and json; the same input gives the same bytes; every number in the page data is a cell of its
source file; the old household-arm views and study tabs are gone; the page is under 1 MB; the glossary check fails on a missing entry. The headless check (check_headless.py) runs on Actions."""
import csv
import importlib.util
import json
import re
import shutil
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
DASH = ROOT / "results" / "230c-dashboard"
spec = importlib.util.spec_from_file_location("dash_build", DASH / "build.py")
db = importlib.util.module_from_spec(spec)
spec.loader.exec_module(db)
DELETED = ("Boundary", "Replacement time", "Failure shares", "Fill year", "Effect of a setting", "Refund cover", "Tax mix", "Headline run", "All outputs", "E0", "E1", "E2", "E3", "studies.js", "Class gap")


def data_of(page):
    s = Path(page).read_text(encoding="utf-8")
    a, b = s.index(db.START) + len(db.START), s.index(db.END)
    return json.loads(s[a:b].strip()[len("window.DATA="):-1])


def rows(rel):
    with open(ROOT / rel, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    p = tmp_path_factory.mktemp("d") / "index.html"
    shutil.copy(DASH / "index.html", p)
    db.write(p, db.build())
    return p


def test_the_committed_page_is_the_one_build_makes(built):
    assert built.read_bytes() == (DASH / "index.html").read_bytes()                    # also: the same input gives the same bytes


def test_two_builds_give_the_same_bytes(tmp_path, built):
    p = tmp_path / "b.html"
    shutil.copy(DASH / "index.html", p)
    db.write(p, db.build())
    assert p.read_bytes() == built.read_bytes()


def test_every_number_in_the_data_is_a_cell_of_its_file(built):
    d = data_of(built)
    for key, rel in (("map", db.FILES["map"]), ("fund", db.FILES["fund"]), ("cap", db.FILES["cap"])):
        src = rows(rel)
        for r in d[key]:
            assert {k: v for k, v in r.items() if k != "_i"} == src[r["_i"]]                  # the row as the file holds it, nothing computed or rounded
    assert len(d["map"]) == len(rows(db.FILES["map"])) == 24
    assert all(r["cap"] == "off" for r in d["fund"])
    sizes = json.loads((ROOT / db.FILES["sizes"]).read_text())
    assert "byyear" not in d
    off = sizes["cells"]["a|N10 payer loss off"]; dflt = sizes["cells"]["a|default"]
    row = next(q for q in d["diffs"] if q["label"] == "N10 payer loss off")
    assert row["d"]["a"][0] == ["political failure flag, pt (numerical diagnostic)", round((off["political_failure_share"] - dflt["political_failure_share"]) * 100, 1)]


def test_every_ledger_row_is_on_the_page(built):
    d = data_of(built)
    ledger = re.findall(r"^\| (N\d+) \|", (ROOT / db.FILES["assume"]).read_text(encoding="utf-8"), re.M)
    assert [q["id"] for q in d["assume"]] == sorted(ledger, key=lambda i: int(i[1:])) and len(ledger) == 45


def test_no_old_view_or_study_tab_remains(built):
    text = built.read_text(encoding="utf-8")
    text = text[text.index(db.END):]                                                       # the code; lever names in the data may start with E1 etc.
    for name in DELETED:
        assert name not in text, name
    for gone in ("studies.py", "studies.js"):
        assert not (DASH / gone).exists()
    assert not (DASH / "screenshots").exists() or not list((DASH / "screenshots").glob("258c-*"))


def test_ten_views_and_the_banner(built):
    text = built.read_text(encoding="utf-8")
    for v in ("Map", "Completion", "Shortfall", "Fund and borrowing", "Cap and levers", "Comparator", "Threshold", "Failure axes", "Charts", "Assumptions"):
        assert f"['{v}'," in text
    assert "not a forecast" in text and "No pace x or net levy N is chosen" in text


def test_the_page_is_under_one_megabyte(built):
    assert built.stat().st_size < 1_000_000


def test_no_result_number_is_typed_into_the_page_code():
    s = (DASH / "index.html").read_text(encoding="utf-8")
    code = s[s.index(db.END):]
    for r in rows(db.FILES["map"]):
        for col in ("political fail %", "fund fail %", "peak claim % GDP"):
            v = r[col]
            if len(v) >= 3:
                assert not re.search(r"(?<![\d.])" + re.escape(v) + r"(?![\d.])", code), (col, v)


def test_builder_fails_on_a_term_without_an_entry():
    gl = json.loads((DASH / "glossary.json").read_text(encoding="utf-8"))
    del gl["political failure"]
    with pytest.raises(ValueError, match="political failure"):
        db.check_glossary(gl, (DASH / "index.html").read_text(encoding="utf-8"))


def test_every_term_the_page_uses_is_in_the_glossary():
    gl = json.loads((DASH / "glossary.json").read_text(encoding="utf-8"))
    db.check_glossary(gl, (DASH / "index.html").read_text(encoding="utf-8"))
    assert all(set(v) == {"name", "definition", "ref"} for v in gl.values())


def test_run_8_views_equal_their_files(built):
    d = data_of(built)
    hl = json.loads((ROOT / db.FILES["sev"]).read_text())["grid"]
    assert sorted(d["sev"]) == sorted(hl) and len(hl) == 32
    for k, v in d["sev"].items():
        assert v == hl[k]["severity"]["shortfall"]                                         # the block as the file holds it
    for key, rel in (("rib", db.FILES["rib"]),):
        src = rows(rel)
        assert [{k: v for k, v in r.items() if k != "_i"} for r in d[key]] == src
    cols = dict(comp=("situation", "x", "levy", "year", "six_done_share", "nine_done_share"), fan=("situation", "x", "levy", "year", "p10", "p25", "p50", "p75", "p90", "p95"))
    for key, rel in (("comp", db.FILES["comp"]), ("fan", db.FILES["fan"])):
        src = rows(rel)
        assert len(d[key]) == len(src)
        for r in d[key]:
            assert r[:-1] == [src[r[-1]][c] for c in cols[key]]                          # the cells as text, nothing computed
    pred = db.predictions(db.FILES["rec"])
    assert len(pred) == 17 and [q["id"] for q in pred] == ["P%d" % i for i in range(1, 18)] and d["pred"] == pred
    assert {q["verdict"].split(",")[0].split(" ")[0] for q in pred} <= {"held", "failed", "not", "partly"}


def test_slim_files_are_rows_of_the_run_8_files():
    for name in ("completion", "shortfall_fan", "ribbons"):
        r = rows("results/230c-dashboard/data/%s.csv" % name)
        assert r and all(x["brief"] == "288c" and x["commit"] == "26d53309" for x in r)
    assert {(r["x"], r["levy"], r["situation"]) for r in rows("results/230c-dashboard/data/completion.csv")} == {(x, l, s) for x in "5 10 20 30".split() for l in ("N1", "N2", "N3", "constant") for s in "ab"}
    assert all(r["year"] == "1" or int(r["year"]) % 5 == 0 for r in rows("results/230c-dashboard/data/completion.csv"))


def test_no_needs_288c_placeholder_remains(built):
    text = built.read_text(encoding="utf-8")
    assert "Needs 288c" not in text and "needs 288c" not in text
    for v in ("Completion", "Shortfall"):
        assert f"['{v}'," in text
    assert "Lever ribbons" in text and "held or failed" in text


def test_comparator_view_rows_are_cells_of_the_378c_run(built):
    d = data_of(built)
    cells, reach = rows(db.FILES["cmpc"]), rows(db.FILES["cmpr"])
    assert d["cmpr"] == [dict(r, _i=i) for i, r in enumerate(reach)]
    assert d["cmpc"] and all(r == dict(cells[r["_i"]], _i=r["_i"]) and r["unit"] == "nine" and r["scen"] == "none" for r in d["cmpc"])
    assert {r["system"] for r in d["cmpc"]} == {"current", "WDT"}


def test_threshold_view_rows_are_cells_of_the_385c_grid(built):
    d = data_of(built)
    src = rows(db.FILES["thr"])
    assert len(src) == 228 and len(d["thr"]) == 192 and {r["block"] for r in d["thr"]} == {"A", "D"}
    for r in d["thr"]:
        assert {k: v for k, v in r.items() if k != "_i"} == {k: src[r["_i"]][k] for k in db.THRCOLS}      # the cells as the file holds them
    assert [p for p, _ in d["thrpaths"]] == ["fixed", "10m_20y_log_linear", "10m_50y_log_linear", "10m_100y_log_linear", "10m_200y_log_linear"]


def test_axes_are_read_as_the_file_holds_them_and_a_case_without_axes_says_so(tmp_path):
    ax = {"horizon": 300, "paths_with_breach": 0.5, "never_breach": 0.5, "severity": {"under 5": 0.25}, "persistence": {"1 to 9": 0.1}, "runway": {"30 or more": 0.9}}
    f = tmp_path / "headline.json"
    f.write_text(json.dumps({"grid": {"a|10|N1": {"axes": ax}, "b|10|N1": {}}}), encoding="utf-8")
    got = db.axes_cells(str(f))
    assert got == {"a|10|N1": ax, "b|10|N1": None}                                          # no axes: None, never a fallback to a flag
    assert "No axes for this case" in db.AXES_NOTE and "not shown in their place" in db.AXES_NOTE


def test_the_committed_run_holds_no_axes_so_the_page_says_so(built):
    d = data_of(built)
    src = json.loads((ROOT / db.FILES["sev"]).read_text(encoding="utf-8"))["grid"]
    assert d["axes"] == {k: g.get("axes") for k, g in src.items()} and set(d["axes"]) == set(d["sev"])
    assert d["axes_note"] == db.AXES_NOTE


def test_no_view_reads_an_old_flag_as_a_verdict(built):
    text = built.read_text(encoding="utf-8")
    code, data = text[text.index(db.END):], text[:text.index(db.END)]
    for verdict in ("Political failure is 100%", "the cap fails", "Failure is read as", "Never</span>", "'Never')", "<th>Political %</th>", "<th>Political failure, %</th>"):
        assert verdict not in code, verdict
    d = data_of(built)
    labels = [l for _, l in d["detail"]] + [l for _, l in d["fundmap"]]
    for l in labels:
        assert "never finish" not in l
        if "failure" in l:
            assert "numerical diagnostic" in l, l                                           # a flag column is only a labelled diagnostic
    assert all(t in d["glossary"] for t in ("breach", "severity", "persistence", "runway"))

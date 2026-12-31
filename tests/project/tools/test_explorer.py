"""results/230c-dashboard/explorer.py (brief 374c S2, S3): the explorer is one static page built from two committed files behind a study switch, results/385c-threshold-grid/cells.csv (385c) and results/397c-schedule-authority/cells.csv (397c); the same input gives the same bytes; the committed page is the one the builder makes; the page embeds exactly the committed rows of each study (every value a string of a cell of its file; the one cell of 397c that did not converge is listed, not drawn); the stated bands are the 382c bands; every outcome axis opens on "any breach" (no tier privileged) and no colour is selected at the start; there are four stated colour bins; the grid's descent is three axes in the order start, years, shape; each study's reference cell is drawn as a strong line; every lever value the page offers is a value some drawn cell carries, so no cell outside the computed set can be reached. The page itself runs on a browser (check_headless.py), not here."""
import csv
import gzip
import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DASH = ROOT / "results" / "230c-dashboard"
spec = importlib.util.spec_from_file_location("explorer", DASH / "explorer.py")
ex = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ex)
PAGE = ex.build()
STUDY = {s["id"]: s for s in ex.STUDIES}


def rows_of(study_id):
    src = ROOT / STUDY[study_id]["src"]
    with (gzip.open if src.suffix == ".gz" else open)(src, "rt", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def data_of(html):
    m = re.search(r"const D=(\{.*?\});\nconst TIERS", html, re.S)
    return json.loads(m.group(1))


D = data_of(PAGE)


def test_the_committed_page_is_the_one_the_builder_makes():
    assert PAGE == (DASH / "explorer.html").read_text(encoding="utf-8")
    assert ex.build() == PAGE                                                          # the same input gives the same bytes


def test_the_page_embeds_exactly_the_committed_rows_of_each_study():
    assert D["order"] == ["grid", "schedule", "new"]
    for sid, want_n, want_listed in (("grid", 228, 0), ("schedule", 182, 1), ("new", 1301, 0)):
        d, src = D["studies"][sid], rows_of(sid)
        keep = [r for r in src if not STUDY[sid]["where"] or r[STUDY[sid]["where"][0]] == STUDY[sid]["where"][1]]
        assert len(d["cells"]) == len(keep) == want_n and len(d["listed"]) == want_listed and len(src) == want_n + want_listed
        by_i = {str(i): r for i, r in enumerate(src)}
        for got in d["cells"]:
            want = by_i[got["_i"]]                                                     # the row of the file: a printed number names its source cell
            assert all(isinstance(v, str) and v == want[k] for k, v in got.items() if k != "_i" and not (sid == "new" and k == "breach_pct"))   # copied as strings: no number is computed on the way in
        assert len({c["_i"] for c in d["cells"]}) == want_n                            # no row dropped or repeated


def test_the_one_unconverged_cell_is_listed_not_drawn():
    lst = D["studies"]["schedule"]["listed"]
    assert len(lst) == 1 and lst[0]["status"] == "not_converged" and lst[0]["why"]
    assert lst[0]["_i"] not in {c["_i"] for c in D["studies"]["schedule"]["cells"]}
    assert all(c["status"] == "ok" for c in D["studies"]["schedule"]["cells"])


def test_the_bands_are_the_382c_bands_and_each_column_exists():
    t = ex.TIERS
    assert [l for _, l in t["severity"][1]] == ["under 5%", "5 to 10%", "10 to 20%", "20% and over"]
    assert [l for _, l in t["persistence"][1]] == ["1 to 9 years", "10 to 49 years", "50 to 99 years", "100 years or more"]
    assert [l for _, l in t["runway"][1]] == ["30 years or more", "20 to 30 years", "10 to 20 years", "5 to 10 years", "under 5 years"]
    for st in ex.STUDIES:
        cols = set(rows_of(st["id"])[0])
        assert all(k in cols for _, (_, bands) in t.items() for k, _ in bands) and st.get("anycol", ex.ANY[0]) in cols
        assert all(k in cols for k, _ in st["levers"] + st["filters"] + st["readout"])
    assert D["tiers"]["severity"]["bands"] == [list(b) for b in t["severity"][1]] and D["any"] == ["breach_pct", "any breach"]


def test_the_stored_bands_are_shares_that_close():
    for sid in ("grid", "schedule"):
        for r in D["studies"][sid]["cells"]:
            sev = sum(float(r[k]) for k, _ in ex.TIERS["severity"][1])
            run = sum(float(r[k]) for k, _ in ex.TIERS["runway"][1])
            assert abs(sev - float(r["breach_pct"])) < 1e-3 and abs(run - 100) < 1e-3  # the file's own identities (stored to six digits), so the page may draw them as stored


def test_the_opening_is_any_breach_no_colour_and_four_stated_bins():
    assert "Object.keys(TIERS).forEach(a=>{S.tier[a]=ANY[0]})" in PAGE and "color:'none'" in PAGE
    assert D["bins"] == [[0, 1], [1, 10], [10, 50], [50, 100.0001]]
    assert "colour = share of paths in the tier" in PAGE and "No colour selected" in PAGE


def test_each_study_has_its_levers_and_its_reference_cell_is_drawn_strong():
    g, s = D["studies"]["grid"], D["studies"]["schedule"]
    assert [k for k, _ in g["levers"]] == ["situation", "x", "levy", "end_gbp", "start_gbp", "years", "shape"]          # the descent is three axes in the stated order
    assert [k for k, _ in s["levers"]] == ["situation", "kind", "target_M2", "family", "tau_0", "tau_m", "k_ln", "end_gbp"]
    assert g["reference"] == {"x": "10", "levy": "N1", "end_gbp": "150000", "path": "fixed"}
    assert s["reference"] == {"kind": "asbuilt", "family": "logistic_ln", "tau_0": "0.04", "tau_m": "0.9", "k_ln": "1", "end_gbp": "150000"}
    assert sum(all(c[k] == v for k, v in g["reference"].items()) for c in g["cells"]) == 4      # two situations, each a grid cell and a 10,000-path point
    assert sum(all(c[k] == v for k, v in s["reference"].items()) for c in s["cells"]) == 2      # the default curve as built, in situations a and b
    assert 'data-ref="1"' in PAGE and "const isRef=" in PAGE


def test_the_study_switch_offers_both_studies_and_none_is_disabled():
    assert "D.order.map(id=>" in PAGE and "disabled" not in PAGE.split("function studies()")[1].split("function levers()")[0]
    assert "setStudy(b.dataset.s)" in PAGE


def test_a_lever_value_is_offered_only_if_a_drawn_cell_carries_it():
    for sid in ("grid", "schedule"):
        d, st = D["studies"][sid], STUDY[sid]
        keep = [r for r in rows_of(sid) if not st["where"] or r[st["where"][0]] == st["where"][1]]
        for k, _ in d["levers"] + d["filters"]:
            assert {c[k] for c in d["cells"]} == {r[k] for r in keep}                  # the values offered are the file's own, from the cells that were computed
    assert "ST.cells.some(c=>match(c,k)&&c[k]===v)" in PAGE                            # a button is enabled only if a remaining cell carries its value


def test_508c_shows_both_rules_tier_labels_and_the_lien_mark():
    d, rows = D["studies"]["new"], rows_of("new")
    assert {c["arm"] for c in d["cells"]} == {"area", "endpoint", "control"} and d["values"]["arm"] == {"area": "area", "endpoint": "end-point", "control": "control"}
    assert all(c["breach_pct"] == rows[int(c["_i"])]["breach_any_year_pct"] for c in d["cells"])
    assert [s[1] for s in d["single"]] == ["tier 1 (lower is better)", "tier 2 (lower is better)"] and d["prefix"] == " (before lien fix)"
    assert all(label.endswith("(before lien fix)") for k, label in d["readout"] if k != "paths")
    assert "lien fix" in d["note"] and "lower is better" in d["note"]
    ref = [c for c in d["cells"] if all(c[k] == v for k, v in d["reference"].items())]
    assert sorted(c["arm"] for c in ref) == ["area"] * 2 + ["control"] * 2 + ["endpoint"] * 2

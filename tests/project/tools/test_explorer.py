"""results/dashboard/explorer.py (brief 374c S2): the grid explorer is one static page built from results/threshold-grid/cells.csv; the same input gives the same bytes; the committed page is the one the builder makes; the page embeds exactly the committed rows (every value a string of a cell of the file) and exactly the stated bands; every outcome axis opens on "any breach" (no tier privileged) and no colour is selected at the start; there are four stated colour bins; the descent is three axes in the order start, years, shape; the reference cell is drawn as a strong line; every lever value the page offers is a value some cell carries, so no cell outside the computed set can be reached. The page itself runs on a browser (check_headless.py), not here."""
import csv
import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DASH = ROOT / "results" / "dashboard"
spec = importlib.util.spec_from_file_location("explorer", DASH / "explorer.py")
ex = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ex)
PAGE = ex.build()


def cells():
    with open(ROOT / ex.SRC, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def data_of(html):
    m = re.search(r"const D=(\{.*?\});\nconst LEV", html, re.S)
    return json.loads(m.group(1))


def test_the_committed_page_is_the_one_the_builder_makes():
    assert PAGE == (DASH / "explorer.html").read_text(encoding="utf-8")
    assert ex.build() == PAGE                                                          # the same input gives the same bytes


def test_the_page_embeds_exactly_the_committed_rows():
    d, src = data_of(PAGE), cells()
    assert len(d["cells"]) == len(src) == 228
    for i, (got, want) in enumerate(zip(d["cells"], src)):
        assert got["_i"] == str(i)                                                     # the row of the file: a printed number names its source cell
        assert all(isinstance(v, str) and v == want[k] for k, v in got.items() if k != "_i")   # copied as strings: no number is computed on the way in
    assert len({tuple(sorted(c.items())) for c in d["cells"]}) == 228                  # no row dropped or repeated


def test_the_bands_are_the_382c_bands_and_each_column_exists():
    cols, t = set(cells()[0]), ex.TIERS
    assert [l for _, l in t["severity"][1]] == ["under 5%", "5 to 10%", "10 to 20%", "20% and over"]
    assert [l for _, l in t["persistence"][1]] == ["1 to 9 years", "10 to 49 years", "50 to 99 years", "100 years or more"]
    assert [l for _, l in t["runway"][1]] == ["30 years or more", "20 to 30 years", "10 to 20 years", "5 to 10 years", "under 5 years"]
    assert all(k in cols for _, (_, bands) in t.items() for k, _ in bands)
    assert all(k in cols for k, _ in ex.LEVERS + ex.FILTERS + ex.READOUT) and ex.ANY[0] in cols
    d = data_of(PAGE)
    assert d["tiers"]["severity"]["bands"] == [list(b) for b in t["severity"][1]] and d["any"] == ["breach_pct", "any breach"]


def test_the_stored_bands_are_shares_that_close():
    for r in cells():
        sev = sum(float(r[k]) for k, _ in ex.TIERS["severity"][1])
        run = sum(float(r[k]) for k, _ in ex.TIERS["runway"][1])
        assert abs(sev - float(r["breach_pct"])) < 1e-3 and abs(run - 100) < 1e-3      # the file's own identities (stored to six digits), so the page may draw them as stored


def test_the_opening_is_any_breach_no_colour_and_four_stated_bins():
    d = data_of(PAGE)
    assert "Object.keys(TIERS).forEach(a=>{S.tier[a]=ANY[0]})" in PAGE and "color:'none'" in PAGE
    assert d["bins"] == [[0, 1], [1, 10], [10, 50], [50, 100.0001]]
    assert "colour = share of paths in the tier" in PAGE and "No colour selected" in PAGE


def test_the_descent_is_three_axes_in_the_stated_order_and_the_reference_is_drawn():
    d = data_of(PAGE)
    assert [k for k, _ in d["levers"]] == ["situation", "x", "levy", "end_gbp", "start_gbp", "years", "shape"]
    assert d["reference"] == {"x": "10", "levy": "N1", "end_gbp": "150000", "path": "fixed"}
    assert sum(all(c[k] == v for k, v in d["reference"].items()) for c in d["cells"]) == 4      # two situations, each a grid cell and a 10,000-path point
    assert 'data-ref="1"' in PAGE and "const isRef=" in PAGE
    assert [x[0] for x in d["studies"]] == ["grid", "schedule"] and [x[2] for x in d["studies"]] == [True, False]


def test_a_lever_value_is_offered_only_if_a_computed_cell_carries_it():
    d = data_of(PAGE)
    for k, _ in d["levers"] + d["filters"]:
        carried = {c[k] for c in d["cells"]}
        assert carried == {r[k] for r in cells()}                                      # the values offered are the file's own
    assert "D.cells.some(c=>match(c,k)&&c[k]===v)" in PAGE                             # a button is enabled only if a remaining cell carries its value

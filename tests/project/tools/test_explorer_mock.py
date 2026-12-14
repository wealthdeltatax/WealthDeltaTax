"""results/dashboard/explorer_mock.py (brief 374c S1): the explorer mock is one static page built from results/threshold-grid/cells.csv; the same input gives the same bytes; the committed page is the one the builder makes; the embedded cells are exactly the committed rows (every value a string of a cell of the file); the stated bands are the 382c bands and each band column exists in the file; no tier is the default colour; a lever value offered is a value some cell carries. The page itself runs on a browser, not here."""
import csv
import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DASH = ROOT / "results" / "dashboard"
spec = importlib.util.spec_from_file_location("explorer_mock", DASH / "explorer_mock.py")
em = importlib.util.module_from_spec(spec)
spec.loader.exec_module(em)


def cells():
    with open(ROOT / em.SRC, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def data_of(html):
    m = re.search(r"const D=(\{.*?\});\nconst LEV", html, re.S)
    return json.loads(m.group(1))


def test_the_committed_page_is_the_one_the_builder_makes():
    assert em.build() == (DASH / "explorer-mock.html").read_text(encoding="utf-8")
    assert em.build() == em.build()                                                    # the same input gives the same bytes


def test_the_embedded_cells_are_the_committed_rows():
    d, src = data_of(em.build()), cells()
    assert len(d["cells"]) == len(src) == 228
    for got, want in zip(d["cells"], src):
        assert all(isinstance(v, str) and v == want[k] for k, v in got.items())        # copied as strings: no number is computed on the way in


def test_the_bands_are_the_382c_bands_and_each_column_exists():
    cols = set(cells()[0])
    t = em.TIERS
    assert [l for _, l in t["severity"][1]] == ["under 5%", "5 to 10%", "10 to 20%", "20% and over"]
    assert [l for _, l in t["persistence"][1]] == ["1 to 9 years", "10 to 49 years", "50 to 99 years", "100 years or more"]
    assert [l for _, l in t["runway"][1]] == ["30 years or more", "20 to 30 years", "10 to 20 years", "5 to 10 years", "under 5 years"]
    for _, (_, bands) in t.items():
        assert all(k in cols for k, _ in bands)
    assert all(k in cols for k, _ in em.LEVERS) and all(k in cols for k, _ in em.READOUT)


def test_the_stored_bands_are_shares_that_close():
    for r in cells():
        sev = sum(float(r[k]) for k, _ in em.TIERS["severity"][1])
        run = sum(float(r[k]) for k, _ in em.TIERS["runway"][1])
        assert abs(sev - float(r["breach_pct"])) < 1e-3 and abs(run - 100) < 1e-3      # the file's own identities (stored to six digits), so the page may draw them as stored


def test_no_tier_is_the_default_colour_and_the_legend_is_stated():
    html = em.build()
    assert "color:'none'" in html and "no colour" in html and "BINS" in html
    assert "Colour by" in html and "colour = share of paths in the tier" in html

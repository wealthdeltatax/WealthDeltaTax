"""results/dashboard/build.py (briefs 228c, 230c): household arm only, no legacy point in the page, the glossary check, readouts equal to the saved series, the M1 identity,
the 233c placeholders switching on in a copy that holds the extra series, and the stage 1 only copy.
232c: the Headline run tab reads its numbers from the run's outputs file as the file holds them, states what the file lacks instead of computing it, and is off when no file is given; the revenue view carries the three-year mean of M1a."""
import importlib.util
import json
import shutil
from pathlib import Path

import numpy as np
import pytest

ROOT = Path(__file__).resolve().parents[3]
DASH = ROOT / "results" / "dashboard"
SCR = ROOT / "results" / "screening"
spec = importlib.util.spec_from_file_location("dash_build", DASH / "build.py")
db = importlib.util.module_from_spec(spec)
spec.loader.exec_module(db)
KEY = "x5_n3_E0_p0.75_o20"


@pytest.fixture(scope="module")
def built():
    return db.build(SCR)


def data_of(page):
    s = Path(page).read_text(encoding="utf-8")
    a, b = s.index(db.START) + len(db.START), s.index(db.END)
    return json.loads(s[a:b].strip()[len("window.DATA="):-1])


def point(d, key=KEY, stage="1"):
    return next(r for r in d["points"] if r["key"] == key and r["stage"] == stage)


def test_household_only_and_repeatable(tmp_path, built):
    p1, p2 = tmp_path / "a.html", tmp_path / "b.html"
    for p, data in ((p1, built), (p2, db.build(SCR))):                                          # two independent builds give the same bytes
        shutil.copy(DASH / "index.html", p)
        db.write(p, data)
    d = data_of(p1)
    assert len(d["points"]) == 448 and len({r["id"] for r in d["points"]}) == 448
    assert p1.read_bytes() == p2.read_bytes()
    assert "legacy" not in p1.read_text(encoding="utf-8").lower()                              # no legacy point, label, legend or datum anywhere in the page
    assert set(d["common"]) == {"household"}


def test_stage1_only_copy(tmp_path):
    shutil.copy(SCR / "household_points.json", tmp_path / "household_points.json")
    shutil.copy(SCR / "legacy_points.json", tmp_path / "legacy_points.json")                   # present, and not read
    page = tmp_path / "p.html"
    shutil.copy(DASH / "index.html", page)
    db.write(page, db.build(tmp_path))
    d = data_of(page)
    assert len(d["points"]) == 48 and {r["stage"] for r in d["points"]} == {"1"}
    assert all("ser" not in r for r in d["points"])


def test_builder_fails_on_a_term_without_an_entry(tmp_path):
    gl = json.loads((DASH / "glossary.json").read_text(encoding="utf-8"))
    del gl["E1"]                                                                                # a required term
    page = tmp_path / "p.html"
    shutil.copy(DASH / "index.html", page)
    with pytest.raises(ValueError, match="E1"):
        db.write(page, {"glossary": gl, "points": []})
    page.write_text(page.read_text(encoding="utf-8").replace("</body>", "<script>G('a made-up term')</script></body>"), encoding="utf-8")   # a term the page uses
    with pytest.raises(ValueError, match="a made-up term"):
        db.write(page, {"glossary": json.loads((DASH / "glossary.json").read_text(encoding="utf-8")), "points": []})
    gl2 = json.loads((DASH / "glossary.json").read_text(encoding="utf-8")); gl2["x"]["ref"] = ""   # an incomplete entry
    shutil.copy(DASH / "index.html", page)
    with pytest.raises(ValueError, match="x"):
        db.write(page, {"glossary": gl2, "points": []})


def test_every_term_the_page_uses_is_in_the_glossary():
    gl = json.loads((DASH / "glossary.json").read_text(encoding="utf-8"))
    db.check_glossary(gl, (DASH / "index.html").read_text(encoding="utf-8"))
    assert all(set(e) == {"name", "definition", "ref"} and all(e.values()) for e in gl.values())


def test_readouts_equal_the_saved_series(built):
    d = built
    r = point(d)
    z, z2, z3 = (np.load(SCR / f"household_series{x}.npz") for x in ("", "2", "3"))
    for n in ("L_pct_gdp", "M1", "M1a", "M1b", "M1c", "D_pct_gdp"):
        q = z[f"q/{KEY}/{n}"]
        for j, idx in enumerate(db.RDY):
            assert r["rd"][n][j] == pytest.approx([float(q[i][idx]) for i in range(3)], rel=1e-5, abs=1e-6), (n, idx)
    for n, src in (("SL_pct_gdp", z[f"q/{KEY}/S_pct_gdp"]), ("S_pct_gdp", z3[f"q/{KEY}/S_short_pct_gdp"]),
                   ("cover_S", z3[f"q/{KEY}/cover_S_fix"]), ("cover_SL", z3[f"q/{KEY}/cover_SL_fix"])):     # 233c: S alone, S + L, and the corrected cover
        for j, idx in enumerate(db.RDY):
            assert r["rd"][n][j] == pytest.approx([float(src[i][idx]) for i in range(3)], rel=1e-5, abs=1e-6), (n, idx)
    for n in ("tax_total_pct_gdp", "tax_wealth_pct_gdp"):
        q = z2[f"q/{KEY}/{n}"]
        for j, idx in enumerate(db.RDY):
            assert r["rd"][n][j][1] == pytest.approx(float(q[1][idx]), rel=1e-5), (n, idx)
    assert np.array_equal(z2[f"q/{KEY}/tax_wealth_pct_gdp"], z[f"q/{KEY}/M1a"])                # the tax-mix wealth line is M1a
    assert r["s2"] == 1 and r["s3"] == 1 and len(r["covern"]) == len(d["years"])
    assert r["rd"]["cover_S"][0][1] == pytest.approx(18.3, abs=0.05)                            # the corrected short-reserve cover at year 10 (report_series3)


def test_old_s_series_is_s_plus_l_per_path():
    z, z3 = np.load(SCR / "household_series.npz"), np.load(SCR / "household_series3.npz")
    S, L, SL = (z3[f"full/{KEY}/S_short_pct_gdp"].astype(float), z[f"full/{KEY}/L_pct_gdp"].astype(float), z[f"full/{KEY}/S_pct_gdp"].astype(float))
    assert np.abs(S + L - SL).max() < 0.01


def test_m1_identity_on_each_path_of_the_full_path_points():
    z = np.load(SCR / "household_series.npz")
    keys = sorted({f.split("/")[1] for f in z.files if f.startswith("full/")})
    assert len(keys) == 5
    for k in keys:
        g = lambda n: z[f"full/{k}/{n}"].astype(float)
        assert np.abs(g("M1a") + g("M1b") + g("M1c") - g("D_pct_gdp") - g("M1")).max() < 1e-4, k


def test_full_path_point_holds_exact_statistics(built):
    d = built
    r = point(d)
    z, z3 = np.load(SCR / "household_series.npz"), np.load(SCR / "household_series3.npz")
    S, L = z3[f"full/{KEY}/S_short_pct_gdp"].astype(float), z[f"full/{KEY}/L_pct_gdp"].astype(float)
    assert r["up"]["S"] == pytest.approx(float(np.mean(S[99] > S[49])), abs=1e-3) and r["npaths"] == 200
    assert r["rd"]["SL_pct_gdp"][2][1] == pytest.approx(float(np.median((S + L)[49])), rel=2e-3)
    t0 = r["t0"]
    assert r["trp"]["S"][0][1] == pytest.approx(float(np.median((S[t0 - 1:]).min(axis=0))), rel=1e-5)
    other = next(x for x in d["points"] if "full" not in x and "ser" in x)
    assert "up" not in other and "trp" not in other and other["tr"]["S"][0][1] >= other["t0"]


def test_series3_events_flags_and_draws_are_stored(built):
    r = point(built)
    z3 = np.load(SCR / "household_series3.npz")
    assert r["sc"]["first_political"] == pytest.approx([float(v) for v in z3[f"scalar/{KEY}/first_political"]], rel=1e-5)
    assert set(r["flags"]) == set(db.FLAG3) and set(r["draw"]) == set(db.DRAW3) and set(r["tgt"]) == {"S", "L"}


def _page_text(folder, tmp_path, name):
    page = tmp_path / name
    shutil.copy(DASH / "index.html", page)
    db.write(page, db.build(folder))
    return page


def test_233c_series_switch_on_and_off(tmp_path):
    sync = pytest.importorskip("playwright.sync_api")
    off = tmp_path / "off"
    off.mkdir()
    for f in ("household_points.json", "household_paths.npz", "household_series.npz", "household_series2.npz"):     # a copy without series3
        shutil.copy(SCR / f, off / f)
    p_off, p_on = _page_text(off, tmp_path, "off.html"), _page_text(SCR, tmp_path, "on.html")
    r_off = point(data_of(p_off))
    assert "S_pct_gdp" not in r_off["ser"] and "s3" not in r_off and "SL_pct_gdp" in r_off["ser"]      # S + L is never offered as S
    with sync.sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("file://" + str(p_off))
        pg.evaluate("st.view=5;render()")
        txt = pg.inner_text("#view")
        assert "Needs 233c" in txt and "First events" not in txt
        pg.goto("file://" + str(p_on))
        pg.evaluate("st.view=5;render()")
        txt = pg.inner_text("#view")
        assert "Needs 233c" not in txt and "First events" in txt and "first political failure" in txt
        assert not errs
        b.close()


HEAD = ROOT / "results" / "household-headline" / "quick" / "outputs.json"
HEAD_COMMIT = "fd5e289"


def test_headline_rows_are_the_cells_of_the_file():
    h = db.headline(HEAD, HEAD_COMMIT)
    outs = json.loads(HEAD.read_text(encoding="utf-8"))["outputs"]
    assert h["commit"] == HEAD_COMMIT and h["size"] == "quick" and h["seed"] == 20261118 and h["file"] == "results/household-headline/quick/outputs.json"
    for key, oid, lines, dim in db.WANT:
        tri = db.TRIPLE[outs[oid]["summary"]]
        cells = [c for c in outs[oid]["cells"] if not lines or c.get("line") in lines]
        rows = h["cells"][key]["rows"]
        assert len(rows) == len(cells)
        for r, c in zip(rows, cells):                                                           # the same order, the same values, nothing rounded or computed
            assert [r[0], r[1], r[5], r[6], r[7]] == [c["schedule"], c["horizon"], c[tri[0]], c[tri[1]], c[tri[2]]]
            assert r[8] == c.get("n_left_out") and r[9] == c.get("n_kept")
    assert not any("median" in json.dumps(h["cells"][k]["fields"]) for k in h["cells"])         # no median is made up
    assert any(m["what"].endswith(": median") for m in h["missing"]) and any("plain share of income" in m["what"] for m in h["missing"])


def test_headline_states_a_missing_output_and_does_not_compute_it(tmp_path):
    doc = json.loads(HEAD.read_text(encoding="utf-8"))
    del doc["outputs"]["OD1"]
    f = tmp_path / "outputs.json"
    f.write_text(json.dumps(doc), encoding="utf-8")
    h = db.headline(f, None)
    assert "m7cd" not in h["cells"] and any(m["key"] == "m7cd" and "not in the file" in m["why"] for m in h["missing"])
    assert h["commit"] is None                                                                  # the page then says "not stated"


def test_headline_tab_is_off_without_a_file_and_on_with_one(tmp_path):
    sync = pytest.importorskip("playwright.sync_api")
    off = _page_text(SCR, tmp_path, "off.html")
    on = tmp_path / "on.html"
    shutil.copy(DASH / "index.html", on)
    db.write(on, db.build(SCR, head=db.headline(HEAD, HEAD_COMMIT)))
    assert data_of(off)["headline"] is None and data_of(on)["headline"]["commit"] == HEAD_COMMIT
    with sync.sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("file://" + str(off))
        assert "Headline run" not in pg.evaluate("VIEWS")
        pg.goto("file://" + str(on))
        assert pg.evaluate("VIEWS")[-1] == "Headline run"
        pg.evaluate("st.view=10;render()")
        txt = pg.inner_text("#view")
        assert "range only" in txt and "What this run does not hold" in txt and "plain share of income" in txt
        assert "fd5e289" in pg.inner_text("#hdr") and "20261118" in pg.inner_text("#hdr")
        assert not errs
        b.close()


def test_committed_page_carries_the_headline_run():
    d = data_of(DASH / "index.html")
    assert d["headline"] == db.headline(HEAD, HEAD_COMMIT)


def test_revenue_view_has_the_three_year_mean_of_m1a():
    sync = pytest.importorskip("playwright.sync_api")
    with sync.sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("file://" + str(DASH / "index.html"))
        pg.evaluate("st.view=6;render()")
        assert "three-year mean" in pg.inner_text("#view") and pg.locator("#view svg path[stroke-dasharray='12 5']").count() == 1
        assert not errs
        b.close()


# ---- 242c: the All outputs tab ----
R4 = ROOT / "results" / "final-run" / "2026-12-02-run4" / "outputs.json"
R3 = ROOT / "results" / "final-run" / "2026-11-29-run3" / "outputs.json"


def _cells(path):
    return json.loads(path.read_text(encoding="utf-8"))["outputs"]


def _ckey(c):
    return json.dumps([c.get("schedule"), c["horizon"], c.get("line"), sorted((c.get("by") or {}).items())])


def _fields(o):
    return {"p10_mean_p90": ("p10", "mean", "p90"), "point_and_range": ("lo", "point", "hi"), "point": ("point",)}[o["summary"]]


def _norm(v):
    """a value as the page's data-v holds it (JS text) compared with the file's (Python), numbers by value"""
    try:
        return float(v)
    except (TypeError, ValueError):
        return str(v)


def _open_all(pg, oid, run="a"):
    pg.evaluate(f"st.view=VIEWS.indexOf('All outputs');AOS.id='{oid}';AOS.run='{run}';AOS.fl['{oid}']=aoDefault(AOO['{oid}']);render()")


def _clear_filters(pg, oid):
    pg.evaluate(f"(()=>{{for(const k in AOS.fl['{oid}'])AOS.fl['{oid}'][k]='*';aoDetail($('aod'))}})()")


def test_all_outputs_page_lists_every_id_with_the_files_cell_counts():
    d = data_of(DASH / "index.html")["allout"]
    f = _cells(R4)
    assert len(f) == len(d["outputs"]) == 47
    assert {o["id"]: o["n"][0] for o in d["outputs"]} == {k: len(v["cells"]) for k, v in f.items()}
    assert sum(o["n"][0] for o in d["outputs"]) == d["runs"][0]["n_cells"]
    assert d["runs"][0]["sha256"] and d["runs"][0]["failed"] and not d["runs"][1]["failed"]


def test_all_outputs_every_id_opens_and_shows_the_file_count_and_the_banner_only_for_run4():
    sync = pytest.importorskip("playwright.sync_api")
    f = _cells(R4)
    with sync.sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1300, "height": 900})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.goto("file://" + str(DASH / "index.html"))
        _open_all(pg, "O1")
        assert pg.locator(".aoi").count() == 47
        assert pg.locator('.ban[data-run="run 4"]').count() == 1 and pg.locator('.ban[data-run="run 3"]').count() == 0
        for oid, o in f.items():
            _open_all(pg, oid)
            _clear_filters(pg, oid)
            assert pg.locator("#aod h3").first.inner_text().startswith(oid)
            if o["cells"]:
                assert f"of {len(o['cells'])} cells" in pg.inner_text("#aocount")
                assert pg.locator("#aod tr:not(.fr) td").count() >= 1
            else:
                assert "holds no cells" in pg.inner_text("#aod")
        assert not errs
        b.close()


@pytest.mark.parametrize("oid,dim", [("O2", "wealth_band"), ("O1", "horizon"), ("O1", "schedule")])
def test_all_outputs_filters_narrow_the_table_as_the_file_does(oid, dim):
    sync = pytest.importorskip("playwright.sync_api")
    cells = _cells(R4)[oid]["cells"]
    get = (lambda c: (c.get("by") or {}).get(dim)) if dim == "wealth_band" else (lambda c: c.get(dim))
    value = sorted({str(get(c)) for c in cells})[1]
    want = [c for c in cells if str(get(c)) == value]
    assert 0 < len(want) < len(cells)
    with sync.sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1300, "height": 900})
        pg.goto("file://" + str(DASH / "index.html"))
        _open_all(pg, oid)
        _clear_filters(pg, oid)
        pg.select_option(f"#aof-{dim}", value)
        assert f"showing {len(want)} of {len(cells)} cells" in pg.inner_text("#aocount")
        assert pg.locator("#aod tr:not(.fr) td[data-v][data-field='mean']").count() == len(want)
        shown = pg.eval_on_selector_all("#aod td[data-v][data-field='p10']", "es=>es.map(e=>e.dataset.v)")
        assert sorted(map(_norm, shown), key=str) == sorted((_norm(c["p10"]) for c in want), key=str)
        b.close()


@pytest.mark.parametrize("oid", ["O1", "O2", "O3"])
def test_all_outputs_run3_beside_run4_shows_the_same_cell_in_both(oid):
    sync = pytest.importorskip("playwright.sync_api")
    o4, o3 = _cells(R4)[oid], _cells(R3)[oid]
    m3 = {_ckey(c): c for c in o3["cells"]}
    both = [(c, m3[_ckey(c)]) for c in o4["cells"] if _ckey(c) in m3]
    assert both and o4["summary"] == o3["summary"]
    fl = _fields(o4)
    with sync.sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1300, "height": 900})
        pg.goto("file://" + str(DASH / "index.html"))
        _open_all(pg, oid, "ab")
        _clear_filters(pg, oid)
        assert f"showing {len(both)} of" in pg.inner_text("#aocount")
        for rk, idx in (("a", 0), ("b", 1)):
            for j, name in enumerate(fl):
                shown = pg.eval_on_selector_all(f"#aod td[data-run='{rk}'][data-field='{name}']", "es=>es.map(e=>e.dataset.v)")
                assert [_norm(x) for x in shown] == [_norm(p[idx][name]) for p in both]
        b.close()


def test_builder_fails_when_an_output_id_has_no_glossary_entry(tmp_path):
    gl = json.loads((DASH / "glossary.json").read_text(encoding="utf-8"))
    del gl["O2"]
    page = tmp_path / "p.html"
    shutil.copy(DASH / "index.html", page)
    d = data_of(DASH / "index.html")
    d["glossary"] = gl
    with pytest.raises(ValueError, match="O2"):
        db.write(page, d)

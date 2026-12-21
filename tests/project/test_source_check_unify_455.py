"""455r: the unified R11 and B09 tables keep the reader's counts and apply the O'Sullivan reclassification (OA-20261220-03 and -04)."""
import collections
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "project/tools"))
import source_check_unify as u  # noqa: E402


def test_r11_counts_are_the_corrected_ones():
    rows = u.r11()
    assert len(rows) == 35 and len({r["row"] for r in rows}) == 35
    c = collections.Counter(r["read"] for r in rows)
    assert c["found"] == 13 and c["not-found"] == 11 and c["ambiguous"] == 2
    assert c["not-opened"] + c["unreachable"] == 9


def test_b09_osullivan_is_unreachable_and_supersedes_the_first_note():
    rows = {r["row"]: r for r in u.b09()}
    assert len(rows) == 4
    o = rows["BIB-OSullivan1998"]
    assert o["read"] == "unreachable" and o["note_id"] == "OA-20261220-04" and o["supersedes"] == "OA-20261220-02"
    assert not any(r["read"] == "record-found" for r in rows.values())


def test_the_three_455r_cautions_are_applied():
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "project/tools"))
    import source_check_notes as n
    r = dict(batch="R11", read="found", note_id="OA-20261220-01", date_read="2026-12-20", where="w", quote="q", url="u")
    for rid in ("REG-I-T1b-ST1", "REG-I-T7e-ST3", "REG-I-T7f-ST7"):
        st, ev = n.apply_cautions(rid, "verified-by-reader", "x", r)
        assert st == "not-checked" and "other-page" in ev
    st, ev = n.apply_cautions("REG-I-D4g-S12", "mismatch", "x", r)
    assert st == "not-checked" and ev.startswith("unit-differs")
    st, ev = n.apply_cautions("REG-I-W4e-SW1", "verified-by-reader", "x", r)
    assert st == "verified-by-reader" and "7.4" in ev and ev.startswith("subgroup-only")
    assert n.apply_cautions("REG-I-W4e-SW1", "x", "y", dict(r, batch="R10")) == ("x", "y")


def test_ledger_rows_carry_the_cautions():
    import csv
    L = {x["id"]: x for x in csv.DictReader(open("research/source-check/ledger.csv"))}
    # R12 (462r) superseded the R11 other-page cautions: T1b-ST1 and T7f-ST7 were re-read on the right page (note -11),
    # T7e-ST3 is now not-found on the right page.
    assert L["REG-I-T1b-ST1"]["status"] == "not-checked" and "OA-20261220-11" in L["REG-I-T1b-ST1"]["evidence"]
    assert L["REG-I-T7f-ST7"]["status"] == "not-checked" and "lacks ['period']" in L["REG-I-T7f-ST7"]["evidence"]
    assert L["REG-I-T7e-ST3"]["status"] in ("source-not-found", "verified-by-reader") and "OA-20261220-08" in L["REG-I-T7e-ST3"]["evidence"]
    assert L["REG-I-D4g-S12"]["status"] == "not-checked" and "unit-differs" in L["REG-I-D4g-S12"]["evidence"]
    assert L["REG-I-W4e-SW1"]["status"] == "verified-by-reader" and "subgroup-only" in L["REG-I-W4e-SW1"]["evidence"]

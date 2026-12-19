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

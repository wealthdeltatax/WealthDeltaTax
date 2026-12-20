import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "project/tools"))
import source_check_notes as n  # noqa: E402

BASE = "id: OA-20261219-99\ntype: {t}\nin-reply-to: {i}\nsupersedes: {s}\nverified: unverified\nconfidence: high\n"
MSG = "project/inbox/to-openai/20261219-06-r06-correction.md"


def head(t="brief-deliverable", i="447", s="none"):
    return BASE.format(t=t, i=i, s=s)


def test_batch_note_with_447_or_452_passes():
    assert n.header_problem(head(i="447")) == ""
    assert n.header_problem(head(i="452")) == ""


def test_correction_replying_to_a_message_file_with_supersedes_passes():
    assert n.header_problem(head("brief-deliverable", MSG, "OA-20261219-07 (REG-I-M5q-S29 only)")) == ""
    assert n.header_problem(head("correction", "452", "OA-20261219-33 (URL fields only)")) == ""
    assert n.header_problem(head("source-check", "452")) == ""


def test_message_file_without_supersedes_or_unknown_target_fails():
    assert "supersedes" in n.header_problem(head("correction", MSG, "none"))
    assert "in-reply-to" in n.header_problem(head("correction", "448", "OA-20261219-07"))
    assert "in-reply-to" in n.header_problem(head("correction", "OA-20261220-01", "OA-20261220-02"))   # a note id that its supersedes does not name
    assert "in-reply-to" in n.header_problem(head("correction", "project/inbox/to-openai/nope.md", "OA-20261219-07"))


def test_type_verified_and_confidence_tests_are_unchanged():
    assert "type" in n.header_problem(head("memo"))
    assert "verified" in n.header_problem(head().replace("unverified", "verified"))
    assert "confidence" in n.header_problem(head().replace("confidence: high\n", ""))


def test_the_r06_correction_note_now_passes():
    assert n.note_header("OA-20261219-31") == ""


def test_455_shapes_pass():
    for i in ("455", "455r", "447r", "452r"):
        assert n.header_problem(head(i=i)) == ""                                    # reading brief, with or without the r
    assert n.header_problem(head("brief-deliverable", "OA-20261220-01", "OA-20261220-01")) == ""      # the id of the note the correction names
    assert "supersedes" in n.header_problem(head("brief-deliverable", "OA-20261220-01", "none"))
    assert "in-reply-to" in n.header_problem(head(i="456r"))


def test_the_455r_notes_that_supply_rows_pass():
    for k in ("01", "02", "04"):
        assert n.note_header(f"OA-20261220-{k}") == ""
    # -03 is a count correction (no row); it says "verified: read-only", which the unchanged verified test still rejects
    assert "verified" in n.note_header("OA-20261220-03")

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


def test_459_reading_brief_passes_with_or_without_the_r():
    assert n.header_problem(head(i="459")) == ""
    assert n.header_problem(head(i="459r")) == ""
    assert "in-reply-to" in n.header_problem(head(i="460r"))


def test_462r_reply_to_a_note_file_name_with_a_supersedes_that_begins_with_its_id_passes():
    # OA-20261220-11: in-reply-to is the file name of -08, supersedes begins with the id of -08 and names the rows it corrects
    irt = "OA-20261220-08-source-read-r12-a.md"
    sup = "OA-20261220-08 for the count and rows REG-I-T1b-ST1 and REG-I-T7f-ST7 only"
    assert n.header_problem(head("correction", irt, sup)) == ""
    assert n.header_problem(head("correction", "OA-20261220-08", sup)) == ""                    # the bare id still passes (455r)
    assert n.note_header("OA-20261220-11") == ""                                                # the real note


def test_462r_note_reply_rejects_what_the_rule_does_not_name():
    irt = "OA-20261220-08-source-read-r12-a.md"
    assert "supersedes" in n.header_problem(head("correction", irt, "none"))                    # no supersedes
    assert "in-reply-to" in n.header_problem(head("correction", irt, "OA-20261220-09"))         # supersedes names another note
    assert "existing note" in n.header_problem(head("correction", "OA-20261220-99-nope.md", "OA-20261220-99"))   # an id with no note file
    assert "in-reply-to" in n.header_problem(head("correction", "notes/OA-20261220-08-x.md", "OA-20261220-08"))  # not an id or a to-openai path


def test_462r_supersedes_must_begin_with_an_existing_note_id():
    assert "existing note" in n.header_problem(head("correction", "OA-20261220-99", "OA-20261220-99 for rows"))
    assert "supersedes" in n.header_problem(head("correction", "OA-20261220-08-source-read-r12-a.md", "for the count, see OA-20261220-08"))


def test_462r_real_r12_notes_pass_their_header_test():
    for k in ("08", "09", "10"):
        assert n.note_header(f"OA-20261220-{k}") == ""

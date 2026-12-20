"""458r invariants: every open row has one class and a route; labels are in the vocabulary."""
import csv, pathlib, re

R = pathlib.Path(__file__).resolve().parents[2]
OUT = R / "results/416r-source-check"


def rows(p):
    return list(csv.DictReader(open(p, newline="", encoding="utf-8")))


def test_every_open_row_classified():
    led = rows(R / "research/source-check/ledger.csv")
    op = {r["id"] for r in led if r["status"] in ("mismatch", "judgement", "not-checked", "source-not-found", "source-unreachable")}
    cl = rows(OUT / "classification-458r.csv")
    assert len(cl) == len(op) == len({c["id"] for c in cl})
    assert {c["id"] for c in cl} == op
    for c in cl:
        assert c["cls"] and c["route"] and c["proposed_ruling"] and c["confidence"] in ("high", "medium", "low")


def test_labels_in_vocabulary_and_on_ledger():
    vocab = {"source-absent", "retrieval-failed", "extraction-failed", "item-absent", "found-not-supportive", "judgement", "derived"}
    led = {r["id"]: r for r in rows(R / "research/source-check/ledger.csv")}
    n = 0
    for c in rows(OUT / "classification-458r.csv"):
        if c["status_now"] in ("not-checked", "source-not-found", "source-unreachable"):
            assert c["retrieval_label"] in vocab
            m = re.match(r"\[([a-z-]+)\] tried: ", led[c["id"]]["evidence"])
            assert m and m.group(1) == c["retrieval_label"]
            n += 1
        else:
            assert c["retrieval_label"] == ""
    assert n == 89


def test_apply_table_is_strict_and_author_list_is_clean():
    cl = {c["id"]: c for c in rows(OUT / "classification-458r.csv")}
    for a in rows(OUT / "apply-without-author-458r.csv"):
        c = cl[a["id"]]
        assert c["cls"] in ("locator-error", "rounding") and c["confidence"] == "high" and c["route"] == "460r"
    for c in cl.values():
        if c["route"] == "454r":
            assert c["cls"] in ("definition-or-vintage", "substantive")


def test_bib_table_has_45_keys_and_two_verdicts():
    b = rows(OUT / "bib-identity-fit-458r.csv")
    assert len(b) == 45
    assert all(x["identity_verdict"] and x["claim_fit_verdict"] for x in b)
    assert sum(1 for x in b if x["in_the_nine"]) == 9

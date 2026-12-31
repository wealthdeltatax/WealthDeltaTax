"""458r invariants: every open row has one class and a route; labels are in the vocabulary."""
import csv, pathlib, re

R = pathlib.Path(__file__).resolve().parents[2]
OUT = R / "results/416r-source-check"


def later(evidence):
    """530c: the row was written by a brief after 458r (its evidence starts with that brief's tag, e.g. [460r])."""
    m = re.match(r"\[(\d{3})[a-z]\]", evidence)
    return bool(m) and int(m.group(1)) > 458


def rows(p):
    return list(csv.DictReader(open(p, newline="", encoding="utf-8")))


def test_every_open_row_classified():
    led = rows(R / "research/source-check/ledger.csv")
    op = {r["id"] for r in led if r["status"] in ("mismatch", "judgement", "not-checked", "source-not-found", "source-unreachable")}
    cl = rows(OUT / "classification-462r.csv")
    ids = {c["id"] for c in cl}
    assert len(cl) == len(ids)
    for r in led:                                          # nothing new is open that 462r did not classify, except a row 460r renamed
        if r["id"] in op - ids:
            assert later(r["evidence"]), r["id"]
    for r in led:                                          # 460r resolved some of the classified rows; each carries its tag
        if r["id"] in ids - op:
            assert later(r["evidence"]) or r["type"] == "paper-citation", r["id"]   # paper rows: 460r's FAL/GOVA mapping fix
    for c in cl:
        assert c["cls"] and c["route"] and c["proposed_ruling"] and c["confidence"] in ("high", "medium", "low")


def test_labels_in_vocabulary_and_on_ledger():
    vocab = {"source-absent", "retrieval-failed", "extraction-failed", "item-absent", "found-not-supportive", "judgement", "derived"}
    led = {r["id"]: r for r in rows(R / "research/source-check/ledger.csv")}
    n = 0
    for c in rows(OUT / "classification-462r.csv"):
        if c["status_now"] in ("not-checked", "source-not-found", "source-unreachable"):
            assert c["retrieval_label"] in vocab
            if c["id"] not in led or later(led[c["id"]]["evidence"]) or led[c["id"]]["status"] not in ("not-checked", "source-not-found", "source-unreachable"):   # re-read or re-mapped in 460r: the label no longer applies
                continue
            m = re.match(r"\[([a-z-]+)\] tried: ", led[c["id"]]["evidence"])
            assert m and m.group(1) == c["retrieval_label"]
            n += 1
        else:
            assert c["retrieval_label"] == ""
    assert n == sum(1 for r in led.values() if r["status"] in ("not-checked", "source-not-found", "source-unreachable") and not later(r["evidence"]))


def test_apply_table_is_strict_and_author_list_is_clean():
    cl = {c["id"]: c for c in rows(OUT / "classification-462r.csv")}
    ap = rows(OUT / "apply-without-author-458r.csv")
    assert {a["part"] for a in ap} == {"458r", "462r"}
    for a in ap:
        c = cl[a["id"]]
        assert c["cls"] in ("locator-error", "rounding") and c["confidence"] == "high" and c["route"] == "460r"
    for c in cl.values():
        assert c["route"] != "459r" and c["route"] != "454r"  # 454r is ruled (rulings-454r.md); 459r is settled by 462r
        if c["disposition"] == "ruled-454r":
            assert c["cls"] in ("definition-or-vintage", "substantive")


def test_bib_table_has_45_keys_and_two_verdicts():
    b = rows(OUT / "bib-identity-fit-458r.csv")
    assert len(b) == 45
    assert all(x["identity_verdict"] and x["claim_fit_verdict"] for x in b)
    assert sum(1 for x in b if x["in_the_nine"]) == 9


def test_462r_no_route_459r_and_bib_corrections():
    cl = rows(OUT / "classification-462r.csv")
    assert not [c for c in cl if c["route"] == "459r"]
    assert sum(1 for c in cl if c["disposition"] == "ruled-454r") == 23
    bc = rows(OUT / "bib-corrections-462r.csv")
    assert len(bc) == 8 and all(b["held"] and b["found"] and b["record_url"] for b in bc)
    ap = [a["id"] for a in rows(OUT / "apply-without-author-458r.csv") if a["part"] == "462r"]
    assert sorted(ap) == sorted(b["key"] for b in bc)

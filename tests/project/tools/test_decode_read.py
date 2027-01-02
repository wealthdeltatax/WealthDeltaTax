"""Brief 291c: project/tools/decode_read.py on a fixture log shaped like `gh run view --log` of a study run (print step of study-reusable.yml)."""
import base64
import gzip
import hashlib
import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
TOOL = ROOT / "project" / "tools" / "decode_read.py"
FIXTURE = Path(__file__).parent / "fixtures" / "decode_read_study.log"
spec = importlib.util.spec_from_file_location("decode_read", TOOL)
dr = importlib.util.module_from_spec(spec)
sys.modules["decode_read"] = dr
spec.loader.exec_module(dr)

TABLES = ("# print selftest (291c)\n\n| item | value |\n|---|---|\n| small.csv rows | 5 |\n"
          "| big.bin bytes | 205000 |\n| sign test | −1.5 |\n").encode()
CSV = b"n,square,half\n1,1,0.5\n2,4,1.0\n3,9,1.5\n4,16,2.0\n5,25,2.5\n"
BLOB_SHA = "cfc47da97071cc0be465a8e9631c003291dbe76a4cca6f89c48f9a7ede7fa624"    # 700 bytes, five base64 lines in the fixture


def decode(log_path, out):
    return dr.main([str(log_path), str(out)])


def test_the_fixture_decodes_to_the_printed_files(tmp_path, capsys):
    assert decode(FIXTURE, tmp_path / "out") == 0
    out = tmp_path / "out"
    assert sorted(p.name for p in out.iterdir()) == ["blob.bin", "small.csv", "tables.md"]   # the echoed script text opened no block
    assert (out / "tables.md").read_bytes() == TABLES
    assert (out / "small.csv").read_bytes() == CSV
    assert hashlib.sha256((out / "blob.bin").read_bytes()).hexdigest() == BLOB_SHA
    text = capsys.readouterr().out
    assert "note print: big.bin skipped" in text                       # the oversize file is named, never decoded
    assert text.count("OK ") == 3 and "UNVERIFIED" not in text


def test_a_wrong_printed_sha256_fails_and_the_file_is_not_written(tmp_path):
    log = FIXTURE.read_text(encoding="utf-8")
    good = hashlib.sha256(CSV).hexdigest()
    bad = tmp_path / "bad.log"
    bad.write_text(log.replace(good, "0" * 64), encoding="utf-8")
    assert decode(bad, tmp_path / "out") == 1
    assert not (tmp_path / "out" / "small.csv").exists()
    assert (tmp_path / "out" / "tables.md").read_bytes() == TABLES      # the other files are still written


def test_a_corrupted_payload_fails(tmp_path):
    lines = FIXTURE.read_text(encoding="utf-8").split("\n")
    i = next(n for n, line in enumerate(lines) if "FILE-BEGIN blob.bin" in line) + 2           # the second payload line
    head, payload = lines[i][:-200], lines[i][-200:]
    lines[i] = head + ("B" if payload[40] != "B" else "C").join([payload[:40], payload[41:]])
    bad = tmp_path / "bad.log"
    bad.write_text("\n".join(lines), encoding="utf-8")
    assert decode(bad, tmp_path / "out") == 1
    assert not (tmp_path / "out" / "blob.bin").exists()


def test_a_log_cut_inside_a_block_fails(tmp_path):
    lines = FIXTURE.read_text(encoding="utf-8").split("\n")
    i = next(n for n, line in enumerate(lines) if "FILE-BEGIN blob.bin" in line)
    cut = tmp_path / "cut.log"
    cut.write_text("\n".join(lines[:i + 3]), encoding="utf-8")
    assert decode(cut, tmp_path / "out") == 1
    assert not (tmp_path / "out" / "blob.bin").exists()


def test_a_log_without_markers_fails(tmp_path):
    log = tmp_path / "plain.log"
    log.write_text("study 291c\tThe study\t2026-12-06T07:41:00.0000000Z nothing printed\n", encoding="utf-8")
    assert decode(log, tmp_path / "out") == 1


def test_a_file_name_that_is_a_path_is_refused(tmp_path):
    data = b"x\n"
    payload = base64.b64encode(gzip.compress(data)).decode()
    log = tmp_path / "evil.log"
    log.write_text(f"=====FILE-BEGIN ../evil.txt =====\n{payload}\n=====FILE-END ../evil.txt =====\n"
                   f"{hashlib.sha256(data).hexdigest()}  ../evil.txt\n", encoding="utf-8")
    out = tmp_path / "sub" / "out"
    assert decode(log, out) == 1
    assert not (tmp_path / "sub" / "evil.txt").exists() and not (out / "evil.txt").exists()


def test_a_read_run_log_with_no_final_newline_and_a_glued_end_marker(tmp_path):
    """read-reusable.yml prints `cat tables.md` then the end marker: a file with no final newline glues them."""
    table = b"| a | b |\n|---|---|\n| 1 | 2 |"
    sha = hashlib.sha256(table).hexdigest()
    ts = "read 291c\tPrint tables.md and the files\t2026-12-06T08:00:00.0000000Z "
    log = tmp_path / "read.log"
    log.write_text(f"read 291c\tDownload the artifact\t2026-12-06T07:59:00.0000000Z {sha}  art/tables.md\n"
                   f"{ts}=====TABLES-BEGIN=====\n{ts}| a | b |\n{ts}|---|---|\n{ts}| 1 | 2 |=====TABLES-END=====\n", encoding="utf-8")
    assert decode(log, tmp_path / "out") == 0
    assert (tmp_path / "out" / "tables.md").read_bytes() == table


def test_the_command_line_runs_isolated(tmp_path):
    r = subprocess.run([sys.executable, "-I", str(TOOL), str(FIXTURE), str(tmp_path / "out")], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert (tmp_path / "out" / "small.csv").read_bytes() == CSV


def _job_lines(job, name, data):
    gz = base64.b64encode(gzip.compress(data)).decode()
    ts = "2026-12-12T10:00:00.0000000Z "
    return [f"{job}\tprint\t{ts}{hashlib.sha256(data).hexdigest()}  out/{name}",
            f"{job}\tprint\t{ts}=====FILE-BEGIN {name} =====", f"{job}\tprint\t{ts}{gz}", f"{job}\tprint\t{ts}=====FILE-END {name} ====="]


def test_a_two_job_log_decodes_per_job_with_every_sha_matching(tmp_path, capsys):
    """387c: two jobs print a file of the same name; each is checked against its own sha256 and written to its own folder."""
    a, b = b"x,1\n", b"x,2\nmore\n"
    log = tmp_path / "two.log"
    log.write_text("\n".join(_job_lines("point (up) / study 342c", "sel.csv", a) + _job_lines("point (adverse) / study 342c", "sel.csv", b)), encoding="utf-8")
    assert decode(log, tmp_path / "out") == 0
    assert (tmp_path / "out" / "point_up_study_342c" / "sel.csv").read_bytes() == a
    assert (tmp_path / "out" / "point_adverse_study_342c" / "sel.csv").read_bytes() == b
    assert capsys.readouterr().out.count("OK ") == 2


def test_a_two_job_log_still_fails_on_a_wrong_sha(tmp_path):
    a, b = b"x,1\n", b"x,2\n"
    lines = _job_lines("j1", "f.csv", a) + _job_lines("j2", "f.csv", b)
    lines[4] = lines[4].replace(hashlib.sha256(b).hexdigest(), "0" * 64)
    log = tmp_path / "two.log"
    log.write_text("\n".join(lines), encoding="utf-8")
    assert decode(log, tmp_path / "out") == 1
    assert (tmp_path / "out" / "j1" / "f.csv").exists() and not (tmp_path / "out" / "j2" / "f.csv").exists()


def test_the_headline_driver_prints_a_peak_memory_line():
    """387c: job() ends with `peak N MB` from ru_maxrss (a fresh process per job, so a per-job peak)."""
    import ast
    src = (ROOT / "results" / "292c-headline" / "run.py").read_text(encoding="utf-8")
    fn = next(n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == "peak_mem")
    ns = {}
    exec(compile(ast.Module([fn], []), "run.py", "exec"), ns)
    line = ns["peak_mem"]()
    assert line.startswith("peak ") and line.endswith(" MB") and int(line.split()[1]) > 0
    assert "peak_mem()" in src.split("def job(item):")[1].split("def ", 1)[0]


def test_a_byte_order_mark_anywhere_in_a_line_is_dropped(tmp_path):
    """473c friction: three chunk lines carried a mark that the decoder rejected as not base64."""
    lines = FIXTURE.read_bytes().split(b"\n")
    bom = b"\xef\xbb\xbf"
    out = []
    for i, ln in enumerate(lines):
        if ln.strip() and i % 7 == 3:
            m = dr.PREFIX.match(ln)
            k = m.end() if m else 0
            ln = bom + ln if i % 2 else ln[:k] + bom + ln[k:k + 4] + bom + ln[k + 4:]
        out.append(ln)
    log = tmp_path / "bom.log"
    log.write_bytes(b"\n".join(out))
    assert decode(log, tmp_path / "out") == 0
    assert (tmp_path / "out" / "small.csv").read_bytes() == CSV


def test_530c_a_read_run_of_a_file_in_a_folder_is_checked_and_written_under_it(tmp_path):
    files = {"legs/a.csv": b"x\n1\n", "other/a.csv": b"x\n2\n"}            # one base name, two folders: each takes its own sha256
    log = tmp_path / "read.log"
    log.write_text("".join(f"{hashlib.sha256(d).hexdigest()}  art/{n}\n" for n, d in files.items())
                   + "".join(f"=====FILE-BEGIN {n} =====\n{base64.b64encode(gzip.compress(d)).decode()}\n=====FILE-END {n} =====\n" for n, d in files.items()), encoding="utf-8")
    assert decode(log, tmp_path / "out") == 0
    assert all((tmp_path / "out" / n).read_bytes() == d for n, d in files.items())

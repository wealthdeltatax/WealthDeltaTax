"""
decode_read.py: decode the files a run printed in its log (brief 291c).

    gh run view <id> --log > run.log
    python -I project/tools/decode_read.py run.log OUTDIR        (LOG "-" reads stdin)

The log is the study run's (print step of study-reusable.yml) or a read run's (read.yml). It holds
`=====TABLES-BEGIN=====` ... `=====TABLES-END=====` (tables.md as plain text) and
`=====FILE-BEGIN <name> =====` ... `=====FILE-END <name> =====` (gzip, base64), plus sha256sum lines.
Every marked file is written to OUTDIR (tables.md included) after its printed sha256 matches the decoded bytes;
a mismatch, a bad block or no file at all exits 1 and writes nothing for that file. A file with no printed sha256
is written and marked UNVERIFIED. Lines of the form `print: <name> skipped ...` (oversize files) are echoed as notes.
Only a line that is exactly a marker opens a block, so the script text the log echoes is never mistaken for one.
Standard library only; reads text, runs no model, study or test.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import re
import sys
import zlib
from pathlib import Path

BOM = b"\xef\xbb\xbf"
PREFIX = re.compile(rb"^(?:[^\t]*\t[^\t]*\t)?\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?Z ?")   # `gh run view --log`, or the zipped log
T_BEGIN, T_END = b"=====TABLES-BEGIN=====", b"=====TABLES-END====="
F_BEGIN = re.compile(rb"^=====FILE-BEGIN (.+?) =====$")
SHA = re.compile(rb"^([0-9a-f]{64}) [ *](.+)$")
NAME = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")        # a plain file name: the log is untrusted, no path leaves OUTDIR
MAX_BYTES = 64 * 1024 * 1024                              # decompressed size limit per file


def content(raw: bytes) -> bytes:
    line = raw.rstrip(b"\r")
    m = PREFIX.match(line)
    line = line[m.end():] if m else line
    return line[len(BOM):] if line.startswith(BOM) else line


def parse(log: bytes):
    """Return (blocks, shas, notes, errors): blocks are (name, kind, payload); kind is 'tables' or 'file'."""
    blocks, shas, notes, errors = [], {}, [], []
    cur = None                                            # [name, kind, lines, glued]
    for raw in log.split(b"\n"):
        line = content(raw)
        if cur is None:
            m = F_BEGIN.match(line)
            if line == T_BEGIN:
                cur = ["tables.md", "tables", [], b""]
            elif m:
                cur = [m.group(1).decode("utf-8", "replace"), "file", [], b""]
            else:
                s = SHA.match(line)
                if s:
                    shas[Path(s.group(2).decode("utf-8", "replace")).name] = s.group(1).decode()
                elif line.startswith(b"print: ") and b" skipped" in line:
                    notes.append(line.decode("utf-8", "replace"))
            continue
        name, kind, lines, _ = cur
        if kind == "tables":
            if T_END in line:                             # a file with no final newline glues the marker to its last line
                head = line.split(T_END)[0]
                blocks.append((name, kind, (lines, head)))
                cur = None
            else:
                lines.append(line)
        else:
            if line == b"=====FILE-END " + name.encode() + b" =====":
                blocks.append((name, kind, b"".join(lines)))
                cur = None
            elif F_BEGIN.match(line) or line == T_BEGIN:
                errors.append(f"{name}: block not closed before the next marker")
                cur = None
            else:
                lines.append(line.strip())
    if cur is not None:
        errors.append(f"{cur[0]}: block never closed (log cut off?)")
    return blocks, shas, notes, errors


def decode(name: str, kind: str, payload, sha: str | None) -> bytes:
    if kind == "tables":
        lines, head = payload
        body = b"\n".join(lines + ([head] if head else []))
        cands = [body + b"\n", body] if not head else [body, body + b"\n"]
        if sha:
            for c in cands:
                if hashlib.sha256(c).hexdigest() == sha:
                    return c
            raise ValueError(f"sha256 {sha[:12]} does not match the printed text")
        return cands[0]
    raw = base64.b64decode(payload, validate=True)
    d = zlib.decompressobj(wbits=31)
    data = d.decompress(raw, MAX_BYTES)
    if d.unconsumed_tail or not d.eof:
        raise ValueError("gzip data cut off or larger than the limit")
    if sha and hashlib.sha256(data).hexdigest() != sha:
        raise ValueError(f"sha256 {sha[:12]} does not match the decoded bytes ({hashlib.sha256(data).hexdigest()[:12]})")
    return data


def run(log: bytes, outdir: Path) -> int:
    blocks, shas, notes, errors = parse(log)
    bad = len(errors)
    for e in errors:
        print(f"FAIL {e}", file=sys.stderr)
    for n in notes:
        print(f"note {n}")
    if not blocks and not errors:
        print("FAIL no marked file in the log (was the run read with print: or read.yml?)", file=sys.stderr)
        return 1
    for name, kind, payload in blocks:
        try:
            if not NAME.match(name) or ".." in name:
                raise ValueError("not a plain file name")
            sha = shas.get(name)
            data = decode(name, kind, payload, sha)
        except (ValueError, zlib.error) as e:             # binascii.Error is a ValueError
            print(f"FAIL {name}: {e}", file=sys.stderr)
            bad += 1
            continue
        outdir.mkdir(parents=True, exist_ok=True)
        (outdir / name).write_bytes(data)
        status = "OK        " if sha else "UNVERIFIED"
        print(f"{status} {name}  {len(data)} bytes  sha256 {hashlib.sha256(data).hexdigest()}")
    return 1 if bad else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("log", help="log file of the run, or - for stdin")
    ap.add_argument("outdir", type=Path)
    a = ap.parse_args(argv)
    log = sys.stdin.buffer.read() if a.log == "-" else Path(a.log).read_bytes()
    return run(log, a.outdir)


if __name__ == "__main__":
    sys.exit(main())

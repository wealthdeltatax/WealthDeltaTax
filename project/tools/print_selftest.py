"""
print_selftest.py: the driver of .github/workflows/print-selftest.yml (brief 291c). Writes a small deterministic output
folder so the print step of study-reusable.yml can be read back with decode_read.py:

    python -I project/tools/print_selftest.py --out out [--fail]

Writes tables.md (non-ASCII on purpose), small.csv, and big.bin of 205,000 bytes: just over the 200 KB default of
`print_max_kb`, so the print step must skip it with one line. With --fail the files are written first, then the
driver exits 1: the run must end failure, still upload run.log and still print the files.
Standard library only; no model, no study.
"""
import argparse
import random
import sys
from pathlib import Path

BIG_BYTES = 205_000


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--fail", action="store_true", help="exit 1 after writing the files")
    args = ap.parse_args(argv)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "tables.md").write_text(
        "# print selftest (291c)\n\n| item | value |\n|---|---|\n| small.csv rows | 5 |\n"
        f"| big.bin bytes | {BIG_BYTES} |\n| sign test | −1.5 |\n",
        encoding="utf-8",
    )
    rows = ["n,square,half"] + [f"{n},{n * n},{n / 2}" for n in range(1, 6)]
    (args.out / "small.csv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    (args.out / "big.bin").write_bytes(random.Random(291).randbytes(BIG_BYTES))   # incompressible, fixed seed
    print(f"print_selftest: wrote tables.md, small.csv, big.bin ({BIG_BYTES} bytes) to {args.out}")
    if args.fail:
        print("print_selftest: failing on purpose (exit 1)", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

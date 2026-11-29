"""
run_suites.py: run each test suite in its own pytest process (brief 077c).

    python model/tools/run_suites.py [SUITE ...] [--list] [--root DIR]

The conftests of the suites clash in one pytest session, so each suite runs as
`python -m pytest tests/<dir> -q` in its own subprocess. Suites (brief 211c): every
folder under tests/ that holds tests. A tests/<group> with no conftest.py of its own but
with conftests below it (model, website) is split into its sub-folders; any other
tests/<dir> (project) is one suite. data, gate, cards, model_v3 and hooks come first.
--list prints one suite a line, with the expected run time where the repo records one.
All selected suites run even after a failure; a table shows the command, exit status
and last output line, and a failed suite lists its first failing tests. Exit 1 if any
suite failed, 2 for an unknown suite name. Expectations are never changed or combined.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
NAMED = ("data", "gate", "cards", "model_v3", "hooks")
RUN_TIMES = {   # only figures the repo records (project/agents/agent-code.md, "Running tests"); never an estimate
    "tests/project": "4 s",
    "tests/model/model_v3": "hours (whole suite)",
    "tests/model/gate": "hours (one test runs accept.sh whole)",
}
SHOW_FAILED = 5


def test_files(d: Path) -> list[Path]:
    return sorted({p for pat in ("test_*.py", "*_test.py") for p in d.rglob(pat)})


def discover(root: Path) -> dict[str, list[Path]]:
    """{suite name: the paths its pytest process is given}, named suites first, then by name."""
    tests = root / "tests"
    if not tests.is_dir():
        return {}
    found: list[tuple[Path, list[Path]]] = []
    for d in sorted(p for p in tests.iterdir() if p.is_dir()):
        if not test_files(d):
            continue
        if (d / "conftest.py").is_file() or not any(d.rglob("conftest.py")):
            found.append((d, [d]))
            continue
        found += [(s, [s]) for s in sorted(d.iterdir()) if s.is_dir() and test_files(s)]   # tests/<group>/<suite>
        own = [p for p in test_files(d) if p.parent == d]
        if own:
            found.append((d, own))
    suites: dict[str, list[Path]] = {}
    for d, paths in found:
        name = d.name if d.name not in suites else d.relative_to(tests).as_posix()   # two folders of one name: both stay listed
        suites[name] = paths
    return {n: suites[n] for n in sorted(suites, key=lambda n: (NAMED.index(n) if n in NAMED else len(NAMED), n))}


def run_suite(root: Path, name: str, paths: list[Path]) -> dict:
    rel = [p.relative_to(root).as_posix() for p in paths]
    cmd = [sys.executable, "-m", "pytest", *rel, "-q"]
    proc = subprocess.run(cmd, cwd=root, capture_output=True, text=True)
    lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
    failed = [ln.split(" ")[1] for ln in lines if ln.startswith(("FAILED ", "ERROR ")) and len(ln.split(" ")) > 1]
    return {
        "name": name, "cmd": " ".join(["python", "-m", "pytest", *rel, "-q"]),
        "code": proc.returncode, "last": lines[-1] if lines else "(no output)", "failed": failed,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("suites", nargs="*", help="suite names (default: all)")
    ap.add_argument("--list", action="store_true", help="print the suites and exit")
    ap.add_argument("--root", type=Path, default=ROOT)
    args = ap.parse_args(argv)
    available = discover(args.root)
    if args.list:
        width = max((len(n) for n in available), default=0)
        for name, paths in available.items():
            took = RUN_TIMES.get(paths[0].relative_to(args.root).as_posix())
            print(f"{name:<{width}}  {took}" if took else name)
        return 0
    unknown = [s for s in args.suites if s not in available]
    if unknown:
        print(f"run_suites: unknown suite(s) {', '.join(unknown)}; available: {', '.join(available)}", file=sys.stderr)
        return 2
    results = [run_suite(args.root, n, available[n]) for n in (args.suites or available)]
    width = max((len(r["name"]) for r in results), default=5)
    print(f"{'suite':<{width}}  exit  result  (command)")
    for r in results:
        print(f"{r['name']:<{width}}  {r['code']:>4}  {r['last']}  ({r['cmd']})")
    for r in results:
        if r["code"]:
            shown = r["failed"][:SHOW_FAILED]
            more = f" (+{len(r['failed']) - SHOW_FAILED} more)" if len(r["failed"]) > SHOW_FAILED else ""
            print(f"FAILED suite {r['name']}: {', '.join(shown) or 'no test names in the output'}{more}")
    bad = [r["name"] for r in results if r["code"]]
    print(f"{len(results) - len(bad)} of {len(results)} suites passed" + (f"; failed: {', '.join(bad)}" if bad else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

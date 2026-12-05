"""Brief 276c: the model's `retirement_order` option against 266c's driver on 50 household paths (default equals 266c's `par`, 'share' equals `S-asc`, 'pounds' equals `M-asc`).
The driver runs in its own process: loading the study patches the runner."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def test_the_option_reproduces_266c_on_50_paths():
    r = subprocess.run([sys.executable, '-I', 'tests/model/model_v3/repro_266c.py', '--paths', '50'], cwd=ROOT, capture_output=True, text=True)
    assert r.returncode == 0 and 'all checks hold' in r.stdout, r.stdout[-3000:] + r.stderr[-3000:]

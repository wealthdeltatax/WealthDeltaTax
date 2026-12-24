"""441c: the death-phases driver's grid and the tables read a runs file. Runs no model cell."""
import csv, json, os, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
D = os.path.join(ROOT, 'results/140c-death-phases')


def test_grid_counts():
    j = json.loads(subprocess.run([sys.executable, '-I', os.path.join(D, 'run.py'), '--list'], check=True, capture_output=True, text=True, cwd=ROOT).stdout)
    assert j['runs'] == 48 and j['part0'] == 12 and j['part1'] == 24 and j['part2'] == 12 and j['phases'] == [6, 10, 15, 30]


def test_tables_read_runs(tmp_path):
    keys = ['phases', 'situation', 'pace', 'seed', 'fail_pct', 'six_p50', 'nine_p50']
    with open(tmp_path / 'runs.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        for n in (6, 10, 15, 30):
            for s in (1, 2):
                w.writerow(dict(phases=n, situation='a', pace=10.0, seed=s, fail_pct=1.0 + 0.1 * s, six_p50=40, nine_p50=100 + n))
    subprocess.run([sys.executable, '-I', os.path.join(D, 'tables.py'), str(tmp_path)], check=True, capture_output=True)
    t = (tmp_path / 'tables.md').read_text()
    assert '## Situation a, x 10' in t and '| nine median |' in t and '6 phases' in t

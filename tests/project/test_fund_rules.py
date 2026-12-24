"""436c: the fund-rules driver's grid is the one the brief names and every setting is legal in the model; the tables read a runs file. Runs no model cell."""
import csv, json, os, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
D = os.path.join(ROOT, 'results/436c-fund-rules')


def test_grid_counts():
    out = subprocess.run([sys.executable, '-I', os.path.join(D, 'run.py'), '--list'], check=True, capture_output=True, text=True, cwd=ROOT).stdout
    j = json.loads(out)
    assert j['settings'] == 25 and j['runs'] == 23 * 54 + 6 and j['paths'] == 1000 and j['years'] == 300


def test_every_setting_is_legal():
    sys.path.insert(0, os.path.join(ROOT, 'model'))
    from model_v3.core import architecture as ar, waterfall as wf
    src = open(os.path.join(D, 'run.py')).read()
    ns = {}
    head = src.split('CS = None')[0].split("A_ = ap.parse_args()")[1]
    exec(head.replace('(50, 120) if A_.smoke else (1000, 300)', '(1000, 300)'), ns)
    for name, lv, _ in ns['settings']():
        lv = dict(lv)
        if 'sustain_gate' in lv:
            lv['gate_return_pct'] = 3.5
        ar.setting(lv)
        wf.cap_setting(lv)


def test_tables_read_runs(tmp_path):
    keys = ['setting', 'situation', 'x', 'R', 'seed', 'paths', 'fund_gdp_p50_y50', 'fund_gdp_p50_y100', 'fund_gdp_p50_y200', 'fund_gdp_p50_y300', 'fund_base_pct_p50_y100', 'identity_gdp_p50_y100', 'gap_paths_pct_100', 'gap_paths_pct_300', 'six_median_by300', 'nine_median_by300',
            'six_never_pct_by300', 'nine_never_pct_by100', 'nine_never_pct_by200', 'nine_never_pct_by300']
    with open(tmp_path / 'runs.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        for s in (20261118, 20261125):
            w.writerow({k: 1 for k in keys} | dict(setting='uncapped', situation='a', x=34, R=4.74, seed=s, paths=1000, gap_paths_pct_300=2.0))
    subprocess.run([sys.executable, '-I', os.path.join(D, 'tables.py'), str(tmp_path)], check=True, capture_output=True)
    t = (tmp_path / 'tables.md').read_text()
    assert '## Situation a, x 34, fund return 4.74%' in t and '| uncapped |' in t and '2.0 (' in t

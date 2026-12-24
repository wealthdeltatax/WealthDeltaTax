"""435c: the study driver's grids are the brief's, and the tables script finds boundaries on a synthetic cells.csv (the boundary rule, the three viability tests, the ramp table)."""
import ast, csv, json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
DIR = ROOT / 'results' / '435c-carries-the-nine'


def consts():
    tree = ast.parse((DIR / 'run.py').read_text())
    return {t.targets[0].id: ast.literal_eval(t.value) for t in tree.body if isinstance(t, ast.Assign) and isinstance(t.targets[0], ast.Name) and t.targets[0].id in ('GROWTH', 'RVALS', 'RAMP', 'YEARS', 'XS', 'SITS')}


def test_the_grids_are_the_briefs():
    c = consts()
    assert c['RVALS'] == (0, 5, 10, 25, 50, 75) and c['RAMP'] == 20 and c['YEARS'] == (100, 200, 300) and c['XS'] == (10.0, 34.0, 70.0) and c['SITS'] == ('a', 'b')
    assert min(c['GROWTH']) == 0.5 and max(c['GROWTH']) == 6.0 and len(c['GROWTH']) == 8


def test_the_tables_find_the_boundaries(tmp_path):
    cols = ['kind', 'sit', 'x', 'W', 'ret', 'R', 'ramp', 'seed', 'fail_pct', 'fail100_pct', 'cond_y100_pct', 'cond_y200_pct', 'cond_y300_pct', 'cond_nofund_y100_pct', 'cond_nofund_y300_pct', 'T_y100', 'D_y100', 'L_y100', 'nine_p50', 'six_p50']
    rows = []
    for w in (0.5, 1.0, 2.0, 4.0):
        for s in (1, 2):
            ok = w >= 2.0
            rows.append(dict(kind='g', sit='a', x=10, W=w, ret=4.74, R=0, ramp=20, seed=s, fail_pct=0 if ok else 40, fail100_pct=0, cond_y100_pct=100 if w >= 1.0 else 50, cond_y200_pct=100 if ok else 10, cond_y300_pct=100 if ok else 10,
                             cond_nofund_y100_pct=100 if w >= 4.0 else 0, cond_nofund_y300_pct=100 if w >= 4.0 else 0, T_y100=w, D_y100=3, L_y100=500, nine_p50=100, six_p50=50))
    for Rv in (0, 25, 75):
        rows.append(dict(kind='r', sit='a', x=10, W='', ret=4.74, R=Rv, ramp=20, seed=1, fail_pct=0, fail100_pct=0, cond_y100_pct=100, cond_y200_pct=100, cond_y300_pct=100, cond_nofund_y100_pct=100 if Rv >= 25 else 0, cond_nofund_y300_pct=100 if Rv >= 25 else 0,
                         T_y100=5, D_y100=10 - Rv / 10, L_y100=500, nine_p50=100, six_p50=50))
    with open(tmp_path / 'cells.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    (tmp_path / 'meta.json').write_text(json.dumps(dict(paths=10, horizon=300, seeds=[1, 2], cells=len(rows), early_units=0, coarse=True, smoke=False, wall_s=1, failed=[], early_bad={}, early_ok=True)))
    r = subprocess.run([sys.executable, '-I', str(DIR / 'tables.py'), str(tmp_path)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    t = (tmp_path / 'tables.md').read_text()
    line = [x for x in t.splitlines() if x.startswith('| a | 10 | 4.74% |')][0].split('|')
    assert [c.strip() for c in line[4:11]] == ['2', 'all', '1', '2', '2', '4', '4']      # V1 any year 2, V1 by y100 all, V2 y100 1, y200 2, y300 2, V3 y100 4, y300 4
    rb = [x for x in t.splitlines() if x.startswith('| a | 10 | ') and x.count('|') == 7][0].split('|')
    assert [c.strip() for c in rb[3:7]] == ['all', 'all', '25', '25']                       # R*: V1 (any year and by y100) holds everywhere, V3 from 25

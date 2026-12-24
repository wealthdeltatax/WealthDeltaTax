"""423c: the drift study's table finds the first commit whose breach set moves, counts the flipped paths, and the driver refuses a ref that is not a plain commit name. Runs no model."""
import json, os, subprocess, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
D = os.path.join(ROOT, 'results/423c-return-size-drift')


def axes(p):
    return dict(paths_with_breach=p, severity={'under 5': 0.0, '5 to 10': 0.0, '10 to 20': p / 2, '20 or more': p / 2}, persistence={'1 to 9': 0.0, '10 to 49': 0.0, '50 to 99': 0.0, '100 or more': p},
                runway={'30 or more': 1 - p, '20 to 30': 0.0, '10 to 20': 0.0, '5 to 10': 0.0, 'under 5': p})


def row(sha, v, sit, paths, n=1000):
    return dict(sha=sha * 8, date='2026-12-14', subject=f'commit {sha}', variant=v, situation=sit, returncode=0, paths=n, axes=axes(len(paths) / n), breach_paths=paths, fund_pct_gdp={'100': [1.0, 1800.0, 9.0]}, patches_skipped=[])


def table(tmp_path, rows):
    (tmp_path / 'summary.json').write_text(json.dumps(rows))
    subprocess.run([sys.executable, '-I', os.path.join(D, 'tables.py'), str(tmp_path)], check=True, capture_output=True)
    return (tmp_path / 'tables.md').read_text()


def test_first_mover_and_flips(tmp_path):
    same = list(range(158))
    moved = list(range(151)) + [500, 501, 502, 503, 504, 505, 506][:0]            # 7 paths leave the set
    rows = [row(s, '401', 'a', p) for s, p in (('a', same), ('b', same), ('c', moved), ('d', moved))]
    t = table(tmp_path, rows)
    assert 'First row whose breach set differs from aaaaaaaa: **cccccccc** (parent in the list: bbbbbbbb)' in t
    assert '| cccccccc | 2026-12-14 | commit c | 15.1 | - | - | 1,800 | +0 / -7 |' in t
    assert '| dddddddd | 2026-12-14 | commit d | 15.1 | - | - | 1,800 | +0 / -0 |' in t
    assert '| breach | paths with breach | 15.8 | 15.8 | 15.1 |' in t


def test_no_mover_and_failed_cells_are_named(tmp_path):
    same = list(range(158))
    rows = [row('a', '401', 'a', same), row('b', '401', 'a', same), dict(sha='b' * 8, date='2026-12-14', subject='commit b', variant='413', situation='a', returncode=1)]
    t = table(tmp_path, rows)
    assert 'No commit in the list changes the breach set' in t
    assert '**Cells that failed:** bbbbbbbb 413 a' in t


def test_driver_refuses_a_ref_that_is_not_a_plain_name():
    r = subprocess.run([sys.executable, '-I', os.path.join(D, 'run.py'), '--refs', 'abc;rm', '--out', os.path.join(os.environ.get('TMPDIR', '/tmp'), 'drift423-never-made')], capture_output=True, text=True, cwd=ROOT)
    assert r.returncode != 0 and 'refused ref' in r.stderr


# the committed scan 2 data and the report (423c): the report's numbers are the data's
def _scan2():
    return json.load(open(os.path.join(D, 'summary-scan2.json')))


def _cell(sha, v, sit):
    return next(r for r in _scan2() if r['sha'].startswith(sha) and r['variant'] == v and r['situation'] == sit)


def test_scan2_base_reproduces_401c_and_389c_is_the_first_mover():
    assert not any(r.get('returncode') for r in _scan2())
    assert _cell('180d1f0b', '401', 'a')['axes']['paths_with_breach'] == 0.158 and _cell('180d1f0b', '401', 'b')['axes']['paths_with_breach'] == 0.006
    order = []
    for r in _scan2():
        if r['sha'] not in order:
            order.append(r['sha'])
    base = _cell(order[0][:8], '401', 'a')['breach_paths']
    first = next(s for s in order if _cell(s[:8], '401', 'a')['breach_paths'] != base)
    assert first.startswith('5100f443')
    before, after = _cell('f4e920d3', '401', 'a'), _cell('5100f443', '401', 'a')
    assert set(before['breach_paths']) - set(after['breach_paths']) == {136, 340, 345, 430, 625, 651, 875} and not set(after['breach_paths']) - set(before['breach_paths'])
    assert [_cell(s[:8], '401', 'a')['breach_paths'] for s in order[order.index(first):]] == [after['breach_paths']] * (len(order) - order.index(first))


def test_413_cell_equals_401_cell_at_every_commit():
    for r in _scan2():
        if r['variant'] == '413':
            assert r['breach_paths'] == _cell(r['sha'][:8], '401', 'a')['breach_paths']


def test_report_quotes_the_data():
    rep = open(os.path.join(D, 'report.md')).read()
    b, a = _cell('f4e920d3', '401', 'a'), _cell('5100f443', '401', 'a')
    for ax in ('severity', 'persistence', 'runway'):
        for k in b['axes'][ax]:
            assert f"{100 * b['axes'][ax][k]:.1f} | {100 * a['axes'][ax][k]:.1f} |" in rep, (ax, k)
    assert f"{100 * b['axes']['paths_with_breach']:.1f} | {100 * a['axes']['paths_with_breach']:.1f} |" in rep
    for need in ('5100f443', '180d1f0', '49545450900', '49631470742', 'intended'):
        assert need in rep

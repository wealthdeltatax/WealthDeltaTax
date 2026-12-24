"""405c: the Round 8 workbook comparer reads the held January 2025 workbooks, finds nothing against itself, and finds an edited cell."""
import importlib.util, os
import openpyxl
import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
spec = importlib.util.spec_from_file_location('r8compare', os.path.join(ROOT, 'results/405c-round8-correction/compare.py'))
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)


def books(total=None):
    return C.Book(C.BASE_TOTAL, C.BASE_FIN), C.Book(total or C.BASE_TOTAL, C.BASE_FIN)


def test_same_workbook_all_zero():
    res = C.run(*books())
    assert len(res) > 50
    assert all(not r['flagged'] for r in res)
    assert all(abs(r['change'] or 0) == 0 and abs(r['pct'] or 0) == 0 for r in res)


@pytest.mark.parametrize('rid,val,tol', [('I-D4a', 6.14, 0.01), ('I-W5a', 40.7, 0.05), ('I-W5e', 35.4, 0.05), ('I-D9e', 6.6, 0.05), ('I-T4d', 3181, 1), ('I-W6a1', 63.7, 0.1), ('I-W6a2', 95.2, 0.1), ('I-W6e2', 24.9, 0.1), ('I-W5b', 13.0, 0.1)])
def test_rows_reproduce_the_register(rid, val, tol):
    r = {x['id']: x for x in C.run(*books())}[rid]
    assert abs(r['before'] - val) <= tol


def test_edited_cell_is_found(tmp_path):
    wb = openpyxl.load_workbook(C.BASE_TOTAL)
    ws = wb['Table 2.2']
    col = C.Book(C.BASE_TOTAL).col('Table 2.2')
    ws.cell(13, col).value = ws.cell(13, col).value * 1.01              # top decile total wealth +1 percent
    p = tmp_path / 'edited.xlsx'; wb.save(p)
    res = {r['id']: r for r in C.run(*books(str(p)))}
    assert res['I-W5a']['flagged'] and res['I-W5a']['change'] > 0                     # 40.7 to about 40.95: +0.6 percent
    assert res['I-D9h']['change'] < 0 and res['I-D9h']['flagged']                     # the D10 financial share falls about 1 percent
    assert res['I-H4a']['flagged'] and res['I-H4a']['pct'] == pytest.approx(1.0)
    assert res['I-T4d']['change'] == 0 and res['I-D4a']['change'] == 0                # other cells untouched (Table 2.1 is reported separately)
    assert not res['I-D9a']['flagged']


def test_period_column_is_found_by_header(tmp_path):
    wb = openpyxl.load_workbook(C.BASE_TOTAL)
    ws = wb['Table 2.1']
    ws.insert_cols(12)                                                  # a later period appended does not move the April 2020 to March 2022 column
    ws.cell(3, 12).value = 'April 2022\nto\nMarch 2024'
    p = tmp_path / 'wider.xlsx'; wb.save(p)
    assert C.Book(str(p)).get('Table 2.1', 8) == 13568


def test_exposure_runs(capsys):
    C.exposure(0.1)
    assert '5.6557' in capsys.readouterr().out

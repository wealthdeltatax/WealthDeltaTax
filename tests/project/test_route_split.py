"""440c S2: the mixes, the job lists and the plan of results/440c-route-split/run.py. No model run."""
import importlib.util
import sys
from pathlib import Path

import pytest

_s = importlib.util.spec_from_file_location('route_split440', Path(__file__).resolve().parents[2] / 'results/440c-route-split/run.py')
RS = importlib.util.module_from_spec(_s)
_s.loader.exec_module(RS)


def test_every_mix_sums_to_one_and_the_register_mix_is_the_registers():
    for name in RS.ALL:
        s = RS.shares(name)
        assert abs(sum(s.values()) - 1) < 1e-12 and min(s.values()) >= 0, name
    r = RS.shares('register')
    assert [round(100 * r[k], 6) for k in 'ABCD'] == [50.0, 25.0, 8.0, 17.0]


def test_the_named_mixes_are_428c_s_table():
    want = dict(ons=(19.0, 46.4, 3.0, 31.6), business=(28.4, 39.9, 4.6, 27.1), business_little=(29.7, 60.3, 3.3, 6.7), business_all=(0.0, 0.0, 33.0, 67.0))
    for name, v in want.items():
        got = RS.shares(name)
        assert [round(100 * got[k], 1) for k in 'ABCD'] == list(v), name


def test_the_fungible_share_is_the_sum_of_a_and_c():
    for name, (f, _, _) in RS.ALL.items():
        s = RS.shares(name)
        assert abs(s['A'] + s['C'] - f) < 1e-12


def test_job_lists_have_the_cells_the_plan_counts():
    assert len(RS.jobs('honest')) == len(RS.ALL) * 2 * 2 * 3
    assert len(RS.jobs('honest', x70=True)) == len(RS.ALL) * 2 * 3 * 3
    assert len(RS.jobs('zone')) == 5 * 2 * 2 * 3 and len(RS.jobs('block')) == 5 * 2
    assert all(j[2] != 40 for k in ('honest', 'zone') for j in RS.jobs(k)), 'x 40 is dropped (G2)'


def test_parts_cover_every_job_once():
    for kind in ('honest', 'zone'):
        jobs = RS.jobs(kind, True)
        got = [j for p in range(4) for j in jobs[p::4]]
        assert sorted(got) == sorted(jobs)


def test_the_plan_with_x70_stays_under_the_limit():
    core = sum(r[3] for r in RS.plan(True))
    assert core / RS.CORES / 60 < RS.LIMIT_H


def test_the_merge_expects_the_rows_the_parts_write():
    assert RS.expected_rows('zone') == 60 * 5 and RS.expected_rows('block') == 10 and RS.expected_rows('honest', True) == 180

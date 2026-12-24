"""444c S2: the grid, the job lists, the levels and the merge counts of results/443c-beneficiary-envelope/sweep.py. No model run."""
import importlib.util
from pathlib import Path

_s = importlib.util.spec_from_file_location('be444', Path(__file__).resolve().parents[2] / 'results/443c-beneficiary-envelope/sweep.py')
SW = importlib.util.module_from_spec(_s)
_s.loader.exec_module(SW)


def test_the_grid_has_the_cells_grid_md_counts():
    assert len(SW.cells()) == 6 * 4 * 2 * 3 * 2 == 288
    assert len(SW.fund_jobs((4.74,))) == 288 * 3 and len(SW.fund_jobs((3.5, 4.74, 5.5))) == 864 * 3
    assert len(SW.block_jobs()) == 288, 'the block is shared across the returns'


def test_the_r_arm_is_its_own_96_run_grid():
    jobs = SW.fund_jobs(kind='rfund')
    assert len({j[:5] + (j[5], j[7]) for j in jobs}) == 96, '96 cells (grid.md section 3), three seeds each'
    assert all(j[3] == 34 for j in jobs) and {j[7] for j in jobs} == set(SW.RS)


def test_parts_cover_every_job_once():
    for jobs, n in ((SW.fund_jobs((4.74,)), 12), (SW.block_jobs(), 4)):
        got = [j for p in range(n) for j in jobs[p::n]]
        assert sorted(got, key=str) == sorted(jobs, key=str)


def test_levels_are_ordered_and_the_fourth_is_one_and_a_half_times_the_twelve():
    for shape in SW.SHAPES:
        s = [SW.cell_rate(shape, lv, 'a')['scale'] for lv in SW.LEVELS]
        assert s[0] < s[1] < s[2] and abs(s[3] - 1.5 * s[2]) < 1e-12
    assert SW.CAPS['Lb'] > 1.0 and all(SW.CAPS[l] == 1.0 for l in ('L5', 'L8', 'L12'))


def test_the_level_names_a_rate_not_an_outcome_so_it_is_the_same_in_both_situations():
    assert SW.cell_rate('council_logistic', 'L8', 'a')['scale'] == SW.cell_rate('council_logistic', 'L8', 'b')['scale']


def test_rho_axis_has_the_base_and_the_zero_case():
    assert SW.RHOS[0] == 0.0 and SW.RHOS[-1] == 1.0 and len(SW.RHOS) == 6


def test_the_merge_expects_the_rows_the_parts_write():
    assert SW.expected_rows('fund') == 864 and SW.expected_rows('block') == 288 and SW.expected_rows('rfund') == 96 * 3

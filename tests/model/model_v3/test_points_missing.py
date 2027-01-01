"""554c: a range that dropped a grid point says so."""
from model_v3.out import assemble as asm


def outs():
    return {'O2': {'summary': 'p10_mean_p90', 'cells': [{'p10': 1.0, 'mean': 2.0, 'p90': 3.0}]}, 'X': {'summary': 'other', 'cells': [{}]}}


def test_every_range_cell_names_the_points_that_failed():
    got = outs()
    asm.mark_missing(got, ['min_mid: I1 fails: the book'])
    assert got['O2']['cells'][0]['points_missing'] == ['min_mid'] and got['X']['cells'][0] == {}


def test_nothing_is_written_when_no_point_failed():
    got = outs()
    asm.mark_missing(got, [])
    assert got == outs()

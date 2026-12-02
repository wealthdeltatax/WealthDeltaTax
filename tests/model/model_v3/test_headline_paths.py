"""Brief 221c part B: the household run carries market risk by default (arm option `paths`); `--fixed-gains` is the comparator "no refunds". The feasibility map that chooses the schedules stays on fixed gains in both settings, so both run the same schedules."""
from types import SimpleNamespace

from model_v3 import run as RUN


def setup(*flags):
    a = RUN.argparse.ArgumentParser()
    a.add_argument('--fixed-gains', action='store_true')
    n = a.parse_args(list(flags))
    return RUN.setup(SimpleNamespace(size='smoke', arm='household', point=['median_mid'], paths=2, o1e_draws=0, fixed_gains=n.fixed_gains))


def test_the_household_run_carries_market_risk_by_default():
    g = setup()
    assert g.paths and RUN.arm_ctx(g, 'median_mid').arm['paths'] is True
    assert RUN.arm_ctx(g, 'median_mid', market=True).arm['fund_return'] == 'market'


def test_the_comparator_is_fixed_gains_and_has_no_paths_option():
    g = setup('--fixed-gains')
    assert not g.paths and 'paths' not in RUN.arm_ctx(g, 'median_mid').arm


def test_the_map_that_chooses_the_schedules_stays_on_fixed_gains():
    assert 'paths' not in RUN.arm_ctx(setup(), 'median_mid', paths=False).arm


def test_run_point_reads_paths_only_when_told():
    import inspect
    assert inspect.signature(RUN.run_point).parameters['paths'].default is False                    # a library call is unchanged; `point_unit` passes the run's setting

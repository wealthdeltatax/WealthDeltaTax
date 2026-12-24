"""392c S2: the plan of the headline run. SEC_PER_WEIGHT is the measured rate (90 s of one core a weight: 22.5 s of wall on four workers, run 8's parts and 389c's part 0), the default suite is run 8's plan unchanged, and the run9 suite adds x 40, 50 and 70 at all four levies and the labelled arms of the guru's ruling (2026-12-13), under the 355-minute cap, with its arms wired to arms9.py (the dry smoke is headline-dry-run9.yml)."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / 'results' / '292c-headline' / 'run.py'


def _plan(*extra):
    r = subprocess.run([sys.executable, '-I', str(RUN), '--mode', 'dry', '--plan', *extra], cwd=ROOT, capture_output=True, text=True, check=True)
    return json.loads(r.stdout.split('arm cells')[0])


def test_the_rate_is_the_measured_one_and_the_estimate_follows_it():
    p = _plan()
    assert p['sec_per_weight'] == 90.0
    assert abs(p['part_minutes_estimate'][0] - p['part_weights'][0] * 90.0 / 4 / 60) < 0.1
    assert 100 < max(p['part_minutes_estimate']) < 130            # run 8's parts took 107 to 126 minutes


def test_the_default_suite_is_run_8s_plan_and_has_no_arm():
    p = _plan()
    assert (p['cases'], p['ribbon_cells'], p['cube_cells'], p['arm_cells'], round(p['total_weight'])) == (32, 166, 120, 0, 1232)


def test_run9_adds_the_pace_axis_and_the_arms_within_the_cap():
    p = _plan('--suite', 'run9')
    assert p['cases'] == 56 and p['cube_cells'] == 210           # 2 situations x 7 paces x 4 levies; 30 cube cells a pace
    assert p['arm_cells_by_arm'] == {'unreactive_pair': 14, 'council': 42, 'council_threshold': 14, 'descent': 28, 'fund_cap_gdp': 12, 'schedule_397': 36, 'rate_control': 6}
    assert 2200 < p['total_weight'] < 2400                        # the guru's ruling: about 2,400 with the 399c arm, which is not in
    assert max(p['part_minutes_estimate']) < p['cap_minutes'] and p['headroom_x'] > 1.4
    assert p['arms_wired'] is True


def test_the_arm_cells_name_the_settings_arms9_reads():
    r = subprocess.run([sys.executable, '-I', str(RUN), '--mode', 'dry', '--plan', '--suite', 'run9'], cwd=ROOT, capture_output=True, text=True, check=True)
    cells = [json.loads(line) for line in r.stdout.split('arm cells (arm, situation, x, setting):')[1].strip().splitlines()]
    keys = dict(unreactive_pair=set(), council={'lag'}, council_threshold={'lag'}, descent={'years', 'end'}, fund_cap_gdp={'g', 'lag'}, schedule_397={'shape'}, rate_control={'m_lo'})
    assert len(cells) == 152 and all(set(c[3]) == keys[c[0]] for c in cells)
    assert {c[3]['lag'] for c in cells if c[0] == 'council'} == {0, 1, 3} and {c[3]['lag'] for c in cells if c[0] == 'council_threshold'} == {1}
    assert sorted({c[3]['shape'] for c in cells if c[0] == 'schedule_397'}) == sorted(('default', 'k_0.5', 'k_2', 'k_4', 'end_75k', 'end_300k', 'flat_0.1', 'flat_0.1_end_75k', 'flat_0.1_end_300k'))

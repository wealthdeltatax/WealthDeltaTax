"""Brief 544c: a study caller with a matrix sets max-parallel, so that a long study leaves a hosted runner free for checks."""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = ROOT / 'project' / 'github' / 'study-caller.yml.template'
# Callers written before 544c. Do not add to this list: a new caller sets max-parallel.
OLD = set("""
409c-two-phase-sweep.yml
415c-run10.yml
428c-declaration-thorough.yml
431c-architecture.yml
436c-fund-rules.yml
440c-route-split.yml
441c-death-phases.yml
442c-run11.yml
444c-beneficiary-envelope.yml
449c-i1-rerun.yml
450c-fund-gap-cap.yml
456c-gate-break-even.yml
478c-tolerant-zone.yml
484c-pilot.yml
485c-scenarios.yml
486c-policies.yml
487c-stack.yml
488c-confirmation.yml
489c-tails.yml
495c-short-reserve.yml
496c-behaviour.yml
498c-reserve-size.yml
499c-share-refunds.yml
500c-route-d.yml
503c-spending-gifts.yml
505c-area-rule.yml
506c-zone-split.yml
507c-fund-units.yml
508c-new-design.yml
510c-rate-rules.yml
511c-units-fixes.yml
537c-walk-cost.yml
540c-speedups.yml
549c-inflation.yml
554c-lien-as-ruled.yml
cost-of-stopping.yml
council-search.yml
coupled-retirement.yml
failure-archetypes.yml
flow-limited-fund.yml
fund-calibration.yml
fund-cap-council.yml
fund-cap-fix.yml
fund-check-tranche.yml
fund-middle-path.yml
fund-return-asset-base.yml
fund-size.yml
fund-targets.yml
funding-decomposition.yml
gdp-draws.yml
headline-dry.yml
headline-selected.yml
headline.yml
line-anchor.yml
multi-instrument-council.yml
pace-rule-anomalies.yml
phased-design.yml
proactive-council-threshold.yml
proactive-council.yml
return-size.yml
schedule-authority.yml
threshold-grid.yml
threshold-growth.yml
threshold-map.yml
""".split())


def uncapped(text):
    """The matrix jobs of one study caller that set no max-parallel."""
    bad = []
    for name, job in (yaml.safe_load(text).get('jobs') or {}).items():
        strategy = job.get('strategy') or {}
        if str(job.get('uses', '')).endswith('study-reusable.yml') and 'matrix' in strategy and 'max-parallel' not in strategy:
            bad.append(name)
    return bad


def test_new_study_callers_cap_their_matrix():
    bad = {p.name: uncapped(p.read_text(encoding='utf-8')) for p in sorted((ROOT / '.github' / 'workflows').glob('*.yml')) if p.name not in OLD}
    assert not {k: v for k, v in bad.items() if v}, 'add `max-parallel` (project/github/study-caller.yml.template)'


def test_the_template_passes_and_the_check_can_fail():
    text = TEMPLATE.read_text(encoding='utf-8')
    assert 'max-parallel' in text and uncapped(text) == []
    without = '\n'.join(line for line in text.splitlines() if 'max-parallel:' not in line)
    assert uncapped(without) == ['study']

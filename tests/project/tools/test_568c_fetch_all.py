"""Brief 568c: no workflow takes part of a run's artifacts unnoticed. A download by pattern uses @v8 with a token (which pages) after a guard on its 1,000 limit."""
import re
from pathlib import Path

import pytest
import yaml

WORKFLOWS = Path(__file__).resolve().parents[3] / ".github" / "workflows"


def pattern_downloads():
    for path in sorted(WORKFLOWS.glob("*.yml")):
        for job, spec in (yaml.safe_load(path.read_text(encoding="utf-8")).get("jobs") or {}).items():
            steps = spec.get("steps") or []
            for i, s in enumerate(steps):
                if s.get("uses", "").startswith("actions/download-artifact") and "pattern" in s.get("with", {}):
                    yield path.name, job, s, steps[:i]


FOUND = list(pattern_downloads())


def test_the_downloads_are_found():
    assert len(FOUND) >= 11


@pytest.mark.parametrize("name, job, step, before", FOUND, ids=[f"{n}:{j}" for n, j, _, _ in FOUND])
def test_a_pattern_download_pages_and_fails_past_the_limit(name, job, step, before):
    assert step["uses"] == "actions/download-artifact@v8"
    assert step["with"]["github-token"] == "${{ github.token }}" and step["with"]["run-id"] == "${{ github.run_id }}"
    if name != "study-reusable.yml":                      # it counts the fetched folders afterwards (566c)
        assert re.search(r"total_count\)\" -le 1000", before[-1]["run"])

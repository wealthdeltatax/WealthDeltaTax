#!/usr/bin/env bash
# Model v3 acceptance (acceptance.md section 1): exits 0 only if every step does; never passes --final (the author's act).  --check FILE runs step 5 only, --compare A B step 6 only (seeded-breakage tests), --r6 step 7 only; ACCEPT_KEEP=1 keeps the two temporary run folders (the Actions accept job uploads them).  The two runs are `--size quick` (author, 2026-11-23: the full-size run is not part of acceptance).
set -euo pipefail
cd "$(dirname "$0")/../../.."
step5() { python -I - "$1" <<'PY'
import json, sys, yaml
d, m = json.load(open(sys.argv[1])), yaml.safe_load(open('model-specs/outputs.yml'))
r = d['run']
nul = lambda x: x is None or (isinstance(x, dict) and any(map(nul, x.values()))) or (isinstance(x, list) and any(map(nul, x)))
bad = [f'no entry for {e["id"]}' for k in ('outputs', 'checks') for e in m[k] if e['id'] not in d['outputs']]
bad += ['a null cell'] * nul(d['outputs'])
bad += [f'run.parts is {p!r}: a partial run is refused' for p in [r.get('parts')] if p is not None]
bad += [f'run.size is {p!r}: a rough run is refused' for p in [r.get('size')] if p is not None]
bad += [f'run.{k} is {r.get(k)!r}' for k, ok in (('fixture', r.get('fixture') is False), ('seed', r.get('seed') == 20261118), ('paths', r['paths'] >= 1000), ('level2_paths', r.get('level2_paths', 0) >= 50),
        ('status', r['status'] == 'provisional')) if not ok]
uf, REF = r.get('unfilled_paths', 0), 0.05   # 370c: the share of paths whose reserve does not fill by year 90 is a model result, so it is reported against the author's 5% (Q3) and never fails the run
warn = [f'WARNING (not a failure): unfilled_paths {uf} of {r["paths"]} paths ({100 * uf / max(r["paths"], 1):.1f}%) is above the {100 * REF:.0f}% reference; the short fill window may not be a property of the central design, the author should see it'] if uf > REF * r['paths'] else []
print('\n'.join((bad or ['step 5: ok']) + warn)); sys.exit(1 if bad else 0)
PY
}
step7() { for p in 'arithmetic' 'refund.{0,40}tau|tau.{0,12}loss' 'envelope.{0,60}reset|reset.{0,30}death'; do   # R6: each convention in a module docstring and in decisions.md
  { grep -q -i -E "$p" model/model_v3/core/returns.py model/model_v3/core/kernel.py && grep -q -i -E "$p" project/decisions.md; } || { echo "R6: convention /$p/ missing"; return 1; }; done; }
case "${1:-}" in --check) step5 "$2"; exit;; --compare) cmp "$2" "$3"; exit;; --r6) step7; exit;; esac
TMP=$(mktemp -d); TMP2=$(mktemp -d); trap '[ -n "${ACCEPT_KEEP:-}" ] || rm -rf "$TMP" "$TMP2"' EXIT
RUN="import sys; sys.path.insert(0, 'model'); from model_v3 import run; run.main(['--size', 'quick', '--out', sys.argv[1], '--workers', sys.argv[2]])"   # python -I ignores the current directory, so -m model_v3.run cannot be found
W=$(python -I -c "import os; m = int(next(l for l in open('/proc/meminfo') if l.startswith('MemTotal')).split()[1]) // 2**20; print(max(1, min(os.cpu_count() or 1, (m - 2) // 3)))")   # one worker per core, 3 GB each at most, 2 GB left for the parent (a level 1 unit peaks at 3.0 GB, 154c); the results do not depend on it
echo "accept.sh: quick runs with --workers $W (nproc $(nproc), $(awk '/MemTotal/ {printf "%.0f", $2 / 2^20}' /proc/meminfo) GB)"
python -I -m pytest tests/model/model_v3 -q -x -m "not converge and not split"                        # 1
python -I -m pytest tests/model/model_v3/test_converge.py -q -m converge                  # 2
python -I -c "$RUN" "$TMP" "$W"                                                        # 3
python -I model/tools/validate_outputs.py "$TMP/outputs.json"                          # 4
step5 "$TMP/outputs.json"                                                           # 5
python -I -c "$RUN" "$TMP2" "$W"                                                         # 6
cmp "$TMP/outputs.json" "$TMP2/outputs.json"
step7                                                                               # 7
echo "accept.sh: all steps passed (provisional run)"

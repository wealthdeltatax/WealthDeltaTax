# How to start, record and read a full run (brief 181c)

1. Pick the ref. The workflow on that ref must have `--workers 2` in split-points (it is on `brief/181-final-run`; main needs it before any run from main). Check `git ls-remote origin <ref>` and note the SHA.
2. Start: `gh workflow run model-checks.yml --ref <ref> -f run_accept=false -f run_final_size=true`. Never pass `--final`. Find the run id with `gh run list --workflow model-checks.yml --limit 3`.
3. Wait about 65 min (longest O1e batch about 51 min, plus plan and merge). Poll with `gh run view <id>` (REST: `gh api repos/wealthdeltatax/WealthDeltaTax/actions/runs/<id>/jobs`); do not stay on the shell for it.
4. A job that fails: rerun the failed job (`gh run rerun <id> --failed`) when the cause is a runner loss; the partial must reproduce byte for byte. A "shutdown signal" in the log means memory; do not raise the worker count. A changed SHA means every unit starts again (the header compares `git_sha`).
5. Record: per job seconds and CPU from the jobs endpoint (`started_at`, `completed_at`, runner CPU line in the log), start and end times, run id, SHA.
6. Read the merged file: `gh run download` is blocked by the egress proxy for the artifact blob. Dispatch `-f read_run_id=<run id>` (model-checks.yml, job `read-merged`): the log prints sha256, size, validator result and the file as gzip+base64 between `BEGIN/END outputs.json.gz.b64`. Decode: take the line between the markers, `base64 -d | gunzip > outputs.json`, check `sha256sum` against the printed one.
7. Commit under `results/final-run/` (or a dated sub-folder for a later run): `outputs.json`, `validation.md`, `run-record.md` copied from the previous record. Add rows to `results/speedup/ledger.md`. Artifacts keep 14 days.
8. Compare with the previous run: hash first, then the targets table, then the per-unit seconds.

Run 2 (2026-11-29, brief 203c): `gh workflow run model-checks.yml --ref main -f run_accept=false -f run_final_size=true`, read back with `-f read_run_id=<id>`; the record is `results/final-run/2026-11-29-run2/`. Per-job CPU lines come from `.github/job-line.sh` (202c): `gh api repos/<repo>/actions/jobs/<id>/logs | grep -m1 'CPU:'`. No push to main while a run is going (the units compare the SHA).

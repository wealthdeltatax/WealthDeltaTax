# How to start, record and read a full run (brief 181c)

1. Pick the ref. The workflow on that ref must have `--workers 2` in split-points (`main` has it). Check `git ls-remote origin <ref>` and note the SHA.
2. Start: `gh workflow run model-checks.yml --ref <ref> -f run_full=true -f by=<role>` (`run_final_size`, its old name, still works). The run is named `<role> full-run` (`AGENTS.md` Names); `by` defaults to `code`. Never pass `--final`. Find the run id with `gh run list --workflow model-checks.yml --limit 3`.
3. Wait about 15 min for the split jobs (run 2: 12 min 25 s; run 3: 10 min 57 s); the `standard-checks` job of the same run can take longer (run 2: 27 min 48 s). Poll with `gh run view <id>` (REST: `gh api repos/wealthdeltatax/WealthDeltaTax/actions/runs/<id>/jobs`); do not stay on the shell for it.
4. A job that fails: rerun the failed job (`gh run rerun <id> --failed`) when the cause is a runner loss; the partial must reproduce byte for byte. A "shutdown signal" in the log means memory; do not raise the worker count. A changed SHA means every unit starts again (the header compares `git_sha`).
5. Record: per job seconds and CPU from the jobs endpoint (`started_at`, `completed_at`, runner CPU line in the log), start and end times, run id, SHA.
6. Read the merged file: `gh run download` is blocked by the egress proxy for the artifact blob. Dispatch `gh workflow run model-checks.yml --ref main -f read_run_id=<run id>` (job `read-merged-output`; named `<role> read-merged`; `run_acceptance` defaults to false, so it need not be passed). The dispatch also starts a `standard-checks` job, which cancels a `standard-checks` job already running on that ref: let `main`'s push run finish first, and let one read job finish before dispatching the next. The job log prints sha256, size, validator result and the file as gzip+base64 between `BEGIN/END outputs.json.gz.b64`. Each log line starts with a timestamp, and the marker text also appears where the log echoes the script, so decode with:

       gh api repos/<repo>/actions/jobs/<read job id>/logs > read.log
       awk '/BEGIN outputs.json.gz.b64$/ && !/echo/{f=1;next} /END outputs.json.gz.b64$/{f=0} f{sub(/^[^ ]+ /,"");print}' read.log | base64 -d | gunzip > outputs.json
       sha256sum outputs.json   # must equal the line the job printed

7. Commit under `results/181c-final-run/` (or a dated sub-folder for a later run): `outputs.json`, `validation.md` (hash table and validator output; form: `2026-11-29-run3/validation.md`) and `run-record.md` (headings of the previous record). Check no file is empty. Add the record to the table in `README.md` (a new baseline is the author's call) and rows to `results/192c-speedup/ledger.md`. Artifacts keep 14 days.
8. Compare with the previous run: hash first, then the targets table, then the per-unit seconds.

Run 2 (2026-11-29, brief 203c; started then as `-f run_accept=false -f run_final_size=true`, now `-f run_full=true`): read back as in step 6; the record is `results/181c-final-run/2026-11-29-run2/`. Per-job CPU lines come from `.github/job-line.sh` (202c): `gh api repos/<repo>/actions/jobs/<id>/logs | grep -m1 'CPU:'`. No push to main while a run is going (the units compare the SHA).

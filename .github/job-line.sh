#!/bin/sh
# 202c: one line per model job in its step summary, so a run record can tell the chip from the work.
# Reads START (epoch seconds, set by the job's first step), UNIT (the matrix unit, or empty), GITHUB_JOB, GITHUB_STEP_SUMMARY. Changes nothing else.
now=$(date +%s)
wall=n/a; [ -n "$START" ] && wall="$((now - START)) s"
cpu=$(lscpu | sed -n 's/^Model name: *//p' | head -n 1)
ram=$(free -g | awk '/^Mem:/{print $2}')
echo "wall time $wall"
line="job: ${GITHUB_JOB}; unit: ${UNIT:--}; CPU: ${cpu:-unknown}; vCPU: $(nproc); RAM: ${ram:-?} GB; seconds: ${wall%% *}"
echo "$line"
[ -n "$GITHUB_STEP_SUMMARY" ] && echo "$line" >> "$GITHUB_STEP_SUMMARY"
exit 0

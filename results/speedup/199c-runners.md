# Hosted runner CPU spread: what can the workflow control? (brief 199c)

**Recommendation: change nothing in the workflow.** No label on the free runners picks a CPU; the paid route (larger runners) costs money for about the same speed per vCPU and may not be open to this account; a stop-and-retry gate is possible but saves little against what the rest of the plan can do; the `X86_V4` pin costs nothing measurable. What to do instead is in section 4.
Everything marked *assumption* could not be verified from this session (no GitHub API access: the session's token cannot read Actions, and the API host is not on its allowlist). Documentation read on 2026-11-29.

## 1. What the repo already holds, by CPU
Every job is a hosted `ubuntu-latest` runner with 4 vCPU and 16 GB (so the repository is public; section 2). Sources: `ledger.md` (177c, 193c, 194c), `193c-support-paths.md`, `results/181c-final-run/run-record.md` (run 46155421750).

**Same code, same job, different chip (the only fair pairs):**

| pair | 9V74 | 6975P-C | 7763 | 7763 / 9V74 |
|---|---:|---:|---:|---:|
| 177c `quick`, run ids 46065485244 / 46065482351 / 46065488130 | 954 s | 975 s | 1,335 s | 1.40 |
| 177c `eval_hh_20` | 11.66 s | 9.90 s | 17.97 s | 1.54 |
| 177c `eval_leg_20` | 2.67 s | 2.31 s | 4.10 s | 1.54 |
| 177c `root_1_20` | 23.31 s | 19.60 s | 35.95 s | 1.54 |
| main `quick`, runs 46189960198 / 46189941487 | 434 s | | 644 s | 1.48 |

EPYC 9V45 appears once: the 193c branch `quick` at 178 s (run 46193062622), against 268 s on 9V74 for the same branch (runs 46193597810, 46193611571, 193c's pair). If those are the same commit (the 193c record does not say), 9V45 is 1.5x faster than 9V74 and, by the main ratio above, about 2.2x faster than the 7763 (an estimate: 644 s / 1.62 saving on 9V74 = about 398 s for the branch on 7763). That is inside the brief's 1.8 to 2.5x.

**Final run (181c), job seconds, not pairs** (each unit does different work, so these cannot be divided by each other):

| unit | seconds | CPU |
|---|---:|---|
| point min_mid | 1,431 | EPYC 9V74 |
| point median_mid | 1,582 | Xeon 6975P-C |
| point median_low | 1,675 | EPYC 7763 |
| point median_high | 1,689 | EPYC 7763 |
| point max_mid | 1,935 | Xeon 8573C (the slowest point unit, not an EPYC 7763) |
| o1e-point | 291 | EPYC 7763 |
| plan, merge | 202, 21 | EPYC 9V74 |
| 24 O1e batches | 263 to 3,038 | all five chips mixed (CPU per batch is not in the record) |

The run record does not pair a CPU with each batch, so the O1e spread (1,119 to 3,038 s for equal-sized S_low batches) cannot be split into chip and work. The critical path was a Xeon 8573C batch (3,038 s).

**How often the slow chip comes up** (jobs whose CPU is recorded singly: 177c 3, final run plan, five points, o1e-point and merge 8, 193c and main 5; 16 jobs): EPYC 7763 5 times (31%), 9V74 6, 6975P-C 2, 9V45 1, 8573C 1 (the 8573C is under-sampled; the batches would add more). *Small sample; the shares are not stable.*

## 2. The options
Pages read: [Actions runner pricing](https://docs.github.com/en/billing/reference/actions-runner-pricing); [Larger runners](https://docs.github.com/en/actions/concepts/runners/larger-runners); [Supported runners and hardware](https://docs.github.com/en/enterprise-cloud@latest/actions/reference/runners/github-hosted-runners); [Re-running workflows and jobs](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs); [Actions workflows are limited to 50 reruns, 2026-04-10](https://github.blog/changelog/2026-04-10-actions-workflows-are-limited-to-50-reruns/); [arm64 runners for public repositories, 2025-08-07](https://github.blog/changelog/2025-08-07-arm64-hosted-runners-for-public-repositories-are-now-generally-available/).

**(a) Larger runners.** "Larger runners are only available for organizations and enterprises using the GitHub Team or GitHub Enterprise Cloud plans" and "are not free for public repositories". Prices per minute, Linux x64: 4-core $0.012, 8-core $0.022, 16-core $0.042, 32-core $0.082. Standard runners are "free and unlimited on public repositories" (public: 4 CPU, 16 GB; private: 2 CPU, 8 GB). *Assumption:* the account's plan and whether the owner is an organization are not visible here; if `wealthdeltatax` is a personal account, larger runners are not available at all. The docs do not say a larger runner has a better or a fixed CPU model, only "more RAM, CPU, and disk space"; speed per vCPU is therefore the same lottery. Cost of the final run on larger runners, arithmetic from the 43,054 job-seconds (717 min): 4-core $8.61; 8-core, if it ran in half the time (an ideal, not measured), 359 min x $0.022 = $7.89. Today it costs $0. Saving: wall time only (and only if workers scale), at a cost where there was none.

**(b) A label that pins a newer CPU.** None found. The documentation names a vCPU count and an image per label, never a processor model. The free arm64 label (`ubuntu-24.04-arm`, 4 vCPU, public repositories, no cost) is a different instruction set: numpy's last-bit behaviour and every pinned digest would change, which is out of scope (numerics) and would need the 169c work again. Not tried.

**(c) Check at job start, stop, retry.** Possible, with limits. A job cannot move to another machine itself: it can read `lscpu`, fail on a slow chip, and something else must rerun it. A rerun inside the same run is not possible while the run is in progress; it needs a second workflow (`workflow_run`) or a person to call re-run, and "a workflow run can be re-run a maximum of 50 times" including subsets of jobs (the docs do not say a rerun gets a different machine; that is *an assumption*, the pool is random so a rerun lands on a slow chip with the same chance, about 31% by the sample). Expected attempts at p = 0.31 slow chips: 1/(1-0.31) = 1.45, so 0.45 extra attempts, each costing the runner start and the check (about 30 s, *estimate*). Gain: a unit that would have taken 1.4 to 1.5x as long on the 7763 takes the fast time. On the final run, though, the point units differ by 1.17x between a 9V74 and a 7763, and the critical path was an O1e batch on a Xeon 8573C, not a 7763, so pinning out the 7763 would not have moved the wall time. I found no Actions rule against cancelling your own job, but did not search the usage terms; *assumption* that it is allowed. Not tried (no Actions access to test).

**(d) `NPY_DISABLE_CPU_FEATURES=X86_V4` (the numerics pin) cost.** Measured here, one chip only, `bench.py` default cases, best of 2, serial, machine: Intel Xeon (AVX512), 2 cores, 2.10 GHz, numpy 2.5.3:

| case | AVX512 on (`NPY_DISABLE_CPU_FEATURES=` empty) | `X86_V4` off (the pin) | pin / AVX512 |
|---|---:|---:|---:|
| eval_hh_20 | 7.87 s | 7.19 s | 0.91 |
| eval_leg_20 | 2.82 s | 2.89 s | 1.02 |
| root_1_20 | 13.62 s | 13.68 s | 1.00 |
| total | 76.5 s | 72.7 s | 0.95 |

So the pin costs nothing visible here (the digests differ for two of three cases, as the pin exists to guarantee). The EPYC 7763 is Zen 3 and has no AVX512, so for it the pin changes nothing by construction. The AVX512 chips on Actions (9V74, 9V45, 6975P-C, 8573C) were not measured: that needs one `speed` run per option on Actions (not available to me). On the one chip tried, nothing to gain by dropping the pin; and dropping it would break the pins (169c).

## 3. Cost and saving, side by side

| option | saving | cost per run | verdict |
|---|---|---|---|
| (a) larger runner | wall time, if workers scale (not measured) | $0.012 to $0.082 per minute, from $0 now; plan-dependent | no |
| (b) CPU-pinning label | none exists | n/a | no |
| (b') arm64 label | unknown | $0 | breaks the numerics pins |
| (c) check and rerun | at most 1.4 to 1.5x on a unit that drew the 7763 (about 31% of units); 0 on the critical path of the last final run | about 0.45 extra attempts x 30 s, plus a second workflow | not worth it now |
| (d) drop `X86_V4` | none measured | breaks the pins | no |

## 4. What I would do instead
1. **Budget from the slowest chip, not the median**: already the rule in `QUICK_BUDGET_S` (177c).
2. **Make the critical path shorter than the spread**: the last final run's wall time was one O1e batch (3,038 s on a Xeon 8573C) while the point units took 1,431 to 1,935 s. Smaller or more evenly cost-weighted batches shrink the wall time more than any chip choice (a 2x chip spread acts on whatever the longest job is). That is a brief of its own (O1e batching), not part of this one.
3. **Record the CPU per job**: the final-run record has it for single jobs but not for the 24 batches; adding it to the job summary would let the next record separate chip from work. One line in the job step (`lscpu | grep 'Model name'`, already logged); put it in `$GITHUB_STEP_SUMMARY`.
4. Revisit (c) only if the share of 7763 draws rises or a unit on the critical path draws it.

## 5. What I could not do
- No test run on Actions (no workflow dispatch from this session); the brief allowed one `quick` per option. The only new measurement is (d) on one local chip.
- Larger-runner availability for this account: unknown (plan and owner type not readable).
- A same-commit pair for the 9V45 is not in the record.

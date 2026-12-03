# Remote branches safe to delete (2026-12-03)

Every branch below is merged into `main` (or, for `brief/230-dashboard-v2-b`, the abandoned duplicate of 230c). Kept: `main`, `inbox/openai`, `archive/legacy-models-2026-11` and every branch not fully merged (about 75 older `brief/*` branches whose commits are not ancestors of `main`; likely squashed or superseded, but not checked one by one).

```powershell
git fetch --prune origin
$branches = @(
    "brief/130-readable-research",
    "brief/145-withdrawal-and-saving-evidence",
    "brief/175r-complete-retired-tax-series",
    "brief/176c-speed-up-bench-and-rules",
    "brief/188-swf-redesign",
    "brief/197-map-fixed-cost",
    "brief/199c",
    "brief/200c",
    "brief/202-record-cpu",
    "brief/206-income-nic-vat-history",
    "brief/208-percentage-cut-replacement",
    "brief/209-retired-tax-switch",
    "brief/210-verify-sources",
    "brief/211-repo-health",
    "brief/213-fund-waterfall",
    "brief/214-household-refunds",
    "brief/215-switch-conditional-ids",
    "brief/216-wire-runner",
    "brief/217-screening-sweep",
    "brief/219-running-cost",
    "brief/221-household-headline",
    "brief/222-fixes",
    "brief/222-progress",
    "brief/222-review",
    "brief/223-household-faults",
    "brief/225-report",
    "brief/227-population",
    "brief/229-p-trace",
    "brief/230c-dashboard-v2-run",
    "brief/231-series2",
    "brief/233-series3",
    "brief/234-no-payer-left-out",
    "brief/235c-rate-trace",
    "brief/237-wealth-growth",
    "brief/238-commitment-brake",
    "brief/239c-boundary-1000-paths",
    "brief/240-political-failure-by-shortfall-size",
    "brief/241-i1-max-mid-median-high",
    "brief/242-dashboard",
    "brief/244-l-diagnostics",
    "chore/markitdown-pdf-reader",
    "docs/scaffold-audit",
    "fix/220-ci-test-levels",
    "merge/221-into-main",
    "merge/227-into-main",
    "merge/235-into-main",
    "merge/240-into-main",
    "tmp/191c-before",
    "tmp/194c-base",
    "brief/230-dashboard-v2-b"
)
foreach ($b in $branches) { git push origin --delete $b }
git fetch --prune origin
```

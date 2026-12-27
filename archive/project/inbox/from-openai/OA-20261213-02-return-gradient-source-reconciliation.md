---
id: OA-20261213-02
type: brief-deliverable
question: What does Fagereng et al. actually report for the gross and after-tax P90–P10 average return gradient, compared with I-W1a?
in-reply-to: 402r
supersedes: OA-20261212-13
repo-commit: 749646d
sources: https://web.stanford.edu/~pista/FGMP.pdf (Econometrica 88(1), 2020, pp. 118-119, 139, 141; Table 3 p. 132; read 2026-12-13); `model-specs/parameter-provenance.csv` (I-W1a, main 749646d)
verified: read-only
confidence: high
status: new
---

## Answer

Fagereng et al. report an **18 percentage-point before-tax average-return gap** between people at the 90th and 10th percentiles of net worth, and a **10 percentage-point after-tax gap**. I-W1a uses 11 pp centrally, with a 10–18 pp range. Thus the model's central value is 7 pp below the directly reported before-tax result, while its range spans both reported measures. The 11 pp central is a modelling judgement, not the paper's reported gross estimate.

## Evidence

The paper's abstract states that moving from the 10th to the 90th percentile of net worth raises the return by 18 percentage points, or 10 percentage points for net-of-tax returns. In the main text, the authors state that people at the 90th percentile have an average return on net worth 18 pp higher than people at the 10th percentile (printed p. 139). Their after-tax discussion says taxes reduce the scale-dependence gradient to 10 pp (printed p. 141).

The relevant parameter in `model-specs/parameter-provenance.csv` is I-W1a: central 11 pp, low 10 pp, high 18 pp. Its description is “Gap in the average return to net worth between the 90th and 10th percentile of net worth.” The description does not specify whether this is gross or after tax. If it is intended to feed a pre-tax return gradient, 18 pp is the directly reported comparator; 10 pp is the after-tax alternative. The current 11 pp is inside the source-spanning range but does not itself reproduce either reported figure.

**Correction to the earlier sample note:** Table 3's P90 minus P10 return-distribution quantiles are not the P90–P10 wealth-rank average-return gradient. Table 3 reports before-tax return quantiles of -3.08% and 11.09% (a derived 14.17 pp gap), and after-tax quantiles of -2.83% and 10.67% (13.50 pp). Those statistics describe the distribution of individual returns, not average returns for individuals ranked by net worth. The earlier OA-20261212-13 conflated these measures; this note supersedes its return-gradient interpretation only.

The study uses Norwegian administrative tax and wealth records, covering 2004–2015, with returns measured over 2005–2015. It is strong evidence for the existence and scale of return heterogeneity in Norway, but not a direct UK estimate.

## What I could not check

I did not find a UK study in the cited source set that estimates the same wealth-rank P90–P10 average-return gradient on a comparable basis. I did not change I-W1a or decide whether the model should use gross or after-tax gradient.

## Suggested next step

Have the guru confirm whether I-W1a is meant to parameterise the pre-tax asset-return process or a post-tax realised-return process. If pre-tax, retain 18 pp as the source comparator and show 11 pp only as a separate modelling judgement; if post-tax, 10 pp is the directly reported comparator.

# 543c S1 extension tables

Gain: mean present value (4.74%) of net tax and fees saved against ratio 1 for the same holder, share of the opening value. "none": no ratio that side gains more than two standard errors (hand paths: of the draws; simulated: across paths). "beats": share of paths whose expected gain is above zero. "bad case": 5th percentile of the gain over paths and draws. Central: entry margin 1 sigma, later 2 sigma, correlation 0.3, look rate 2% a year of the figure's age, errors afresh at each look, price true, fee GBP 20k, GBP 10m, sale at year 30, area rule. design-ext.md.

## Honest holders (ratio 1), central

| type | holder | paths | called at entry | called later, at least once | called ever |
|---|---|---|---|---|---|
| property | declares once | hand | 3.20% | 83.43% | 84.00% |
| property | declares once | simulated | 3.43% | 99.40% | 99.40% |
| property | every 5 years | hand | 3.20% | 21.17% | 23.77% |
| property | every 5 years | simulated | 3.43% | 24.88% | 27.45% |
| private company | declares once | hand | 3.20% | 45.37% | 47.00% |
| private company | declares once | simulated | 3.43% | 71.03% | 71.85% |
| private company | every 5 years | hand | 3.20% | 1.17% | 4.37% |
| private company | every 5 years | simulated | 3.43% | 0.45% | 3.88% |
| chattels and art | declares once | hand | 3.20% | 66.43% | 67.43% |
| chattels and art | declares once | simulated | 3.43% | 87.60% | 88.00% |
| chattels and art | every 5 years | hand | 3.20% | 4.87% | 7.97% |
| chattels and art | every 5 years | simulated | 3.43% | 1.52% | 4.83% |
| other | declares once | hand | 3.20% | 59.27% | 60.40% |
| other | declares once | simulated | 3.43% | 82.95% | 83.53% |
| other | every 5 years | hand | 3.20% | 2.97% | 6.13% |
| other | every 5 years | simulated | 3.43% | 0.95% | 4.32% |

## What the honest holder pays, central

Present value of net tax and call fees, share of the opening value.

| type | paths | declares once | every 5 years |
|---|---|---|---|
| property | hand | 52.37% | 51.12% |
| property | simulated | 67.84% | 67.55% |
| private company | hand | 44.50% | 49.89% |
| private company | simulated | 66.76% | 67.50% |
| chattels and art | hand | 47.80% | 50.31% |
| chattels and art | simulated | 67.02% | 67.50% |
| other | hand | 46.85% | 50.11% |
| other | simulated | 67.00% | 67.49% |

## Best misstatement, central, hand paths

| type | holder | best over | gain | beats | bad case | best under | gain | beats | bad case |
|---|---|---|---|---|---|---|---|---|---|
| property | declares once | 1.15 | 1.93% | 67% | -0.2% | none |  |  |  |
| property | every 5 years | none |  |  |  | 0.95 | 0.19% | 50% | -2.3% |
| private company | declares once | 1.75 | 7.60% | 67% | -1.7% | none |  |  |  |
| private company | every 5 years | none |  |  |  | 0.8 | 1.22% | 67% | -4.0% |
| chattels and art | declares once | 1.5 | 6.33% | 67% | -3.4% | none |  |  |  |
| chattels and art | every 5 years | none |  |  |  | 0.85 | 1.15% | 50% | -5.1% |
| other | declares once | 1.5 | 7.56% | 67% | -1.8% | none |  |  |  |
| other | every 5 years | none |  |  |  | 0.8 | 1.20% | 50% | -7.1% |

## Best misstatement, central, simulated paths

| type | holder | best over | gain | beats | bad case | best under | gain | beats | bad case |
|---|---|---|---|---|---|---|---|---|---|
| property | declares once | 1.15 | 1.46% | 79% | -2.2% | none |  |  |  |
| property | every 5 years | none |  |  |  | none |  |  |  |
| private company | declares once | 2 | 9.02% | 85% | -2.8% | none |  |  |  |
| private company | every 5 years | none |  |  |  | 0.8 | 0.57% | 57% | -5.8% |
| chattels and art | declares once | 1.5 | 5.37% | 85% | -4.6% | none |  |  |  |
| chattels and art | every 5 years | none |  |  |  | 0.85 | 0.33% | 56% | -4.6% |
| other | declares once | 1.75 | 6.44% | 82% | -3.3% | none |  |  |  |
| other | every 5 years | none |  |  |  | 0.85 | 0.44% | 58% | -4.2% |

## Along the ratio: property, declares once, simulated paths, central

| ratio | gain | standard error | beats | bad case | called at entry | called later |
|---|---|---|---|---|---|---|
| 0.5 | -8.43% | 0.42% | 24% | -26.7% | 100.0% | 99.4% |
| 0.6 | -6.91% | 0.34% | 24% | -21.8% | 100.0% | 99.4% |
| 0.7 | -5.31% | 0.26% | 23% | -16.7% | 98.8% | 99.4% |
| 0.8 | -3.61% | 0.16% | 21% | -11.2% | 75.1% | 99.4% |
| 0.85 | -2.70% | 0.11% | 18% | -8.3% | 47.1% | 99.7% |
| 0.9 | -1.75% | 0.07% | 18% | -5.5% | 22.1% | 99.8% |
| 0.925 | -1.29% | 0.05% | 17% | -4.0% | 12.8% | 99.8% |
| 0.95 | -0.85% | 0.04% | 16% | -2.6% | 7.4% | 99.7% |
| 0.975 | -0.38% | 0.03% | 18% | -1.1% | 4.3% | 99.6% |
| 1 | 0.00% | 0.00% | 0% | -0.0% | 3.4% | 99.4% |
| 1.025 | 0.39% | 0.02% | 83% | -0.4% | 4.2% | 99.2% |
| 1.05 | 0.78% | 0.04% | 83% | -1.1% | 7.0% | 99.1% |
| 1.075 | 1.10% | 0.05% | 82% | -1.8% | 11.4% | 99.1% |
| 1.1 | 1.35% | 0.06% | 82% | -2.2% | 18.2% | 99.0% |
| 1.15 | 1.46% | 0.06% | 79% | -2.2% | 36.8% | 99.0% |
| 1.2 | 1.33% | 0.07% | 72% | -1.2% | 56.6% | 98.9% |
| 1.25 | 0.85% | 0.06% | 51% | -0.2% | 75.1% | 99.1% |
| 1.35 | 0.11% | 0.03% | 14% | -0.2% | 94.6% | 99.2% |
| 1.5 | -0.18% | 0.01% | 1% | -0.2% | 99.7% | 99.4% |
| 1.75 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 99.4% |
| 2 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 99.4% |
| 2.5 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 99.4% |
| 3 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 99.4% |
| 5 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 99.4% |
| 10 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 99.4% |

## Along the ratio: property, every 5 years, simulated paths, central

| ratio | gain | standard error | beats | bad case | called at entry | called later |
|---|---|---|---|---|---|---|
| 0.5 | -8.39% | 0.35% | 22% | -23.2% | 100.0% | 24.9% |
| 0.6 | -6.78% | 0.29% | 22% | -18.7% | 100.0% | 24.9% |
| 0.7 | -5.05% | 0.21% | 22% | -14.0% | 98.8% | 25.4% |
| 0.8 | -2.76% | 0.12% | 22% | -9.2% | 75.1% | 32.8% |
| 0.85 | -1.42% | 0.07% | 24% | -6.5% | 47.1% | 37.4% |
| 0.9 | -0.50% | 0.04% | 32% | -4.1% | 22.1% | 36.0% |
| 0.925 | -0.22% | 0.03% | 37% | -2.9% | 12.8% | 34.0% |
| 0.95 | -0.07% | 0.02% | 42% | -1.8% | 7.4% | 31.1% |
| 0.975 | -0.01% | 0.01% | 46% | -0.8% | 4.3% | 28.2% |
| 1 | 0.00% | 0.00% | 0% | -0.0% | 3.4% | 24.9% |
| 1.025 | -0.06% | 0.01% | 45% | -0.7% | 4.2% | 21.8% |
| 1.05 | -0.21% | 0.02% | 37% | -1.4% | 7.0% | 20.2% |
| 1.075 | -0.44% | 0.03% | 31% | -2.3% | 11.4% | 18.6% |
| 1.1 | -0.67% | 0.04% | 26% | -3.2% | 18.2% | 18.0% |
| 1.15 | -1.05% | 0.05% | 20% | -4.9% | 36.8% | 20.0% |
| 1.2 | -1.16% | 0.05% | 14% | -6.1% | 56.6% | 21.6% |
| 1.25 | -0.96% | 0.04% | 8% | -6.2% | 75.1% | 24.1% |
| 1.35 | -0.44% | 0.03% | 2% | -0.2% | 94.6% | 25.2% |
| 1.5 | -0.20% | 0.01% | 0.3% | -0.2% | 99.7% | 24.9% |
| 1.75 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 24.9% |
| 2 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 24.9% |
| 2.5 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 24.9% |
| 3 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 24.9% |
| 5 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 24.9% |
| 10 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 24.9% |

## Along the ratio: private company, declares once, simulated paths, central

| ratio | gain | standard error | beats | bad case | called at entry | called later |
|---|---|---|---|---|---|---|
| 0.5 | -8.59% | 0.42% | 22% | -29.9% | 43.5% | 86.2% |
| 0.6 | -6.93% | 0.33% | 21% | -25.2% | 25.7% | 88.0% |
| 0.7 | -5.45% | 0.24% | 18% | -22.0% | 13.2% | 87.2% |
| 0.8 | -3.52% | 0.17% | 18% | -16.5% | 7.2% | 83.0% |
| 0.85 | -2.60% | 0.14% | 16% | -12.5% | 5.2% | 80.6% |
| 0.9 | -1.74% | 0.11% | 17% | -7.8% | 4.1% | 77.6% |
| 0.925 | -1.28% | 0.09% | 15% | -5.1% | 3.8% | 76.0% |
| 0.95 | -0.83% | 0.07% | 13% | -2.5% | 3.5% | 74.5% |
| 0.975 | -0.42% | 0.05% | 10% | -0.9% | 3.5% | 72.8% |
| 1 | 0.00% | 0.00% | 0% | -0.0% | 3.4% | 71.0% |
| 1.025 | 0.36% | 0.04% | 90% | -0.02% | 3.5% | 69.8% |
| 1.05 | 0.78% | 0.06% | 87% | -0.6% | 3.5% | 68.2% |
| 1.075 | 1.16% | 0.09% | 84% | -2.1% | 3.7% | 67.0% |
| 1.1 | 1.59% | 0.10% | 85% | -3.1% | 4.0% | 65.5% |
| 1.15 | 2.45% | 0.13% | 84% | -5.0% | 4.7% | 63.3% |
| 1.2 | 3.11% | 0.16% | 83% | -6.3% | 5.7% | 61.0% |
| 1.25 | 3.80% | 0.19% | 84% | -7.2% | 7.2% | 58.8% |
| 1.35 | 5.26% | 0.23% | 85% | -7.5% | 10.2% | 55.3% |
| 1.5 | 6.97% | 0.27% | 86% | -8.4% | 16.6% | 51.5% |
| 1.75 | 8.59% | 0.29% | 87% | -5.7% | 30.0% | 49.7% |
| 2 | 9.02% | 0.30% | 85% | -2.8% | 43.5% | 51.6% |
| 2.5 | 7.28% | 0.29% | 70% | -0.2% | 66.7% | 59.2% |
| 3 | 4.33% | 0.24% | 46% | -0.2% | 81.9% | 65.9% |
| 5 | 0.04% | 0.06% | 4% | -0.2% | 98.8% | 71.2% |
| 10 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 71.0% |

## Along the ratio: private company, every 5 years, simulated paths, central

| ratio | gain | standard error | beats | bad case | called at entry | called later |
|---|---|---|---|---|---|---|
| 0.5 | -4.27% | 0.24% | 26% | -22.0% | 43.5% | 11.0% |
| 0.6 | -1.61% | 0.18% | 36% | -16.7% | 25.7% | 7.2% |
| 0.7 | 0.08% | 0.14% | 48% | -11.1% | 13.2% | 4.0% |
| 0.8 | 0.57% | 0.09% | 57% | -5.8% | 7.2% | 1.8% |
| 0.85 | 0.53% | 0.07% | 60% | -3.8% | 5.2% | 1.2% |
| 0.9 | 0.39% | 0.04% | 62% | -2.0% | 4.1% | 0.8% |
| 0.925 | 0.29% | 0.03% | 62% | -1.5% | 3.8% | 0.7% |
| 0.95 | 0.19% | 0.02% | 61% | -1.0% | 3.5% | 0.6% |
| 0.975 | 0.10% | 0.01% | 61% | -0.5% | 3.5% | 0.5% |
| 1 | 0.00% | 0.00% | 0% | -0.0% | 3.4% | 0.4% |
| 1.025 | -0.13% | 0.01% | 33% | -0.7% | 3.5% | 0.4% |
| 1.05 | -0.32% | 0.02% | 27% | -1.3% | 3.5% | 0.3% |
| 1.075 | -0.60% | 0.03% | 23% | -2.1% | 3.7% | 0.2% |
| 1.1 | -0.90% | 0.04% | 22% | -2.9% | 4.0% | 0.2% |
| 1.15 | -1.52% | 0.06% | 19% | -4.7% | 4.7% | 0.3% |
| 1.2 | -2.17% | 0.08% | 17% | -6.5% | 5.7% | 0.3% |
| 1.25 | -2.82% | 0.10% | 16% | -8.3% | 7.2% | 0.4% |
| 1.35 | -4.15% | 0.14% | 14% | -11.9% | 10.2% | 0.5% |
| 1.5 | -5.93% | 0.18% | 12% | -16.8% | 16.6% | 1.0% |
| 1.75 | -7.96% | 0.24% | 10% | -24.8% | 30.0% | 2.5% |
| 2 | -8.78% | 0.27% | 8% | -30.5% | 43.5% | 4.1% |
| 2.5 | -7.09% | 0.26% | 7% | -37.7% | 66.7% | 5.9% |
| 3 | -4.50% | 0.22% | 6% | -36.0% | 81.9% | 5.6% |
| 5 | -0.55% | 0.07% | 1% | -0.2% | 98.8% | 1.1% |
| 10 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 0.4% |

## Along the ratio: chattels and art, declares once, simulated paths, central

| ratio | gain | standard error | beats | bad case | called at entry | called later |
|---|---|---|---|---|---|---|
| 0.5 | -8.64% | 0.43% | 23% | -28.4% | 78.1% | 90.5% |
| 0.6 | -7.22% | 0.32% | 21% | -23.7% | 50.9% | 93.4% |
| 0.7 | -5.39% | 0.24% | 20% | -18.9% | 27.7% | 94.6% |
| 0.8 | -3.59% | 0.16% | 18% | -14.2% | 11.9% | 93.3% |
| 0.85 | -2.70% | 0.13% | 18% | -11.6% | 7.8% | 92.2% |
| 0.9 | -1.83% | 0.10% | 18% | -8.4% | 5.2% | 91.2% |
| 0.925 | -1.36% | 0.08% | 18% | -5.8% | 4.3% | 90.3% |
| 0.95 | -0.86% | 0.07% | 17% | -2.9% | 3.7% | 89.3% |
| 0.975 | -0.44% | 0.04% | 13% | -1.0% | 3.5% | 88.4% |
| 1 | 0.00% | 0.00% | 0% | -0.0% | 3.4% | 87.6% |
| 1.025 | 0.39% | 0.03% | 86% | -0.2% | 3.5% | 86.6% |
| 1.05 | 0.87% | 0.05% | 84% | -0.8% | 3.7% | 85.3% |
| 1.075 | 1.30% | 0.06% | 84% | -1.7% | 4.2% | 84.5% |
| 1.1 | 1.71% | 0.08% | 84% | -2.8% | 4.9% | 83.5% |
| 1.15 | 2.47% | 0.11% | 83% | -4.6% | 6.6% | 81.3% |
| 1.2 | 3.26% | 0.13% | 84% | -4.9% | 8.8% | 79.9% |
| 1.25 | 3.90% | 0.15% | 84% | -5.3% | 11.9% | 78.2% |
| 1.35 | 4.87% | 0.17% | 85% | -5.1% | 19.9% | 75.3% |
| 1.5 | 5.37% | 0.20% | 85% | -4.6% | 34.8% | 75.1% |
| 1.75 | 4.82% | 0.20% | 73% | -1.6% | 58.7% | 78.3% |
| 2 | 3.02% | 0.17% | 50% | -0.2% | 78.1% | 82.9% |
| 2.5 | 0.64% | 0.10% | 14% | -0.2% | 95.2% | 86.8% |
| 3 | -0.04% | 0.04% | 3% | -0.2% | 99.0% | 87.5% |
| 5 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 87.6% |
| 10 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 87.6% |

## Along the ratio: chattels and art, every 5 years, simulated paths, central

| ratio | gain | standard error | beats | bad case | called at entry | called later |
|---|---|---|---|---|---|---|
| 0.5 | -7.15% | 0.30% | 22% | -22.9% | 78.1% | 11.5% |
| 0.6 | -3.90% | 0.19% | 24% | -17.7% | 50.9% | 15.7% |
| 0.7 | -1.20% | 0.13% | 36% | -12.3% | 27.7% | 11.8% |
| 0.8 | 0.16% | 0.09% | 50% | -7.0% | 11.9% | 7.2% |
| 0.85 | 0.33% | 0.07% | 56% | -4.6% | 7.8% | 5.2% |
| 0.9 | 0.31% | 0.04% | 59% | -2.7% | 5.2% | 3.5% |
| 0.925 | 0.26% | 0.03% | 60% | -1.7% | 4.3% | 2.9% |
| 0.95 | 0.18% | 0.02% | 60% | -1.0% | 3.7% | 2.1% |
| 0.975 | 0.09% | 0.01% | 60% | -0.5% | 3.5% | 1.9% |
| 1 | 0.00% | 0.00% | 0% | -0.0% | 3.4% | 1.5% |
| 1.025 | -0.13% | 0.01% | 33% | -0.7% | 3.5% | 1.3% |
| 1.05 | -0.32% | 0.02% | 28% | -1.3% | 3.7% | 1.2% |
| 1.075 | -0.60% | 0.03% | 24% | -2.2% | 4.2% | 1.0% |
| 1.1 | -0.89% | 0.04% | 22% | -2.9% | 4.9% | 0.9% |
| 1.15 | -1.50% | 0.06% | 19% | -4.7% | 6.6% | 0.8% |
| 1.2 | -2.13% | 0.08% | 17% | -6.5% | 8.8% | 0.9% |
| 1.25 | -2.71% | 0.10% | 16% | -8.3% | 11.9% | 1.1% |
| 1.35 | -3.74% | 0.13% | 14% | -11.8% | 19.9% | 1.8% |
| 1.5 | -4.72% | 0.16% | 11% | -16.3% | 34.8% | 3.5% |
| 1.75 | -4.81% | 0.17% | 8% | -22.3% | 58.7% | 6.1% |
| 2 | -3.35% | 0.15% | 5% | -23.9% | 78.1% | 6.4% |
| 2.5 | -1.10% | 0.10% | 2% | -0.2% | 95.2% | 3.6% |
| 3 | -0.42% | 0.06% | 1% | -0.2% | 99.0% | 2.1% |
| 5 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 1.5% |
| 10 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 1.5% |

## Along the ratio: other, declares once, simulated paths, central

| ratio | gain | standard error | beats | bad case | called at entry | called later |
|---|---|---|---|---|---|---|
| 0.5 | -8.71% | 0.42% | 22% | -28.8% | 64.3% | 89.0% |
| 0.6 | -7.06% | 0.32% | 21% | -24.1% | 39.7% | 92.5% |
| 0.7 | -5.14% | 0.24% | 20% | -19.0% | 20.8% | 92.5% |
| 0.8 | -3.53% | 0.16% | 19% | -14.6% | 9.6% | 90.5% |
| 0.85 | -2.62% | 0.12% | 18% | -11.5% | 6.6% | 89.1% |
| 0.9 | -1.78% | 0.09% | 19% | -7.7% | 4.7% | 87.3% |
| 0.925 | -1.28% | 0.08% | 19% | -5.5% | 4.0% | 86.4% |
| 0.95 | -0.88% | 0.06% | 15% | -2.9% | 3.6% | 85.0% |
| 0.975 | -0.46% | 0.04% | 13% | -1.0% | 3.5% | 84.1% |
| 1 | 0.00% | 0.00% | 0% | -0.0% | 3.4% | 83.0% |
| 1.025 | 0.44% | 0.04% | 88% | -0.1% | 3.5% | 81.6% |
| 1.05 | 0.92% | 0.06% | 86% | -0.6% | 3.6% | 80.0% |
| 1.075 | 1.39% | 0.08% | 85% | -1.3% | 4.0% | 78.9% |
| 1.1 | 1.83% | 0.09% | 85% | -2.4% | 4.5% | 77.8% |
| 1.15 | 2.60% | 0.12% | 84% | -4.4% | 5.6% | 75.5% |
| 1.2 | 3.32% | 0.14% | 84% | -5.1% | 7.5% | 73.2% |
| 1.25 | 4.05% | 0.16% | 85% | -5.7% | 9.6% | 71.0% |
| 1.35 | 5.24% | 0.20% | 86% | -6.8% | 15.0% | 68.0% |
| 1.5 | 6.19% | 0.24% | 85% | -6.4% | 26.5% | 66.8% |
| 1.75 | 6.44% | 0.25% | 82% | -3.3% | 46.0% | 68.8% |
| 2 | 5.40% | 0.24% | 68% | -0.9% | 64.3% | 72.5% |
| 2.5 | 2.30% | 0.18% | 33% | -0.2% | 87.0% | 79.4% |
| 3 | 0.61% | 0.11% | 12% | -0.2% | 96.2% | 82.2% |
| 5 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 83.0% |
| 10 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 83.0% |

## Along the ratio: other, every 5 years, simulated paths, central

| ratio | gain | standard error | beats | bad case | called at entry | called later |
|---|---|---|---|---|---|---|
| 0.5 | -6.24% | 0.27% | 21% | -22.8% | 64.3% | 13.7% |
| 0.6 | -2.94% | 0.18% | 29% | -17.3% | 39.7% | 12.2% |
| 0.7 | -0.64% | 0.13% | 42% | -11.9% | 20.8% | 8.4% |
| 0.8 | 0.38% | 0.09% | 54% | -6.6% | 9.6% | 4.5% |
| 0.85 | 0.44% | 0.07% | 58% | -4.2% | 6.6% | 3.0% |
| 0.9 | 0.36% | 0.04% | 61% | -2.2% | 4.7% | 1.9% |
| 0.925 | 0.28% | 0.03% | 62% | -1.6% | 4.0% | 1.6% |
| 0.95 | 0.18% | 0.02% | 61% | -1.0% | 3.6% | 1.3% |
| 0.975 | 0.10% | 0.01% | 61% | -0.5% | 3.5% | 1.1% |
| 1 | 0.00% | 0.00% | 0% | -0.0% | 3.4% | 0.9% |
| 1.025 | -0.13% | 0.01% | 32% | -0.7% | 3.5% | 0.8% |
| 1.05 | -0.33% | 0.02% | 27% | -1.3% | 3.6% | 0.8% |
| 1.075 | -0.60% | 0.03% | 23% | -2.1% | 4.0% | 0.6% |
| 1.1 | -0.90% | 0.04% | 22% | -2.9% | 4.5% | 0.5% |
| 1.15 | -1.51% | 0.06% | 19% | -4.7% | 5.6% | 0.4% |
| 1.2 | -2.15% | 0.08% | 17% | -6.6% | 7.5% | 0.6% |
| 1.25 | -2.77% | 0.10% | 16% | -8.3% | 9.6% | 0.7% |
| 1.35 | -3.95% | 0.13% | 14% | -11.8% | 15.0% | 1.0% |
| 1.5 | -5.26% | 0.17% | 11% | -16.7% | 26.5% | 2.3% |
| 1.75 | -6.24% | 0.20% | 9% | -23.6% | 46.0% | 4.5% |
| 2 | -5.49% | 0.20% | 7% | -27.7% | 64.3% | 5.9% |
| 2.5 | -2.82% | 0.16% | 4% | -26.4% | 87.0% | 5.1% |
| 3 | -1.07% | 0.10% | 2% | -0.2% | 96.2% | 2.6% |
| 5 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 0.9% |
| 10 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 0.9% |

## Cases: property, declares once, simulated paths

| case | best over | gain | best under | gain | honest called at entry | honest called later |
|---|---|---|---|---|---|---|
| central | 1.15 | 1.46% | none |  | 3.43% | 99.40% |
| sigma low | 1.1 | 0.96% | none |  | 3.43% | 99.90% |
| sigma high | 1.25 | 2.34% | none |  | 3.43% | 97.78% |
| entry margin 2 sigma | 1.2 | 2.77% | none |  | 0.07% | 99.40% |
| later margin 1 sigma | 1.15 | 1.37% | none |  | 3.43% | 99.95% |
| later margin 3 sigma | 1.15 | 1.55% | none |  | 3.43% | 98.05% |
| correlation 0 | 1.15 | 1.68% | none |  | 0.57% | 99.20% |
| correlation 0.6 | 1.15 | 1.26% | none |  | 8.43% | 99.60% |
| look rate 1% a year of age | 1.15 | 1.48% | none |  | 3.43% | 96.85% |
| look rate 5% a year of age | 1.15 | 1.30% | none |  | 3.43% | 99.88% |
| one error draw for life | 1.15 | 1.53% | none |  | 3.05% | 98.95% |
| each new declaration also looked at | 1.15 | 1.46% | none |  | 3.43% | 99.40% |
| price 0.8 of true | 1.075 | 0.69% | none |  | 3.43% | 99.40% |
| fee GBP 100k | 1.1 | 1.27% | none |  | 3.43% | 99.40% |
| GBP 0.5m | 1.05 | 0.21% | none |  | 3.43% | 99.40% |
| GBP 100m | 1.15 | 1.85% | none |  | 3.43% | 99.40% |
| ended by death | 1.1 | 0.35% | none |  | 3.43% | 99.40% |
| end-point rule | 1.15 | 1.58% | none |  | 3.43% | 99.40% |

## Cases: property, every 5 years, simulated paths

| case | best over | gain | best under | gain | honest called at entry | honest called later |
|---|---|---|---|---|---|---|
| central | none |  | none |  | 3.43% | 24.88% |
| sigma low | none |  | none |  | 3.43% | 36.88% |
| sigma high | none |  | 0.95 | 0.06% | 3.43% | 11.53% |
| entry margin 2 sigma | none |  | none |  | 0.07% | 24.88% |
| later margin 1 sigma | none |  | none |  | 3.43% | 41.12% |
| later margin 3 sigma | none |  | 0.975 | 0.04% | 3.43% | 12.10% |
| correlation 0 | none |  | none |  | 0.57% | 21.95% |
| correlation 0.6 | none |  | none |  | 8.43% | 27.93% |
| look rate 1% a year of age | none |  | 0.975 | 0.04% | 3.43% | 13.73% |
| look rate 5% a year of age | none |  | none |  | 3.43% | 51.68% |
| one error draw for life | none |  | none |  | 3.05% | 23.90% |
| each new declaration also looked at | none |  | none |  | 3.43% | 25.20% |
| price 0.8 of true | none |  | 0.975 | 0.04% | 3.43% | 25.10% |
| fee GBP 100k | none |  | none |  | 3.43% | 24.88% |
| GBP 0.5m | none |  | none |  | 3.43% | 24.88% |
| GBP 100m | none |  | none |  | 3.43% | 24.88% |
| ended by death | none |  | 0.925 | 0.63% | 3.43% | 24.88% |
| end-point rule | none |  | none |  | 3.43% | 24.88% |

## Cases: private company, declares once, simulated paths

| case | best over | gain | best under | gain | honest called at entry | honest called later |
|---|---|---|---|---|---|---|
| central | 2 | 9.02% | none |  | 3.43% | 71.03% |
| sigma low | 1.5 | 4.33% | none |  | 3.43% | 91.75% |
| sigma high | 2.5 | 13.78% | none |  | 3.43% | 54.30% |
| entry margin 2 sigma | 2.5 | 16.97% | none |  | 0.07% | 71.03% |
| later margin 1 sigma | 1.75 | 7.55% | none |  | 3.43% | 93.83% |
| later margin 3 sigma | 2 | 10.08% | none |  | 3.43% | 42.43% |
| correlation 0 | 2 | 10.70% | none |  | 0.57% | 64.10% |
| correlation 0.6 | 2 | 7.48% | none |  | 8.43% | 78.57% |
| look rate 1% a year of age | 2 | 9.52% | none |  | 3.43% | 56.97% |
| look rate 5% a year of age | 2 | 8.59% | none |  | 3.43% | 81.45% |
| one error draw for life | 2 | 10.37% | none |  | 3.05% | 52.48% |
| each new declaration also looked at | 2 | 9.02% | none |  | 3.43% | 71.03% |
| price 0.8 of true | 1.75 | 6.82% | none |  | 3.43% | 71.33% |
| fee GBP 100k | 2 | 8.77% | none |  | 3.43% | 71.03% |
| GBP 0.5m | 1.5 | 1.83% | none |  | 3.43% | 71.03% |
| GBP 100m | 2 | 10.79% | none |  | 3.43% | 71.03% |
| ended by death | 2 | 1.96% | none |  | 3.43% | 71.03% |
| end-point rule | 2 | 9.74% | none |  | 3.43% | 71.03% |

## Cases: private company, every 5 years, simulated paths

| case | best over | gain | best under | gain | honest called at entry | honest called later |
|---|---|---|---|---|---|---|
| central | none |  | 0.8 | 0.57% | 3.43% | 0.45% |
| sigma low | none |  | 0.9 | 0.26% | 3.43% | 2.83% |
| sigma high | none |  | 0.8 | 0.68% | 3.43% | 0.18% |
| entry margin 2 sigma | none |  | 0.8 | 0.82% | 0.07% | 0.45% |
| later margin 1 sigma | none |  | 0.85 | 0.24% | 3.43% | 8.33% |
| later margin 3 sigma | none |  | 0.8 | 0.62% | 3.43% | 0.00% |
| correlation 0 | none |  | 0.8 | 0.76% | 0.57% | 0.05% |
| correlation 0.6 | none |  | 0.85 | 0.31% | 8.43% | 1.45% |
| look rate 1% a year of age | none |  | 0.8 | 0.60% | 3.43% | 0.12% |
| look rate 5% a year of age | none |  | 0.85 | 0.48% | 3.43% | 1.12% |
| one error draw for life | none |  | 0.8 | 0.57% | 3.05% | 0.38% |
| each new declaration also looked at | none |  | 0.8 | 0.54% | 3.43% | 0.85% |
| price 0.8 of true | none |  | 0.8 | 0.70% | 3.43% | 0.45% |
| fee GBP 100k | none |  | 0.8 | 0.53% | 3.43% | 0.45% |
| GBP 0.5m | none |  | 0.8 | 1.16% | 3.43% | 0.45% |
| GBP 100m | none |  | none |  | 3.43% | 0.45% |
| ended by death | none |  | 0.7 | 4.94% | 3.43% | 0.45% |
| end-point rule | none |  | 0.85 | 0.54% | 3.43% | 0.45% |

## Cases: chattels and art, declares once, simulated paths

| case | best over | gain | best under | gain | honest called at entry | honest called later |
|---|---|---|---|---|---|---|
| central | 1.5 | 5.37% | none |  | 3.43% | 87.60% |
| sigma low | 1.35 | 3.41% | none |  | 3.43% | 95.15% |
| sigma high | 1.75 | 7.70% | none |  | 3.43% | 77.28% |
| entry margin 2 sigma | 1.75 | 9.98% | none |  | 0.07% | 87.60% |
| later margin 1 sigma | 1.5 | 4.81% | none |  | 3.43% | 97.72% |
| later margin 3 sigma | 1.5 | 5.43% | none |  | 3.43% | 69.55% |
| correlation 0 | 1.5 | 6.19% | none |  | 0.57% | 84.25% |
| correlation 0.6 | 1.5 | 4.54% | none |  | 8.43% | 90.67% |
| look rate 1% a year of age | 1.5 | 5.54% | none |  | 3.43% | 77.95% |
| look rate 5% a year of age | 1.5 | 5.08% | none |  | 3.43% | 93.00% |
| one error draw for life | 1.5 | 5.93% | none |  | 3.05% | 77.28% |
| each new declaration also looked at | 1.5 | 5.37% | none |  | 3.43% | 87.60% |
| price 0.8 of true | 1.5 | 3.75% | none |  | 3.43% | 87.83% |
| fee GBP 100k | 1.5 | 5.20% | none |  | 3.43% | 87.60% |
| GBP 0.5m | 1.35 | 1.14% | none |  | 3.43% | 87.60% |
| GBP 100m | 1.5 | 6.56% | none |  | 3.43% | 87.60% |
| ended by death | 1.35 | 1.16% | none |  | 3.43% | 87.60% |
| end-point rule | 1.5 | 5.81% | none |  | 3.43% | 87.60% |

## Cases: chattels and art, every 5 years, simulated paths

| case | best over | gain | best under | gain | honest called at entry | honest called later |
|---|---|---|---|---|---|---|
| central | none |  | 0.85 | 0.33% | 3.43% | 1.52% |
| sigma low | none |  | 0.925 | 0.14% | 3.43% | 5.90% |
| sigma high | none |  | 0.85 | 0.51% | 3.43% | 0.68% |
| entry margin 2 sigma | none |  | 0.8 | 0.59% | 0.07% | 1.52% |
| later margin 1 sigma | none |  | 0.925 | 0.09% | 3.43% | 13.65% |
| later margin 3 sigma | none |  | 0.85 | 0.46% | 3.43% | 0.05% |
| correlation 0 | none |  | 0.85 | 0.54% | 0.57% | 0.45% |
| correlation 0.6 | none |  | 0.9 | 0.16% | 8.43% | 3.35% |
| look rate 1% a year of age | none |  | 0.85 | 0.40% | 3.43% | 0.65% |
| look rate 5% a year of age | none |  | 0.9 | 0.22% | 3.43% | 3.55% |
| one error draw for life | none |  | 0.85 | 0.39% | 3.05% | 1.18% |
| each new declaration also looked at | none |  | 0.85 | 0.31% | 3.43% | 1.93% |
| price 0.8 of true | none |  | 0.85 | 0.43% | 3.43% | 1.52% |
| fee GBP 100k | none |  | 0.9 | 0.29% | 3.43% | 1.52% |
| GBP 0.5m | none |  | 0.85 | 0.73% | 3.43% | 1.52% |
| GBP 100m | none |  | none |  | 3.43% | 1.52% |
| ended by death | none |  | 0.8 | 3.17% | 3.43% | 1.52% |
| end-point rule | none |  | 0.9 | 0.34% | 3.43% | 1.52% |

## Cases: other, declares once, simulated paths

| case | best over | gain | best under | gain | honest called at entry | honest called later |
|---|---|---|---|---|---|---|
| central | 1.75 | 6.44% | none |  | 3.43% | 82.95% |
| sigma low | 1.35 | 3.41% | none |  | 3.43% | 95.15% |
| sigma high | 2 | 10.52% | none |  | 3.43% | 65.55% |
| entry margin 2 sigma | 2 | 12.30% | none |  | 0.07% | 82.95% |
| later margin 1 sigma | 1.5 | 5.55% | none |  | 3.43% | 96.62% |
| later margin 3 sigma | 1.75 | 7.04% | none |  | 3.43% | 60.08% |
| correlation 0 | 1.75 | 7.39% | none |  | 0.57% | 78.05% |
| correlation 0.6 | 1.75 | 5.46% | none |  | 8.43% | 87.17% |
| look rate 1% a year of age | 1.75 | 6.84% | none |  | 3.43% | 71.78% |
| look rate 5% a year of age | 1.5 | 6.11% | none |  | 3.43% | 89.68% |
| one error draw for life | 1.75 | 7.35% | none |  | 3.05% | 69.23% |
| each new declaration also looked at | 1.75 | 6.44% | none |  | 3.43% | 82.95% |
| price 0.8 of true | 1.5 | 4.75% | none |  | 3.43% | 83.25% |
| fee GBP 100k | 1.75 | 6.16% | none |  | 3.43% | 82.95% |
| GBP 0.5m | 1.35 | 1.45% | none |  | 3.43% | 82.95% |
| GBP 100m | 1.75 | 7.79% | none |  | 3.43% | 82.95% |
| ended by death | 1.5 | 1.33% | none |  | 3.43% | 82.95% |
| end-point rule | 1.75 | 6.94% | none |  | 3.43% | 82.95% |

## Cases: other, every 5 years, simulated paths

| case | best over | gain | best under | gain | honest called at entry | honest called later |
|---|---|---|---|---|---|---|
| central | none |  | 0.85 | 0.44% | 3.43% | 0.95% |
| sigma low | none |  | 0.925 | 0.14% | 3.43% | 5.90% |
| sigma high | none |  | 0.8 | 0.62% | 3.43% | 0.35% |
| entry margin 2 sigma | none |  | 0.8 | 0.71% | 0.07% | 0.95% |
| later margin 1 sigma | none |  | 0.9 | 0.16% | 3.43% | 11.35% |
| later margin 3 sigma | none |  | 0.8 | 0.53% | 3.43% | 0.03% |
| correlation 0 | none |  | 0.8 | 0.67% | 0.57% | 0.12% |
| correlation 0.6 | none |  | 0.9 | 0.22% | 8.43% | 2.35% |
| look rate 1% a year of age | none |  | 0.85 | 0.49% | 3.43% | 0.30% |
| look rate 5% a year of age | none |  | 0.85 | 0.33% | 3.43% | 2.30% |
| one error draw for life | none |  | 0.85 | 0.47% | 3.05% | 0.75% |
| each new declaration also looked at | none |  | 0.85 | 0.42% | 3.43% | 1.35% |
| price 0.8 of true | none |  | 0.8 | 0.54% | 3.43% | 0.95% |
| fee GBP 100k | none |  | 0.85 | 0.41% | 3.43% | 0.95% |
| GBP 0.5m | none |  | 0.8 | 0.89% | 3.43% | 0.95% |
| GBP 100m | none |  | none |  | 3.43% | 0.95% |
| ended by death | none |  | 0.7 | 3.84% | 3.43% | 0.95% |
| end-point rule | none |  | 0.85 | 0.45% | 3.43% | 0.95% |


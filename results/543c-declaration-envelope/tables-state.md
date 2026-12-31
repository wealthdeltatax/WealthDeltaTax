# 543c S1d tables: the state's side

Present values, share of the opening value (GBP 10m). S1c central values. Fee rule (WDT.md 4.7): the state bears a call's fee (GBP 20k) when the price is within the triggering margin of the declared value. State position = tax collected - refunds paid - fees borne by the state. "vs 1": against ratio 1 for the same holder, path by path and draw by draw; positive means the state is better off (so fewer refunds and fewer fees count as positive). "gains": share of paths whose mean is above zero. Single assets under chosen ratios: no system-wide total.

## At the holder's best ratio of S1c (before the fee rule), 4.74%

### hand paths

| type | holder | ratio | holder gain, owner pays all | holder gain, fee rule | tax vs 1 | refunds vs 1 | net tax vs 1 | state fees vs 1 | state position vs 1 | 5th to 95th | state gains |
|---|---|---|---|---|---|---|---|---|---|---|---|
| property | declares once | 1.15 | 1.93% | 1.93% | -1.94% | -0.06% | -2.00% | 0.002% | -2.00% | -7.41% to 0.20% | 17% |
| property | every 5 years | 0.95 | 0.19% | 0.19% | -0.48% | 0.28% | -0.19% | -0.01% | -0.20% | -1.87% to 2.24% | 33% |
| private company | declares once | 1.5 | 6.33% | 6.32% | -6.78% | 0.40% | -6.38% | 0.01% | -6.37% | -39.52% to 3.30% | 17% |
| private company | every 5 years | 0.85 | 1.15% | 1.16% | -2.36% | 1.20% | -1.16% | -0.01% | -1.17% | -4.79% to 4.88% | 50% |
| chattels and art | declares once | 1.5 | 7.52% | 7.51% | -8.48% | 0.94% | -7.54% | 0.01% | -7.54% | -46.90% to 1.62% | 17% |
| chattels and art | every 5 years | 0.8 | 1.21% | 1.22% | -2.81% | 1.59% | -1.22% | -0.01% | -1.23% | -5.12% to 6.53% | 50% |
| other | declares once | 1.5 | 7.56% | 7.56% | -8.33% | 0.74% | -7.59% | 0.004% | -7.59% | -47.00% to 1.62% | 17% |
| other | every 5 years | 0.8 | 1.20% | 1.22% | -2.76% | 1.55% | -1.22% | -0.01% | -1.23% | -5.12% to 6.73% | 50% |

### simulated paths

| type | holder | ratio | holder gain, owner pays all | holder gain, fee rule | tax vs 1 | refunds vs 1 | net tax vs 1 | state fees vs 1 | state position vs 1 | 5th to 95th | state gains |
|---|---|---|---|---|---|---|---|---|---|---|---|
| property | declares once | 1.15 | 1.46% | 1.45% | -1.50% | -0.02% | -1.52% | 0.01% | -1.51% | -6.42% to 2.17% | 17% |
| property | every 5 years | none |  |  |  |  |  |  |  |  |  |
| private company | declares once | 1.5 | 5.37% | 5.37% | -5.37% | -0.05% | -5.42% | 0.01% | -5.41% | -22.03% to 4.60% | 13% |
| private company | every 5 years | 0.85 | 0.33% | 0.34% | -1.52% | 1.18% | -0.35% | -0.01% | -0.36% | -4.22% to 4.50% | 44% |
| chattels and art | declares once | 1.75 | 7.70% | 7.69% | -7.71% | -0.03% | -7.74% | 0.01% | -7.74% | -29.49% to 4.65% | 13% |
| chattels and art | every 5 years | 0.85 | 0.51% | 0.51% | -1.76% | 1.25% | -0.51% | -0.01% | -0.52% | -4.27% to 3.71% | 41% |
| other | declares once | 1.75 | 6.44% | 6.43% | -6.46% | -0.04% | -6.51% | 0.01% | -6.50% | -28.46% to 3.20% | 13% |
| other | every 5 years | 0.85 | 0.44% | 0.45% | -1.67% | 1.22% | -0.45% | -0.01% | -0.46% | -4.25% to 4.04% | 42% |

## The holder's best ratio before and after the fee rule

| type | holder | paths | best, owner pays all | gain | best, fee rule | gain | honest holder saves |
|---|---|---|---|---|---|---|---|
| property | declares once | hand | 1.15 | 1.93% | 1.15 | 1.93% | 0.011% |
| property | declares once | simulated | 1.15 | 1.46% | 1.15 | 1.45% | 0.013% |
| property | every 5 years | hand | 0.95 | 0.19% | 0.95 | 0.19% | 0.008% |
| property | every 5 years | simulated | none |  | none |  | 0.010% |
| private company | declares once | hand | 1.5 | 6.33% | 1.5 | 6.32% | 0.024% |
| private company | declares once | simulated | 1.5 | 5.37% | 1.5 | 5.37% | 0.022% |
| private company | every 5 years | hand | 0.85 | 1.15% | 0.85 | 1.16% | 0.007% |
| private company | every 5 years | simulated | 0.85 | 0.33% | 0.85 | 0.34% | 0.008% |
| chattels and art | declares once | hand | 1.5 | 7.52% | 1.5 | 7.51% | 0.023% |
| chattels and art | declares once | simulated | 1.75 | 7.70% | 1.75 | 7.69% | 0.025% |
| chattels and art | every 5 years | hand | 0.8 | 1.21% | 0.8 | 1.22% | 0.008% |
| chattels and art | every 5 years | simulated | 0.85 | 0.51% | 0.85 | 0.51% | 0.008% |
| other | declares once | hand | 1.5 | 7.56% | 1.5 | 7.56% | 0.022% |
| other | declares once | simulated | 1.75 | 6.44% | 1.75 | 6.43% | 0.025% |
| other | every 5 years | hand | 0.8 | 1.20% | 0.8 | 1.22% | 0.007% |
| other | every 5 years | simulated | 0.85 | 0.44% | 0.85 | 0.45% | 0.008% |

## The honest holder: what the state gets (levels)

"once - five": position of declares once less every 5 years, paired; its standard error beside it.

### hand paths

| type | discount | holder | tax | refunds | net tax | state fees | position | once - five | standard error |
|---|---|---|---|---|---|---|---|---|---|
| property | 4.74% | declares once | 53.14% | 0.95% | 52.19% | 0.01% | 52.17% | 1.10% | 0.15% |
| property | 4.74% | every 5 years | 55.20% | 4.12% | 51.09% | 0.01% | 51.08% |  |  |
| property | 1.75% | declares once | 80.42% | 2.27% | 78.15% | 0.01% | 78.14% | 12.20% | 0.30% |
| property | 1.75% | every 5 years | 74.40% | 8.45% | 65.95% | 0.01% | 65.94% |  |  |
| property | no discount | declares once | 105.59% | 3.82% | 101.76% | 0.02% | 101.75% | 23.92% | 0.47% |
| property | no discount | every 5 years | 90.92% | 13.07% | 77.84% | 0.01% | 77.83% |  |  |
| private company | 4.74% | declares once | 49.34% | 1.62% | 47.71% | 0.02% | 47.69% | -2.60% | 0.15% |
| private company | 4.74% | every 5 years | 54.59% | 4.30% | 50.30% | 0.01% | 50.29% |  |  |
| private company | 1.75% | declares once | 79.59% | 3.87% | 75.72% | 0.04% | 75.68% | 11.05% | 0.30% |
| private company | 1.75% | every 5 years | 73.49% | 8.85% | 64.64% | 0.01% | 64.63% |  |  |
| private company | no discount | declares once | 108.91% | 6.51% | 102.41% | 0.05% | 102.36% | 26.41% | 0.46% |
| private company | no discount | every 5 years | 89.67% | 13.71% | 75.96% | 0.01% | 75.96% |  |  |
| chattels and art | 4.74% | declares once | 47.26% | 1.64% | 45.62% | 0.02% | 45.60% | -4.34% | 0.19% |
| chattels and art | 4.74% | every 5 years | 54.25% | 4.30% | 49.95% | 0.01% | 49.94% |  |  |
| chattels and art | 1.75% | declares once | 78.88% | 3.91% | 74.98% | 0.03% | 74.94% | 10.90% | 0.31% |
| chattels and art | 1.75% | every 5 years | 72.90% | 8.85% | 64.05% | 0.01% | 64.04% |  |  |
| chattels and art | no discount | declares once | 110.21% | 6.58% | 103.63% | 0.05% | 103.59% | 28.46% | 0.44% |
| chattels and art | no discount | every 5 years | 88.86% | 13.72% | 75.14% | 0.01% | 75.13% |  |  |
| other | 4.74% | declares once | 48.48% | 1.71% | 46.78% | 0.02% | 46.75% | -3.34% | 0.17% |
| other | 4.74% | every 5 years | 54.40% | 4.30% | 50.10% | 0.01% | 50.10% |  |  |
| other | 1.75% | declares once | 79.68% | 4.08% | 75.61% | 0.03% | 75.57% | 11.26% | 0.30% |
| other | 1.75% | every 5 years | 73.17% | 8.85% | 64.32% | 0.01% | 64.31% |  |  |
| other | no discount | declares once | 110.30% | 6.86% | 103.44% | 0.05% | 103.39% | 27.89% | 0.45% |
| other | no discount | every 5 years | 89.23% | 13.72% | 75.51% | 0.01% | 75.50% |  |  |

### simulated paths

| type | discount | holder | tax | refunds | net tax | state fees | position | once - five | standard error |
|---|---|---|---|---|---|---|---|---|---|
| property | 4.74% | declares once | 67.98% | 0.34% | 67.64% | 0.01% | 67.63% | 0.12% | 0.22% |
| property | 4.74% | every 5 years | 70.42% | 2.90% | 67.51% | 0.01% | 67.50% |  |  |
| property | 1.75% | declares once | 117.72% | 0.81% | 116.91% | 0.02% | 116.90% | 9.59% | 0.50% |
| property | 1.75% | every 5 years | 112.37% | 5.05% | 107.31% | 0.01% | 107.30% |  |  |
| property | no discount | declares once | 167.72% | 1.36% | 166.37% | 0.02% | 166.35% | 20.52% | 0.83% |
| property | no discount | every 5 years | 153.02% | 7.17% | 145.85% | 0.01% | 145.83% |  |  |
| private company | 4.74% | declares once | 67.22% | 0.30% | 66.92% | 0.02% | 66.90% | -0.58% | 0.33% |
| private company | 4.74% | every 5 years | 70.40% | 2.91% | 67.49% | 0.01% | 67.48% |  |  |
| private company | 1.75% | declares once | 124.48% | 0.71% | 123.77% | 0.03% | 123.74% | 16.19% | 0.69% |
| private company | 1.75% | every 5 years | 112.64% | 5.08% | 107.56% | 0.01% | 107.55% |  |  |
| private company | no discount | declares once | 183.63% | 1.20% | 182.43% | 0.04% | 182.39% | 35.98% | 1.12% |
| private company | no discount | every 5 years | 153.64% | 7.22% | 146.42% | 0.01% | 146.41% |  |  |
| chattels and art | 4.74% | declares once | 67.04% | 0.27% | 66.76% | 0.02% | 66.74% | -0.74% | 0.39% |
| chattels and art | 4.74% | every 5 years | 70.40% | 2.91% | 67.49% | 0.01% | 67.48% |  |  |
| chattels and art | 1.75% | declares once | 128.66% | 0.65% | 128.01% | 0.04% | 127.98% | 20.40% | 0.83% |
| chattels and art | 1.75% | every 5 years | 112.66% | 5.08% | 107.58% | 0.01% | 107.57% |  |  |
| chattels and art | no discount | declares once | 193.33% | 1.10% | 192.23% | 0.05% | 192.18% | 45.74% | 1.34% |
| chattels and art | no discount | every 5 years | 153.68% | 7.23% | 146.45% | 0.01% | 146.44% |  |  |
| other | 4.74% | declares once | 67.20% | 0.29% | 66.92% | 0.02% | 66.89% | -0.59% | 0.36% |
| other | 4.74% | every 5 years | 70.40% | 2.91% | 67.49% | 0.01% | 67.48% |  |  |
| other | 1.75% | declares once | 126.62% | 0.68% | 125.94% | 0.04% | 125.91% | 18.34% | 0.76% |
| other | 1.75% | every 5 years | 112.66% | 5.08% | 107.57% | 0.01% | 107.56% |  |  |
| other | no discount | declares once | 188.44% | 1.14% | 187.29% | 0.05% | 187.25% | 40.82% | 1.23% |
| other | no discount | every 5 years | 153.67% | 7.23% | 146.44% | 0.01% | 146.43% |  |  |

## Cost per valuation at which the two holders change places for the state

Cost c per valuation, borne by the state and discounted like the rest: the places change at c = (position once - position five) / (discounted valuations once - five).

| type | paths | discount | ratios | once / five ratio | once - five position | standard error | once - five valuations (discounted) | places change at |
|---|---|---|---|---|---|---|---|---|
| property | hand | 4.74% | both honest | 1 / 1 | 1.10% | 0.15% | 3.25 | GBP 34k |
| property | hand | 4.74% | each at its S1c best | 1.15 / 0.95 | -0.69% | 0.15% | 3.91 | never: every 5 years is ahead at any cost |
| property | hand | 1.75% | both honest | 1 / 1 | 12.20% | 0.30% | 5.21 | GBP 234k |
| property | hand | 1.75% | each at its S1c best | 1.15 / 0.95 | 9.44% | 0.29% | 5.92 | GBP 159k |
| property | hand | no discount | both honest | 1 / 1 | 23.92% | 0.47% | 7.05 | GBP 339k |
| property | hand | no discount | each at its S1c best | 1.15 / 0.95 | 20.15% | 0.45% | 7.81 | GBP 258k |
| private company | hand | 4.74% | both honest | 1 / 1 | -2.60% | 0.15% | 3.70 | never: every 5 years is ahead at any cost |
| private company | hand | 4.74% | each at its S1c best | 1.5 / 0.85 | -7.80% | 0.21% | 4.24 | never: every 5 years is ahead at any cost |
| private company | hand | 1.75% | both honest | 1 / 1 | 11.05% | 0.30% | 6.20 | GBP 178k |
| private company | hand | 1.75% | each at its S1c best | 1.5 / 0.85 | 0.92% | 0.34% | 6.73 | GBP 14k |
| private company | hand | no discount | both honest | 1 / 1 | 26.41% | 0.46% | 8.59 | GBP 307k |
| private company | hand | no discount | each at its S1c best | 1.5 / 0.85 | 10.97% | 0.50% | 9.13 | GBP 120k |
| chattels and art | hand | 4.74% | both honest | 1 / 1 | -4.34% | 0.19% | 3.76 | never: every 5 years is ahead at any cost |
| chattels and art | hand | 4.74% | each at its S1c best | 1.5 / 0.8 | -10.65% | 0.17% | 3.97 | never: every 5 years is ahead at any cost |
| chattels and art | hand | 1.75% | both honest | 1 / 1 | 10.90% | 0.31% | 6.36 | GBP 171k |
| chattels and art | hand | 1.75% | each at its S1c best | 1.5 / 0.8 | -3.17% | 0.29% | 6.50 | never: every 5 years is ahead at any cost |
| chattels and art | hand | no discount | both honest | 1 / 1 | 28.46% | 0.44% | 8.88 | GBP 321k |
| chattels and art | hand | no discount | each at its S1c best | 1.5 / 0.8 | 5.67% | 0.44% | 8.92 | GBP 64k |
| other | hand | 4.74% | both honest | 1 / 1 | -3.34% | 0.17% | 3.74 | never: every 5 years is ahead at any cost |
| other | hand | 4.74% | each at its S1c best | 1.5 / 0.8 | -9.70% | 0.19% | 4.06 | never: every 5 years is ahead at any cost |
| other | hand | 1.75% | both honest | 1 / 1 | 11.26% | 0.30% | 6.29 | GBP 179k |
| other | hand | 1.75% | each at its S1c best | 1.5 / 0.8 | -2.45% | 0.32% | 6.59 | never: every 5 years is ahead at any cost |
| other | hand | no discount | both honest | 1 / 1 | 27.89% | 0.45% | 8.75 | GBP 319k |
| other | hand | no discount | each at its S1c best | 1.5 / 0.8 | 6.00% | 0.48% | 9.02 | GBP 66k |
| property | simulated | 4.74% | both honest | 1 / 1 | 0.12% | 0.22% | 3.22 | GBP 4k (difference within two standard errors) |
| property | simulated | 4.74% | each at its S1c best | 1.15 / 1 | -1.39% | 0.25% | 3.89 | never: every 5 years is ahead at any cost |
| property | simulated | 1.75% | both honest | 1 / 1 | 9.59% | 0.50% | 5.08 | GBP 189k |
| property | simulated | 1.75% | each at its S1c best | 1.15 / 1 | 8.94% | 0.56% | 5.75 | GBP 155k |
| property | simulated | no discount | both honest | 1 / 1 | 20.52% | 0.83% | 6.80 | GBP 302k |
| property | simulated | no discount | each at its S1c best | 1.15 / 1 | 21.05% | 0.92% | 7.48 | GBP 281k |
| private company | simulated | 4.74% | both honest | 1 / 1 | -0.58% | 0.33% | 3.70 | never: every 5 years is ahead at any cost (difference within two standard errors) |
| private company | simulated | 4.74% | each at its S1c best | 1.5 / 0.85 | -5.63% | 0.42% | 4.16 | never: every 5 years is ahead at any cost |
| private company | simulated | 1.75% | both honest | 1 / 1 | 16.19% | 0.69% | 6.06 | GBP 267k |
| private company | simulated | 1.75% | each at its S1c best | 1.5 / 0.85 | 7.38% | 0.87% | 6.61 | GBP 112k |
| private company | simulated | no discount | both honest | 1 / 1 | 35.98% | 1.12% | 8.29 | GBP 434k |
| private company | simulated | no discount | each at its S1c best | 1.5 / 0.85 | 23.24% | 1.38% | 8.94 | GBP 260k |
| chattels and art | simulated | 4.74% | both honest | 1 / 1 | -0.74% | 0.39% | 3.81 | never: every 5 years is ahead at any cost (difference within two standard errors) |
| chattels and art | simulated | 4.74% | each at its S1c best | 1.75 / 0.85 | -7.96% | 0.52% | 4.39 | never: every 5 years is ahead at any cost |
| chattels and art | simulated | 1.75% | both honest | 1 / 1 | 20.40% | 0.83% | 6.35 | GBP 321k |
| chattels and art | simulated | 1.75% | each at its S1c best | 1.75 / 0.85 | 7.94% | 1.12% | 7.01 | GBP 113k |
| chattels and art | simulated | no discount | both honest | 1 / 1 | 45.74% | 1.34% | 8.78 | GBP 521k |
| chattels and art | simulated | no discount | each at its S1c best | 1.75 / 0.85 | 28.36% | 1.82% | 9.55 | GBP 297k |
| other | simulated | 4.74% | both honest | 1 / 1 | -0.59% | 0.36% | 3.75 | never: every 5 years is ahead at any cost (difference within two standard errors) |
| other | simulated | 4.74% | each at its S1c best | 1.75 / 0.85 | -6.63% | 0.47% | 4.45 | never: every 5 years is ahead at any cost |
| other | simulated | 1.75% | both honest | 1 / 1 | 18.34% | 0.76% | 6.20 | GBP 296k |
| other | simulated | 1.75% | each at its S1c best | 1.75 / 0.85 | 7.54% | 0.99% | 6.98 | GBP 108k |
| other | simulated | no discount | both honest | 1 / 1 | 40.82% | 1.23% | 8.52 | GBP 479k |
| other | simulated | no discount | each at its S1c best | 1.75 / 0.85 | 25.23% | 1.60% | 9.40 | GBP 268k |

## Valuations per asset (undiscounted, entry included)

| type | holder | paths | ratio 0.8 | ratio 0.85 | ratio 1 | ratio 1.15 | ratio 1.5 | ratio 1.75 | ratio 2 |
|---|---|---|---|---|---|---|---|---|---|
| property | declares once | hand | 11.9 | 11.7 | 10.7 | 11.6 | 12.1 | 12.1 | 12.1 |
| property | declares once | simulated | 11.7 | 11.3 | 10.5 | 11.2 | 11.9 | 11.9 | 11.9 |
| property | every 5 years | hand | 4.9 | 4.7 | 3.7 | 4.5 | 5.0 | 5.0 | 5.0 |
| property | every 5 years | simulated | 5.1 | 4.9 | 3.7 | 4.3 | 5.1 | 5.1 | 5.1 |
| private company | declares once | hand | 11.9 | 11.8 | 11.8 | 11.9 | 12.5 | 12.7 | 12.8 |
| private company | declares once | simulated | 11.3 | 11.2 | 11.4 | 11.6 | 12.3 | 12.6 | 12.7 |
| private company | every 5 years | hand | 3.5 | 3.4 | 3.2 | 3.3 | 4.1 | 4.4 | 4.6 |
| private company | every 5 years | simulated | 3.6 | 3.4 | 3.1 | 3.1 | 3.9 | 4.3 | 4.4 |
| chattels and art | declares once | hand | 12.1 | 12.1 | 12.0 | 11.9 | 12.2 | 12.6 | 12.8 |
| chattels and art | declares once | simulated | 11.6 | 11.7 | 11.8 | 12.0 | 12.5 | 12.7 | 12.9 |
| chattels and art | every 5 years | hand | 3.3 | 3.2 | 3.1 | 3.2 | 3.7 | 4.1 | 4.3 |
| chattels and art | every 5 years | simulated | 3.3 | 3.2 | 3.0 | 3.0 | 3.5 | 3.9 | 4.2 |
| other | declares once | hand | 12.0 | 12.0 | 11.9 | 11.9 | 12.4 | 12.7 | 12.8 |
| other | declares once | simulated | 11.4 | 11.4 | 11.6 | 11.8 | 12.4 | 12.7 | 12.8 |
| other | every 5 years | hand | 3.4 | 3.3 | 3.1 | 3.2 | 3.9 | 4.3 | 4.5 |
| other | every 5 years | simulated | 3.4 | 3.3 | 3.0 | 3.1 | 3.7 | 4.1 | 4.3 |

## State position against ratio 1, 4.74%, simulated paths

Mean [5th to 95th], share of paths where the state gains.

| ratio | property, declares once | property, every 5 years | private company, declares once | private company, every 5 years | chattels and art, declares once | chattels and art, every 5 years | other, declares once | other, every 5 years |
|---|---|---|---|---|---|---|---|---|
| 0.8 | 3.47% [-6.4% to 11.0%], 78% | 2.61% [-4.9% to 9.0%], 76% | 3.53% [-6.9% to 14.2%], 81% | -0.21% [-5.8% to 6.8%], 49% | 3.57% [-7.8% to 15.9%], 80% | -0.52% [-5.8% to 6.1%], 43% | 3.49% [-7.4% to 14.5%], 81% | -0.41% [-5.8% to 6.5%], 45% |
| 0.85 | 2.61% [-4.6% to 8.1%], 81% | 1.33% [-4.0% to 6.4%], 75% | 2.66% [-5.7% to 11.5%], 81% | -0.36% [-4.2% to 4.5%], 44% | 2.76% [-5.7% to 12.4%], 82% | -0.52% [-4.3% to 3.7%], 41% | 2.59% [-6.0% to 11.5%], 81% | -0.46% [-4.3% to 4.0%], 42% |
| 1 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 |
| 1.15 | -1.51% [-6.4% to 2.2%], 17% | 1.00% [-1.7% to 4.9%], 76% | -2.47% [-10.3% to 4.5%], 16% | 1.49% [-1.3% to 4.7%], 80% | -2.45% [-10.7% to 4.9%], 15% | 1.51% [-1.3% to 4.7%], 81% | -2.59% [-11.1% to 4.4%], 15% | 1.51% [-1.3% to 4.7%], 81% |
| 1.5 | -0.01% [0 to 0], 13% | 0.02% [0 to 0], 14% | -5.41% [-22.0% to 4.6%], 13% | 4.66% [-1.5% to 16.3%], 87% | -6.75% [-24.5% to 7.1%], 13% | 5.63% [-2.1% to 16.7%], 88% | -6.21% [-24.1% to 6.5%], 14% | 5.22% [-2.0% to 16.7%], 88% |
| 1.75 | 0.01% [0 to 0], 13% | 0.01% [0 to 0], 13% | -4.91% [-25.9% to 1.6%], 15% | 4.70% [-0.004% to 22.3%], 81% | -7.74% [-29.5% to 4.7%], 13% | 7.17% [-1.5% to 23.9%], 88% | -6.50% [-28.5% to 3.2%], 13% | 6.16% [-0.7% to 23.6%], 86% |
| 2 | 0.01% [0 to 0], 13% | 0.01% [0 to 0], 13% | -3.16% [-24.7% to 0.2%], 16% | 3.20% [0 to 23.9%], 61% | -7.48% [-33.7% to 2.0%], 12% | 7.23% [0 to 29.6%], 86% | -5.51% [-31.6% to 0.8%], 16% | 5.36% [0 to 27.6%], 77% |

## State position against ratio 1, 1.75%, simulated paths

Mean [5th to 95th], share of paths where the state gains.

| ratio | property, declares once | property, every 5 years | private company, declares once | private company, every 5 years | chattels and art, declares once | chattels and art, every 5 years | other, declares once | other, every 5 years |
|---|---|---|---|---|---|---|---|---|
| 0.8 | -2.32% [-19.9% to 9.7%], 46% | -0.29% [-13.9% to 9.5%], 57% | 0.09% [-22.0% to 11.9%], 58% | 5.70% [-4.8% to 18.6%], 92% | 0.47% [-24.5% to 14.5%], 58% | 6.18% [-4.0% to 19.1%], 92% | 0.33% [-23.0% to 12.3%], 58% | 5.96% [-4.5% to 18.9%], 92% |
| 0.85 | -0.83% [-14.4% to 7.7%], 52% | 1.31% [-9.5% to 9.4%], 73% | 0.27% [-16.7% to 9.2%], 60% | 4.40% [-3.5% to 13.6%], 92% | 0.82% [-19.2% to 10.9%], 63% | 4.60% [-2.9% to 13.6%], 92% | 0.49% [-18.4% to 9.5%], 60% | 4.52% [-3.2% to 13.6%], 93% |
| 1 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 |
| 1.15 | -0.65% [-7.8% to 7.8%], 36% | -1.28% [-8.4% to 3.3%], 27% | -1.50% [-9.7% to 14.5%], 32% | -2.48% [-10.1% to 2.1%], 22% | -1.32% [-9.5% to 19.6%], 32% | -2.56% [-10.2% to 2.1%], 22% | -1.65% [-9.9% to 15.4%], 30% | -2.53% [-10.1% to 2.1%], 22% |
| 1.5 | -0.002% [0 to 0], 14% | -0.01% [0 to 0], 14% | -4.41% [-27.4% to 20.9%], 28% | -1.62% [-19.5% to 11.7%], 45% | -5.86% [-29.4% to 30.2%], 29% | -2.15% [-21.3% to 12.0%], 44% | -5.22% [-29.3% to 26.4%], 28% | -1.90% [-20.2% to 11.8%], 44% |
| 1.75 | 0.01% [0 to 0], 13% | 0.01% [0 to 0], 13% | -4.54% [-34.9% to 14.0%], 26% | 0.22% [-16.7% to 18.0%], 51% | -7.86% [-39.4% to 26.7%], 26% | -0.08% [-22.4% to 20.0%], 54% | -6.29% [-38.0% to 20.4%], 26% | 0.14% [-19.7% to 19.0%], 53% |
| 2 | 0.01% [0 to 0], 13% | 0.01% [0 to 0], 13% | -3.08% [-37.5% to 2.1%], 23% | 0.75% [-9.4% to 19.5%], 44% | -8.41% [-48.0% to 19.2%], 23% | 1.50% [-21.0% to 26.2%], 59% | -5.74% [-44.7% to 11.6%], 24% | 1.15% [-16.9% to 24.5%], 54% |

## State position against ratio 1, no discount, simulated paths

Mean [5th to 95th], share of paths where the state gains.

| ratio | property, declares once | property, every 5 years | private company, declares once | private company, every 5 years | chattels and art, declares once | chattels and art, every 5 years | other, declares once | other, every 5 years |
|---|---|---|---|---|---|---|---|---|
| 0.8 | -8.27% [-34.0% to 9.4%], 29% | -2.72% [-24.1% to 17.0%], 48% | -4.27% [-39.0% to 13.8%], 44% | 13.65% [-9.2% to 39.4%], 98% | -3.89% [-43.6% to 15.0%], 45% | 15.12% [-3.3% to 40.3%], 98% | -3.86% [-39.5% to 14.3%], 42% | 14.49% [-7.2% to 40.3%], 98% |
| 0.85 | -4.56% [-24.6% to 8.3%], 35% | 1.87% [-16.4% to 19.5%], 70% | -2.84% [-30.4% to 10.8%], 48% | 10.73% [-3.5% to 28.6%], 98% | -2.06% [-35.6% to 11.4%], 50% | 11.39% [-1.4% to 28.9%], 98% | -2.37% [-32.9% to 11.0%], 46% | 11.12% [-2.3% to 28.7%], 98% |
| 1 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 | 0 [0 to 0], 0 |
| 1.15 | 0.53% [-9.6% to 14.7%], 46% | -4.35% [-18.5% to 1.7%], 11% | 0.15% [-11.5% to 26.5%], 43% | -7.81% [-21.9% to 0], 4% | 0.65% [-11.6% to 37.2%], 42% | -8.02% [-22.8% to 0], 4% | 0.06% [-11.7% to 30.0%], 41% | -7.95% [-21.9% to 0], 4% |
| 1.5 | 0.005% [0 to 0], 14% | -0.05% [0 to 0], 14% | -2.01% [-35.7% to 42.6%], 40% | -10.23% [-45.7% to 6.8%], 17% | -3.02% [-37.1% to 62.5%], 39% | -12.80% [-48.8% to 7.0%], 16% | -2.54% [-36.7% to 53.2%], 39% | -11.67% [-47.4% to 6.9%], 17% |
| 1.75 | 0.01% [0 to 0], 13% | 0.01% [0 to 0], 13% | -2.97% [-50.2% to 35.8%], 35% | -5.98% [-42.8% to 11.5%], 29% | -5.99% [-54.5% to 60.2%], 35% | -10.09% [-56.2% to 14.9%], 28% | -4.47% [-54.5% to 47.9%], 35% | -8.19% [-50.3% to 14.3%], 29% |
| 2 | 0.01% [0 to 0], 13% | 0.01% [0 to 0], 13% | -2.29% [-46.4% to 11.1%], 27% | -2.62% [-32.8% to 11.0%], 30% | -7.62% [-73.7% to 52.2%], 31% | -6.44% [-54.8% to 21.6%], 36% | -4.67% [-67.9% to 37.8%], 32% | -4.65% [-43.9% to 18.2%], 34% |

Every ratio, both path sets, and all five quantities with their spreads: `state.csv`.


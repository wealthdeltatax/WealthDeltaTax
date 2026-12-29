# 543c S1 extension tables

Gain: mean present value (4.74%) of net tax and fees saved against ratio 1 for the same holder, share of the opening value. "none": no ratio that side gains more than two standard errors (hand paths: of the draws; simulated: across paths). "beats": share of paths whose expected gain is above zero. "bad case": 5th percentile of the gain over paths and draws. Central: entry margin 1 sigma, later 2 sigma, correlation 0.3, look rate 2% a year of the figure's age, errors afresh at each look, price true, fee GBP 20k, GBP 10m, sale at year 30, area rule. design-ext.md.

## Honest holders (ratio 1), central

| type | holder | paths | called at entry | called later, at least once | called ever |
|---|---|---|---|---|---|
| property | declares once | hand | 3.20% | 83.43% | 84.00% |
| property | declares once | simulated | 3.43% | 99.40% | 99.40% |
| property | every 5 years | hand | 3.20% | 21.17% | 23.77% |
| property | every 5 years | simulated | 3.43% | 24.88% | 27.45% |
| private company | declares once | hand | 3.20% | 66.43% | 67.43% |
| private company | declares once | simulated | 3.43% | 87.60% | 88.00% |
| private company | every 5 years | hand | 3.20% | 4.87% | 7.97% |
| private company | every 5 years | simulated | 3.43% | 1.52% | 4.83% |
| chattels and art | declares once | hand | 3.20% | 52.30% | 53.63% |
| chattels and art | declares once | simulated | 3.43% | 77.28% | 77.98% |
| chattels and art | every 5 years | hand | 3.20% | 1.67% | 4.87% |
| chattels and art | every 5 years | simulated | 3.43% | 0.68% | 4.08% |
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
| private company | hand | 47.80% | 50.31% |
| private company | simulated | 67.02% | 67.50% |
| chattels and art | hand | 45.69% | 49.96% |
| chattels and art | simulated | 66.84% | 67.50% |
| other | hand | 46.85% | 50.11% |
| other | simulated | 67.00% | 67.49% |

## First-body flags apart from auctions, central, simulated paths

Flag: the first blind estimate differs by more than the margin (1 sigma at entry, 2 sigma later). Valuations per asset: one for each look, two more for each flag. "over the holding" is after entry, years 1 to 29.

### property, declares once

| ratio | entry: flagged | entry: auction | later, per look: flagged | later, per look: auction | later looks | later flags | later auctions | valuations at entry | valuations over the holding |
|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 100.0% | 100.00% | 63.82% | 52.18% | 3.9 | 2.50 | 2.04 | 3.00 | 8.9 |
| 0.8 | 89.2% | 75.12% | 65.29% | 54.00% | 3.9 | 2.52 | 2.08 | 2.78 | 8.9 |
| 0.9 | 54.1% | 22.15% | 66.80% | 55.66% | 3.8 | 2.54 | 2.11 | 2.08 | 8.9 |
| 1 | 31.7% | 3.43% | 63.82% | 52.18% | 3.9 | 2.50 | 2.04 | 1.63 | 8.9 |
| 1.1 | 50.7% | 18.18% | 61.53% | 49.62% | 4.0 | 2.46 | 1.98 | 2.01 | 8.9 |
| 1.25 | 89.2% | 75.12% | 62.30% | 50.45% | 4.0 | 2.48 | 2.01 | 2.78 | 8.9 |
| 1.5 | 99.9% | 99.70% | 63.82% | 52.20% | 3.9 | 2.50 | 2.04 | 3.00 | 8.9 |
| 2 | 100.0% | 100.00% | 63.82% | 52.18% | 3.9 | 2.50 | 2.04 | 3.00 | 8.9 |
| 5 | 100.0% | 100.00% | 63.82% | 52.18% | 3.9 | 2.50 | 2.04 | 3.00 | 8.9 |

### property, every 5 years

| ratio | entry: flagged | entry: auction | later, per look: flagged | later, per look: auction | later looks | later flags | later auctions | valuations at entry | valuations over the holding |
|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 100.0% | 100.00% | 38.99% | 23.74% | 1.2 | 0.46 | 0.28 | 3.00 | 2.1 |
| 0.8 | 89.2% | 75.12% | 46.33% | 31.17% | 1.2 | 0.55 | 0.37 | 2.78 | 2.3 |
| 0.9 | 54.1% | 22.15% | 50.42% | 34.41% | 1.2 | 0.60 | 0.41 | 2.08 | 2.4 |
| 1 | 31.7% | 3.43% | 38.99% | 23.74% | 1.2 | 0.46 | 0.28 | 1.63 | 2.1 |
| 1.1 | 50.7% | 18.18% | 32.58% | 17.01% | 1.2 | 0.39 | 0.20 | 2.01 | 2.0 |
| 1.25 | 89.2% | 75.12% | 38.21% | 22.84% | 1.2 | 0.45 | 0.27 | 2.78 | 2.1 |
| 1.5 | 99.9% | 99.70% | 39.05% | 23.80% | 1.2 | 0.46 | 0.28 | 3.00 | 2.1 |
| 2 | 100.0% | 100.00% | 38.99% | 23.74% | 1.2 | 0.46 | 0.28 | 3.00 | 2.1 |
| 5 | 100.0% | 100.00% | 38.99% | 23.74% | 1.2 | 0.46 | 0.28 | 3.00 | 2.1 |

### private company, declares once

| ratio | entry: flagged | entry: auction | later, per look: flagged | later, per look: auction | later looks | later flags | later auctions | valuations at entry | valuations over the holding |
|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 90.5% | 78.12% | 39.72% | 22.06% | 5.3 | 2.12 | 1.18 | 2.81 | 9.6 |
| 0.8 | 44.0% | 11.92% | 42.49% | 24.16% | 5.1 | 2.16 | 1.23 | 1.88 | 9.4 |
| 0.9 | 34.7% | 5.17% | 39.91% | 21.96% | 5.3 | 2.11 | 1.16 | 1.69 | 9.5 |
| 1 | 31.7% | 3.43% | 37.24% | 19.27% | 5.6 | 2.08 | 1.07 | 1.63 | 9.7 |
| 1.1 | 34.1% | 4.88% | 34.41% | 17.16% | 5.8 | 2.01 | 1.00 | 1.68 | 9.8 |
| 1.25 | 44.0% | 11.92% | 31.57% | 14.87% | 6.1 | 1.94 | 0.91 | 1.88 | 10.0 |
| 1.5 | 64.7% | 34.77% | 30.36% | 14.11% | 6.2 | 1.90 | 0.88 | 2.29 | 10.0 |
| 2 | 90.5% | 78.12% | 34.90% | 17.49% | 5.8 | 2.03 | 1.02 | 2.81 | 9.9 |
| 5 | 100.0% | 100.00% | 37.24% | 19.27% | 5.6 | 2.08 | 1.07 | 3.00 | 9.7 |

### private company, every 5 years

| ratio | entry: flagged | entry: auction | later, per look: flagged | later, per look: auction | later looks | later flags | later auctions | valuations at entry | valuations over the holding |
|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 90.5% | 78.12% | 21.07% | 9.72% | 1.2 | 0.25 | 0.12 | 2.81 | 1.7 |
| 0.8 | 44.0% | 11.92% | 21.67% | 6.15% | 1.2 | 0.26 | 0.07 | 1.88 | 1.7 |
| 0.9 | 34.7% | 5.17% | 14.81% | 2.95% | 1.2 | 0.18 | 0.04 | 1.69 | 1.5 |
| 1 | 31.7% | 3.43% | 10.33% | 1.28% | 1.2 | 0.12 | 0.02 | 1.63 | 1.4 |
| 1.1 | 34.1% | 4.88% | 8.48% | 0.75% | 1.2 | 0.10 | 0.01 | 1.68 | 1.4 |
| 1.25 | 44.0% | 11.92% | 9.53% | 0.96% | 1.2 | 0.11 | 0.01 | 1.88 | 1.4 |
| 1.5 | 64.7% | 34.77% | 15.28% | 2.91% | 1.2 | 0.18 | 0.03 | 2.29 | 1.6 |
| 2 | 90.5% | 78.12% | 17.34% | 5.37% | 1.2 | 0.21 | 0.06 | 2.81 | 1.6 |
| 5 | 100.0% | 100.00% | 10.33% | 1.28% | 1.2 | 0.12 | 0.02 | 3.00 | 1.4 |

### chattels and art, declares once

| ratio | entry: flagged | entry: auction | later, per look: flagged | later, per look: auction | later looks | later flags | later auctions | valuations at entry | valuations over the holding |
|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 77.1% | 52.40% | 36.75% | 19.12% | 5.5 | 2.04 | 1.06 | 2.54 | 9.6 |
| 0.8 | 38.9% | 8.03% | 36.68% | 17.65% | 5.6 | 2.07 | 1.00 | 1.78 | 9.8 |
| 0.9 | 33.4% | 4.32% | 34.15% | 15.50% | 5.9 | 2.03 | 0.92 | 1.67 | 10.0 |
| 1 | 31.7% | 3.43% | 31.30% | 13.59% | 6.2 | 1.95 | 0.85 | 1.63 | 10.2 |
| 1.1 | 33.1% | 4.12% | 28.82% | 11.95% | 6.5 | 1.87 | 0.77 | 1.66 | 10.2 |
| 1.25 | 38.9% | 8.03% | 26.15% | 10.13% | 6.8 | 1.78 | 0.69 | 1.78 | 10.4 |
| 1.5 | 52.7% | 20.45% | 23.94% | 8.82% | 7.0 | 1.69 | 0.62 | 2.05 | 10.4 |
| 2 | 77.1% | 52.40% | 25.58% | 9.92% | 6.8 | 1.75 | 0.68 | 2.54 | 10.4 |
| 5 | 99.9% | 99.67% | 31.31% | 13.59% | 6.2 | 1.96 | 0.85 | 3.00 | 10.2 |

### chattels and art, every 5 years

| ratio | entry: flagged | entry: auction | later, per look: flagged | later, per look: auction | later looks | later flags | later auctions | valuations at entry | valuations over the holding |
|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 77.1% | 52.40% | 26.01% | 10.48% | 1.2 | 0.31 | 0.12 | 2.54 | 1.8 |
| 0.8 | 38.9% | 8.03% | 14.73% | 2.31% | 1.2 | 0.18 | 0.03 | 1.78 | 1.5 |
| 0.9 | 33.4% | 4.32% | 10.35% | 1.03% | 1.2 | 0.12 | 0.01 | 1.67 | 1.4 |
| 1 | 31.7% | 3.43% | 7.77% | 0.57% | 1.2 | 0.09 | 0.01 | 1.63 | 1.4 |
| 1.1 | 33.1% | 4.12% | 6.73% | 0.27% | 1.2 | 0.08 | 0.00 | 1.66 | 1.4 |
| 1.25 | 38.9% | 8.03% | 7.28% | 0.46% | 1.2 | 0.09 | 0.01 | 1.78 | 1.4 |
| 1.5 | 52.7% | 20.45% | 11.21% | 1.17% | 1.2 | 0.13 | 0.01 | 2.05 | 1.5 |
| 2 | 77.1% | 52.40% | 17.72% | 4.26% | 1.2 | 0.21 | 0.05 | 2.54 | 1.6 |
| 5 | 99.9% | 99.67% | 7.92% | 0.71% | 1.2 | 0.09 | 0.01 | 3.00 | 1.4 |

### other, declares once

| ratio | entry: flagged | entry: auction | later, per look: flagged | later, per look: auction | later looks | later flags | later auctions | valuations at entry | valuations over the holding |
|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 83.8% | 64.28% | 37.88% | 20.42% | 5.5 | 2.07 | 1.12 | 2.68 | 9.6 |
| 0.8 | 40.9% | 9.57% | 39.24% | 20.47% | 5.4 | 2.11 | 1.10 | 1.82 | 9.6 |
| 0.9 | 33.9% | 4.65% | 36.80% | 18.21% | 5.6 | 2.07 | 1.02 | 1.68 | 9.8 |
| 1 | 31.7% | 3.43% | 33.93% | 16.10% | 5.9 | 2.01 | 0.95 | 1.63 | 9.9 |
| 1.1 | 33.5% | 4.45% | 31.27% | 14.18% | 6.2 | 1.94 | 0.88 | 1.67 | 10.1 |
| 1.25 | 40.9% | 9.57% | 28.47% | 12.11% | 6.5 | 1.84 | 0.78 | 1.82 | 10.2 |
| 1.5 | 57.8% | 26.47% | 26.79% | 11.02% | 6.7 | 1.79 | 0.74 | 2.16 | 10.3 |
| 2 | 83.8% | 64.28% | 29.76% | 13.08% | 6.4 | 1.89 | 0.83 | 2.68 | 10.2 |
| 5 | 100.0% | 100.00% | 33.93% | 16.10% | 5.9 | 2.01 | 0.95 | 3.00 | 9.9 |

### other, every 5 years

| ratio | entry: flagged | entry: auction | later, per look: flagged | later, per look: auction | later looks | later flags | later auctions | valuations at entry | valuations over the holding |
|---|---|---|---|---|---|---|---|---|---|
| 0.5 | 83.8% | 64.28% | 24.85% | 11.60% | 1.2 | 0.30 | 0.14 | 2.68 | 1.8 |
| 0.8 | 40.9% | 9.57% | 17.60% | 3.75% | 1.2 | 0.21 | 0.04 | 1.82 | 1.6 |
| 0.9 | 33.9% | 4.65% | 12.14% | 1.57% | 1.2 | 0.14 | 0.02 | 1.68 | 1.5 |
| 1 | 31.7% | 3.43% | 8.78% | 0.80% | 1.2 | 0.10 | 0.01 | 1.63 | 1.4 |
| 1.1 | 33.5% | 4.45% | 7.42% | 0.44% | 1.2 | 0.09 | 0.01 | 1.67 | 1.4 |
| 1.25 | 40.9% | 9.57% | 8.17% | 0.57% | 1.2 | 0.10 | 0.01 | 1.82 | 1.4 |
| 1.5 | 57.8% | 26.47% | 12.91% | 1.95% | 1.2 | 0.15 | 0.02 | 2.16 | 1.5 |
| 2 | 83.8% | 64.28% | 18.28% | 4.91% | 1.2 | 0.22 | 0.06 | 2.68 | 1.6 |
| 5 | 100.0% | 100.00% | 8.78% | 0.80% | 1.2 | 0.10 | 0.01 | 3.00 | 1.4 |

## Best misstatement, central, hand paths

| type | holder | best over | gain | beats | bad case | best under | gain | beats | bad case |
|---|---|---|---|---|---|---|---|---|---|
| property | declares once | 1.15 | 1.93% | 67% | -0.2% | none |  |  |  |
| property | every 5 years | none |  |  |  | 0.95 | 0.19% | 50% | -2.3% |
| private company | declares once | 1.5 | 6.33% | 67% | -3.4% | none |  |  |  |
| private company | every 5 years | none |  |  |  | 0.85 | 1.15% | 50% | -5.1% |
| chattels and art | declares once | 1.5 | 7.52% | 67% | -1.8% | none |  |  |  |
| chattels and art | every 5 years | none |  |  |  | 0.8 | 1.21% | 50% | -6.7% |
| other | declares once | 1.5 | 7.56% | 67% | -1.8% | none |  |  |  |
| other | every 5 years | none |  |  |  | 0.8 | 1.20% | 50% | -7.1% |

## Best misstatement, central, simulated paths

| type | holder | best over | gain | beats | bad case | best under | gain | beats | bad case |
|---|---|---|---|---|---|---|---|---|---|
| property | declares once | 1.15 | 1.46% | 79% | -2.2% | none |  |  |  |
| property | every 5 years | none |  |  |  | none |  |  |  |
| private company | declares once | 1.5 | 5.37% | 85% | -4.6% | none |  |  |  |
| private company | every 5 years | none |  |  |  | 0.85 | 0.33% | 56% | -4.6% |
| chattels and art | declares once | 1.75 | 7.70% | 85% | -4.6% | none |  |  |  |
| chattels and art | every 5 years | none |  |  |  | 0.85 | 0.51% | 59% | -3.9% |
| other | declares once | 1.75 | 6.44% | 82% | -3.3% | none |  |  |  |
| other | every 5 years | none |  |  |  | 0.85 | 0.44% | 58% | -4.2% |

## S1c against S1b: the central sigma changed (545r's values)

S1b rows use the earlier central sigma with everything else the same.

| type | holder | paths | stage | sigma | best over | gain | best under | gain | honest called later | honest pays |
|---|---|---|---|---|---|---|---|---|---|---|
| property | declares once | hand | S1b | 0.10 | 1.15 | 1.93% | none |  | 83.43% | 52.37% |
| property | declares once | hand | S1c | 0.10 | 1.15 | 1.93% | none |  | 83.43% | 52.37% |
| property | declares once | simulated | S1b | 0.10 | 1.15 | 1.46% | none |  | 99.40% | 67.84% |
| property | declares once | simulated | S1c | 0.10 | 1.15 | 1.46% | none |  | 99.40% | 67.84% |
| property | every 5 years | hand | S1b | 0.10 | none |  | 0.95 | 0.19% | 21.17% | 51.12% |
| property | every 5 years | hand | S1c | 0.10 | none |  | 0.95 | 0.19% | 21.17% | 51.12% |
| property | every 5 years | simulated | S1b | 0.10 | none |  | none |  | 24.88% | 67.55% |
| property | every 5 years | simulated | S1c | 0.10 | none |  | none |  | 24.88% | 67.55% |
| private company | declares once | hand | S1b | 0.45 | 1.75 | 7.60% | none |  | 45.37% | 44.50% |
| private company | declares once | hand | S1c | 0.30 | 1.5 | 6.33% | none |  | 66.43% | 47.80% |
| private company | declares once | simulated | S1b | 0.45 | 2 | 9.02% | none |  | 71.03% | 66.76% |
| private company | declares once | simulated | S1c | 0.30 | 1.5 | 5.37% | none |  | 87.60% | 67.02% |
| private company | every 5 years | hand | S1b | 0.45 | none |  | 0.8 | 1.22% | 1.17% | 49.89% |
| private company | every 5 years | hand | S1c | 0.30 | none |  | 0.85 | 1.15% | 4.87% | 50.31% |
| private company | every 5 years | simulated | S1b | 0.45 | none |  | 0.8 | 0.57% | 0.45% | 67.50% |
| private company | every 5 years | simulated | S1c | 0.30 | none |  | 0.85 | 0.33% | 1.52% | 67.50% |
| chattels and art | declares once | hand | S1b | 0.30 | 1.5 | 6.33% | none |  | 66.43% | 47.80% |
| chattels and art | declares once | hand | S1c | 0.40 | 1.5 | 7.52% | none |  | 52.30% | 45.69% |
| chattels and art | declares once | simulated | S1b | 0.30 | 1.5 | 5.37% | none |  | 87.60% | 67.02% |
| chattels and art | declares once | simulated | S1c | 0.40 | 1.75 | 7.70% | none |  | 77.28% | 66.84% |
| chattels and art | every 5 years | hand | S1b | 0.30 | none |  | 0.85 | 1.15% | 4.87% | 50.31% |
| chattels and art | every 5 years | hand | S1c | 0.40 | none |  | 0.8 | 1.21% | 1.67% | 49.96% |
| chattels and art | every 5 years | simulated | S1b | 0.30 | none |  | 0.85 | 0.33% | 1.52% | 67.50% |
| chattels and art | every 5 years | simulated | S1c | 0.40 | none |  | 0.85 | 0.51% | 0.68% | 67.50% |
| other | declares once | hand | S1b | 0.35 | 1.5 | 7.56% | none |  | 59.27% | 46.85% |
| other | declares once | hand | S1c | 0.35 | 1.5 | 7.56% | none |  | 59.27% | 46.85% |
| other | declares once | simulated | S1b | 0.35 | 1.75 | 6.44% | none |  | 82.95% | 67.00% |
| other | declares once | simulated | S1c | 0.35 | 1.75 | 6.44% | none |  | 82.95% | 67.00% |
| other | every 5 years | hand | S1b | 0.35 | none |  | 0.8 | 1.20% | 2.97% | 50.11% |
| other | every 5 years | hand | S1c | 0.35 | none |  | 0.8 | 1.20% | 2.97% | 50.11% |
| other | every 5 years | simulated | S1b | 0.35 | none |  | 0.85 | 0.44% | 0.95% | 67.49% |
| other | every 5 years | simulated | S1c | 0.35 | none |  | 0.85 | 0.44% | 0.95% | 67.49% |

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

## Along the ratio: private company, every 5 years, simulated paths, central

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

## Along the ratio: chattels and art, declares once, simulated paths, central

| ratio | gain | standard error | beats | bad case | called at entry | called later |
|---|---|---|---|---|---|---|
| 0.5 | -8.72% | 0.41% | 23% | -29.3% | 52.4% | 87.7% |
| 0.6 | -6.86% | 0.32% | 22% | -24.5% | 31.6% | 90.6% |
| 0.7 | -5.27% | 0.23% | 20% | -20.8% | 16.2% | 90.0% |
| 0.8 | -3.61% | 0.17% | 20% | -16.0% | 8.0% | 87.4% |
| 0.85 | -2.78% | 0.13% | 18% | -12.5% | 5.7% | 85.2% |
| 0.9 | -1.79% | 0.10% | 18% | -8.1% | 4.3% | 82.7% |
| 0.925 | -1.34% | 0.08% | 17% | -5.4% | 3.9% | 81.7% |
| 0.95 | -0.87% | 0.06% | 15% | -2.5% | 3.6% | 80.2% |
| 0.975 | -0.41% | 0.04% | 13% | -0.9% | 3.5% | 78.7% |
| 1 | 0.00% | 0.00% | 0% | -0.0% | 3.4% | 77.3% |
| 1.025 | 0.41% | 0.04% | 88% | -0.1% | 3.5% | 76.1% |
| 1.05 | 0.86% | 0.06% | 86% | -0.5% | 3.6% | 74.7% |
| 1.075 | 1.32% | 0.08% | 85% | -1.4% | 3.8% | 73.4% |
| 1.1 | 1.73% | 0.09% | 84% | -2.6% | 4.1% | 71.7% |
| 1.15 | 2.45% | 0.12% | 84% | -4.8% | 5.1% | 69.0% |
| 1.2 | 3.21% | 0.15% | 84% | -6.0% | 6.5% | 66.3% |
| 1.25 | 3.97% | 0.17% | 85% | -6.2% | 8.0% | 64.6% |
| 1.35 | 5.21% | 0.21% | 85% | -7.2% | 12.1% | 61.7% |
| 1.5 | 6.75% | 0.26% | 87% | -7.1% | 20.4% | 58.5% |
| 1.75 | 7.70% | 0.28% | 85% | -4.6% | 36.9% | 58.8% |
| 2 | 7.40% | 0.28% | 80% | -2.1% | 52.4% | 61.7% |
| 2.5 | 4.56% | 0.24% | 53% | -0.2% | 77.6% | 70.1% |
| 3 | 2.20% | 0.19% | 26% | -0.2% | 90.0% | 74.7% |
| 5 | -0.15% | 0.03% | 1% | -0.2% | 99.7% | 77.2% |
| 10 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 77.3% |

## Along the ratio: chattels and art, every 5 years, simulated paths, central

| ratio | gain | standard error | beats | bad case | called at entry | called later |
|---|---|---|---|---|---|---|
| 0.5 | -5.12% | 0.24% | 24% | -22.5% | 52.4% | 12.4% |
| 0.6 | -2.19% | 0.18% | 33% | -17.0% | 31.6% | 9.4% |
| 0.7 | -0.24% | 0.13% | 45% | -11.4% | 16.2% | 5.8% |
| 0.8 | 0.50% | 0.09% | 56% | -6.3% | 8.0% | 2.8% |
| 0.85 | 0.51% | 0.07% | 59% | -3.9% | 5.7% | 1.9% |
| 0.9 | 0.39% | 0.04% | 62% | -2.0% | 4.3% | 1.2% |
| 0.925 | 0.29% | 0.03% | 62% | -1.5% | 3.9% | 1.0% |
| 0.95 | 0.20% | 0.02% | 61% | -1.0% | 3.6% | 0.9% |
| 0.975 | 0.10% | 0.01% | 61% | -0.5% | 3.5% | 0.8% |
| 1 | 0.00% | 0.00% | 0% | -0.0% | 3.4% | 0.7% |
| 1.025 | -0.13% | 0.01% | 33% | -0.7% | 3.5% | 0.6% |
| 1.05 | -0.32% | 0.02% | 27% | -1.3% | 3.6% | 0.4% |
| 1.075 | -0.60% | 0.03% | 24% | -2.1% | 3.8% | 0.3% |
| 1.1 | -0.89% | 0.04% | 22% | -2.9% | 4.1% | 0.3% |
| 1.15 | -1.51% | 0.06% | 19% | -4.7% | 5.1% | 0.4% |
| 1.2 | -2.16% | 0.08% | 17% | -6.5% | 6.5% | 0.4% |
| 1.25 | -2.80% | 0.10% | 16% | -8.3% | 8.0% | 0.5% |
| 1.35 | -4.06% | 0.14% | 14% | -11.9% | 12.1% | 0.7% |
| 1.5 | -5.66% | 0.18% | 12% | -16.7% | 20.4% | 1.4% |
| 1.75 | -7.23% | 0.22% | 10% | -23.9% | 36.9% | 3.1% |
| 2 | -7.33% | 0.24% | 8% | -29.7% | 52.4% | 5.1% |
| 2.5 | -4.68% | 0.21% | 6% | -32.8% | 77.6% | 5.9% |
| 3 | -2.58% | 0.17% | 3% | -26.0% | 90.0% | 4.3% |
| 5 | -0.26% | 0.04% | 0.2% | -0.2% | 99.7% | 0.9% |
| 10 | -0.19% | 0.0006% | 0% | -0.2% | 100.0% | 0.7% |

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
| sigma high | 1.25 | 2.67% | none |  | 3.43% | 96.97% |
| S1b sigma, low | 1.1 | 0.96% | none |  | 3.43% | 99.90% |
| S1b sigma, central | 1.15 | 1.46% | none |  | 3.43% | 99.40% |
| S1b sigma, high | 1.25 | 2.34% | none |  | 3.43% | 97.78% |
| entry margin 2 sigma | 1.2 | 2.77% | none |  | 0.07% | 99.40% |
| later margin 1 sigma | 1.15 | 1.37% | none |  | 3.43% | 99.95% |
| later margin 3 sigma | 1.15 | 1.55% | none |  | 3.43% | 98.05% |
| correlation 0 | 1.15 | 1.68% | none |  | 0.57% | 99.20% |
| correlation 0.6 | 1.15 | 1.26% | none |  | 8.43% | 99.60% |
| correlation 0.8 (stress) | 1.15 | 1.13% | none |  | 14.55% | 99.80% |
| look rate 1% a year of age | 1.15 | 1.48% | none |  | 3.43% | 96.85% |
| look rate 5% a year of age | 1.15 | 1.30% | none |  | 3.43% | 99.88% |
| one error draw for life | 1.15 | 1.53% | none |  | 3.05% | 98.95% |
| each new declaration also looked at | 1.15 | 1.46% | none |  | 3.43% | 99.40% |
| price 0.8 of true | 1.075 | 0.69% | none |  | 3.43% | 99.40% |
| fee GBP 100k | 1.1 | 1.27% | none |  | 3.43% | 99.40% |
| keeps misstating after an auction | 1.15 | 1.46% | none |  | 3.43% | 99.40% |
| GBP 0.5m | 1.05 | 0.21% | none |  | 3.43% | 99.40% |
| GBP 100m | 1.15 | 1.85% | none |  | 3.43% | 99.40% |
| ended by death | 1.1 | 0.35% | none |  | 3.43% | 99.40% |
| end-point rule | 1.15 | 1.58% | none |  | 3.43% | 99.40% |

## Cases: property, every 5 years, simulated paths

| case | best over | gain | best under | gain | honest called at entry | honest called later |
|---|---|---|---|---|---|---|
| central | none |  | none |  | 3.43% | 24.88% |
| sigma low | none |  | none |  | 3.43% | 36.88% |
| sigma high | none |  | 0.95 | 0.10% | 3.43% | 8.50% |
| S1b sigma, low | none |  | none |  | 3.43% | 36.88% |
| S1b sigma, central | none |  | none |  | 3.43% | 24.88% |
| S1b sigma, high | none |  | 0.95 | 0.06% | 3.43% | 11.53% |
| entry margin 2 sigma | none |  | none |  | 0.07% | 24.88% |
| later margin 1 sigma | none |  | none |  | 3.43% | 41.12% |
| later margin 3 sigma | none |  | 0.975 | 0.04% | 3.43% | 12.10% |
| correlation 0 | none |  | none |  | 0.57% | 21.95% |
| correlation 0.6 | none |  | none |  | 8.43% | 27.93% |
| correlation 0.8 (stress) | none |  | none |  | 14.55% | 31.13% |
| look rate 1% a year of age | none |  | 0.975 | 0.04% | 3.43% | 13.73% |
| look rate 5% a year of age | none |  | none |  | 3.43% | 51.68% |
| one error draw for life | none |  | none |  | 3.05% | 23.90% |
| each new declaration also looked at | none |  | none |  | 3.43% | 25.20% |
| price 0.8 of true | none |  | 0.975 | 0.04% | 3.43% | 25.10% |
| fee GBP 100k | none |  | none |  | 3.43% | 24.88% |
| keeps misstating after an auction | none |  | 0.95 | 0.12% | 3.43% | 24.88% |
| GBP 0.5m | none |  | none |  | 3.43% | 24.88% |
| GBP 100m | none |  | none |  | 3.43% | 24.88% |
| ended by death | none |  | 0.925 | 0.63% | 3.43% | 24.88% |
| end-point rule | none |  | none |  | 3.43% | 24.88% |

## Cases: private company, declares once, simulated paths

| case | best over | gain | best under | gain | honest called at entry | honest called later |
|---|---|---|---|---|---|---|
| central | 1.5 | 5.37% | none |  | 3.43% | 87.60% |
| sigma low | 1.35 | 3.89% | none |  | 3.43% | 93.70% |
| sigma high | 2 | 10.52% | none |  | 3.43% | 65.55% |
| S1b sigma, low | 1.5 | 4.33% | none |  | 3.43% | 91.75% |
| S1b sigma, central | 2 | 9.02% | none |  | 3.43% | 71.03% |
| S1b sigma, high | 2.5 | 13.78% | none |  | 3.43% | 54.30% |
| entry margin 2 sigma | 1.75 | 9.98% | none |  | 0.07% | 87.60% |
| later margin 1 sigma | 1.5 | 4.81% | none |  | 3.43% | 97.72% |
| later margin 3 sigma | 1.5 | 5.43% | none |  | 3.43% | 69.55% |
| correlation 0 | 1.5 | 6.19% | none |  | 0.57% | 84.25% |
| correlation 0.6 | 1.5 | 4.54% | none |  | 8.43% | 90.67% |
| correlation 0.8 (stress) | 1.5 | 4.02% | none |  | 14.55% | 92.85% |
| look rate 1% a year of age | 1.5 | 5.54% | none |  | 3.43% | 77.95% |
| look rate 5% a year of age | 1.5 | 5.08% | none |  | 3.43% | 93.00% |
| one error draw for life | 1.5 | 5.93% | none |  | 3.05% | 77.28% |
| each new declaration also looked at | 1.5 | 5.37% | none |  | 3.43% | 87.60% |
| price 0.8 of true | 1.5 | 3.75% | none |  | 3.43% | 87.83% |
| fee GBP 100k | 1.5 | 5.20% | none |  | 3.43% | 87.60% |
| keeps misstating after an auction | 1.5 | 5.37% | none |  | 3.43% | 87.60% |
| GBP 0.5m | 1.35 | 1.14% | none |  | 3.43% | 87.60% |
| GBP 100m | 1.5 | 6.56% | none |  | 3.43% | 87.60% |
| ended by death | 1.35 | 1.16% | none |  | 3.43% | 87.60% |
| end-point rule | 1.5 | 5.81% | none |  | 3.43% | 87.60% |

## Cases: private company, every 5 years, simulated paths

| case | best over | gain | best under | gain | honest called at entry | honest called later |
|---|---|---|---|---|---|---|
| central | none |  | 0.85 | 0.33% | 3.43% | 1.52% |
| sigma low | none |  | 0.925 | 0.18% | 3.43% | 4.45% |
| sigma high | none |  | 0.8 | 0.62% | 3.43% | 0.35% |
| S1b sigma, low | none |  | 0.9 | 0.26% | 3.43% | 2.83% |
| S1b sigma, central | none |  | 0.8 | 0.57% | 3.43% | 0.45% |
| S1b sigma, high | none |  | 0.8 | 0.68% | 3.43% | 0.18% |
| entry margin 2 sigma | none |  | 0.8 | 0.59% | 0.07% | 1.52% |
| later margin 1 sigma | none |  | 0.925 | 0.09% | 3.43% | 13.65% |
| later margin 3 sigma | none |  | 0.85 | 0.46% | 3.43% | 0.05% |
| correlation 0 | none |  | 0.85 | 0.54% | 0.57% | 0.45% |
| correlation 0.6 | none |  | 0.9 | 0.16% | 8.43% | 3.35% |
| correlation 0.8 (stress) | none |  | none |  | 14.55% | 5.67% |
| look rate 1% a year of age | none |  | 0.85 | 0.40% | 3.43% | 0.65% |
| look rate 5% a year of age | none |  | 0.9 | 0.22% | 3.43% | 3.55% |
| one error draw for life | none |  | 0.85 | 0.39% | 3.05% | 1.18% |
| each new declaration also looked at | none |  | 0.85 | 0.31% | 3.43% | 1.93% |
| price 0.8 of true | none |  | 0.85 | 0.43% | 3.43% | 1.52% |
| fee GBP 100k | none |  | 0.9 | 0.29% | 3.43% | 1.52% |
| keeps misstating after an auction | none |  | 0.8 | 0.61% | 3.43% | 1.52% |
| GBP 0.5m | none |  | 0.85 | 0.73% | 3.43% | 1.52% |
| GBP 100m | none |  | none |  | 3.43% | 1.52% |
| ended by death | none |  | 0.8 | 3.17% | 3.43% | 1.52% |
| end-point rule | none |  | 0.9 | 0.34% | 3.43% | 1.52% |

## Cases: chattels and art, declares once, simulated paths

| case | best over | gain | best under | gain | honest called at entry | honest called later |
|---|---|---|---|---|---|---|
| central | 1.75 | 7.70% | none |  | 3.43% | 77.28% |
| sigma low | 1.35 | 3.41% | none |  | 3.43% | 95.15% |
| sigma high | 2 | 10.52% | none |  | 3.43% | 65.55% |
| S1b sigma, low | 1.35 | 3.41% | none |  | 3.43% | 95.15% |
| S1b sigma, central | 1.5 | 5.37% | none |  | 3.43% | 87.60% |
| S1b sigma, high | 1.75 | 7.70% | none |  | 3.43% | 77.28% |
| entry margin 2 sigma | 2.5 | 13.91% | none |  | 0.07% | 77.28% |
| later margin 1 sigma | 1.75 | 6.64% | none |  | 3.43% | 95.15% |
| later margin 3 sigma | 2 | 8.25% | none |  | 3.43% | 51.08% |
| correlation 0 | 1.75 | 8.82% | none |  | 0.57% | 71.08% |
| correlation 0.6 | 1.75 | 6.37% | none |  | 8.43% | 83.33% |
| correlation 0.8 (stress) | 1.75 | 5.68% | none |  | 14.55% | 87.15% |
| look rate 1% a year of age | 1.75 | 8.16% | none |  | 3.43% | 64.53% |
| look rate 5% a year of age | 1.75 | 7.42% | none |  | 3.43% | 85.60% |
| one error draw for life | 1.75 | 8.73% | none |  | 3.05% | 60.08% |
| each new declaration also looked at | 1.75 | 7.70% | none |  | 3.43% | 77.28% |
| price 0.8 of true | 1.75 | 5.74% | none |  | 3.43% | 77.62% |
| fee GBP 100k | 1.75 | 7.51% | none |  | 3.43% | 77.28% |
| keeps misstating after an auction | 1.75 | 7.70% | none |  | 3.43% | 77.28% |
| GBP 0.5m | 1.5 | 1.69% | none |  | 3.43% | 77.28% |
| GBP 100m | 1.75 | 9.28% | none |  | 3.43% | 77.28% |
| ended by death | 1.75 | 1.56% | none |  | 3.43% | 77.28% |
| end-point rule | 1.75 | 8.32% | none |  | 3.43% | 77.28% |

## Cases: chattels and art, every 5 years, simulated paths

| case | best over | gain | best under | gain | honest called at entry | honest called later |
|---|---|---|---|---|---|---|
| central | none |  | 0.85 | 0.51% | 3.43% | 0.68% |
| sigma low | none |  | 0.925 | 0.14% | 3.43% | 5.90% |
| sigma high | none |  | 0.8 | 0.62% | 3.43% | 0.35% |
| S1b sigma, low | none |  | 0.925 | 0.14% | 3.43% | 5.90% |
| S1b sigma, central | none |  | 0.85 | 0.33% | 3.43% | 1.52% |
| S1b sigma, high | none |  | 0.85 | 0.51% | 3.43% | 0.68% |
| entry margin 2 sigma | none |  | 0.8 | 0.78% | 0.07% | 0.68% |
| later margin 1 sigma | none |  | 0.9 | 0.19% | 3.43% | 9.55% |
| later margin 3 sigma | none |  | 0.8 | 0.59% | 3.43% | 0.00% |
| correlation 0 | none |  | 0.8 | 0.73% | 0.57% | 0.05% |
| correlation 0.6 | none |  | 0.85 | 0.26% | 8.43% | 1.85% |
| correlation 0.8 (stress) | none |  | none |  | 14.55% | 3.65% |
| look rate 1% a year of age | none |  | 0.8 | 0.55% | 3.43% | 0.22% |
| look rate 5% a year of age | none |  | 0.85 | 0.43% | 3.43% | 1.60% |
| one error draw for life | none |  | 0.8 | 0.53% | 3.05% | 0.45% |
| each new declaration also looked at | none |  | 0.85 | 0.49% | 3.43% | 1.07% |
| price 0.8 of true | none |  | 0.8 | 0.64% | 3.43% | 0.68% |
| fee GBP 100k | none |  | 0.85 | 0.48% | 3.43% | 0.68% |
| keeps misstating after an auction | none |  | 0.8 | 0.77% | 3.43% | 0.68% |
| GBP 0.5m | none |  | 0.8 | 1.07% | 3.43% | 0.68% |
| GBP 100m | none |  | none |  | 3.43% | 0.68% |
| ended by death | none |  | 0.7 | 4.46% | 3.43% | 0.68% |
| end-point rule | none |  | 0.85 | 0.51% | 3.43% | 0.68% |

## Cases: other, declares once, simulated paths

| case | best over | gain | best under | gain | honest called at entry | honest called later |
|---|---|---|---|---|---|---|
| central | 1.75 | 6.44% | none |  | 3.43% | 82.95% |
| sigma low | 1.35 | 3.41% | none |  | 3.43% | 95.15% |
| sigma high | 2 | 10.52% | none |  | 3.43% | 65.55% |
| S1b sigma, low | 1.35 | 3.41% | none |  | 3.43% | 95.15% |
| S1b sigma, central | 1.75 | 6.44% | none |  | 3.43% | 82.95% |
| S1b sigma, high | 2 | 10.52% | none |  | 3.43% | 65.55% |
| entry margin 2 sigma | 2 | 12.30% | none |  | 0.07% | 82.95% |
| later margin 1 sigma | 1.5 | 5.55% | none |  | 3.43% | 96.62% |
| later margin 3 sigma | 1.75 | 7.04% | none |  | 3.43% | 60.08% |
| correlation 0 | 1.75 | 7.39% | none |  | 0.57% | 78.05% |
| correlation 0.6 | 1.75 | 5.46% | none |  | 8.43% | 87.17% |
| correlation 0.8 (stress) | 1.5 | 4.60% | none |  | 14.55% | 90.25% |
| look rate 1% a year of age | 1.75 | 6.84% | none |  | 3.43% | 71.78% |
| look rate 5% a year of age | 1.5 | 6.11% | none |  | 3.43% | 89.68% |
| one error draw for life | 1.75 | 7.35% | none |  | 3.05% | 69.23% |
| each new declaration also looked at | 1.75 | 6.44% | none |  | 3.43% | 82.95% |
| price 0.8 of true | 1.5 | 4.75% | none |  | 3.43% | 83.25% |
| fee GBP 100k | 1.75 | 6.16% | none |  | 3.43% | 82.95% |
| keeps misstating after an auction | 1.75 | 6.44% | none |  | 3.43% | 82.95% |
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
| S1b sigma, low | none |  | 0.925 | 0.14% | 3.43% | 5.90% |
| S1b sigma, central | none |  | 0.85 | 0.44% | 3.43% | 0.95% |
| S1b sigma, high | none |  | 0.8 | 0.62% | 3.43% | 0.35% |
| entry margin 2 sigma | none |  | 0.8 | 0.71% | 0.07% | 0.95% |
| later margin 1 sigma | none |  | 0.9 | 0.16% | 3.43% | 11.35% |
| later margin 3 sigma | none |  | 0.8 | 0.53% | 3.43% | 0.03% |
| correlation 0 | none |  | 0.8 | 0.67% | 0.57% | 0.12% |
| correlation 0.6 | none |  | 0.9 | 0.22% | 8.43% | 2.35% |
| correlation 0.8 (stress) | none |  | 0.925 | 0.06% | 14.55% | 4.52% |
| look rate 1% a year of age | none |  | 0.85 | 0.49% | 3.43% | 0.30% |
| look rate 5% a year of age | none |  | 0.85 | 0.33% | 3.43% | 2.30% |
| one error draw for life | none |  | 0.85 | 0.47% | 3.05% | 0.75% |
| each new declaration also looked at | none |  | 0.85 | 0.42% | 3.43% | 1.35% |
| price 0.8 of true | none |  | 0.8 | 0.54% | 3.43% | 0.95% |
| fee GBP 100k | none |  | 0.85 | 0.41% | 3.43% | 0.95% |
| keeps misstating after an auction | none |  | 0.8 | 0.72% | 3.43% | 0.95% |
| GBP 0.5m | none |  | 0.8 | 0.89% | 3.43% | 0.95% |
| GBP 100m | none |  | none |  | 3.43% | 0.95% |
| ended by death | none |  | 0.7 | 3.84% | 3.43% | 0.95% |
| end-point rule | none |  | 0.85 | 0.45% | 3.43% | 0.95% |


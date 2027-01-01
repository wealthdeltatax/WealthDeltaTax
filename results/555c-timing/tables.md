# 555c S2 tables

Per cent of the opening value, against the honest holder named in the strategy; positive is better for the holder. "PV" is tax less refunds and owner fees at 4.74% over 60 years. "End wealth" is per cent of that honest holder's wealth after the sale in year 60, less owner fees. Market: 1,000 paths.

## Best timing strategy, market paths, GBP 10m: PV

| check | foresight | area: best | area: strategy | end-point: best | end-point: strategy |
|---|---|---|---|---|---|
| none | no | +2.02 | declare on rises; against every 5 years | +2.52 | declare on rises; against every 5 years |
| none | yes | -0.66 | 1.25 x at the peak, yearly | -0.71 | 1.25 x at the peak, yearly |
| sigma 0.10 | no | +1.41 | declare on rises; against every 5 years | +1.91 | declare on rises; against every 5 years |
| sigma 0.10 | yes | -0.64 | 1.25 x at the peak, yearly | -0.69 | 1.25 x at the peak, yearly |
| sigma 0.30 | no | +1.89 | declare on rises; against every 5 years | +2.39 | declare on rises; against every 5 years |
| sigma 0.30 | yes | -0.64 | 1.25 x at the peak, yearly | -0.69 | 1.25 x at the peak, yearly |
| sigma 0.40 | no | +1.97 | declare on rises; against every 5 years | +2.47 | declare on rises; against every 5 years |
| sigma 0.40 | yes | -0.64 | 1.25 x at the peak, yearly | -0.69 | 1.25 x at the peak, yearly |

## Best timing strategy, market paths, GBP 10m: end wealth

| check | foresight | area: best | area: strategy | end-point: best | end-point: strategy |
|---|---|---|---|---|---|
| none | no | +81.35 | hold, declare at sale only; against yearly | +74.45 | hold, declare at sale only; against yearly |
| none | yes | +38.48 | declare at the peak only; against yearly | +32.43 | declare at the peak only; against yearly |
| sigma 0.10 | no | +16.04 | hold, declare at sale only; against yearly | +17.13 | declare once in year 20; against yearly |
| sigma 0.10 | yes | +14.34 | declare at the peak only; against yearly | +15.60 | declare at the peak only; against yearly |
| sigma 0.30 | no | +23.59 | hold, declare at sale only; against yearly | +22.15 | hold, declare at sale only; against yearly |
| sigma 0.30 | yes | +22.02 | declare at the peak only; against yearly | +21.17 | declare at the peak only; against yearly |
| sigma 0.40 | no | +26.18 | hold, declare at sale only; against yearly | +23.56 | hold, declare at sale only; against yearly |
| sigma 0.40 | yes | +24.82 | declare at the peak only; against yearly | +22.97 | declare at the peak only; against yearly |

## Best timing strategy, market paths, GBP 10m: PV, first 30 years (tax still to come not counted)

| check | foresight | area: best | area: strategy | end-point: best | end-point: strategy |
|---|---|---|---|---|---|
| none | no | +67.50 | hold, declare at sale only; against every 5 years | +68.84 | hold, declare at sale only; against every 5 years |
| none | yes | -2.23 | 1.25 x at the peak, yearly | -2.70 | 1.25 x at the peak, yearly |
| sigma 0.10 | no | +8.12 | declare once in year 20; against every 5 years | +7.67 | declare once in year 20; against every 5 years |
| sigma 0.10 | yes | -1.68 | declare at the peak only; against every 5 years | -2.14 | declare at the peak only; against every 5 years |
| sigma 0.30 | no | +13.33 | declare once in year 20; against every 5 years | +12.43 | declare once in year 20; against every 5 years |
| sigma 0.30 | yes | -2.13 | declare at the peak only; against every 5 years | -2.61 | 1.25 x at the peak, yearly |
| sigma 0.40 | no | +15.88 | declare once in year 10; against every 5 years | +15.19 | declare once in year 10; against every 5 years |
| sigma 0.40 | yes | -2.16 | 1.25 x at the peak, yearly | -2.61 | 1.25 x at the peak, yearly |

## Timing strategies, market paths, GBP 10m, check: none

| strategy | knows | PV: area | PV: end-point | end wealth: area | end wealth: end-point | share that gains: area | share that gains: end-point | state PV: area | state PV: end-point |
|---|---|---|---|---|---|---|---|---|---|
| hold, declare at sale only; against yearly | nothing | -3.46 | -5.04 | +81.35 | +74.45 | 0.667 | 0.645 | +3.46 | +5.04 |
| declare once in year 10; against yearly | nothing (date fixed in advance) | -2.80 | -3.87 | +56.22 | +49.78 | 0.641 | 0.621 | +2.80 | +3.87 |
| declare once in year 20; against yearly | nothing (date fixed in advance) | -3.86 | -4.73 | +43.13 | +36.80 | 0.609 | 0.590 | +3.86 | +4.73 |
| declare once in year 30; against yearly | nothing (date fixed in advance) | -4.00 | -4.80 | +38.40 | +32.29 | 0.615 | 0.599 | +4.00 | +4.80 |
| declare on falls; against yearly | the past only | -3.69 | -5.35 | +78.69 | +70.70 | 0.664 | 0.639 | +3.69 | +5.35 |
| declare on rises; against yearly | the past only | -0.33 | +0.48 | +10.70 | +18.35 | 0.531 | 0.684 | +0.33 | -0.48 |
| declare on turn; against yearly | the past only | -7.97 | -8.87 | +42.41 | +37.71 | 0.625 | 0.612 | +7.97 | +8.87 |
| declare at the peak only; against yearly | the peak (foresight) | -12.66 | -13.93 | +38.48 | +32.43 | 0.465 | 0.439 | +12.66 | +13.93 |
| 1.25 x at the peak, yearly | the peak (foresight) | -0.66 | -0.71 | -0.86 | -1.24 | 0.280 | 0.271 | +0.66 | +0.71 |
| 1.5 x at the peak, yearly | the peak (foresight) | -2.86 | -2.85 | -9.95 | -9.50 | 0.211 | 0.232 | +2.86 | +2.85 |
| 2.0 x at the peak, yearly | the peak (foresight) | -12.89 | -13.23 | -63.42 | -70.18 | 0.155 | 0.163 | +12.89 | +13.23 |
| hold, declare at sale only; against every 5 years | nothing | -1.11 | -3.00 | +60.11 | +51.40 | 0.674 | 0.651 | +1.11 | +3.00 |
| declare once in year 10; against every 5 years | nothing (date fixed in advance) | -0.45 | -1.83 | +38.31 | +30.41 | 0.649 | 0.630 | +0.45 | +1.83 |
| declare once in year 20; against every 5 years | nothing (date fixed in advance) | -1.51 | -2.69 | +27.10 | +19.50 | 0.629 | 0.601 | +1.51 | +2.69 |
| declare once in year 30; against every 5 years | nothing (date fixed in advance) | -1.64 | -2.75 | +23.08 | +15.72 | 0.637 | 0.614 | +1.64 | +2.75 |
| declare on falls; against every 5 years | the past only | -1.34 | -3.30 | +57.74 | +48.13 | 0.672 | 0.649 | +1.34 | +3.30 |
| declare on rises; against every 5 years | the past only | +2.02 | +2.52 | -1.12 | +3.74 | 0.584 | 0.628 | -2.02 | -2.52 |
| declare on turn; against every 5 years | the past only | -5.61 | -6.82 | +26.19 | +20.17 | 0.658 | 0.639 | +5.61 | +6.82 |
| declare at the peak only; against every 5 years | the peak (foresight) | -10.31 | -11.89 | +23.15 | +15.84 | 0.462 | 0.434 | +10.31 | +11.89 |
| 1.25 x at the peak, every 5 years | the peak (foresight) | -2.13 | -2.30 | -5.49 | -6.62 | 0.232 | 0.228 | +2.13 | +2.30 |
| 1.5 x at the peak, every 5 years | the peak (foresight) | -5.64 | -6.00 | -22.27 | -25.44 | 0.182 | 0.186 | +5.64 | +6.00 |
| 2.0 x at the peak, every 5 years | the peak (foresight) | -16.81 | -16.67 | -83.91 | -88.48 | 0.159 | 0.164 | +16.81 | +16.67 |

## Timing strategies, market paths, GBP 10m, check: sigma 0.30

| strategy | knows | PV: area | PV: end-point | end wealth: area | end wealth: end-point | share that gains: area | share that gains: end-point | state PV: area | state PV: end-point |
|---|---|---|---|---|---|---|---|---|---|
| hold, declare at sale only; against yearly | nothing | -3.03 | -3.15 | +23.59 | +22.15 | 0.527 | 0.517 | +2.89 | +3.02 |
| declare once in year 10; against yearly | nothing (date fixed in advance) | -2.70 | -2.76 | +21.96 | +21.05 | 0.532 | 0.522 | +2.61 | +2.68 |
| declare once in year 20; against yearly | nothing (date fixed in advance) | -3.10 | -3.17 | +22.54 | +21.58 | 0.531 | 0.520 | +2.99 | +3.07 |
| declare once in year 30; against yearly | nothing (date fixed in advance) | -3.20 | -3.26 | +22.65 | +21.66 | 0.515 | 0.504 | +3.08 | +3.15 |
| declare on falls; against yearly | the past only | -3.18 | -3.32 | +20.34 | +18.19 | 0.521 | 0.512 | +3.04 | +3.18 |
| declare on rises; against yearly | the past only | -0.46 | +0.36 | +9.11 | +16.64 | 0.523 | 0.670 | +0.45 | -0.36 |
| declare on turn; against yearly | the past only | -4.46 | -4.59 | +20.17 | +18.56 | 0.499 | 0.489 | +4.35 | +4.49 |
| declare at the peak only; against yearly | the peak (foresight) | -5.77 | -5.84 | +22.02 | +21.17 | 0.434 | 0.424 | +5.66 | +5.73 |
| 1.25 x at the peak, yearly | the peak (foresight) | -0.64 | -0.69 | -0.82 | -1.20 | 0.273 | 0.264 | +0.64 | +0.69 |
| 1.5 x at the peak, yearly | the peak (foresight) | -2.78 | -2.76 | -9.63 | -9.21 | 0.204 | 0.226 | +2.78 | +2.76 |
| 2.0 x at the peak, yearly | the peak (foresight) | -12.50 | -12.83 | -61.47 | -68.02 | 0.149 | 0.157 | +12.50 | +12.83 |
| hold, declare at sale only; against every 5 years | nothing | -0.69 | -1.11 | +10.25 | +7.05 | 0.548 | 0.524 | +0.55 | +0.98 |
| declare once in year 10; against every 5 years | nothing (date fixed in advance) | -0.36 | -0.73 | +8.80 | +6.08 | 0.562 | 0.537 | +0.27 | +0.64 |
| declare once in year 20; against every 5 years | nothing (date fixed in advance) | -0.75 | -1.14 | +9.32 | +6.55 | 0.553 | 0.538 | +0.65 | +1.03 |
| declare once in year 30; against every 5 years | nothing (date fixed in advance) | -0.85 | -1.23 | +9.41 | +6.62 | 0.537 | 0.517 | +0.74 | +1.11 |
| declare on falls; against every 5 years | the past only | -0.83 | -1.28 | +7.37 | +3.62 | 0.542 | 0.512 | +0.70 | +1.15 |
| declare on rises; against every 5 years | the past only | +1.89 | +2.39 | -2.55 | +2.21 | 0.581 | 0.622 | -1.89 | -2.39 |
| declare on turn; against every 5 years | the past only | -2.11 | -2.55 | +7.21 | +3.93 | 0.520 | 0.492 | +2.01 | +2.45 |
| declare at the peak only; against every 5 years | the peak (foresight) | -3.43 | -3.81 | +8.84 | +6.17 | 0.440 | 0.418 | +3.32 | +3.70 |
| 1.25 x at the peak, every 5 years | the peak (foresight) | -2.06 | -2.22 | -5.23 | -6.32 | 0.237 | 0.232 | +2.06 | +2.22 |
| 1.5 x at the peak, every 5 years | the peak (foresight) | -5.44 | -5.77 | -21.31 | -24.33 | 0.190 | 0.193 | +5.44 | +5.77 |
| 2.0 x at the peak, every 5 years | the peak (foresight) | -16.12 | -15.99 | -80.12 | -84.48 | 0.168 | 0.172 | +16.12 | +15.99 |

## Best timing strategy by holder size, market paths: PV

| GBP m | check | area, no foresight | end-point, no foresight | area, foresight | end-point, foresight |
|---|---|---|---|---|---|
| 0.5 | none | +6.02 | +3.76 | +0.95 | -1.46 |
| 0.5 | sigma 0.30 | +1.02 | +3.65 | -0.41 | -1.42 |
| 2 | none | +1.56 | +2.86 | -0.59 | -1.23 |
| 2 | sigma 0.30 | +1.28 | +2.74 | -0.57 | -1.20 |
| 10 | none | +2.02 | +2.52 | -0.66 | -0.71 |
| 10 | sigma 0.30 | +1.89 | +2.39 | -0.64 | -0.69 |
| 100 | none | +2.10 | +2.15 | -1.06 | -1.02 |
| 100 | sigma 0.30 | +1.95 | +2.00 | -1.03 | -0.99 |
| 1000 | none | +2.11 | +2.11 | -1.21 | -1.21 |
| 1000 | sigma 0.30 | +1.96 | +1.96 | -1.18 | -1.17 |

## Best timing strategy by path, GBP 10m: PV

| path | check | area, no foresight | end-point, no foresight | area, foresight | end-point, foresight |
|---|---|---|---|---|---|
| market | none | +2.02 | +2.52 | -0.66 | -0.71 |
| market | sigma 0.30 | +1.89 | +2.39 | -0.64 | -0.69 |
| rise x2, fall back | none | +21.48 | +25.84 | -10.81 | -12.07 |
| rise x2, fall back | sigma 0.30 | +20.32 | +24.29 | -10.36 | -11.56 |
| jump, held, fall | none | +92.25 | +114.95 | -50.04 | -37.22 |
| jump, held, fall | sigma 0.30 | +83.32 | +103.67 | -54.21 | -40.35 |
| fall, recover | none | +40.64 | +42.40 | +13.20 | +13.92 |
| fall, recover | sigma 0.30 | +34.35 | +35.86 | +13.11 | +13.82 |
| rise, then flat | none | +54.65 | +56.67 | -7.92 | -9.16 |
| rise, then flat | sigma 0.30 | +20.61 | +21.14 | -7.90 | -8.86 |
| 0.00% a year | none | 0 | 0 | 0 | 0 |
| 0.00% a year | sigma 0.30 | 0 | 0 | 0 | 0 |
| 3.00% a year | none | +24.81 | +23.52 | +13.03 | +11.64 |
| 3.00% a year | sigma 0.30 | +10.25 | +9.07 | +9.50 | +8.40 |
| 4.74% a year | none | +7.15 | +4.43 | +2.61 | +0.63 |
| 4.74% a year | sigma 0.30 | +1.16 | +0.07 | +1.07 | -0.05 |
| 10.00% a year | none | +31.27 | +25.71 | +47.87 | +44.61 |
| 10.00% a year | sigma 0.30 | +31.19 | +25.64 | +45.13 | +42.05 |

## Best timing strategy by holder size, market paths: end wealth

| GBP m | check | area, no foresight | end-point, no foresight | area, foresight | end-point, foresight |
|---|---|---|---|---|---|
| 0.5 | none | +27.17 | +11.56 | +19.27 | +7.94 |
| 0.5 | sigma 0.30 | +11.70 | +11.05 | +11.27 | +8.55 |
| 2 | none | +48.41 | +25.26 | +30.23 | +16.88 |
| 2 | sigma 0.30 | +20.01 | +18.07 | +18.98 | +15.93 |
| 10 | none | +81.35 | +74.45 | +38.48 | +32.43 |
| 10 | sigma 0.30 | +23.59 | +22.15 | +22.02 | +21.17 |
| 100 | none | +105.61 | +105.61 | +39.02 | +38.35 |
| 100 | sigma 0.30 | +19.75 | +19.57 | +17.72 | +17.61 |
| 1000 | none | +108.95 | +108.96 | +38.59 | +38.52 |
| 1000 | sigma 0.30 | +18.64 | +18.62 | +16.53 | +16.52 |

## Best timing strategy by path, GBP 10m: end wealth

| path | check | area, no foresight | end-point, no foresight | area, foresight | end-point, foresight |
|---|---|---|---|---|---|
| market | none | +81.35 | +74.45 | +38.48 | +32.43 |
| market | sigma 0.30 | +23.59 | +22.15 | +22.02 | +21.17 |
| rise x2, fall back | none | +2.66 | +1.96 | +4.54 | -0.73 |
| rise x2, fall back | sigma 0.30 | -0.50 | +2.71 | -5.88 | -6.95 |
| jump, held, fall | none | +14.00 | +6.12 | +14.00 | 0 |
| jump, held, fall | sigma 0.30 | +0.81 | +5.45 | -26.84 | -40.53 |
| fall, recover | none | +31.59 | +34.66 | +31.59 | +34.66 |
| fall, recover | sigma 0.30 | +31.48 | +34.52 | +31.48 | +34.52 |
| rise, then flat | none | +1.22 | +0.17 | +1.22 | 0 |
| rise, then flat | sigma 0.30 | +1.17 | +0.18 | +1.21 | +0.01 |
| 0.00% a year | none | 0 | 0 | 0 | 0 |
| 0.00% a year | sigma 0.30 | 0 | 0 | 0 | 0 |
| 3.00% a year | none | +17.64 | +4.97 | +7.53 | -0.18 |
| 3.00% a year | sigma 0.30 | +5.20 | +0.36 | +4.81 | -0.60 |
| 4.74% a year | none | +55.08 | +34.55 | +20.09 | +4.93 |
| 4.74% a year | sigma 0.30 | +9.67 | +0.55 | +8.83 | +0.19 |
| 10.00% a year | none | +778.04 | +761.94 | +163.75 | +118.91 |
| 10.00% a year | sigma 0.30 | +33.59 | +12.72 | +31.02 | +11.28 |

## Low or high figure at entry, later or both, market paths, GBP 10m, check: none

| strategy | PV 30y: area | PV 30y: end-point | PV 60y: area | PV 60y: end-point | undiscounted 60y: area | undiscounted 60y: end-point | tax PV: area | tax PV: end-point | refunds PV: area | refunds PV: end-point | end wealth: area | end wealth: end-point | state PV: area | state PV: end-point |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| entry 0.5, then honest, yearly | -8.61 | -9.52 | -2.46 | -2.67 | +57.04 | +63.62 | -3.82 | -4.34 | -6.28 | -7.01 | -23.55 | -28.22 | +2.46 | +2.67 |
| entry honest, then 0.5, yearly | +23.10 | +23.78 | +2.49 | +2.90 | -253.02 | -254.53 | -17.17 | -15.22 | -14.69 | -12.32 | +57.43 | +65.79 | -2.49 | -2.90 |
| entry 0.5, then 0.5, yearly | +22.38 | +23.04 | +2.40 | +2.81 | -246.22 | -247.51 | -17.03 | -15.10 | -14.63 | -12.29 | +55.67 | +63.79 | -2.40 | -2.81 |
| entry 0.8, then honest, yearly | -3.09 | -3.31 | -0.83 | -0.90 | +21.23 | +22.61 | -0.65 | -0.90 | -1.48 | -1.80 | -8.39 | -9.77 | +0.83 | +0.90 |
| entry honest, then 0.8, yearly | +6.40 | +6.78 | +0.12 | +0.45 | -67.36 | -66.59 | -9.09 | -8.10 | -8.97 | -7.65 | +15.03 | +18.84 | -0.12 | -0.45 |
| entry 0.8, then 0.8, yearly | +5.58 | +5.92 | +0.03 | +0.34 | -60.20 | -59.22 | -8.97 | -8.01 | -8.94 | -7.67 | +12.79 | +16.30 | -0.03 | -0.34 |
| entry 1.25, then honest, yearly | +0.83 | +0.88 | +0.11 | +0.13 | -6.94 | -7.23 | -0.05 | +0.05 | +0.07 | +0.18 | +2.55 | +2.92 | -0.11 | -0.13 |
| entry honest, then 1.25, yearly | -9.42 | -8.57 | -1.76 | -1.01 | +72.76 | +72.74 | +5.72 | +7.30 | +3.96 | +6.29 | -26.64 | -22.89 | +1.76 | +1.01 |
| entry 1.25, then 1.25, yearly | -6.53 | -5.57 | -1.00 | -0.22 | +51.79 | +50.90 | +6.66 | +8.38 | +5.65 | +8.15 | -19.50 | -14.80 | +1.00 | +0.22 |
| entry 2.0, then honest, yearly | +0.83 | +0.88 | +0.11 | +0.13 | -6.98 | -7.27 | -0.04 | +0.05 | +0.07 | +0.18 | +2.56 | +2.94 | -0.11 | -0.13 |
| entry honest, then 2.0, yearly | -27.52 | -26.94 | -7.49 | -6.82 | +182.38 | +184.56 | -3.52 | -2.76 | -11.01 | -9.58 | -82.74 | -84.63 | +7.49 | +6.82 |
| entry 2.0, then 2.0, yearly | -19.45 | -18.34 | -4.79 | -4.04 | +118.36 | +115.12 | +9.58 | +11.18 | +4.79 | +7.14 | -68.87 | -69.28 | +4.79 | +4.04 |
| entry 0.5, then honest, every 5 years | -8.01 | -9.10 | -1.60 | -1.74 | +63.09 | +72.60 | +0.10 | +0.07 | -1.50 | -1.67 | -21.71 | -26.05 | +1.60 | +1.74 |
| entry honest, then 0.5, every 5 years | +31.66 | +31.88 | +5.59 | +5.42 | -337.65 | -340.75 | -9.20 | -8.48 | -3.62 | -3.06 | +69.15 | +73.88 | -5.59 | -5.42 |
| entry 0.5, then 0.5, every 5 years | +27.86 | +27.87 | +5.00 | +4.81 | -301.25 | -302.24 | -8.57 | -7.83 | -3.56 | -3.02 | +60.53 | +64.04 | -5.00 | -4.81 |
| entry 0.8, then honest, every 5 years | -3.14 | -3.40 | -0.62 | -0.65 | +25.04 | +27.27 | +0.15 | +0.10 | -0.46 | -0.55 | -8.38 | -9.67 | +0.62 | +0.65 |
| entry honest, then 0.8, every 5 years | +11.62 | +11.78 | +2.43 | +2.50 | -101.72 | -102.02 | -4.81 | -4.44 | -2.37 | -1.94 | +29.38 | +32.55 | -2.43 | -2.50 |
| entry 0.8, then 0.8, every 5 years | +8.81 | +8.83 | +1.95 | +2.00 | -78.12 | -77.11 | -4.35 | -4.00 | -2.40 | -2.00 | +22.34 | +24.57 | -1.95 | -2.00 |
| entry 1.25, then honest, every 5 years | +2.84 | +2.98 | +0.48 | +0.50 | -23.77 | -24.94 | -0.33 | -0.27 | +0.14 | +0.22 | +7.61 | +8.60 | -0.48 | -0.50 |
| entry honest, then 1.25, every 5 years | -12.02 | -11.93 | -2.79 | -2.58 | +89.89 | +90.99 | +3.40 | +3.41 | +0.61 | +0.83 | -33.57 | -34.62 | +2.79 | +2.58 |
| entry 1.25, then 1.25, every 5 years | -9.05 | -8.78 | -2.33 | -2.10 | +64.20 | +63.48 | +3.52 | +3.59 | +1.19 | +1.49 | -26.03 | -26.07 | +2.33 | +2.10 |
| entry 2.0, then honest, every 5 years | +4.68 | +4.87 | +0.62 | +0.65 | -41.05 | -42.67 | -0.52 | -0.42 | +0.10 | +0.23 | +12.80 | +14.43 | -0.62 | -0.65 |
| entry honest, then 2.0, every 5 years | -30.46 | -29.66 | -7.06 | -6.49 | +223.64 | +222.98 | +3.79 | +3.54 | -3.27 | -2.95 | -89.89 | -91.27 | +7.06 | +6.49 |
| entry 2.0, then 2.0, every 5 years | -24.17 | -23.50 | -6.41 | -6.01 | +151.24 | +148.19 | +6.88 | +6.67 | +0.46 | +0.65 | -75.20 | -77.46 | +6.41 | +6.01 |

## Low or high figure at entry, later or both, market paths, GBP 10m, check: sigma 0.30

| strategy | PV 30y: area | PV 30y: end-point | PV 60y: area | PV 60y: end-point | undiscounted 60y: area | undiscounted 60y: end-point | tax PV: area | tax PV: end-point | refunds PV: area | refunds PV: end-point | end wealth: area | end wealth: end-point | state PV: area | state PV: end-point |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| entry 0.5, then honest, yearly | -8.80 | -9.69 | -2.59 | -2.81 | +58.67 | +64.95 | -3.54 | -4.13 | -5.97 | -6.78 | -23.83 | -28.43 | +2.44 | +2.66 |
| entry honest, then 0.5, yearly | +22.41 | +23.08 | +2.52 | +2.92 | -244.01 | -245.46 | -16.73 | -14.83 | -14.21 | -11.91 | +55.44 | +63.54 | -2.52 | -2.92 |
| entry 0.5, then 0.5, yearly | -1.93 | -2.45 | -1.19 | -1.27 | -4.76 | -0.19 | -6.74 | -6.80 | -7.78 | -7.90 | -7.03 | -8.81 | +1.04 | +1.12 |
| entry 0.8, then honest, yearly | -3.09 | -3.30 | -0.83 | -0.89 | +21.34 | +22.69 | -0.59 | -0.85 | -1.42 | -1.74 | -8.40 | -9.78 | +0.81 | +0.88 |
| entry honest, then 0.8, yearly | +6.22 | +6.59 | +0.15 | +0.47 | -65.04 | -64.33 | -8.83 | -7.86 | -8.68 | -7.39 | +14.50 | +18.21 | -0.15 | -0.47 |
| entry 0.8, then 0.8, yearly | +4.60 | +4.88 | -0.02 | +0.25 | -50.31 | -49.31 | -8.00 | -7.18 | -8.02 | -6.93 | +10.31 | +13.30 | 0 | -0.27 |
| entry 1.25, then honest, yearly | +0.75 | +0.80 | +0.12 | +0.14 | -6.05 | -6.32 | -0.08 | +0.01 | +0.05 | +0.15 | +2.25 | +2.57 | -0.14 | -0.15 |
| entry honest, then 1.25, yearly | -9.12 | -8.29 | -1.72 | -0.98 | +70.29 | +70.29 | +5.55 | +7.08 | +3.83 | +6.10 | -25.80 | -22.16 | +1.72 | +0.98 |
| entry 1.25, then 1.25, yearly | -5.79 | -4.93 | -0.90 | -0.21 | +45.65 | +44.92 | +5.92 | +7.44 | +5.02 | +7.23 | -17.22 | -13.04 | +0.89 | +0.19 |
| entry 2.0, then honest, yearly | +0.04 | +0.06 | -0.10 | -0.10 | -1.54 | -1.59 | -0.02 | 0 | +0.03 | +0.06 | +0.46 | +0.54 | -0.05 | -0.05 |
| entry honest, then 2.0, yearly | -26.64 | -26.06 | -7.25 | -6.60 | +176.33 | +178.46 | -3.40 | -2.65 | -10.65 | -9.25 | -80.18 | -82.00 | +7.25 | +6.60 |
| entry 2.0, then 2.0, yearly | -4.60 | -4.36 | -1.47 | -1.30 | +24.74 | +24.07 | +2.39 | +2.74 | +1.08 | +1.60 | -15.01 | -15.10 | +1.32 | +1.15 |
| entry 0.5, then honest, every 5 years | -8.31 | -9.10 | -1.65 | -1.75 | +72.02 | +79.47 | +0.37 | +0.24 | -1.11 | -1.35 | -22.62 | -26.28 | +1.49 | +1.59 |
| entry honest, then 0.5, every 5 years | +16.41 | +16.23 | +1.14 | +1.01 | -157.31 | -157.04 | -4.11 | -3.62 | -2.92 | -2.57 | +24.13 | +25.06 | -1.18 | -1.05 |
| entry 0.5, then 0.5, every 5 years | -4.04 | -4.67 | -0.85 | -0.93 | +37.52 | +43.54 | -0.77 | -0.82 | -1.45 | -1.58 | -15.51 | -18.33 | +0.69 | +0.77 |
| entry 0.8, then honest, every 5 years | -3.13 | -3.38 | -0.59 | -0.63 | +25.63 | +27.68 | +0.20 | +0.15 | -0.39 | -0.48 | -8.43 | -9.68 | +0.58 | +0.61 |
| entry honest, then 0.8, every 5 years | +10.46 | +10.61 | +2.12 | +2.19 | -90.16 | -90.46 | -4.33 | -4.00 | -2.21 | -1.80 | +25.38 | +28.21 | -2.13 | -2.20 |
| entry 0.8, then 0.8, every 5 years | +6.59 | +6.58 | +1.48 | +1.52 | -56.59 | -55.62 | -3.50 | -3.23 | -2.02 | -1.71 | +15.62 | +17.24 | -1.50 | -1.55 |
| entry 1.25, then honest, every 5 years | +2.53 | +2.65 | +0.44 | +0.46 | -20.88 | -21.92 | -0.31 | -0.26 | +0.12 | +0.20 | +6.71 | +7.58 | -0.45 | -0.47 |
| entry honest, then 1.25, every 5 years | -11.64 | -11.56 | -2.73 | -2.52 | +86.43 | +87.54 | +3.29 | +3.30 | +0.56 | +0.78 | -32.54 | -33.54 | +2.73 | +2.52 |
| entry 1.25, then 1.25, every 5 years | -7.99 | -7.75 | -2.08 | -1.88 | +55.99 | +55.37 | +3.10 | +3.17 | +1.02 | +1.29 | -23.06 | -23.09 | +2.07 | +1.86 |
| entry 2.0, then honest, every 5 years | +0.99 | +1.03 | +0.12 | +0.13 | -8.76 | -9.10 | -0.21 | -0.19 | +0.07 | +0.10 | +2.77 | +3.13 | -0.27 | -0.28 |
| entry honest, then 2.0, every 5 years | -29.19 | -28.46 | -6.70 | -6.14 | +214.23 | +214.27 | +3.40 | +3.21 | -3.28 | -2.91 | -85.41 | -86.81 | +6.68 | +6.12 |
| entry 2.0, then 2.0, every 5 years | -5.07 | -4.94 | -1.69 | -1.60 | +27.76 | +27.38 | +1.45 | +1.43 | -0.07 | -0.01 | -14.04 | -14.40 | +1.53 | +1.44 |

## State side of the best timing strategy without foresight (by holder PV), market paths, GBP 10m

| check | rule | strategy | holder PV | state 4.74% | state 1.75% | state undiscounted | standard error of holder PV |
|---|---|---|---|---|---|---|---|
| none | area | declare on rises; against every 5 years | +2.02 | -2.02 | -19.65 | -50.68 | +0.20 |
| none | end-point | declare on rises; against every 5 years | +2.52 | -2.52 | -18.73 | -46.43 | +0.19 |
| sigma 0.10 | area | declare on rises; against every 5 years | +1.41 | -1.40 | -17.67 | -46.50 | +0.20 |
| sigma 0.10 | end-point | declare on rises; against every 5 years | +1.91 | -1.90 | -16.92 | -42.81 | +0.19 |
| sigma 0.30 | area | declare on rises; against every 5 years | +1.89 | -1.89 | -19.15 | -49.48 | +0.20 |
| sigma 0.30 | end-point | declare on rises; against every 5 years | +2.39 | -2.39 | -18.27 | -45.36 | +0.19 |
| sigma 0.40 | area | declare on rises; against every 5 years | +1.97 | -1.97 | -19.44 | -50.15 | +0.20 |
| sigma 0.40 | end-point | declare on rises; against every 5 years | +2.47 | -2.47 | -18.53 | -45.97 | +0.19 |


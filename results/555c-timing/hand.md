# 555c hand cases

`hand.py`. One Route D holder, GBP 10m at entry, study schedule, no checks. Each row is computed by hand (plain Python) and by the kernel; the two agree to 1e-9 in every year.

Tax is the sum paid; refund is in fund units at their value when passed; PV is tax less refund at 4.74%. GBP m.

| case | rule | tax | refund | PV | holder ends with |
|---|---|---|---|---|---|
| rise then fall, declared yearly | area | 7.3655 | 4.2109 | 3.1938 | 10.5282 |
| rise then fall, declared yearly | end-point | 7.7503 | 3.6110 | 4.1079 | 9.7359 |
| rise then fall, held to the sale | area | 0.0000 | 0.0000 | 0.0000 | 10.0000 |
| rise then fall, held to the sale | end-point | 0.0000 | 0.0000 | 0.0000 | 10.0000 |
| rise then fall, declared at the peak only | area | 7.3655 | 4.2109 | 3.3675 | 10.5282 |
| rise then fall, declared at the peak only | end-point | 7.7503 | 3.6110 | 4.2569 | 9.7359 |
| flat, double declared the year before a fall | area | 26.7948 | 2.4615 | 22.9444 | 3.5299 |
| flat, double declared the year before a fall | end-point | 27.3264 | 0.8683 | 24.8556 | 1.7595 |
| long rise, declared once at the end | area | 15.3262 | 0.0000 | 12.7346 | 14.6738 |
| long rise, declared once at the end | end-point | 16.2528 | 0.0000 | 13.5045 | 13.7472 |
| long rise, declared yearly | area | 10.5747 | 0.0000 | 9.5409 | 14.0204 |
| long rise, declared yearly | end-point | 10.7252 | 0.0000 | 9.6852 | 13.7192 |
| flat, honest entry then half, then honest | area | 3.1215 | 0.0000 | 2.7166 | 6.8785 |
| flat, honest entry then half, then honest | end-point | 3.4026 | 0.0000 | 2.9613 | 6.5974 |
| flat, half at entry then honest | area | 3.1215 | 0.0000 | 2.9802 | 6.8785 |
| flat, half at entry then honest | end-point | 3.4026 | 0.0000 | 3.2487 | 6.5974 |
| flat, double at entry then honest | area | 0.0000 | 0.0000 | 0.0000 | 10.0000 |
| flat, double at entry then honest | end-point | 0.0000 | 0.0000 | 0.0000 | 10.0000 |

## With the check

An opening figure of 1% of the true value, flat path: the auction is all but certain. Tax on the correction, by hand and by the kernel; the owner pays the fee (the price is outside 1 sigma of the figure).

| rule | tax by hand | tax, kernel | fee paid by owner |
|---|---|---|---|
| area | 4.9010 | 4.9010 | 0.0200 |
| end-point | 6.7372 | 6.7372 | 0.0200 |

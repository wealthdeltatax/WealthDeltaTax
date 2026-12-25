# 502c tables

Written by `run.py`. Gain over honest declaration as % of the honest holder's gross tax, present value at 4.74%; trigger 25%; no charge when caught; W_min 0.150. q is check rate x catch chance, % a year. Every cell at both discount rates and all triggers is in results.csv. In the last column, 100.0 means the gain ends only if every year's check is sure; 'none' means it never ends.

## Jump 1.6x, shown at death, annual window

| route | strategy | rule | q 0 | q 2.5 | q 5 | q 10 | q 20 | q at which the gain ends |
|---|---|---|---|---|---|---|---|---|
| C | spread2 | endpoint | 3.0 | 3.0 | 3.0 | 3.0 | 3.0 | none |
| C | spread2 | area | -0.2 | -0.2 | -0.2 | -0.2 | -0.2 | no gain |
| C | spread2 | area-capfloor | -0.2 | -0.2 | -0.2 | -0.2 | -0.2 | no gain |
| C | spread3 | endpoint | 5.3 | 5.2 | 5.0 | 4.8 | 4.2 | 100.0 |
| C | spread3 | area | 1.0 | 1.0 | 1.0 | 0.9 | 0.8 | 100.0 |
| C | spread3 | area-capfloor | 1.0 | 1.0 | 1.0 | 0.9 | 0.8 | 100.0 |
| C | spread5 | endpoint | 9.3 | 8.9 | 8.6 | 7.9 | 6.6 | 100.0 |
| C | spread5 | area | 4.3 | 4.1 | 4.0 | 3.7 | 3.0 | 100.0 |
| C | spread5 | area-capfloor | 4.3 | 4.1 | 4.0 | 3.7 | 3.0 | 100.0 |
| C | spread7 | endpoint | 12.9 | 12.2 | 11.6 | 10.4 | 8.3 | 100.0 |
| C | spread7 | area | 7.7 | 7.3 | 6.9 | 6.2 | 4.9 | 100.0 |
| C | spread7 | area-capfloor | 7.7 | 7.3 | 6.9 | 6.2 | 4.9 | 100.0 |
| C | spread10 | endpoint | 17.8 | 16.7 | 15.6 | 13.5 | 10.1 | 100.0 |
| C | spread10 | area | 12.7 | 11.9 | 11.1 | 9.6 | 7.2 | 100.0 |
| C | spread10 | area-capfloor | 12.7 | 11.9 | 11.1 | 9.6 | 7.2 | 100.0 |
| C | hold-until-shown | endpoint | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |
| C | hold-until-shown | area | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |
| C | hold-until-shown | area-capfloor | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |
| C | overstate-before-fall | endpoint | -43.9 | -45.2 | -46.5 | -49.1 | -54.3 | no gain |
| C | overstate-before-fall | area | -31.9 | -33.4 | -35.0 | -38.1 | -44.3 | no gain |
| C | overstate-before-fall | area-capfloor | -14.8 | -16.9 | -19.0 | -23.2 | -31.7 | no gain |
| D-annual | spread2 | endpoint | 3.1 | 3.1 | 3.1 | 3.1 | 3.1 | none |
| D-annual | spread2 | area | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | no gain |
| D-annual | spread2 | area-capfloor | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | no gain |
| D-annual | spread3 | endpoint | 4.2 | -3.0 | -10.1 | -24.5 | -53.2 | 1.5 |
| D-annual | spread3 | area | 0.0 | -7.1 | -14.2 | -28.3 | -56.6 | no gain |
| D-annual | spread3 | area-capfloor | 0.0 | -7.1 | -14.2 | -28.3 | -56.6 | no gain |
| D-annual | spread5 | endpoint | 5.2 | -8.5 | -21.7 | -47.3 | -94.5 | 1.0 |
| D-annual | spread5 | area | 0.0 | -13.6 | -26.8 | -52.2 | -99.1 | no gain |
| D-annual | spread5 | area-capfloor | 0.0 | -13.6 | -26.8 | -52.2 | -99.1 | no gain |
| D-annual | spread7 | endpoint | 5.6 | -13.9 | -32.5 | -66.9 | -125.8 | 0.8 |
| D-annual | spread7 | area | 0.0 | -19.5 | -38.0 | -72.4 | -131.0 | no gain |
| D-annual | spread7 | area-capfloor | 0.0 | -19.5 | -38.0 | -72.4 | -131.0 | no gain |
| D-annual | spread10 | endpoint | 5.9 | -19.0 | -42.2 | -83.7 | -149.6 | 0.8 |
| D-annual | spread10 | area | 0.0 | -24.9 | -48.0 | -89.4 | -154.9 | no gain |
| D-annual | spread10 | area-capfloor | 0.0 | -24.9 | -48.0 | -89.4 | -154.9 | no gain |
| D-annual | hold-until-shown | endpoint | 0.0 | -69.2 | -116.4 | -173.6 | -224.4 | no gain |
| D-annual | hold-until-shown | area | 0.0 | -69.2 | -116.4 | -173.6 | -224.4 | no gain |
| D-annual | hold-until-shown | area-capfloor | 0.0 | -69.2 | -116.4 | -173.6 | -224.4 | no gain |
| D-annual | overstate-before-fall | endpoint | -83.9 | -88.0 | -92.0 | -100.1 | -116.2 | no gain |
| D-annual | overstate-before-fall | area | 0.0 | -7.0 | -13.9 | -27.8 | -55.6 | no gain |
| D-annual | overstate-before-fall | area-capfloor | 0.0 | -7.0 | -13.9 | -27.8 | -55.6 | no gain |
| D-reset | reset-year2 | endpoint | 4.5 | 4.4 | 4.3 | 4.1 | 3.6 | 100.0 |
| D-reset | reset-year2 | area | 4.5 | 4.4 | 4.3 | 4.1 | 3.6 | 100.0 |
| D-reset | reset-year2 | area-capfloor | 4.5 | 4.4 | 4.3 | 4.1 | 3.6 | 100.0 |
| D-reset | reset-year3 | endpoint | 8.8 | 8.5 | 8.2 | 7.6 | 6.4 | 100.0 |
| D-reset | reset-year3 | area | 8.8 | 8.5 | 8.2 | 7.6 | 6.4 | 100.0 |
| D-reset | reset-year3 | area-capfloor | 8.8 | 8.5 | 8.2 | 7.6 | 6.4 | 100.0 |
| D-reset | reset-year5 | endpoint | 16.9 | 15.9 | 14.9 | 13.2 | 10.1 | 100.0 |
| D-reset | reset-year5 | area | 16.9 | 15.9 | 14.9 | 13.2 | 10.1 | 100.0 |
| D-reset | reset-year5 | area-capfloor | 16.9 | 15.9 | 14.9 | 13.2 | 10.1 | 100.0 |
| D-reset | reset-year7 | endpoint | 24.3 | 22.3 | 20.5 | 17.3 | 12.3 | 100.0 |
| D-reset | reset-year7 | area | 24.3 | 22.3 | 20.5 | 17.3 | 12.3 | 100.0 |
| D-reset | reset-year7 | area-capfloor | 24.3 | 22.3 | 20.5 | 17.3 | 12.3 | 100.0 |
| D-reset | reset-year10 | endpoint | 34.1 | 30.3 | 27.0 | 21.6 | 14.0 | 100.0 |
| D-reset | reset-year10 | area | 34.1 | 30.3 | 27.0 | 21.6 | 14.0 | 100.0 |
| D-reset | reset-year10 | area-capfloor | 34.1 | 30.3 | 27.0 | 21.6 | 14.0 | 100.0 |
| D-reset | no-reset | endpoint | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |
| D-reset | no-reset | area | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |
| D-reset | no-reset | area-capfloor | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |

## Jump 3x, shown at death, annual window

| route | strategy | rule | q 0 | q 2.5 | q 5 | q 10 | q 20 | q at which the gain ends |
|---|---|---|---|---|---|---|---|---|
| C | spread2 | endpoint | 2.2 | 2.2 | 2.1 | 2.0 | 1.8 | 100.0 |
| C | spread2 | area | -2.0 | -2.0 | -1.9 | -1.8 | -1.6 | no gain |
| C | spread2 | area-capfloor | -2.0 | -2.0 | -1.9 | -1.8 | -1.6 | no gain |
| C | spread3 | endpoint | 4.3 | 4.1 | 4.0 | 3.7 | 3.2 | 100.0 |
| C | spread3 | area | -1.7 | -1.6 | -1.6 | -1.5 | -1.3 | no gain |
| C | spread3 | area-capfloor | -1.7 | -1.6 | -1.6 | -1.5 | -1.3 | no gain |
| C | spread5 | endpoint | 7.8 | 7.4 | 7.1 | 6.5 | 5.3 | 100.0 |
| C | spread5 | area | 0.6 | 0.5 | 0.5 | 0.4 | 0.3 | 62.2 |
| C | spread5 | area-capfloor | 0.6 | 0.5 | 0.5 | 0.4 | 0.3 | 62.2 |
| C | spread7 | endpoint | 10.9 | 10.3 | 9.7 | 8.7 | 6.8 | 100.0 |
| C | spread7 | area | 3.3 | 3.0 | 2.9 | 2.5 | 1.9 | 100.0 |
| C | spread7 | area-capfloor | 3.3 | 3.0 | 2.9 | 2.5 | 1.9 | 100.0 |
| C | spread10 | endpoint | 15.1 | 14.0 | 13.0 | 11.2 | 8.3 | 100.0 |
| C | spread10 | area | 7.4 | 6.8 | 6.2 | 5.3 | 3.8 | 100.0 |
| C | spread10 | area-capfloor | 7.4 | 6.8 | 6.2 | 5.3 | 3.8 | 100.0 |
| C | hold-until-shown | endpoint | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |
| C | hold-until-shown | area | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |
| C | hold-until-shown | area-capfloor | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |
| C | overstate-before-fall | endpoint | -23.0 | -23.3 | -23.7 | -24.3 | -25.6 | no gain |
| C | overstate-before-fall | area | -20.8 | -21.1 | -21.5 | -22.3 | -23.8 | no gain |
| C | overstate-before-fall | area-capfloor | -10.9 | -11.8 | -12.6 | -14.3 | -17.7 | no gain |
| D-annual | spread2 | endpoint | 4.1 | -3.1 | -10.3 | -24.6 | -53.4 | 1.5 |
| D-annual | spread2 | area | 0.0 | -7.1 | -14.2 | -28.3 | -56.6 | no gain |
| D-annual | spread2 | area-capfloor | 0.0 | -7.1 | -14.2 | -28.3 | -56.6 | no gain |
| D-annual | spread3 | endpoint | 5.7 | -7.7 | -20.9 | -46.2 | -93.0 | 1.2 |
| D-annual | spread3 | area | 0.0 | -13.6 | -26.8 | -52.2 | -99.1 | no gain |
| D-annual | spread3 | area-capfloor | 0.0 | -13.6 | -26.8 | -52.2 | -99.1 | no gain |
| D-annual | spread5 | endpoint | 7.2 | -12.0 | -30.4 | -64.5 | -122.9 | 1.0 |
| D-annual | spread5 | area | 0.0 | -19.5 | -38.0 | -72.4 | -131.0 | no gain |
| D-annual | spread5 | area-capfloor | 0.0 | -19.5 | -38.0 | -72.4 | -131.0 | no gain |
| D-annual | spread7 | endpoint | 7.9 | -16.7 | -39.5 | -80.5 | -145.9 | 1.0 |
| D-annual | spread7 | area | 0.0 | -24.9 | -48.0 | -89.4 | -154.9 | no gain |
| D-annual | spread7 | area-capfloor | 0.0 | -24.9 | -48.0 | -89.4 | -154.9 | no gain |
| D-annual | spread10 | endpoint | 8.4 | -29.1 | -61.8 | -115.1 | -185.5 | 0.8 |
| D-annual | spread10 | area | 0.0 | -38.4 | -71.8 | -125.9 | -196.1 | no gain |
| D-annual | spread10 | area-capfloor | 0.0 | -38.4 | -71.8 | -125.9 | -196.1 | no gain |
| D-annual | hold-until-shown | endpoint | 0.0 | -69.2 | -116.4 | -173.6 | -224.4 | no gain |
| D-annual | hold-until-shown | area | 0.0 | -69.2 | -116.4 | -173.6 | -224.4 | no gain |
| D-annual | hold-until-shown | area-capfloor | 0.0 | -69.2 | -116.4 | -173.6 | -224.4 | no gain |
| D-annual | overstate-before-fall | endpoint | -41.4 | -41.4 | -41.4 | -41.4 | -41.4 | no gain |
| D-annual | overstate-before-fall | area | 0.0 | -1.9 | -3.7 | -7.5 | -14.9 | no gain |
| D-annual | overstate-before-fall | area-capfloor | 0.0 | -1.9 | -3.7 | -7.5 | -14.9 | no gain |
| D-reset | reset-year2 | endpoint | 4.5 | 4.4 | 4.3 | 4.1 | 3.6 | 100.0 |
| D-reset | reset-year2 | area | 4.5 | 4.4 | 4.3 | 4.1 | 3.6 | 100.0 |
| D-reset | reset-year2 | area-capfloor | 4.5 | 4.4 | 4.3 | 4.1 | 3.6 | 100.0 |
| D-reset | reset-year3 | endpoint | 8.8 | 8.5 | 8.2 | 7.6 | 6.4 | 100.0 |
| D-reset | reset-year3 | area | 8.8 | 8.5 | 8.2 | 7.6 | 6.4 | 100.0 |
| D-reset | reset-year3 | area-capfloor | 8.8 | 8.5 | 8.2 | 7.6 | 6.4 | 100.0 |
| D-reset | reset-year5 | endpoint | 16.9 | 15.9 | 14.9 | 13.2 | 10.1 | 100.0 |
| D-reset | reset-year5 | area | 16.9 | 15.9 | 14.9 | 13.2 | 10.1 | 100.0 |
| D-reset | reset-year5 | area-capfloor | 16.9 | 15.9 | 14.9 | 13.2 | 10.1 | 100.0 |
| D-reset | reset-year7 | endpoint | 24.3 | 22.3 | 20.5 | 17.3 | 12.3 | 100.0 |
| D-reset | reset-year7 | area | 24.3 | 22.3 | 20.5 | 17.3 | 12.3 | 100.0 |
| D-reset | reset-year7 | area-capfloor | 24.3 | 22.3 | 20.5 | 17.3 | 12.3 | 100.0 |
| D-reset | reset-year10 | endpoint | 34.1 | 30.3 | 27.0 | 21.6 | 14.0 | 100.0 |
| D-reset | reset-year10 | area | 34.1 | 30.3 | 27.0 | 21.6 | 14.0 | 100.0 |
| D-reset | reset-year10 | area-capfloor | 34.1 | 30.3 | 27.0 | 21.6 | 14.0 | 100.0 |
| D-reset | no-reset | endpoint | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |
| D-reset | no-reset | area | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |
| D-reset | no-reset | area-capfloor | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |

## Jump 10x, shown at death, annual window

| route | strategy | rule | q 0 | q 2.5 | q 5 | q 10 | q 20 | q at which the gain ends |
|---|---|---|---|---|---|---|---|---|
| C | spread2 | endpoint | -1.2 | -1.2 | -1.1 | -1.1 | -0.9 | no gain |
| C | spread2 | area | -3.4 | -3.4 | -3.3 | -3.1 | -2.8 | no gain |
| C | spread2 | area-capfloor | -3.4 | -3.4 | -3.3 | -3.1 | -2.8 | no gain |
| C | spread3 | endpoint | -0.6 | -0.6 | -0.6 | -0.5 | -0.5 | no gain |
| C | spread3 | area | -4.0 | -3.9 | -3.8 | -3.6 | -3.2 | no gain |
| C | spread3 | area-capfloor | -4.0 | -3.9 | -3.8 | -3.6 | -3.2 | no gain |
| C | spread5 | endpoint | 1.4 | 1.3 | 1.2 | 1.0 | 0.8 | 80.2 |
| C | spread5 | area | -3.4 | -3.3 | -3.2 | -3.0 | -2.6 | no gain |
| C | spread5 | area-capfloor | -3.4 | -3.3 | -3.2 | -3.0 | -2.6 | no gain |
| C | spread7 | endpoint | 3.4 | 3.2 | 2.9 | 2.5 | 1.9 | 100.0 |
| C | spread7 | area | -1.9 | -1.9 | -1.9 | -1.8 | -1.7 | no gain |
| C | spread7 | area-capfloor | -1.9 | -1.9 | -1.9 | -1.8 | -1.7 | no gain |
| C | spread10 | endpoint | 6.3 | 5.8 | 5.3 | 4.5 | 3.3 | 100.0 |
| C | spread10 | area | 0.5 | 0.4 | 0.2 | 0.0 | -0.3 | 10.2 |
| C | spread10 | area-capfloor | 0.5 | 0.4 | 0.2 | 0.0 | -0.3 | 10.2 |
| C | hold-until-shown | endpoint | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |
| C | hold-until-shown | area | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |
| C | hold-until-shown | area-capfloor | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |
| C | overstate-before-fall | endpoint | -9.2 | -9.3 | -9.3 | -9.4 | -9.6 | no gain |
| C | overstate-before-fall | area | -10.4 | -10.4 | -10.4 | -10.4 | -10.4 | no gain |
| C | overstate-before-fall | area-capfloor | -6.7 | -7.0 | -7.3 | -7.9 | -9.1 | no gain |
| D-annual | spread2 | endpoint | 2.4 | -4.8 | -11.9 | -26.2 | -54.7 | 1.0 |
| D-annual | spread2 | area | 0.0 | -7.1 | -14.2 | -28.3 | -56.6 | no gain |
| D-annual | spread2 | area-capfloor | 0.0 | -7.1 | -14.2 | -28.3 | -56.6 | no gain |
| D-annual | spread3 | endpoint | 3.6 | -9.9 | -23.0 | -48.4 | -95.2 | 0.8 |
| D-annual | spread3 | area | 0.0 | -13.6 | -26.8 | -52.2 | -99.1 | no gain |
| D-annual | spread3 | area-capfloor | 0.0 | -13.6 | -26.8 | -52.2 | -99.1 | no gain |
| D-annual | spread5 | endpoint | 4.9 | -14.3 | -32.7 | -66.8 | -125.1 | 0.8 |
| D-annual | spread5 | area | 0.0 | -19.5 | -38.0 | -72.4 | -131.0 | no gain |
| D-annual | spread5 | area-capfloor | 0.0 | -19.5 | -38.0 | -72.4 | -131.0 | no gain |
| D-annual | spread7 | endpoint | 5.6 | -23.6 | -50.2 | -96.3 | -164.9 | 0.5 |
| D-annual | spread7 | area | 0.0 | -29.8 | -56.9 | -103.7 | -172.8 | no gain |
| D-annual | spread7 | area-capfloor | 0.0 | -29.8 | -56.9 | -103.7 | -172.8 | no gain |
| D-annual | spread10 | endpoint | 6.2 | -31.3 | -64.0 | -117.3 | -187.3 | 0.5 |
| D-annual | spread10 | area | 0.0 | -38.4 | -71.8 | -125.9 | -196.1 | no gain |
| D-annual | spread10 | area-capfloor | 0.0 | -38.4 | -71.8 | -125.9 | -196.1 | no gain |
| D-annual | hold-until-shown | endpoint | 0.0 | -69.2 | -116.4 | -173.6 | -224.4 | no gain |
| D-annual | hold-until-shown | area | 0.0 | -69.2 | -116.4 | -173.6 | -224.4 | no gain |
| D-annual | hold-until-shown | area-capfloor | 0.0 | -69.2 | -116.4 | -173.6 | -224.4 | no gain |
| D-annual | overstate-before-fall | endpoint | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | no gain |
| D-annual | overstate-before-fall | area | 0.0 | -0.4 | -0.7 | -1.4 | -2.9 | no gain |
| D-annual | overstate-before-fall | area-capfloor | 0.0 | -0.4 | -0.7 | -1.4 | -2.9 | no gain |
| D-reset | reset-year2 | endpoint | 4.5 | 4.4 | 4.3 | 4.1 | 3.6 | 100.0 |
| D-reset | reset-year2 | area | 4.5 | 4.4 | 4.3 | 4.1 | 3.6 | 100.0 |
| D-reset | reset-year2 | area-capfloor | 4.5 | 4.4 | 4.3 | 4.1 | 3.6 | 100.0 |
| D-reset | reset-year3 | endpoint | 8.8 | 8.5 | 8.2 | 7.6 | 6.4 | 100.0 |
| D-reset | reset-year3 | area | 8.8 | 8.5 | 8.2 | 7.6 | 6.4 | 100.0 |
| D-reset | reset-year3 | area-capfloor | 8.8 | 8.5 | 8.2 | 7.6 | 6.4 | 100.0 |
| D-reset | reset-year5 | endpoint | 16.9 | 15.9 | 14.9 | 13.2 | 10.1 | 100.0 |
| D-reset | reset-year5 | area | 16.9 | 15.9 | 14.9 | 13.2 | 10.1 | 100.0 |
| D-reset | reset-year5 | area-capfloor | 16.9 | 15.9 | 14.9 | 13.2 | 10.1 | 100.0 |
| D-reset | reset-year7 | endpoint | 24.3 | 22.3 | 20.5 | 17.3 | 12.3 | 100.0 |
| D-reset | reset-year7 | area | 24.3 | 22.3 | 20.5 | 17.3 | 12.3 | 100.0 |
| D-reset | reset-year7 | area-capfloor | 24.3 | 22.3 | 20.5 | 17.3 | 12.3 | 100.0 |
| D-reset | reset-year10 | endpoint | 34.1 | 30.3 | 27.0 | 21.6 | 14.0 | 100.0 |
| D-reset | reset-year10 | area | 34.1 | 30.3 | 27.0 | 21.6 | 14.0 | 100.0 |
| D-reset | reset-year10 | area-capfloor | 34.1 | 30.3 | 27.0 | 21.6 | 14.0 | 100.0 |
| D-reset | no-reset | endpoint | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |
| D-reset | no-reset | area | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |
| D-reset | no-reset | area-capfloor | 73.9 | 55.8 | 43.5 | 28.6 | 15.3 | 100.0 |

## What reveals the value (jump 3x)

| route | strategy | rule | shown by | 2.40%, q 0 | 2.40%, q 5 | 4.74%, q 0 | 4.74%, q 5 |
|---|---|---|---|---|---|---|---|
| C | spread5 | endpoint | death | 5.0 | 4.6 | 7.8 | 7.1 |
| C | spread5 | endpoint | sale10 | 5.0 | 4.6 | 7.8 | 7.1 |
| C | spread5 | endpoint | death-unchecked | 5.0 | 4.6 | 7.8 | 7.1 |
| C | spread5 | area | death | -2.5 | -2.3 | 0.6 | 0.5 |
| C | spread5 | area | sale10 | -2.5 | -2.3 | 0.6 | 0.5 |
| C | spread5 | area | death-unchecked | -2.5 | -2.3 | 0.6 | 0.5 |
| C | spread5 | area-capfloor | death | -2.5 | -2.3 | 0.6 | 0.5 |
| C | spread5 | area-capfloor | sale10 | -2.5 | -2.3 | 0.6 | 0.5 |
| C | spread5 | area-capfloor | death-unchecked | -2.5 | -2.3 | 0.6 | 0.5 |
| C | hold-until-shown | endpoint | death | 49.7 | 27.3 | 73.9 | 43.5 |
| C | hold-until-shown | endpoint | sale10 | 19.2 | 15.1 | 34.1 | 27.0 |
| C | hold-until-shown | endpoint | death-unchecked | 100.0 | 38.1 | 100.0 | 49.1 |
| C | hold-until-shown | area | death | 49.7 | 27.3 | 73.9 | 43.5 |
| C | hold-until-shown | area | sale10 | 19.2 | 15.1 | 34.1 | 27.0 |
| C | hold-until-shown | area | death-unchecked | 100.0 | 38.1 | 100.0 | 49.1 |
| C | hold-until-shown | area-capfloor | death | 49.7 | 27.3 | 73.9 | 43.5 |
| C | hold-until-shown | area-capfloor | sale10 | 19.2 | 15.1 | 34.1 | 27.0 |
| C | hold-until-shown | area-capfloor | death-unchecked | 100.0 | 38.1 | 100.0 | 49.1 |
| C | overstate-before-fall | endpoint | death | -27.5 | -28.3 | -23.0 | -23.7 |
| C | overstate-before-fall | endpoint | sale10 | -27.5 | -28.3 | -23.0 | -23.7 |
| C | overstate-before-fall | endpoint | death-unchecked | -27.5 | -28.3 | -23.0 | -23.7 |
| C | overstate-before-fall | area | death | -24.6 | -25.6 | -20.8 | -21.5 |
| C | overstate-before-fall | area | sale10 | -24.6 | -25.6 | -20.8 | -21.5 |
| C | overstate-before-fall | area | death-unchecked | -24.6 | -25.6 | -20.8 | -21.5 |
| C | overstate-before-fall | area-capfloor | death | -12.6 | -14.6 | -10.9 | -12.6 |
| C | overstate-before-fall | area-capfloor | sale10 | -12.6 | -14.6 | -10.9 | -12.6 |
| C | overstate-before-fall | area-capfloor | death-unchecked | -12.6 | -14.6 | -10.9 | -12.6 |
| D-annual | spread5 | endpoint | death | 7.2 | -6.5 | 7.2 | -30.4 |
| D-annual | spread5 | endpoint | sale10 | 7.2 | 3.7 | 7.2 | 0.3 |
| D-annual | spread5 | area | death | 0.0 | -13.5 | 0.0 | -38.0 |
| D-annual | spread5 | area | sale10 | 0.0 | -3.0 | 0.0 | -6.4 |
| D-annual | spread5 | area-capfloor | death | 0.0 | -13.5 | 0.0 | -38.0 |
| D-annual | spread5 | area-capfloor | sale10 | 0.0 | -3.0 | 0.0 | -6.4 |
| D-annual | hold-until-shown | endpoint | death | 0.0 | -44.6 | 0.0 | -116.4 |
| D-annual | hold-until-shown | endpoint | sale10 | 0.0 | -5.1 | 0.0 | -10.7 |
| D-annual | hold-until-shown | area | death | 0.0 | -44.6 | 0.0 | -116.4 |
| D-annual | hold-until-shown | area | sale10 | 0.0 | -5.1 | 0.0 | -10.7 |
| D-annual | hold-until-shown | area-capfloor | death | 0.0 | -44.6 | 0.0 | -116.4 |
| D-annual | hold-until-shown | area-capfloor | sale10 | 0.0 | -5.1 | 0.0 | -10.7 |
| D-annual | overstate-before-fall | endpoint | death | -41.4 | -41.4 | -41.4 | -41.4 |
| D-annual | overstate-before-fall | endpoint | sale10 | -41.4 | -41.4 | -41.4 | -41.4 |
| D-annual | overstate-before-fall | area | death | 0.0 | -3.7 | 0.0 | -3.7 |
| D-annual | overstate-before-fall | area | sale10 | 0.0 | -3.7 | 0.0 | -3.7 |
| D-annual | overstate-before-fall | area-capfloor | death | 0.0 | -3.7 | 0.0 | -3.7 |
| D-annual | overstate-before-fall | area-capfloor | sale10 | 0.0 | -3.7 | 0.0 | -3.7 |
| D-reset | reset-year5 | endpoint | death | 9.1 | 8.0 | 16.9 | 14.9 |
| D-reset | reset-year5 | endpoint | sale10 | 9.1 | 8.0 | 16.9 | 14.9 |
| D-reset | reset-year5 | area | death | 9.1 | 8.0 | 16.9 | 14.9 |
| D-reset | reset-year5 | area | sale10 | 9.1 | 8.0 | 16.9 | 14.9 |
| D-reset | reset-year5 | area-capfloor | death | 9.1 | 8.0 | 16.9 | 14.9 |
| D-reset | reset-year5 | area-capfloor | sale10 | 9.1 | 8.0 | 16.9 | 14.9 |
| D-reset | no-reset | endpoint | death | 49.7 | 27.3 | 73.9 | 43.5 |
| D-reset | no-reset | endpoint | sale10 | 19.2 | 15.1 | 34.1 | 27.0 |
| D-reset | no-reset | area | death | 49.7 | 27.3 | 73.9 | 43.5 |
| D-reset | no-reset | area | sale10 | 19.2 | 15.1 | 34.1 | 27.0 |
| D-reset | no-reset | area-capfloor | death | 49.7 | 27.3 | 73.9 | 43.5 |
| D-reset | no-reset | area-capfloor | sale10 | 19.2 | 15.1 | 34.1 | 27.0 |

## Overstating 2x in year 9, fall back to 5 in year 10: present value, and wealth at year 30

| route | rule | jump | shown by | PV, q 0 | PV, q 10 | year 30, q 0 | year 30, q 10 |
|---|---|---|---|---|---|---|---|
| C | endpoint | 1.6x | death | -43.9 | -49.1 | -19.2 | -27.1 |
| C | endpoint | 1.6x | sale10 | -43.9 | -49.1 | -19.2 | -27.1 |
| C | endpoint | 3x | death | -23.0 | -24.3 | -7.8 | -9.7 |
| C | endpoint | 3x | sale10 | -23.0 | -24.3 | -7.8 | -9.7 |
| C | endpoint | 10x | death | -9.2 | -9.4 | -2.2 | -2.5 |
| C | endpoint | 10x | sale10 | -9.2 | -9.4 | -2.2 | -2.5 |
| C | area | 1.6x | death | -31.9 | -38.1 | 0.0 | -9.4 |
| C | area | 1.6x | sale10 | -31.9 | -38.1 | 0.0 | -9.4 |
| C | area | 3x | death | -20.8 | -22.3 | 0.0 | -2.3 |
| C | area | 3x | sale10 | -20.8 | -22.3 | 0.0 | -2.3 |
| C | area | 10x | death | -10.4 | -10.4 | 0.0 | 0.0 |
| C | area | 10x | sale10 | -10.4 | -10.4 | 0.0 | 0.0 |
| C | area-capfloor | 1.6x | death | -14.8 | -23.2 | 26.0 | 13.1 |
| C | area-capfloor | 1.6x | sale10 | -14.8 | -23.2 | 26.0 | 13.1 |
| C | area-capfloor | 3x | death | -10.9 | -14.3 | 14.9 | 9.8 |
| C | area-capfloor | 3x | sale10 | -10.9 | -14.3 | 14.9 | 9.8 |
| C | area-capfloor | 10x | death | -6.7 | -7.9 | 5.7 | 3.8 |
| C | area-capfloor | 10x | sale10 | -6.7 | -7.9 | 5.7 | 3.8 |
| D-annual | endpoint | 1.6x | death | -83.9 | -100.1 | -83.9 | -100.1 |
| D-annual | endpoint | 1.6x | sale10 | -83.9 | -100.1 | -83.9 | -100.1 |
| D-annual | endpoint | 3x | death | -41.4 | -41.4 | -41.4 | -41.4 |
| D-annual | endpoint | 3x | sale10 | -41.4 | -41.4 | -41.4 | -41.4 |
| D-annual | endpoint | 10x | death | 0.0 | 0.0 | 0.0 | 0.0 |
| D-annual | endpoint | 10x | sale10 | 0.0 | 0.0 | 0.0 | 0.0 |
| D-annual | area | 1.6x | death | 0.0 | -27.8 | 0.0 | -27.8 |
| D-annual | area | 1.6x | sale10 | 0.0 | -27.8 | 0.0 | -27.8 |
| D-annual | area | 3x | death | 0.0 | -7.5 | 0.0 | -7.5 |
| D-annual | area | 3x | sale10 | 0.0 | -7.5 | 0.0 | -7.5 |
| D-annual | area | 10x | death | 0.0 | -1.4 | 0.0 | -1.4 |
| D-annual | area | 10x | sale10 | 0.0 | -1.4 | 0.0 | -1.4 |
| D-annual | area-capfloor | 1.6x | death | 0.0 | -27.8 | 0.0 | -27.8 |
| D-annual | area-capfloor | 1.6x | sale10 | 0.0 | -27.8 | 0.0 | -27.8 |
| D-annual | area-capfloor | 3x | death | 0.0 | -7.5 | 0.0 | -7.5 |
| D-annual | area-capfloor | 3x | sale10 | 0.0 | -7.5 | 0.0 | -7.5 |
| D-annual | area-capfloor | 10x | death | 0.0 | -1.4 | 0.0 | -1.4 |
| D-annual | area-capfloor | 10x | sale10 | 0.0 | -1.4 | 0.0 | -1.4 |

## Windows (jump 3x). Priced asset: gain from the window itself over annual. Route C: gain over an honest holder with the same window, q 5

| rule | window | priced, rise | priced, rise then fall | C spread5 | C hold | C overstate |
|---|---|---|---|---|---|---|
| endpoint | 1 | 0.0 | 0.0 | 7.1 | 43.5 | -23.7 |
| endpoint | 2 | 18.6 | 18.6 | -11.5 | 30.6 | 9.3 |
| endpoint | 3 | 22.3 | 20.7 | -13.8 | 27.3 | -30.7 |
| endpoint | 5 | 29.1 | 29.1 | -20.0 | 20.3 | 10.7 |
| endpoint | 7 | 35.4 | 32.4 | -20.2 | 12.5 | 10.3 |
| area | 1 | 0.0 | 0.0 | 0.5 | 43.5 | -21.5 |
| area | 2 | 4.5 | 4.5 | -1.5 | 40.8 | -21.1 |
| area | 3 | 8.8 | 6.9 | -3.3 | 38.0 | -24.5 |
| area | 5 | 16.9 | 16.9 | -7.6 | 32.0 | -24.3 |
| area | 7 | 24.3 | 20.5 | -9.3 | 25.4 | -22.1 |
| area-capfloor | 1 | 0.0 | 0.0 | 0.5 | 43.5 | -12.6 |
| area-capfloor | 2 | 4.5 | 4.5 | -1.5 | 40.8 | -11.8 |
| area-capfloor | 3 | 8.8 | 6.2 | -3.3 | 38.0 | -15.6 |
| area-capfloor | 5 | 16.9 | 16.9 | -7.6 | 32.0 | -13.5 |
| area-capfloor | 7 | 24.3 | 19.1 | -9.3 | 25.4 | -12.3 |

## Trigger (q 10, annual window)

| rule | trigger | hold 1.6x | spread5 1.6x | spread5 3x | spread10 3x | overstate 3x |
|---|---|---|---|---|---|---|
| endpoint | 10% | 28.6 | 7.7 | 6.4 | 11.2 | -24.3 |
| endpoint | 25% | 28.6 | 7.9 | 6.5 | 11.2 | -24.3 |
| endpoint | 50% | 28.6 | 9.3 | 6.6 | 11.4 | -24.3 |
| area | 10% | 28.6 | 3.6 | 0.4 | 5.3 | -22.3 |
| area | 25% | 28.6 | 3.7 | 0.4 | 5.3 | -22.3 |
| area | 50% | 28.6 | 4.3 | 0.4 | 5.4 | -22.3 |
| area-capfloor | 10% | 28.6 | 3.6 | 0.4 | 5.3 | -14.3 |
| area-capfloor | 25% | 28.6 | 3.7 | 0.4 | 5.3 | -14.3 |
| area-capfloor | 50% | 28.6 | 4.3 | 0.4 | 5.4 | -14.3 |

## q at which the gain ends, with a charge when caught (jump 3x)

| route | strategy | rule | charge 0% | charge 25% | charge 50% | levy 1%/yr | levy 2%/yr | levy 4%/yr |
|---|---|---|---|---|---|---|---|---|
| C | hold-until-shown | endpoint | 100.0 | 15.5 | 8.5 | 78.2 | 57.5 | 23.2 |
| C | hold-until-shown | area | 100.0 | 15.5 | 8.5 | 78.2 | 57.5 | 23.2 |
| C | hold-until-shown | area-capfloor | 100.0 | 15.5 | 8.5 | 78.2 | 57.5 | 23.2 |
| D-annual | hold-until-shown | endpoint | no gain | no gain | no gain | no gain | no gain | no gain |
| D-annual | hold-until-shown | area | no gain | no gain | no gain | no gain | no gain | no gain |
| D-annual | hold-until-shown | area-capfloor | no gain | no gain | no gain | no gain | no gain | no gain |
| D-reset | no-reset | endpoint | 100.0 | 15.5 | 8.5 | 78.2 | 57.5 | 23.2 |
| D-reset | no-reset | area | 100.0 | 15.5 | 8.5 | 78.2 | 57.5 | 23.2 |
| D-reset | no-reset | area-capfloor | 100.0 | 15.5 | 8.5 | 78.2 | 57.5 | 23.2 |

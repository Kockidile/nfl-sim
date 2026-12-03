# Backtest (engine v0.3)

1152 settled windows, 2026-11-21T00:15:00.000Z to 2026-12-03T00:00:00.000Z. Second half starts 2026-11-27T00:15:00.000Z.

## Calibration (Brier: lower is better; 0.25 = coin flip)
- 10m left (n=1152): model 0.193, model without tilt 0.1909, Kalshi mid 0.1904
- 5m left (n=1152): model 0.1151, model without tilt 0.1136, Kalshi mid 0.1139
- 2m left (n=1152): model 0.0631, model without tilt 0.0618, Kalshi mid 0.0619

## Hold to settlement
- 10m left, edge>=2c, with tilt: n=477, win 0.524, avg -4.46c/contract, PF 0.8, max DD $24.86 | 1st half avg -1.31c (n=233), 2nd half avg -7.48c (n=244)
- 10m left, edge>=2c, no tilt: n=41, win 0.439, avg -10.29c/contract, PF 0.5, max DD $5.61 | 1st half avg -2.19c (n=21), 2nd half avg -18.81c (n=20)
- 10m left, edge>=4c, with tilt: n=213, win 0.559, avg -0.55c/contract, PF 0.97, max DD $9.25 | 1st half avg 3.98c (n=106), 2nd half avg -5.04c (n=107)
- 10m left, edge>=4c, no tilt: n=3, win 0.333, avg -23.02c/contract, PF 0.18, max DD $0.72 | 1st half avg -11.69c (n=1), 2nd half avg -28.69c (n=2)
- 10m left, edge>=6c, with tilt: n=26, win 0.577, avg -4.64c/contract, PF 0.82, max DD $2.29 | 1st half avg 3.99c (n=11), 2nd half avg -10.97c (n=15)
- 10m left, edge>=6c, no tilt: n=0, win undefined, avg undefinedc/contract, PF undefined, max DD $undefined | 1st half avg -c (n=0), 2nd half avg -c (n=0)
- 5m left, edge>=2c, with tilt: n=339, win 0.584, avg -1.11c/contract, PF 0.94, max DD $9.04 | 1st half avg -0.08c (n=165), 2nd half avg -2.08c (n=174)
- 5m left, edge>=2c, no tilt: n=44, win 0.659, avg 5.21c/contract, PF 1.58, max DD $1.66 | 1st half avg -5.15c (n=22), 2nd half avg 15.57c (n=22)
- 5m left, edge>=4c, with tilt: n=137, win 0.562, avg -2.23c/contract, PF 0.89, max DD $8.42 | 1st half avg 2.74c (n=69), 2nd half avg -7.27c (n=68)
- 5m left, edge>=4c, no tilt: n=3, win 0.667, avg -16.68c/contract, PF 0.4, max DD $0.83 | 1st half avg -35.41c (n=2), 2nd half avg 20.8c (n=1)
- 5m left, edge>=6c, with tilt: n=14, win 0.786, avg 13.22c/contract, PF 2.08, max DD $1.15 | 1st half avg 1.51c (n=9), 2nd half avg 34.3c (n=5)
- 5m left, edge>=6c, no tilt: n=0, win undefined, avg undefinedc/contract, PF undefined, max DD $undefined | 1st half avg -c (n=0), 2nd half avg -c (n=0)
- 2m left, edge>=2c, with tilt: n=203, win 0.532, avg -4.14c/contract, PF 0.8, max DD $13.72 | 1st half avg -3.93c (n=95), 2nd half avg -4.32c (n=108)
- 2m left, edge>=2c, no tilt: n=22, win 0.818, avg 6.81c/contract, PF 2.18, max DD $0.78 | 1st half avg 8.1c (n=16), 2nd half avg 3.36c (n=6)
- 2m left, edge>=4c, with tilt: n=81, win 0.506, avg -4.8c/contract, PF 0.8, max DD $7.89 | 1st half avg 3.99c (n=36), 2nd half avg -11.84c (n=45)
- 2m left, edge>=4c, no tilt: n=4, win 0.5, avg 3.75c/contract, PF 1.88, max DD $0.17 | 1st half avg -1.29c (n=3), 2nd half avg 18.88c (n=1)
- 2m left, edge>=6c, with tilt: n=19, win 0.579, avg -4.35c/contract, PF 0.81, max DD $2.83 | 1st half avg 12.67c (n=9), 2nd half avg -19.67c (n=10)
- 2m left, edge>=6c, no tilt: n=0, win undefined, avg undefinedc/contract, PF undefined, max DD $undefined | 1st half avg -c (n=0), 2nd half avg -c (n=0)

## Scalp (edge>=4c, TP 1.3x, stop -25%, out with 3m left, fills at bid close)
- enter 12m left, with tilt, zone filter off: n=252, win 0.429, avg -7.5c/contract, PF 0.43, max DD $19.17 | 1st half avg -6.74c (n=124), 2nd half avg -8.23c (n=128)
- enter 12m left, with tilt, zone filter on: n=172, win 0.413, avg -7.94c/contract, PF 0.38, max DD $14.27 | 1st half avg -7.66c (n=88), 2nd half avg -8.24c (n=84) | skipped by zones 80
- enter 12m left, no tilt, zone filter off: n=3, win 0, avg -20.44c/contract, PF 0, max DD $0.61 | 1st half avg -6.42c (n=1), 2nd half avg -27.45c (n=2)
- enter 12m left, no tilt, zone filter on: n=1, win 0, avg -6.42c/contract, PF 0, max DD $0.06 | 1st half avg -6.42c (n=1), 2nd half avg -c (n=0) | skipped by zones 2
- enter 10m left, with tilt, zone filter off: n=213, win 0.493, avg -5.29c/contract, PF 0.54, max DD $11.34 | 1st half avg -4.11c (n=106), 2nd half avg -6.46c (n=107)
- enter 10m left, with tilt, zone filter on: n=151, win 0.464, avg -6.52c/contract, PF 0.45, max DD $10.06 | 1st half avg -7.18c (n=78), 2nd half avg -5.82c (n=73) | skipped by zones 62
- enter 10m left, no tilt, zone filter off: n=3, win 0, avg -19.62c/contract, PF 0, max DD $0.59 | 1st half avg -6.08c (n=1), 2nd half avg -26.4c (n=2)
- enter 10m left, no tilt, zone filter on: n=2, win 0, avg -16.63c/contract, PF 0, max DD $0.33 | 1st half avg -6.08c (n=1), 2nd half avg -27.18c (n=1) | skipped by zones 1
- enter 8m left, with tilt, zone filter off: n=187, win 0.535, avg -3.12c/contract, PF 0.67, max DD $5.94 | 1st half avg -3.12c (n=98), 2nd half avg -3.13c (n=89)
- enter 8m left, with tilt, zone filter on: n=133, win 0.504, avg -3.94c/contract, PF 0.59, max DD $5.33 | 1st half avg -4.34c (n=60), 2nd half avg -3.61c (n=73) | skipped by zones 54
- enter 8m left, no tilt, zone filter off: n=2, win 1, avg 6.83c/contract, PF null, max DD $0 | 1st half avg 0.85c (n=1), 2nd half avg 12.81c (n=1)
- enter 8m left, no tilt, zone filter on: n=1, win 1, avg 0.85c/contract, PF null, max DD $0 | 1st half avg 0.85c (n=1), 2nd half avg -c (n=0) | skipped by zones 1

## Baseline: buy the market favourite at the ask
- 10m left: n=1152, win 0.701, avg -2.75c/contract, PF 0.86, max DD $38.22 | 1st half avg -3.97c (n=576), 2nd half avg -1.52c (n=576)
- 5m left: n=1152, win 0.832, avg 0.17c/contract, PF 1.01, max DD $9.21 | 1st half avg -1.16c (n=576), 2nd half avg 1.5c (n=576)
- 2m left: n=1152, win 0.912, avg 1.69c/contract, PF 1.28, max DD $4.25 | 1st half avg 1.68c (n=576), 2nd half avg 1.69c (n=576)

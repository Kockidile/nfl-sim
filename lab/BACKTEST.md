# Backtest (engine v0.3)

5638 settled windows, 2026-10-05T00:00:00.000Z to 2026-12-03T11:15:00.000Z. Second half starts 2026-11-03T16:45:00.000Z.

## Calibration (Brier: lower is better; 0.25 = coin flip)
- 10m left (n=5636): model 0.1956, model without tilt 0.1938, Kalshi mid 0.1924
- 5m left (n=5636): model 0.1335, model without tilt 0.1325, Kalshi mid 0.1295
- 2m left (n=5636): model 0.0779, model without tilt 0.0774, Kalshi mid 0.0702

## Hold to settlement
- 10m left, edge>=2c, with tilt: n=3505, win 0.519, avg -0.52c/contract, PF 0.97, max DD $32.66 | 1st half avg -0.75c (n=1741), 2nd half avg -0.3c (n=1764)
- 10m left, edge>=2c, no tilt: n=2262, win 0.484, avg 0.23c/contract, PF 1.01, max DD $26.97 | 1st half avg -0.76c (n=1156), 2nd half avg 1.26c (n=1106)
- 10m left, edge>=4c, with tilt: n=2477, win 0.505, avg -0.3c/contract, PF 0.98, max DD $25.28 | 1st half avg -0.04c (n=1202), 2nd half avg -0.55c (n=1275)
- 10m left, edge>=4c, no tilt: n=1190, win 0.461, avg -0.77c/contract, PF 0.96, max DD $17.59 | 1st half avg -0.62c (n=630), 2nd half avg -0.94c (n=560)
- 10m left, edge>=6c, with tilt: n=1567, win 0.471, avg -1.4c/contract, PF 0.93, max DD $32.1 | 1st half avg -1.46c (n=744), 2nd half avg -1.34c (n=823)
- 10m left, edge>=6c, no tilt: n=549, win 0.455, avg -1.49c/contract, PF 0.92, max DD $12.43 | 1st half avg -1.62c (n=306), 2nd half avg -1.33c (n=243)
- 5m left, edge>=2c, with tilt: n=3041, win 0.366, avg 0.08c/contract, PF 1, max DD $25.99 | 1st half avg 0.52c (n=1547), 2nd half avg -0.39c (n=1494)
- 5m left, edge>=2c, no tilt: n=2824, win 0.299, avg -0.06c/contract, PF 1, max DD $20.97 | 1st half avg 0.19c (n=1505), 2nd half avg -0.35c (n=1319)
- 5m left, edge>=4c, with tilt: n=2131, win 0.327, avg 0.2c/contract, PF 1.01, max DD $18.38 | 1st half avg 0.38c (n=1098), 2nd half avg 0c (n=1033)
- 5m left, edge>=4c, no tilt: n=1828, win 0.259, avg -0.29c/contract, PF 0.98, max DD $18.35 | 1st half avg 0.02c (n=1021), 2nd half avg -0.67c (n=807)
- 5m left, edge>=6c, with tilt: n=1469, win 0.303, avg 0.08c/contract, PF 1, max DD $17.53 | 1st half avg 1.29c (n=756), 2nd half avg -1.2c (n=713)
- 5m left, edge>=6c, no tilt: n=1156, win 0.242, avg -0.59c/contract, PF 0.96, max DD $16.25 | 1st half avg -0.37c (n=682), 2nd half avg -0.89c (n=474)
- 2m left, edge>=2c, with tilt: n=2733, win 0.195, avg -0.88c/contract, PF 0.92, max DD $36.83 | 1st half avg -1.26c (n=1397), 2nd half avg -0.48c (n=1336)
- 2m left, edge>=2c, no tilt: n=2817, win 0.167, avg -1.04c/contract, PF 0.9, max DD $40.23 | 1st half avg -1.7c (n=1459), 2nd half avg -0.32c (n=1358)
- 2m left, edge>=4c, with tilt: n=2163, win 0.193, avg -0.93c/contract, PF 0.92, max DD $32.83 | 1st half avg -1.26c (n=1117), 2nd half avg -0.58c (n=1046)
- 2m left, edge>=4c, no tilt: n=2228, win 0.165, avg -1.03c/contract, PF 0.91, max DD $32.24 | 1st half avg -1.4c (n=1178), 2nd half avg -0.62c (n=1050)
- 2m left, edge>=6c, with tilt: n=1693, win 0.184, avg -1.26c/contract, PF 0.9, max DD $31.09 | 1st half avg -1.52c (n=878), 2nd half avg -0.99c (n=815)
- 2m left, edge>=6c, no tilt: n=1710, win 0.168, avg -0.97c/contract, PF 0.92, max DD $25.44 | 1st half avg -1.59c (n=926), 2nd half avg -0.25c (n=784)

## Scalp (edge>=4c, TP 1.3x, stop -25%, out with 3m left, fills at bid close)
- enter 12m left, with tilt, zone filter off: n=2505, win 0.472, avg -5.45c/contract, PF 0.5, max DD $136.84 | 1st half avg -5.81c (n=1212), 2nd half avg -5.11c (n=1293)
- enter 12m left, with tilt, zone filter on: n=2178, win 0.459, avg -5.69c/contract, PF 0.47, max DD $124.06 | 1st half avg -6.15c (n=1031), 2nd half avg -5.27c (n=1147) | skipped by zones 327
- enter 12m left, no tilt, zone filter off: n=959, win 0.482, avg -4.78c/contract, PF 0.53, max DD $46.23 | 1st half avg -4.88c (n=525), 2nd half avg -4.67c (n=434)
- enter 12m left, no tilt, zone filter on: n=815, win 0.465, avg -5.08c/contract, PF 0.49, max DD $41.87 | 1st half avg -5.16c (n=432), 2nd half avg -4.98c (n=383) | skipped by zones 144
- enter 10m left, with tilt, zone filter off: n=2387, win 0.478, avg -5.32c/contract, PF 0.49, max DD $127.13 | 1st half avg -5.16c (n=1157), 2nd half avg -5.47c (n=1230)
- enter 10m left, with tilt, zone filter on: n=2112, win 0.465, avg -5.62c/contract, PF 0.45, max DD $118.72 | 1st half avg -5.62c (n=1017), 2nd half avg -5.62c (n=1095) | skipped by zones 275
- enter 10m left, no tilt, zone filter off: n=1116, win 0.447, avg -4.93c/contract, PF 0.46, max DD $55.04 | 1st half avg -4.72c (n=593), 2nd half avg -5.17c (n=523)
- enter 10m left, no tilt, zone filter on: n=1000, win 0.432, avg -5.24c/contract, PF 0.42, max DD $52.38 | 1st half avg -5.23c (n=522), 2nd half avg -5.24c (n=478) | skipped by zones 116
- enter 8m left, with tilt, zone filter off: n=2180, win 0.431, avg -5.97c/contract, PF 0.4, max DD $131.48 | 1st half avg -5.35c (n=1067), 2nd half avg -6.57c (n=1113)
- enter 8m left, with tilt, zone filter on: n=1999, win 0.419, avg -6.06c/contract, PF 0.38, max DD $122.32 | 1st half avg -5.45c (n=979), 2nd half avg -6.65c (n=1020) | skipped by zones 181
- enter 8m left, no tilt, zone filter off: n=1297, win 0.412, avg -5.24c/contract, PF 0.37, max DD $68.32 | 1st half avg -4.66c (n=700), 2nd half avg -5.91c (n=597)
- enter 8m left, no tilt, zone filter on: n=1215, win 0.398, avg -5.51c/contract, PF 0.33, max DD $67.38 | 1st half avg -4.98c (n=655), 2nd half avg -6.13c (n=560) | skipped by zones 82

## Baseline: buy the market favourite at the ask
- 10m left: n=5636, win 0.704, avg -2.14c/contract, PF 0.89, max DD $121.74 | 1st half avg -1.53c (n=2817), 2nd half avg -2.75c (n=2819)
- 5m left: n=5636, win 0.809, avg -2c/contract, PF 0.85, max DD $113.93 | 1st half avg -2.22c (n=2817), 2nd half avg -1.78c (n=2819)
- 2m left: n=5636, win 0.813, avg -1.15c/contract, PF 0.84, max DD $66.31 | 1st half avg -1.29c (n=2817), 2nd half avg -1.01c (n=2819)

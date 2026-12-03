# Backtest (engine v0.3)

5632 settled windows, 2026-10-05T00:00:00.000Z to 2026-12-03T07:45:00.000Z. Second half starts 2026-11-03T16:00:00.000Z.

## Calibration (Brier: lower is better; 0.25 = coin flip)
- 10m left (n=5630): model 0.1956, model without tilt 0.1937, Kalshi mid 0.1923
- 5m left (n=5630): model 0.1336, model without tilt 0.1326, Kalshi mid 0.1297
- 2m left (n=5630): model 0.078, model without tilt 0.0775, Kalshi mid 0.0702

## Hold to settlement
- 10m left, edge>=2c, with tilt: n=3500, win 0.519, avg -0.57c/contract, PF 0.97, max DD $32.66 | 1st half avg -0.72c (n=1739), 2nd half avg -0.42c (n=1761)
- 10m left, edge>=2c, no tilt: n=2259, win 0.484, avg 0.21c/contract, PF 1.01, max DD $26.97 | 1st half avg -0.72c (n=1155), 2nd half avg 1.18c (n=1104)
- 10m left, edge>=4c, with tilt: n=2472, win 0.504, avg -0.37c/contract, PF 0.98, max DD $25.28 | 1st half avg 0c (n=1200), 2nd half avg -0.71c (n=1272)
- 10m left, edge>=4c, no tilt: n=1188, win 0.461, avg -0.75c/contract, PF 0.96, max DD $17.59 | 1st half avg -0.62c (n=630), 2nd half avg -0.91c (n=558)
- 10m left, edge>=6c, with tilt: n=1562, win 0.471, avg -1.5c/contract, PF 0.93, max DD $32.1 | 1st half avg -1.4c (n=742), 2nd half avg -1.6c (n=820)
- 10m left, edge>=6c, no tilt: n=548, win 0.456, avg -1.47c/contract, PF 0.92, max DD $12.43 | 1st half avg -1.62c (n=306), 2nd half avg -1.29c (n=242)
- 5m left, edge>=2c, with tilt: n=3037, win 0.366, avg 0.08c/contract, PF 1.01, max DD $25.99 | 1st half avg 0.53c (n=1546), 2nd half avg -0.39c (n=1491)
- 5m left, edge>=2c, no tilt: n=2820, win 0.299, avg -0.04c/contract, PF 1, max DD $20.97 | 1st half avg 0.21c (n=1503), 2nd half avg -0.33c (n=1317)
- 5m left, edge>=4c, with tilt: n=2129, win 0.327, avg 0.2c/contract, PF 1.01, max DD $18.38 | 1st half avg 0.4c (n=1097), 2nd half avg 0c (n=1032)
- 5m left, edge>=4c, no tilt: n=1824, win 0.259, avg -0.26c/contract, PF 0.98, max DD $18.35 | 1st half avg 0.02c (n=1021), 2nd half avg -0.61c (n=803)
- 5m left, edge>=6c, with tilt: n=1469, win 0.303, avg 0.08c/contract, PF 1, max DD $17.53 | 1st half avg 1.31c (n=755), 2nd half avg -1.22c (n=714)
- 5m left, edge>=6c, no tilt: n=1153, win 0.243, avg -0.55c/contract, PF 0.96, max DD $16.25 | 1st half avg -0.37c (n=682), 2nd half avg -0.81c (n=471)
- 2m left, edge>=2c, with tilt: n=2728, win 0.195, avg -0.86c/contract, PF 0.92, max DD $36.83 | 1st half avg -1.26c (n=1396), 2nd half avg -0.44c (n=1332)
- 2m left, edge>=2c, no tilt: n=2812, win 0.167, avg -1.02c/contract, PF 0.91, max DD $40.23 | 1st half avg -1.7c (n=1458), 2nd half avg -0.29c (n=1354)
- 2m left, edge>=4c, with tilt: n=2160, win 0.194, avg -0.91c/contract, PF 0.93, max DD $32.83 | 1st half avg -1.26c (n=1116), 2nd half avg -0.55c (n=1044)
- 2m left, edge>=4c, no tilt: n=2223, win 0.165, avg -1.01c/contract, PF 0.91, max DD $32.24 | 1st half avg -1.39c (n=1177), 2nd half avg -0.58c (n=1046)
- 2m left, edge>=6c, with tilt: n=1691, win 0.184, avg -1.25c/contract, PF 0.9, max DD $31.09 | 1st half avg -1.51c (n=877), 2nd half avg -0.97c (n=814)
- 2m left, edge>=6c, no tilt: n=1706, win 0.169, avg -0.94c/contract, PF 0.92, max DD $25.44 | 1st half avg -1.58c (n=925), 2nd half avg -0.19c (n=781)

## Scalp (edge>=4c, TP 1.3x, stop -25%, out with 3m left, fills at bid close)
- enter 12m left, with tilt, zone filter off: n=2500, win 0.473, avg -5.44c/contract, PF 0.5, max DD $136.56 | 1st half avg -5.8c (n=1211), 2nd half avg -5.11c (n=1289)
- enter 12m left, with tilt, zone filter on: n=2173, win 0.46, avg -5.68c/contract, PF 0.47, max DD $123.75 | 1st half avg -6.14c (n=1030), 2nd half avg -5.26c (n=1143) | skipped by zones 327
- enter 12m left, no tilt, zone filter off: n=958, win 0.482, avg -4.77c/contract, PF 0.53, max DD $46.12 | 1st half avg -4.88c (n=525), 2nd half avg -4.64c (n=433)
- enter 12m left, no tilt, zone filter on: n=814, win 0.466, avg -5.06c/contract, PF 0.49, max DD $41.76 | 1st half avg -5.16c (n=432), 2nd half avg -4.95c (n=382) | skipped by zones 144
- enter 10m left, with tilt, zone filter off: n=2382, win 0.479, avg -5.33c/contract, PF 0.49, max DD $127 | 1st half avg -5.16c (n=1155), 2nd half avg -5.48c (n=1227)
- enter 10m left, with tilt, zone filter on: n=2107, win 0.466, avg -5.62c/contract, PF 0.45, max DD $118.6 | 1st half avg -5.61c (n=1015), 2nd half avg -5.63c (n=1092) | skipped by zones 275
- enter 10m left, no tilt, zone filter off: n=1114, win 0.448, avg -4.93c/contract, PF 0.46, max DD $54.97 | 1st half avg -4.72c (n=593), 2nd half avg -5.17c (n=521)
- enter 10m left, no tilt, zone filter on: n=998, win 0.433, avg -5.24c/contract, PF 0.42, max DD $52.32 | 1st half avg -5.23c (n=522), 2nd half avg -5.24c (n=476) | skipped by zones 116
- enter 8m left, with tilt, zone filter off: n=2178, win 0.43, avg -5.99c/contract, PF 0.4, max DD $131.48 | 1st half avg -5.35c (n=1067), 2nd half avg -6.6c (n=1111)
- enter 8m left, with tilt, zone filter on: n=1997, win 0.419, avg -6.08c/contract, PF 0.38, max DD $122.32 | 1st half avg -5.45c (n=979), 2nd half avg -6.68c (n=1018) | skipped by zones 181
- enter 8m left, no tilt, zone filter off: n=1296, win 0.413, avg -5.24c/contract, PF 0.37, max DD $68.32 | 1st half avg -4.66c (n=700), 2nd half avg -5.91c (n=596)
- enter 8m left, no tilt, zone filter on: n=1214, win 0.399, avg -5.51c/contract, PF 0.33, max DD $67.38 | 1st half avg -4.98c (n=655), 2nd half avg -6.13c (n=559) | skipped by zones 82

## Baseline: buy the market favourite at the ask
- 10m left: n=5630, win 0.704, avg -2.1c/contract, PF 0.89, max DD $119.47 | 1st half avg -1.56c (n=2814), 2nd half avg -2.64c (n=2816)
- 5m left: n=5630, win 0.809, avg -2.02c/contract, PF 0.85, max DD $113.93 | 1st half avg -2.23c (n=2814), 2nd half avg -1.8c (n=2816)
- 2m left: n=5630, win 0.813, avg -1.16c/contract, PF 0.84, max DD $66.31 | 1st half avg -1.3c (n=2814), 2nd half avg -1.02c (n=2816)

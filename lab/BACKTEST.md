# Backtest (engine v0.4)

6415 settled windows, 2026-09-27T00:00:00.000Z to 2026-12-03T15:30:00.000Z. Second half starts 2026-10-30T19:45:00.000Z.

## Calibration (Brier: lower is better; 0.25 = coin flip)
- 10m left (n=6415): model 0.1944, model without tilt 0.1923, Kalshi mid 0.1907
- 5m left (n=6415): model 0.1338, model without tilt 0.1326, Kalshi mid 0.1291
- 2m left (n=6415): model 0.0785, model without tilt 0.0778, Kalshi mid 0.0706

## Hold to settlement
- 10m left, edge>=2c, with tilt: n=3988, win 0.517, avg -0.85c/contract, PF 0.96, max DD $42.97 | 1st half avg -1.52c (n=1982), 2nd half avg -0.18c (n=2006)
- 10m left, edge>=2c, no tilt: n=2619, win 0.482, avg -0.4c/contract, PF 0.98, max DD $36.52 | 1st half avg -1.86c (n=1304), 2nd half avg 1.04c (n=1315)
- 10m left, edge>=4c, with tilt: n=2824, win 0.501, avg -0.67c/contract, PF 0.97, max DD $25.28 | 1st half avg -0.83c (n=1375), 2nd half avg -0.53c (n=1449)
- 10m left, edge>=4c, no tilt: n=1393, win 0.462, avg -1.21c/contract, PF 0.93, max DD $17.99 | 1st half avg -1.66c (n=698), 2nd half avg -0.76c (n=695)
- 10m left, edge>=6c, with tilt: n=1785, win 0.47, avg -1.58c/contract, PF 0.92, max DD $33.29 | 1st half avg -1.52c (n=851), 2nd half avg -1.63c (n=934)
- 10m left, edge>=6c, no tilt: n=639, win 0.448, avg -2.68c/contract, PF 0.86, max DD $20.64 | 1st half avg -4.01c (n=316), 2nd half avg -1.39c (n=323)
- 5m left, edge>=2c, with tilt: n=3473, win 0.358, avg -0.45c/contract, PF 0.97, max DD $28.66 | 1st half avg -0.89c (n=1769), 2nd half avg 0c (n=1704)
- 5m left, edge>=2c, no tilt: n=3256, win 0.294, avg -0.51c/contract, PF 0.96, max DD $26.04 | 1st half avg -0.98c (n=1720), 2nd half avg 0.01c (n=1536)
- 5m left, edge>=4c, with tilt: n=2436, win 0.317, avg -0.52c/contract, PF 0.97, max DD $27.46 | 1st half avg -1.49c (n=1247), 2nd half avg 0.49c (n=1189)
- 5m left, edge>=4c, no tilt: n=2102, win 0.252, avg -0.92c/contract, PF 0.94, max DD $25.3 | 1st half avg -1.42c (n=1143), 2nd half avg -0.33c (n=959)
- 5m left, edge>=6c, with tilt: n=1674, win 0.291, avg -0.85c/contract, PF 0.95, max DD $18.48 | 1st half avg -1.19c (n=851), 2nd half avg -0.51c (n=823)
- 5m left, edge>=6c, no tilt: n=1329, win 0.231, avg -1.44c/contract, PF 0.91, max DD $25.43 | 1st half avg -2.4c (n=754), 2nd half avg -0.18c (n=575)
- 2m left, edge>=2c, with tilt: n=3138, win 0.193, avg -0.82c/contract, PF 0.93, max DD $40.64 | 1st half avg -0.39c (n=1622), 2nd half avg -1.28c (n=1516)
- 2m left, edge>=2c, no tilt: n=3207, win 0.166, avg -0.9c/contract, PF 0.92, max DD $43.18 | 1st half avg -0.78c (n=1659), 2nd half avg -1.03c (n=1548)
- 2m left, edge>=4c, with tilt: n=2494, win 0.192, avg -0.9c/contract, PF 0.93, max DD $32.83 | 1st half avg -0.41c (n=1304), 2nd half avg -1.43c (n=1190)
- 2m left, edge>=4c, no tilt: n=2539, win 0.164, avg -0.84c/contract, PF 0.93, max DD $32.3 | 1st half avg -0.39c (n=1332), 2nd half avg -1.34c (n=1207)
- 2m left, edge>=6c, with tilt: n=1950, win 0.18, avg -1.34c/contract, PF 0.89, max DD $34.25 | 1st half avg -1.17c (n=1015), 2nd half avg -1.53c (n=935)
- 2m left, edge>=6c, no tilt: n=1966, win 0.166, avg -0.92c/contract, PF 0.92, max DD $29.68 | 1st half avg -1.08c (n=1056), 2nd half avg -0.74c (n=910)

## Scalp (edge>=4c, TP 1.3x, stop -25%, out with 3m left, fills at bid close)
- enter 12m left, with tilt, zone filter off: n=2852, win 0.473, avg -5.44c/contract, PF 0.5, max DD $155.28 | 1st half avg -5.72c (n=1395), 2nd half avg -5.17c (n=1457)
- enter 12m left, with tilt, zone filter on: n=2471, win 0.457, avg -5.76c/contract, PF 0.47, max DD $142.59 | 1st half avg -6.2c (n=1187), 2nd half avg -5.36c (n=1284) | skipped by zones 381
- enter 12m left, no tilt, zone filter off: n=1108, win 0.478, avg -4.99c/contract, PF 0.52, max DD $55.43 | 1st half avg -4.49c (n=559), 2nd half avg -5.49c (n=549)
- enter 12m left, no tilt, zone filter on: n=939, win 0.46, avg -5.3c/contract, PF 0.47, max DD $49.98 | 1st half avg -4.97c (n=471), 2nd half avg -5.63c (n=468) | skipped by zones 169
- enter 10m left, with tilt, zone filter off: n=2715, win 0.476, avg -5.34c/contract, PF 0.48, max DD $145.75 | 1st half avg -5.24c (n=1317), 2nd half avg -5.44c (n=1398)
- enter 10m left, with tilt, zone filter on: n=2398, win 0.462, avg -5.64c/contract, PF 0.45, max DD $135.72 | 1st half avg -5.74c (n=1158), 2nd half avg -5.56c (n=1240) | skipped by zones 317
- enter 10m left, no tilt, zone filter off: n=1306, win 0.449, avg -4.96c/contract, PF 0.47, max DD $65.09 | 1st half avg -4.64c (n=653), 2nd half avg -5.28c (n=653)
- enter 10m left, no tilt, zone filter on: n=1165, win 0.431, avg -5.33c/contract, PF 0.42, max DD $62.18 | 1st half avg -5.34c (n=578), 2nd half avg -5.32c (n=587) | skipped by zones 141
- enter 8m left, with tilt, zone filter off: n=2479, win 0.432, avg -5.93c/contract, PF 0.4, max DD $147.68 | 1st half avg -5.31c (n=1214), 2nd half avg -6.52c (n=1265)
- enter 8m left, with tilt, zone filter on: n=2274, win 0.42, avg -6.03c/contract, PF 0.38, max DD $137.56 | 1st half avg -5.41c (n=1119), 2nd half avg -6.62c (n=1155) | skipped by zones 205
- enter 8m left, no tilt, zone filter off: n=1495, win 0.409, avg -5.45c/contract, PF 0.35, max DD $82.04 | 1st half avg -5.28c (n=760), 2nd half avg -5.64c (n=735)
- enter 8m left, no tilt, zone filter on: n=1399, win 0.397, avg -5.64c/contract, PF 0.32, max DD $79.17 | 1st half avg -5.46c (n=715), 2nd half avg -5.82c (n=684) | skipped by zones 96

## Baseline: buy the market favourite at the ask
- 10m left: n=6415, win 0.708, avg -1.78c/contract, PF 0.91, max DD $125.4 | 1st half avg -0.73c (n=3207), 2nd half avg -2.83c (n=3208)
- 5m left: n=6415, win 0.811, avg -1.96c/contract, PF 0.85, max DD $128.79 | 1st half avg -1.81c (n=3207), 2nd half avg -2.11c (n=3208)
- 2m left: n=6415, win 0.817, avg -1.21c/contract, PF 0.84, max DD $79.26 | 1st half avg -1.21c (n=3207), 2nd half avg -1.2c (n=3208)

# Backtest (engine v0.4)

6403 settled windows, 2026-09-26T23:00:00.000Z to 2026-12-03T11:30:00.000Z. Second half starts 2026-10-30T17:15:00.000Z.

## Calibration (Brier: lower is better; 0.25 = coin flip)
- 10m left (n=6403): model 0.1945, model without tilt 0.1923, Kalshi mid 0.1907
- 5m left (n=6403): model 0.1337, model without tilt 0.1325, Kalshi mid 0.1289
- 2m left (n=6403): model 0.0784, model without tilt 0.0776, Kalshi mid 0.0704

## Hold to settlement
- 10m left, edge>=2c, with tilt: n=3984, win 0.517, avg -0.87c/contract, PF 0.96, max DD $42.97 | 1st half avg -1.65c (n=1978), 2nd half avg -0.09c (n=2006)
- 10m left, edge>=2c, no tilt: n=2616, win 0.483, avg -0.38c/contract, PF 0.98, max DD $36.73 | 1st half avg -1.95c (n=1302), 2nd half avg 1.17c (n=1314)
- 10m left, edge>=4c, with tilt: n=2819, win 0.501, avg -0.69c/contract, PF 0.97, max DD $25.28 | 1st half avg -0.98c (n=1370), 2nd half avg -0.42c (n=1449)
- 10m left, edge>=4c, no tilt: n=1392, win 0.463, avg -1.21c/contract, PF 0.93, max DD $18.35 | 1st half avg -1.82c (n=698), 2nd half avg -0.61c (n=694)
- 10m left, edge>=6c, with tilt: n=1785, win 0.471, avg -1.57c/contract, PF 0.92, max DD $33.29 | 1st half avg -1.73c (n=848), 2nd half avg -1.42c (n=937)
- 10m left, edge>=6c, no tilt: n=639, win 0.448, avg -2.78c/contract, PF 0.85, max DD $20.83 | 1st half avg -4.36c (n=316), 2nd half avg -1.24c (n=323)
- 5m left, edge>=2c, with tilt: n=3469, win 0.359, avg -0.48c/contract, PF 0.97, max DD $29.33 | 1st half avg -0.91c (n=1767), 2nd half avg -0.04c (n=1702)
- 5m left, edge>=2c, no tilt: n=3249, win 0.293, avg -0.64c/contract, PF 0.96, max DD $26.45 | 1st half avg -0.95c (n=1718), 2nd half avg -0.3c (n=1531)
- 5m left, edge>=4c, with tilt: n=2435, win 0.317, avg -0.57c/contract, PF 0.96, max DD $28.13 | 1st half avg -1.5c (n=1247), 2nd half avg 0.4c (n=1188)
- 5m left, edge>=4c, no tilt: n=2100, win 0.252, avg -0.98c/contract, PF 0.94, max DD $26.21 | 1st half avg -1.46c (n=1144), 2nd half avg -0.42c (n=956)
- 5m left, edge>=6c, with tilt: n=1673, win 0.29, avg -0.92c/contract, PF 0.95, max DD $19.07 | 1st half avg -1.18c (n=850), 2nd half avg -0.65c (n=823)
- 5m left, edge>=6c, no tilt: n=1329, win 0.231, avg -1.44c/contract, PF 0.91, max DD $25.51 | 1st half avg -2.38c (n=754), 2nd half avg -0.2c (n=575)
- 2m left, edge>=2c, with tilt: n=3132, win 0.192, avg -0.9c/contract, PF 0.92, max DD $40.64 | 1st half avg -0.46c (n=1621), 2nd half avg -1.38c (n=1511)
- 2m left, edge>=2c, no tilt: n=3202, win 0.166, avg -0.97c/contract, PF 0.91, max DD $43.18 | 1st half avg -0.82c (n=1657), 2nd half avg -1.14c (n=1545)
- 2m left, edge>=4c, with tilt: n=2490, win 0.192, avg -0.93c/contract, PF 0.92, max DD $32.83 | 1st half avg -0.5c (n=1303), 2nd half avg -1.41c (n=1187)
- 2m left, edge>=4c, no tilt: n=2534, win 0.163, avg -0.95c/contract, PF 0.92, max DD $32.3 | 1st half avg -0.47c (n=1331), 2nd half avg -1.49c (n=1203)
- 2m left, edge>=6c, with tilt: n=1949, win 0.18, avg -1.42c/contract, PF 0.89, max DD $34.25 | 1st half avg -1.28c (n=1014), 2nd half avg -1.57c (n=935)
- 2m left, edge>=6c, no tilt: n=1960, win 0.165, avg -1.06c/contract, PF 0.91, max DD $29.68 | 1st half avg -1.16c (n=1054), 2nd half avg -0.93c (n=906)

## Scalp (edge>=4c, TP 1.3x, stop -25%, out with 3m left, fills at bid close)
- enter 12m left, with tilt, zone filter off: n=2849, win 0.473, avg -5.43c/contract, PF 0.5, max DD $155.25 | 1st half avg -5.71c (n=1389), 2nd half avg -5.16c (n=1460)
- enter 12m left, with tilt, zone filter on: n=2468, win 0.458, avg -5.75c/contract, PF 0.47, max DD $142.57 | 1st half avg -6.17c (n=1184), 2nd half avg -5.37c (n=1284) | skipped by zones 381
- enter 12m left, no tilt, zone filter off: n=1108, win 0.479, avg -4.95c/contract, PF 0.52, max DD $55.26 | 1st half avg -4.5c (n=559), 2nd half avg -5.42c (n=549)
- enter 12m left, no tilt, zone filter on: n=939, win 0.461, avg -5.27c/contract, PF 0.48, max DD $49.81 | 1st half avg -4.93c (n=472), 2nd half avg -5.61c (n=467) | skipped by zones 169
- enter 10m left, with tilt, zone filter off: n=2710, win 0.475, avg -5.35c/contract, PF 0.48, max DD $145.75 | 1st half avg -5.25c (n=1312), 2nd half avg -5.46c (n=1398)
- enter 10m left, with tilt, zone filter on: n=2392, win 0.461, avg -5.66c/contract, PF 0.45, max DD $135.72 | 1st half avg -5.75c (n=1152), 2nd half avg -5.58c (n=1240) | skipped by zones 318
- enter 10m left, no tilt, zone filter off: n=1305, win 0.448, avg -4.94c/contract, PF 0.47, max DD $64.93 | 1st half avg -4.67c (n=653), 2nd half avg -5.22c (n=652)
- enter 10m left, no tilt, zone filter on: n=1163, win 0.431, avg -5.31c/contract, PF 0.42, max DD $62.02 | 1st half avg -5.37c (n=577), 2nd half avg -5.25c (n=586) | skipped by zones 142
- enter 8m left, with tilt, zone filter off: n=2480, win 0.431, avg -5.95c/contract, PF 0.4, max DD $148.1 | 1st half avg -5.3c (n=1211), 2nd half avg -6.58c (n=1269)
- enter 8m left, with tilt, zone filter on: n=2274, win 0.42, avg -6.04c/contract, PF 0.38, max DD $137.79 | 1st half avg -5.37c (n=1115), 2nd half avg -6.68c (n=1159) | skipped by zones 206
- enter 8m left, no tilt, zone filter off: n=1491, win 0.409, avg -5.46c/contract, PF 0.35, max DD $82.04 | 1st half avg -5.28c (n=760), 2nd half avg -5.66c (n=731)
- enter 8m left, no tilt, zone filter on: n=1395, win 0.396, avg -5.65c/contract, PF 0.32, max DD $79.17 | 1st half avg -5.46c (n=715), 2nd half avg -5.85c (n=680) | skipped by zones 96

## Baseline: buy the market favourite at the ask
- 10m left: n=6403, win 0.708, avg -1.78c/contract, PF 0.91, max DD $124.41 | 1st half avg -0.75c (n=3201), 2nd half avg -2.81c (n=3202)
- 5m left: n=6403, win 0.811, avg -1.91c/contract, PF 0.86, max DD $126.14 | 1st half avg -1.9c (n=3201), 2nd half avg -1.92c (n=3202)
- 2m left: n=6403, win 0.817, avg -1.16c/contract, PF 0.84, max DD $78.21 | 1st half avg -1.16c (n=3201), 2nd half avg -1.16c (n=3202)

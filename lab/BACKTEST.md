# Backtest (engine v0.5)

7692 settled windows, 2026-09-27T00:00:00.000Z to 2026-12-17T00:45:00.000Z. Second half starts 2026-11-06T13:30:00.000Z.

## Calibration (Brier: lower is better; 0.25 = coin flip)
- 10m left (n=7692): model 0.1937, model without tilt 0.1918, Kalshi mid 0.1904
- 5m left (n=7692): model 0.1333, model without tilt 0.1322, Kalshi mid 0.129
- 2m left (n=7692): model 0.0767, model without tilt 0.0761, Kalshi mid 0.0693

## Hold to settlement
- 10m left, edge>=2c, with tilt: n=4760, win 0.522, avg -0.62c/contract, PF 0.97, max DD $42.97 | 1st half avg -0.95c (n=2386), 2nd half avg -0.29c (n=2374)
- 10m left, edge>=2c, no tilt: n=3024, win 0.488, avg -0.3c/contract, PF 0.98, max DD $36.52 | 1st half avg -0.98c (n=1605), 2nd half avg 0.47c (n=1419)
- 10m left, edge>=4c, with tilt: n=3355, win 0.508, avg -0.43c/contract, PF 0.98, max DD $25.28 | 1st half avg -0.39c (n=1659), 2nd half avg -0.46c (n=1696)
- 10m left, edge>=4c, no tilt: n=1582, win 0.468, avg -0.95c/contract, PF 0.95, max DD $21.86 | 1st half avg -0.94c (n=879), 2nd half avg -0.95c (n=703)
- 10m left, edge>=6c, with tilt: n=2079, win 0.48, avg -1.15c/contract, PF 0.94, max DD $33.29 | 1st half avg -1.16c (n=1034), 2nd half avg -1.15c (n=1045)
- 10m left, edge>=6c, no tilt: n=718, win 0.461, avg -1.79c/contract, PF 0.9, max DD $20.64 | 1st half avg -2.65c (n=412), 2nd half avg -0.63c (n=306)
- 5m left, edge>=2c, with tilt: n=4118, win 0.358, avg -0.07c/contract, PF 1, max DD $28.66 | 1st half avg -0.44c (n=2110), 2nd half avg 0.31c (n=2008)
- 5m left, edge>=2c, no tilt: n=3777, win 0.289, avg -0.46c/contract, PF 0.97, max DD $26.04 | 1st half avg -0.54c (n=2043), 2nd half avg -0.35c (n=1734)
- 5m left, edge>=4c, with tilt: n=2866, win 0.32, avg -0.06c/contract, PF 1, max DD $27.46 | 1st half avg -0.75c (n=1488), 2nd half avg 0.7c (n=1378)
- 5m left, edge>=4c, no tilt: n=2413, win 0.247, avg -0.91c/contract, PF 0.94, max DD $25.3 | 1st half avg -0.55c (n=1345), 2nd half avg -1.37c (n=1068)
- 5m left, edge>=6c, with tilt: n=1948, win 0.295, avg -0.21c/contract, PF 0.99, max DD $18.48 | 1st half avg -0.32c (n=1014), 2nd half avg -0.09c (n=934)
- 5m left, edge>=6c, no tilt: n=1513, win 0.225, avg -1.22c/contract, PF 0.92, max DD $25.43 | 1st half avg -0.82c (n=888), 2nd half avg -1.78c (n=625)
- 2m left, edge>=2c, with tilt: n=3731, win 0.186, avg -0.81c/contract, PF 0.93, max DD $45.99 | 1st half avg -1.49c (n=1911), 2nd half avg -0.1c (n=1820)
- 2m left, edge>=2c, no tilt: n=3852, win 0.161, avg -0.79c/contract, PF 0.93, max DD $43.29 | 1st half avg -1.55c (n=1959), 2nd half avg -0.01c (n=1893)
- 2m left, edge>=4c, with tilt: n=2962, win 0.185, avg -0.9c/contract, PF 0.92, max DD $44.14 | 1st half avg -1.35c (n=1528), 2nd half avg -0.43c (n=1434)
- 2m left, edge>=4c, no tilt: n=3036, win 0.16, avg -0.67c/contract, PF 0.94, max DD $33.62 | 1st half avg -1.41c (n=1574), 2nd half avg 0.13c (n=1462)
- 2m left, edge>=6c, with tilt: n=2319, win 0.174, avg -1.47c/contract, PF 0.88, max DD $45.44 | 1st half avg -1.75c (n=1200), 2nd half avg -1.17c (n=1119)
- 2m left, edge>=6c, no tilt: n=2345, win 0.163, avg -0.75c/contract, PF 0.94, max DD $31.64 | 1st half avg -1.67c (n=1240), 2nd half avg 0.27c (n=1105)

## Scalp (edge>=4c, TP 1.3x, stop -25%, out with 3m left, fills at bid close)
- enter 12m left, with tilt, zone filter off: n=3362, win 0.477, avg -5.36c/contract, PF 0.51, max DD $180.71 | 1st half avg -5.34c (n=1684), 2nd half avg -5.39c (n=1678)
- enter 12m left, with tilt, zone filter on: n=2898, win 0.461, avg -5.69c/contract, PF 0.47, max DD $165.19 | 1st half avg -5.84c (n=1437), 2nd half avg -5.54c (n=1461) | skipped by zones 464
- enter 12m left, no tilt, zone filter off: n=1264, win 0.484, avg -4.85c/contract, PF 0.53, max DD $61.66 | 1st half avg -4.95c (n=704), 2nd half avg -4.72c (n=560)
- enter 12m left, no tilt, zone filter on: n=1068, win 0.463, avg -5.33c/contract, PF 0.48, max DD $57.29 | 1st half avg -5.19c (n=584), 2nd half avg -5.5c (n=484) | skipped by zones 196
- enter 10m left, with tilt, zone filter off: n=3220, win 0.478, avg -5.18c/contract, PF 0.5, max DD $167.24 | 1st half avg -5.12c (n=1592), 2nd half avg -5.24c (n=1628)
- enter 10m left, with tilt, zone filter on: n=2842, win 0.465, avg -5.46c/contract, PF 0.46, max DD $155.17 | 1st half avg -5.6c (n=1398), 2nd half avg -5.31c (n=1444) | skipped by zones 378
- enter 10m left, no tilt, zone filter off: n=1482, win 0.454, avg -4.83c/contract, PF 0.48, max DD $71.93 | 1st half avg -4.69c (n=827), 2nd half avg -5.02c (n=655)
- enter 10m left, no tilt, zone filter on: n=1319, win 0.438, avg -5.15c/contract, PF 0.43, max DD $68.02 | 1st half avg -5.25c (n=725), 2nd half avg -5.03c (n=594) | skipped by zones 163
- enter 8m left, with tilt, zone filter off: n=2916, win 0.436, avg -5.77c/contract, PF 0.42, max DD $168.54 | 1st half avg -5.5c (n=1468), 2nd half avg -6.05c (n=1448)
- enter 8m left, with tilt, zone filter on: n=2668, win 0.426, avg -5.84c/contract, PF 0.4, max DD $155.77 | 1st half avg -5.61c (n=1349), 2nd half avg -6.07c (n=1319) | skipped by zones 248
- enter 8m left, no tilt, zone filter off: n=1689, win 0.411, avg -5.29c/contract, PF 0.36, max DD $89.63 | 1st half avg -5.14c (n=941), 2nd half avg -5.49c (n=748)
- enter 8m left, no tilt, zone filter on: n=1575, win 0.398, avg -5.51c/contract, PF 0.33, max DD $86.82 | 1st half avg -5.3c (n=879), 2nd half avg -5.78c (n=696) | skipped by zones 114

## Baseline: buy the market favourite at the ask
- 10m left: n=7692, win 0.709, avg -1.44c/contract, PF 0.93, max DD $135.18 | 1st half avg -1.08c (n=3846), 2nd half avg -1.8c (n=3846)
- 5m left: n=7692, win 0.811, avg -1.93c/contract, PF 0.86, max DD $152.07 | 1st half avg -2.19c (n=3846), 2nd half avg -1.66c (n=3846)
- 2m left: n=7692, win 0.822, avg -1.01c/contract, PF 0.86, max DD $80.95 | 1st half avg -1.24c (n=3846), 2nd half avg -0.78c (n=3846)

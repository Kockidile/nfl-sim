# Backtest (engine v0.5)

7114 settled windows, 2026-09-27T00:00:00.000Z to 2026-12-11T00:15:00.000Z. Second half starts 2026-11-03T11:15:00.000Z.

## Calibration (Brier: lower is better; 0.25 = coin flip)
- 10m left (n=7114): model 0.1948, model without tilt 0.1928, Kalshi mid 0.1912
- 5m left (n=7114): model 0.1344, model without tilt 0.1332, Kalshi mid 0.1298
- 2m left (n=7114): model 0.0771, model without tilt 0.0764, Kalshi mid 0.0693

## Hold to settlement
- 10m left, edge>=2c, with tilt: n=4400, win 0.52, avg -0.77c/contract, PF 0.96, max DD $42.97 | 1st half avg -1.26c (n=2205), 2nd half avg -0.29c (n=2195)
- 10m left, edge>=2c, no tilt: n=2850, win 0.485, avg -0.38c/contract, PF 0.98, max DD $36.52 | 1st half avg -1.52c (n=1504), 2nd half avg 0.88c (n=1346)
- 10m left, edge>=4c, with tilt: n=3115, win 0.505, avg -0.53c/contract, PF 0.97, max DD $25.28 | 1st half avg -0.72c (n=1536), 2nd half avg -0.35c (n=1579)
- 10m left, edge>=4c, no tilt: n=1505, win 0.463, avg -1.21c/contract, PF 0.93, max DD $21.86 | 1st half avg -1.33c (n=830), 2nd half avg -1.06c (n=675)
- 10m left, edge>=6c, with tilt: n=1956, win 0.476, avg -1.3c/contract, PF 0.94, max DD $33.29 | 1st half avg -1.68c (n=956), 2nd half avg -0.94c (n=1000)
- 10m left, edge>=6c, no tilt: n=690, win 0.457, avg -1.86c/contract, PF 0.9, max DD $20.64 | 1st half avg -3.5c (n=395), 2nd half avg 0.35c (n=295)
- 5m left, edge>=2c, with tilt: n=3815, win 0.356, avg -0.34c/contract, PF 0.98, max DD $28.66 | 1st half avg -0.54c (n=1964), 2nd half avg -0.14c (n=1851)
- 5m left, edge>=2c, no tilt: n=3533, win 0.289, avg -0.48c/contract, PF 0.97, max DD $26.04 | 1st half avg -0.75c (n=1918), 2nd half avg -0.15c (n=1615)
- 5m left, edge>=4c, with tilt: n=2656, win 0.315, avg -0.43c/contract, PF 0.97, max DD $27.46 | 1st half avg -0.88c (n=1395), 2nd half avg 0.06c (n=1261)
- 5m left, edge>=4c, no tilt: n=2268, win 0.247, avg -0.89c/contract, PF 0.94, max DD $25.3 | 1st half avg -1.05c (n=1287), 2nd half avg -0.67c (n=981)
- 5m left, edge>=6c, with tilt: n=1815, win 0.29, avg -0.54c/contract, PF 0.97, max DD $18.48 | 1st half avg -0.56c (n=955), 2nd half avg -0.52c (n=860)
- 5m left, edge>=6c, no tilt: n=1430, win 0.225, avg -1.34c/contract, PF 0.91, max DD $25.43 | 1st half avg -1.69c (n=852), 2nd half avg -0.84c (n=578)
- 2m left, edge>=2c, with tilt: n=3463, win 0.186, avg -1c/contract, PF 0.91, max DD $41.95 | 1st half avg -1.1c (n=1785), 2nd half avg -0.89c (n=1678)
- 2m left, edge>=2c, no tilt: n=3557, win 0.161, avg -0.93c/contract, PF 0.91, max DD $43.18 | 1st half avg -1.42c (n=1834), 2nd half avg -0.42c (n=1723)
- 2m left, edge>=4c, with tilt: n=2745, win 0.183, avg -1.2c/contract, PF 0.9, max DD $39.52 | 1st half avg -1.11c (n=1436), 2nd half avg -1.3c (n=1309)
- 2m left, edge>=4c, no tilt: n=2800, win 0.158, avg -0.95c/contract, PF 0.92, max DD $32.3 | 1st half avg -1.11c (n=1476), 2nd half avg -0.77c (n=1324)
- 2m left, edge>=6c, with tilt: n=2148, win 0.171, avg -1.74c/contract, PF 0.86, max DD $42.06 | 1st half avg -1.64c (n=1128), 2nd half avg -1.85c (n=1020)
- 2m left, edge>=6c, no tilt: n=2167, win 0.16, avg -1.13c/contract, PF 0.9, max DD $29.68 | 1st half avg -1.53c (n=1170), 2nd half avg -0.67c (n=997)

## Scalp (edge>=4c, TP 1.3x, stop -25%, out with 3m left, fills at bid close)
- enter 12m left, with tilt, zone filter off: n=3122, win 0.476, avg -5.4c/contract, PF 0.51, max DD $168.91 | 1st half avg -5.67c (n=1546), 2nd half avg -5.12c (n=1576)
- enter 12m left, with tilt, zone filter on: n=2698, win 0.46, avg -5.72c/contract, PF 0.47, max DD $154.38 | 1st half avg -6.2c (n=1313), 2nd half avg -5.26c (n=1385) | skipped by zones 424
- enter 12m left, no tilt, zone filter off: n=1207, win 0.481, avg -4.91c/contract, PF 0.52, max DD $59.47 | 1st half avg -5.17c (n=671), 2nd half avg -4.59c (n=536)
- enter 12m left, no tilt, zone filter on: n=1021, win 0.462, avg -5.31c/contract, PF 0.48, max DD $54.35 | 1st half avg -5.55c (n=554), 2nd half avg -5.01c (n=467) | skipped by zones 186
- enter 10m left, with tilt, zone filter off: n=2995, win 0.482, avg -5.11c/contract, PF 0.5, max DD $154.61 | 1st half avg -5.27c (n=1472), 2nd half avg -4.95c (n=1523)
- enter 10m left, with tilt, zone filter on: n=2644, win 0.469, avg -5.38c/contract, PF 0.47, max DD $143.54 | 1st half avg -5.72c (n=1290), 2nd half avg -5.06c (n=1354) | skipped by zones 351
- enter 10m left, no tilt, zone filter off: n=1413, win 0.454, avg -4.84c/contract, PF 0.48, max DD $70.42 | 1st half avg -4.82c (n=780), 2nd half avg -4.87c (n=633)
- enter 10m left, no tilt, zone filter on: n=1257, win 0.438, avg -5.16c/contract, PF 0.43, max DD $66.64 | 1st half avg -5.39c (n=684), 2nd half avg -4.89c (n=573) | skipped by zones 156
- enter 8m left, with tilt, zone filter off: n=2712, win 0.435, avg -5.83c/contract, PF 0.41, max DD $158.52 | 1st half avg -5.36c (n=1357), 2nd half avg -6.3c (n=1355)
- enter 8m left, with tilt, zone filter on: n=2482, win 0.423, avg -5.92c/contract, PF 0.39, max DD $147.04 | 1st half avg -5.49c (n=1246), 2nd half avg -6.35c (n=1236) | skipped by zones 230
- enter 8m left, no tilt, zone filter off: n=1598, win 0.411, avg -5.35c/contract, PF 0.36, max DD $86.26 | 1st half avg -5.16c (n=892), 2nd half avg -5.59c (n=706)
- enter 8m left, no tilt, zone filter on: n=1495, win 0.398, avg -5.56c/contract, PF 0.33, max DD $83.49 | 1st half avg -5.35c (n=834), 2nd half avg -5.83c (n=661) | skipped by zones 103

## Baseline: buy the market favourite at the ask
- 10m left: n=7114, win 0.708, avg -1.68c/contract, PF 0.91, max DD $135.18 | 1st half avg -1.08c (n=3557), 2nd half avg -2.28c (n=3557)
- 5m left: n=7114, win 0.81, avg -2.05c/contract, PF 0.85, max DD $150.41 | 1st half avg -2c (n=3557), 2nd half avg -2.1c (n=3557)
- 2m left: n=7114, win 0.822, avg -1.04c/contract, PF 0.86, max DD $80.14 | 1st half avg -1.37c (n=3557), 2nd half avg -0.7c (n=3557)

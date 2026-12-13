# Backtest (engine v0.5)

7306 settled windows, 2026-09-27T00:00:00.000Z to 2026-12-13T00:15:00.000Z. Second half starts 2026-11-04T11:15:00.000Z.

## Calibration (Brier: lower is better; 0.25 = coin flip)
- 10m left (n=7306): model 0.1943, model without tilt 0.1923, Kalshi mid 0.1908
- 5m left (n=7306): model 0.1337, model without tilt 0.1325, Kalshi mid 0.1292
- 2m left (n=7306): model 0.0773, model without tilt 0.0766, Kalshi mid 0.0694

## Hold to settlement
- 10m left, edge>=2c, with tilt: n=4523, win 0.521, avg -0.72c/contract, PF 0.96, max DD $42.97 | 1st half avg -1.12c (n=2258), 2nd half avg -0.32c (n=2265)
- 10m left, edge>=2c, no tilt: n=2905, win 0.488, avg -0.3c/contract, PF 0.98, max DD $36.52 | 1st half avg -1.51c (n=1533), 2nd half avg 1.06c (n=1372)
- 10m left, edge>=4c, with tilt: n=3197, win 0.507, avg -0.46c/contract, PF 0.98, max DD $25.28 | 1st half avg -0.56c (n=1572), 2nd half avg -0.37c (n=1625)
- 10m left, edge>=4c, no tilt: n=1528, win 0.465, avg -1.13c/contract, PF 0.94, max DD $21.86 | 1st half avg -1.33c (n=847), 2nd half avg -0.89c (n=681)
- 10m left, edge>=6c, with tilt: n=1999, win 0.479, avg -1.24c/contract, PF 0.94, max DD $33.29 | 1st half avg -1.42c (n=978), 2nd half avg -1.07c (n=1021)
- 10m left, edge>=6c, no tilt: n=701, win 0.459, avg -1.73c/contract, PF 0.9, max DD $20.64 | 1st half avg -3.09c (n=405), 2nd half avg 0.13c (n=296)
- 5m left, edge>=2c, with tilt: n=3919, win 0.357, avg -0.29c/contract, PF 0.98, max DD $28.66 | 1st half avg -0.47c (n=2003), 2nd half avg -0.09c (n=1916)
- 5m left, edge>=2c, no tilt: n=3611, win 0.29, avg -0.52c/contract, PF 0.96, max DD $26.04 | 1st half avg -0.74c (n=1958), 2nd half avg -0.26c (n=1653)
- 5m left, edge>=4c, with tilt: n=2729, win 0.318, avg -0.32c/contract, PF 0.98, max DD $27.46 | 1st half avg -0.92c (n=1419), 2nd half avg 0.33c (n=1310)
- 5m left, edge>=4c, no tilt: n=2314, win 0.248, avg -0.9c/contract, PF 0.94, max DD $25.3 | 1st half avg -0.88c (n=1305), 2nd half avg -0.93c (n=1009)
- 5m left, edge>=6c, with tilt: n=1861, win 0.292, avg -0.54c/contract, PF 0.97, max DD $18.48 | 1st half avg -0.58c (n=969), 2nd half avg -0.51c (n=892)
- 5m left, edge>=6c, no tilt: n=1452, win 0.226, avg -1.3c/contract, PF 0.91, max DD $25.43 | 1st half avg -1.56c (n=865), 2nd half avg -0.92c (n=587)
- 2m left, edge>=2c, with tilt: n=3550, win 0.185, avg -1.04c/contract, PF 0.91, max DD $45.99 | 1st half avg -1.14c (n=1827), 2nd half avg -0.94c (n=1723)
- 2m left, edge>=2c, no tilt: n=3650, win 0.161, avg -0.93c/contract, PF 0.91, max DD $43.29 | 1st half avg -1.4c (n=1878), 2nd half avg -0.42c (n=1772)
- 2m left, edge>=4c, with tilt: n=2812, win 0.183, avg -1.21c/contract, PF 0.9, max DD $44.14 | 1st half avg -1.06c (n=1466), 2nd half avg -1.36c (n=1346)
- 2m left, edge>=4c, no tilt: n=2871, win 0.16, avg -0.88c/contract, PF 0.92, max DD $33.62 | 1st half avg -1.12c (n=1513), 2nd half avg -0.61c (n=1358)
- 2m left, edge>=6c, with tilt: n=2204, win 0.172, avg -1.68c/contract, PF 0.87, max DD $45.44 | 1st half avg -1.56c (n=1154), 2nd half avg -1.82c (n=1050)
- 2m left, edge>=6c, no tilt: n=2222, win 0.161, avg -1.06c/contract, PF 0.91, max DD $31.64 | 1st half avg -1.43c (n=1197), 2nd half avg -0.63c (n=1025)

## Scalp (edge>=4c, TP 1.3x, stop -25%, out with 3m left, fills at bid close)
- enter 12m left, with tilt, zone filter off: n=3208, win 0.476, avg -5.38c/contract, PF 0.51, max DD $172.76 | 1st half avg -5.54c (n=1588), 2nd half avg -5.22c (n=1620)
- enter 12m left, with tilt, zone filter on: n=2769, win 0.46, avg -5.73c/contract, PF 0.47, max DD $158.73 | 1st half avg -6.05c (n=1349), 2nd half avg -5.41c (n=1420) | skipped by zones 439
- enter 12m left, no tilt, zone filter off: n=1235, win 0.483, avg -4.9c/contract, PF 0.53, max DD $61.18 | 1st half avg -5.07c (n=680), 2nd half avg -4.69c (n=555)
- enter 12m left, no tilt, zone filter on: n=1045, win 0.462, avg -5.36c/contract, PF 0.47, max DD $56.58 | 1st half avg -5.37c (n=562), 2nd half avg -5.35c (n=483) | skipped by zones 190
- enter 10m left, with tilt, zone filter off: n=3073, win 0.481, avg -5.11c/contract, PF 0.5, max DD $157.47 | 1st half avg -5.16c (n=1507), 2nd half avg -5.06c (n=1566)
- enter 10m left, with tilt, zone filter on: n=2710, win 0.468, avg -5.43c/contract, PF 0.47, max DD $147.33 | 1st half avg -5.6c (n=1323), 2nd half avg -5.27c (n=1387) | skipped by zones 363
- enter 10m left, no tilt, zone filter off: n=1434, win 0.453, avg -4.89c/contract, PF 0.47, max DD $70.74 | 1st half avg -4.72c (n=797), 2nd half avg -5.1c (n=637)
- enter 10m left, no tilt, zone filter on: n=1275, win 0.436, avg -5.24c/contract, PF 0.43, max DD $67.18 | 1st half avg -5.26c (n=699), 2nd half avg -5.2c (n=576) | skipped by zones 159
- enter 8m left, with tilt, zone filter off: n=2788, win 0.435, avg -5.82c/contract, PF 0.41, max DD $162.55 | 1st half avg -5.4c (n=1388), 2nd half avg -6.23c (n=1400)
- enter 8m left, with tilt, zone filter on: n=2552, win 0.424, avg -5.89c/contract, PF 0.39, max DD $150.63 | 1st half avg -5.52c (n=1273), 2nd half avg -6.27c (n=1279) | skipped by zones 236
- enter 8m left, no tilt, zone filter off: n=1629, win 0.411, avg -5.34c/contract, PF 0.36, max DD $87.4 | 1st half avg -5.22c (n=907), 2nd half avg -5.49c (n=722)
- enter 8m left, no tilt, zone filter on: n=1523, win 0.399, avg -5.53c/contract, PF 0.33, max DD $84.75 | 1st half avg -5.38c (n=846), 2nd half avg -5.72c (n=677) | skipped by zones 106

## Baseline: buy the market favourite at the ask
- 10m left: n=7306, win 0.709, avg -1.45c/contract, PF 0.93, max DD $135.18 | 1st half avg -1.18c (n=3653), 2nd half avg -1.72c (n=3653)
- 5m left: n=7306, win 0.811, avg -1.93c/contract, PF 0.86, max DD $150.41 | 1st half avg -2.03c (n=3653), 2nd half avg -1.83c (n=3653)
- 2m left: n=7306, win 0.822, avg -1.05c/contract, PF 0.85, max DD $80.14 | 1st half avg -1.33c (n=3653), 2nd half avg -0.77c (n=3653)

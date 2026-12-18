# BTC lab data report

Coverage: 2025-12-04 to 2026-12-18, 380 days, 547,092 Coinbase minutes, 7,865 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.19, 95th pct $19.41, mean signed $2.49.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9762 of 7865 windows; within $25 of the strike: 0.8881 of 1644.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7865, Brier 0.1902, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=297, avg mid 0.069, actual yes 0.047
    - mid 10-20c: n=740, avg mid 0.152, actual yes 0.143
    - mid 20-30c: n=938, avg mid 0.25, actual yes 0.243
    - mid 30-40c: n=997, avg mid 0.349, actual yes 0.327
    - mid 40-50c: n=986, avg mid 0.452, actual yes 0.43
    - mid 50-60c: n=1020, avg mid 0.55, actual yes 0.541
    - mid 60-70c: n=990, avg mid 0.651, actual yes 0.632
    - mid 70-80c: n=908, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=680, avg mid 0.848, actual yes 0.826
    - mid 90-100c: n=309, avg mid 0.933, actual yes 0.961
- 5m_left: n=7865, Brier 0.1285, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1639, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=779, avg mid 0.147, actual yes 0.167
    - mid 20-30c: n=634, avg mid 0.248, actual yes 0.219
    - mid 30-40c: n=506, avg mid 0.35, actual yes 0.342
    - mid 40-50c: n=477, avg mid 0.45, actual yes 0.468
    - mid 50-60c: n=474, avg mid 0.551, actual yes 0.53
    - mid 60-70c: n=492, avg mid 0.65, actual yes 0.596
    - mid 70-80c: n=573, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=724, avg mid 0.853, actual yes 0.833
    - mid 90-100c: n=1567, avg mid 0.96, actual yes 0.962
- 2m_left: n=7227, Brier 0.0754, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2578, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=404, avg mid 0.146, actual yes 0.156
    - mid 20-30c: n=296, avg mid 0.249, actual yes 0.287
    - mid 30-40c: n=228, avg mid 0.348, actual yes 0.333
    - mid 40-50c: n=253, avg mid 0.45, actual yes 0.427
    - mid 50-60c: n=223, avg mid 0.549, actual yes 0.475
    - mid 60-70c: n=250, avg mid 0.651, actual yes 0.676
    - mid 70-80c: n=266, avg mid 0.748, actual yes 0.726
    - mid 80-90c: n=375, avg mid 0.854, actual yes 0.837
    - mid 90-100c: n=2354, avg mid 0.978, actual yes 0.982

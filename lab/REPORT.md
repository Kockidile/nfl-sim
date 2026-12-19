# BTC lab data report

Coverage: 2025-12-04 to 2026-12-19, 381 days, 548,061 Coinbase minutes, 7,930 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.17, 95th pct $19.4, mean signed $2.47.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9763 of 7930 windows; within $25 of the strike: 0.8886 of 1660.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7930, Brier 0.1902, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=298, avg mid 0.069, actual yes 0.047
    - mid 10-20c: n=746, avg mid 0.152, actual yes 0.143
    - mid 20-30c: n=942, avg mid 0.25, actual yes 0.243
    - mid 30-40c: n=1009, avg mid 0.35, actual yes 0.327
    - mid 40-50c: n=995, avg mid 0.452, actual yes 0.432
    - mid 50-60c: n=1033, avg mid 0.549, actual yes 0.54
    - mid 60-70c: n=996, avg mid 0.651, actual yes 0.632
    - mid 70-80c: n=917, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=683, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=311, avg mid 0.933, actual yes 0.961
- 5m_left: n=7930, Brier 0.1287, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1650, avg mid 0.041, actual yes 0.042
    - mid 10-20c: n=786, avg mid 0.147, actual yes 0.165
    - mid 20-30c: n=637, avg mid 0.248, actual yes 0.22
    - mid 30-40c: n=513, avg mid 0.35, actual yes 0.343
    - mid 40-50c: n=480, avg mid 0.45, actual yes 0.469
    - mid 50-60c: n=480, avg mid 0.551, actual yes 0.533
    - mid 60-70c: n=496, avg mid 0.65, actual yes 0.593
    - mid 70-80c: n=578, avg mid 0.751, actual yes 0.749
    - mid 80-90c: n=729, avg mid 0.854, actual yes 0.831
    - mid 90-100c: n=1581, avg mid 0.96, actual yes 0.962
- 2m_left: n=7291, Brier 0.0757, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2597, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=409, avg mid 0.146, actual yes 0.154
    - mid 20-30c: n=300, avg mid 0.249, actual yes 0.29
    - mid 30-40c: n=231, avg mid 0.347, actual yes 0.329
    - mid 40-50c: n=256, avg mid 0.449, actual yes 0.434
    - mid 50-60c: n=223, avg mid 0.549, actual yes 0.475
    - mid 60-70c: n=250, avg mid 0.651, actual yes 0.676
    - mid 70-80c: n=267, avg mid 0.748, actual yes 0.727
    - mid 80-90c: n=382, avg mid 0.854, actual yes 0.832
    - mid 90-100c: n=2376, avg mid 0.978, actual yes 0.981

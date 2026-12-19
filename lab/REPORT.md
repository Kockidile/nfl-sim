# BTC lab data report

Coverage: 2025-12-04 to 2026-12-19, 381 days, 548,539 Coinbase minutes, 7,962 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.18, 95th pct $19.54, mean signed $2.28.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9758 of 7962 windows; within $25 of the strike: 0.888 of 1669.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7962, Brier 0.1904, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=299, avg mid 0.069, actual yes 0.047
    - mid 10-20c: n=747, avg mid 0.152, actual yes 0.145
    - mid 20-30c: n=944, avg mid 0.25, actual yes 0.243
    - mid 30-40c: n=1015, avg mid 0.35, actual yes 0.328
    - mid 40-50c: n=1000, avg mid 0.452, actual yes 0.433
    - mid 50-60c: n=1037, avg mid 0.55, actual yes 0.54
    - mid 60-70c: n=1004, avg mid 0.651, actual yes 0.631
    - mid 70-80c: n=918, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=687, avg mid 0.848, actual yes 0.827
    - mid 90-100c: n=311, avg mid 0.933, actual yes 0.961
- 5m_left: n=7962, Brier 0.1288, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1655, avg mid 0.041, actual yes 0.042
    - mid 10-20c: n=788, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=639, avg mid 0.248, actual yes 0.219
    - mid 30-40c: n=516, avg mid 0.35, actual yes 0.345
    - mid 40-50c: n=480, avg mid 0.45, actual yes 0.469
    - mid 50-60c: n=483, avg mid 0.551, actual yes 0.532
    - mid 60-70c: n=499, avg mid 0.65, actual yes 0.593
    - mid 70-80c: n=583, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=734, avg mid 0.854, actual yes 0.831
    - mid 90-100c: n=1585, avg mid 0.96, actual yes 0.962
- 2m_left: n=7323, Brier 0.0757, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2605, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=413, avg mid 0.146, actual yes 0.155
    - mid 20-30c: n=301, avg mid 0.249, actual yes 0.289
    - mid 30-40c: n=231, avg mid 0.347, actual yes 0.329
    - mid 40-50c: n=258, avg mid 0.449, actual yes 0.438
    - mid 50-60c: n=223, avg mid 0.549, actual yes 0.475
    - mid 60-70c: n=253, avg mid 0.651, actual yes 0.672
    - mid 70-80c: n=271, avg mid 0.748, actual yes 0.731
    - mid 80-90c: n=383, avg mid 0.854, actual yes 0.833
    - mid 90-100c: n=2385, avg mid 0.978, actual yes 0.982

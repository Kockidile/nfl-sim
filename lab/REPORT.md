# BTC lab data report

Coverage: 2025-12-04 to 2026-12-16, 378 days, 543,366 Coinbase minutes, 7,625 settled Kalshi markets.
Incomplete full days: 307.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.2, 95th pct $19.49, mean signed $2.54.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 7625 windows; within $25 of the strike: 0.8872 of 1605.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7625, Brier 0.1903, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=289, avg mid 0.069, actual yes 0.048
    - mid 10-20c: n=713, avg mid 0.152, actual yes 0.14
    - mid 20-30c: n=916, avg mid 0.25, actual yes 0.246
    - mid 30-40c: n=963, avg mid 0.349, actual yes 0.329
    - mid 40-50c: n=955, avg mid 0.452, actual yes 0.428
    - mid 50-60c: n=990, avg mid 0.549, actual yes 0.541
    - mid 60-70c: n=962, avg mid 0.651, actual yes 0.634
    - mid 70-80c: n=881, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=662, avg mid 0.848, actual yes 0.825
    - mid 90-100c: n=294, avg mid 0.933, actual yes 0.963
- 5m_left: n=7625, Brier 0.1291, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1589, avg mid 0.042, actual yes 0.041
    - mid 10-20c: n=758, avg mid 0.147, actual yes 0.172
    - mid 20-30c: n=611, avg mid 0.248, actual yes 0.223
    - mid 30-40c: n=492, avg mid 0.35, actual yes 0.337
    - mid 40-50c: n=467, avg mid 0.45, actual yes 0.471
    - mid 50-60c: n=457, avg mid 0.551, actual yes 0.536
    - mid 60-70c: n=471, avg mid 0.65, actual yes 0.594
    - mid 70-80c: n=557, avg mid 0.751, actual yes 0.749
    - mid 80-90c: n=709, avg mid 0.854, actual yes 0.829
    - mid 90-100c: n=1514, avg mid 0.96, actual yes 0.961
- 2m_left: n=7015, Brier 0.0748, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2505, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=395, avg mid 0.146, actual yes 0.157
    - mid 20-30c: n=281, avg mid 0.248, actual yes 0.288
    - mid 30-40c: n=222, avg mid 0.347, actual yes 0.333
    - mid 40-50c: n=243, avg mid 0.449, actual yes 0.428
    - mid 50-60c: n=216, avg mid 0.549, actual yes 0.472
    - mid 60-70c: n=241, avg mid 0.652, actual yes 0.68
    - mid 70-80c: n=256, avg mid 0.749, actual yes 0.73
    - mid 80-90c: n=365, avg mid 0.853, actual yes 0.841
    - mid 90-100c: n=2291, avg mid 0.978, actual yes 0.982

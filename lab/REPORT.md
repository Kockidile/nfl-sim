# BTC lab data report

Coverage: 2025-12-04 to 2026-12-15, 377 days, 542,452 Coinbase minutes, 7,564 settled Kalshi markets.
Incomplete full days: 307.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.2, 95th pct $19.54, mean signed $2.56.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9757 of 7564 windows; within $25 of the strike: 0.8868 of 1599.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7564, Brier 0.1904, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=285, avg mid 0.069, actual yes 0.049
    - mid 10-20c: n=706, avg mid 0.152, actual yes 0.14
    - mid 20-30c: n=907, avg mid 0.251, actual yes 0.245
    - mid 30-40c: n=959, avg mid 0.349, actual yes 0.33
    - mid 40-50c: n=948, avg mid 0.451, actual yes 0.428
    - mid 50-60c: n=984, avg mid 0.549, actual yes 0.542
    - mid 60-70c: n=951, avg mid 0.651, actual yes 0.633
    - mid 70-80c: n=875, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=657, avg mid 0.848, actual yes 0.825
    - mid 90-100c: n=292, avg mid 0.933, actual yes 0.962
- 5m_left: n=7564, Brier 0.1293, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1577, avg mid 0.042, actual yes 0.041
    - mid 10-20c: n=750, avg mid 0.147, actual yes 0.173
    - mid 20-30c: n=609, avg mid 0.248, actual yes 0.223
    - mid 30-40c: n=486, avg mid 0.35, actual yes 0.335
    - mid 40-50c: n=465, avg mid 0.45, actual yes 0.471
    - mid 50-60c: n=450, avg mid 0.551, actual yes 0.538
    - mid 60-70c: n=471, avg mid 0.65, actual yes 0.594
    - mid 70-80c: n=552, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=703, avg mid 0.853, actual yes 0.828
    - mid 90-100c: n=1501, avg mid 0.96, actual yes 0.961
- 2m_left: n=6964, Brier 0.0749, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2489, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=389, avg mid 0.146, actual yes 0.154
    - mid 20-30c: n=279, avg mid 0.248, actual yes 0.287
    - mid 30-40c: n=219, avg mid 0.347, actual yes 0.333
    - mid 40-50c: n=242, avg mid 0.449, actual yes 0.43
    - mid 50-60c: n=215, avg mid 0.55, actual yes 0.474
    - mid 60-70c: n=239, avg mid 0.652, actual yes 0.678
    - mid 70-80c: n=254, avg mid 0.748, actual yes 0.728
    - mid 80-90c: n=363, avg mid 0.853, actual yes 0.84
    - mid 90-100c: n=2275, avg mid 0.978, actual yes 0.982

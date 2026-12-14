# BTC lab data report

Coverage: 2025-12-04 to 2026-12-14, 376 days, 540,309 Coinbase minutes, 7,421 settled Kalshi markets.
Incomplete full days: 307.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.2, 95th pct $19.56, mean signed $2.65.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9756 of 7421 windows; within $25 of the strike: 0.8873 of 1580.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7421, Brier 0.1907, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=282, avg mid 0.069, actual yes 0.05
    - mid 10-20c: n=693, avg mid 0.152, actual yes 0.141
    - mid 20-30c: n=888, avg mid 0.251, actual yes 0.249
    - mid 30-40c: n=939, avg mid 0.349, actual yes 0.332
    - mid 40-50c: n=931, avg mid 0.451, actual yes 0.427
    - mid 50-60c: n=972, avg mid 0.549, actual yes 0.543
    - mid 60-70c: n=930, avg mid 0.651, actual yes 0.633
    - mid 70-80c: n=854, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=650, avg mid 0.848, actual yes 0.826
    - mid 90-100c: n=282, avg mid 0.933, actual yes 0.961
- 5m_left: n=7421, Brier 0.129, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1546, avg mid 0.042, actual yes 0.041
    - mid 10-20c: n=735, avg mid 0.147, actual yes 0.176
    - mid 20-30c: n=600, avg mid 0.248, actual yes 0.223
    - mid 30-40c: n=480, avg mid 0.35, actual yes 0.335
    - mid 40-50c: n=460, avg mid 0.45, actual yes 0.472
    - mid 50-60c: n=443, avg mid 0.551, actual yes 0.542
    - mid 60-70c: n=460, avg mid 0.65, actual yes 0.596
    - mid 70-80c: n=536, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=688, avg mid 0.853, actual yes 0.831
    - mid 90-100c: n=1473, avg mid 0.96, actual yes 0.963
- 2m_left: n=6832, Brier 0.0753, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2438, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=381, avg mid 0.146, actual yes 0.155
    - mid 20-30c: n=274, avg mid 0.249, actual yes 0.292
    - mid 30-40c: n=214, avg mid 0.348, actual yes 0.341
    - mid 40-50c: n=238, avg mid 0.45, actual yes 0.433
    - mid 50-60c: n=214, avg mid 0.55, actual yes 0.477
    - mid 60-70c: n=235, avg mid 0.652, actual yes 0.681
    - mid 70-80c: n=250, avg mid 0.749, actual yes 0.728
    - mid 80-90c: n=356, avg mid 0.853, actual yes 0.84
    - mid 90-100c: n=2232, avg mid 0.978, actual yes 0.981

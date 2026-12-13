# BTC lab data report

Coverage: 2025-12-04 to 2026-12-13, 375 days, 538,576 Coinbase minutes, 7,306 settled Kalshi markets.
Incomplete full days: 307.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.22, 95th pct $19.65, mean signed $2.73.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9755 of 7306 windows; within $25 of the strike: 0.8864 of 1549.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7306, Brier 0.1908, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=279, avg mid 0.07, actual yes 0.05
    - mid 10-20c: n=687, avg mid 0.152, actual yes 0.143
    - mid 20-30c: n=874, avg mid 0.25, actual yes 0.248
    - mid 30-40c: n=920, avg mid 0.349, actual yes 0.33
    - mid 40-50c: n=912, avg mid 0.451, actual yes 0.425
    - mid 50-60c: n=954, avg mid 0.549, actual yes 0.544
    - mid 60-70c: n=913, avg mid 0.651, actual yes 0.632
    - mid 70-80c: n=846, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=644, avg mid 0.848, actual yes 0.825
    - mid 90-100c: n=277, avg mid 0.933, actual yes 0.96
- 5m_left: n=7306, Brier 0.1292, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1523, avg mid 0.042, actual yes 0.042
    - mid 10-20c: n=726, avg mid 0.147, actual yes 0.175
    - mid 20-30c: n=595, avg mid 0.248, actual yes 0.224
    - mid 30-40c: n=467, avg mid 0.35, actual yes 0.338
    - mid 40-50c: n=454, avg mid 0.45, actual yes 0.469
    - mid 50-60c: n=437, avg mid 0.551, actual yes 0.535
    - mid 60-70c: n=452, avg mid 0.65, actual yes 0.597
    - mid 70-80c: n=522, avg mid 0.751, actual yes 0.747
    - mid 80-90c: n=673, avg mid 0.853, actual yes 0.831
    - mid 90-100c: n=1457, avg mid 0.96, actual yes 0.962
- 2m_left: n=6720, Brier 0.0753, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2401, avg mid 0.022, actual yes 0.025
    - mid 10-20c: n=377, avg mid 0.146, actual yes 0.156
    - mid 20-30c: n=271, avg mid 0.248, actual yes 0.292
    - mid 30-40c: n=212, avg mid 0.348, actual yes 0.335
    - mid 40-50c: n=234, avg mid 0.449, actual yes 0.436
    - mid 50-60c: n=210, avg mid 0.55, actual yes 0.481
    - mid 60-70c: n=229, avg mid 0.652, actual yes 0.677
    - mid 70-80c: n=244, avg mid 0.748, actual yes 0.73
    - mid 80-90c: n=350, avg mid 0.853, actual yes 0.843
    - mid 90-100c: n=2192, avg mid 0.978, actual yes 0.981

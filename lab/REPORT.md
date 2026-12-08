# BTC lab data report

Coverage: 2025-12-04 to 2026-12-08, 370 days, 532,373 Coinbase minutes, 6,900 settled Kalshi markets.
Incomplete full days: 306.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.29, 95th pct $19.89, mean signed $3.0.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9748 of 6900 windows; within $25 of the strike: 0.8827 of 1458.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=6900, Brier 0.1906, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=266, avg mid 0.07, actual yes 0.049
    - mid 10-20c: n=671, avg mid 0.152, actual yes 0.14
    - mid 20-30c: n=829, avg mid 0.251, actual yes 0.256
    - mid 30-40c: n=859, avg mid 0.35, actual yes 0.331
    - mid 40-50c: n=839, avg mid 0.451, actual yes 0.423
    - mid 50-60c: n=898, avg mid 0.549, actual yes 0.541
    - mid 60-70c: n=845, avg mid 0.651, actual yes 0.626
    - mid 70-80c: n=805, avg mid 0.752, actual yes 0.75
    - mid 80-90c: n=618, avg mid 0.848, actual yes 0.822
    - mid 90-100c: n=270, avg mid 0.933, actual yes 0.959
- 5m_left: n=6900, Brier 0.1291, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1460, avg mid 0.042, actual yes 0.042
    - mid 10-20c: n=683, avg mid 0.147, actual yes 0.18
    - mid 20-30c: n=554, avg mid 0.248, actual yes 0.226
    - mid 30-40c: n=436, avg mid 0.349, actual yes 0.335
    - mid 40-50c: n=435, avg mid 0.45, actual yes 0.469
    - mid 50-60c: n=409, avg mid 0.55, actual yes 0.531
    - mid 60-70c: n=423, avg mid 0.65, actual yes 0.593
    - mid 70-80c: n=488, avg mid 0.751, actual yes 0.742
    - mid 80-90c: n=631, avg mid 0.853, actual yes 0.832
    - mid 90-100c: n=1381, avg mid 0.96, actual yes 0.963
- 2m_left: n=6344, Brier 0.0749, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2281, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=353, avg mid 0.147, actual yes 0.147
    - mid 20-30c: n=257, avg mid 0.248, actual yes 0.3
    - mid 30-40c: n=196, avg mid 0.348, actual yes 0.332
    - mid 40-50c: n=219, avg mid 0.449, actual yes 0.443
    - mid 50-60c: n=194, avg mid 0.55, actual yes 0.485
    - mid 60-70c: n=218, avg mid 0.652, actual yes 0.679
    - mid 70-80c: n=222, avg mid 0.748, actual yes 0.721
    - mid 80-90c: n=332, avg mid 0.854, actual yes 0.837
    - mid 90-100c: n=2072, avg mid 0.978, actual yes 0.981

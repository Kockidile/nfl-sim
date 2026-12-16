# BTC lab data report

Coverage: 2025-12-04 to 2026-12-16, 378 days, 544,019 Coinbase minutes, 7,668 settled Kalshi markets.
Incomplete full days: 307.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.21, 95th pct $19.51, mean signed $2.55.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9759 of 7668 windows; within $25 of the strike: 0.887 of 1611.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7668, Brier 0.1903, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=292, avg mid 0.069, actual yes 0.048
    - mid 10-20c: n=721, avg mid 0.152, actual yes 0.14
    - mid 20-30c: n=918, avg mid 0.25, actual yes 0.246
    - mid 30-40c: n=969, avg mid 0.349, actual yes 0.328
    - mid 40-50c: n=962, avg mid 0.452, actual yes 0.429
    - mid 50-60c: n=995, avg mid 0.549, actual yes 0.541
    - mid 60-70c: n=967, avg mid 0.651, actual yes 0.633
    - mid 70-80c: n=886, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=664, avg mid 0.848, actual yes 0.825
    - mid 90-100c: n=294, avg mid 0.933, actual yes 0.963
- 5m_left: n=7668, Brier 0.129, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1599, avg mid 0.042, actual yes 0.041
    - mid 10-20c: n=764, avg mid 0.147, actual yes 0.17
    - mid 20-30c: n=616, avg mid 0.248, actual yes 0.222
    - mid 30-40c: n=495, avg mid 0.35, actual yes 0.339
    - mid 40-50c: n=468, avg mid 0.45, actual yes 0.472
    - mid 50-60c: n=458, avg mid 0.551, actual yes 0.535
    - mid 60-70c: n=475, avg mid 0.65, actual yes 0.592
    - mid 70-80c: n=559, avg mid 0.751, actual yes 0.748
    - mid 80-90c: n=712, avg mid 0.853, actual yes 0.83
    - mid 90-100c: n=1522, avg mid 0.96, actual yes 0.961
- 2m_left: n=7054, Brier 0.075, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2523, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=396, avg mid 0.146, actual yes 0.157
    - mid 20-30c: n=283, avg mid 0.248, actual yes 0.286
    - mid 30-40c: n=223, avg mid 0.347, actual yes 0.332
    - mid 40-50c: n=244, avg mid 0.449, actual yes 0.43
    - mid 50-60c: n=217, avg mid 0.549, actual yes 0.47
    - mid 60-70c: n=243, avg mid 0.652, actual yes 0.679
    - mid 70-80c: n=256, avg mid 0.749, actual yes 0.73
    - mid 80-90c: n=368, avg mid 0.853, actual yes 0.84
    - mid 90-100c: n=2301, avg mid 0.978, actual yes 0.982

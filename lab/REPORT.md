# BTC lab data report

Coverage: 2025-12-04 to 2026-12-07, 369 days, 530,137 Coinbase minutes, 6,751 settled Kalshi markets.
Incomplete full days: 306.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.29, 95th pct $19.86, mean signed $3.03.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9748 of 6751 windows; within $25 of the strike: 0.8841 of 1441.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=6751, Brier 0.1902, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=264, avg mid 0.07, actual yes 0.045
    - mid 10-20c: n=665, avg mid 0.152, actual yes 0.14
    - mid 20-30c: n=807, avg mid 0.251, actual yes 0.254
    - mid 30-40c: n=836, avg mid 0.35, actual yes 0.331
    - mid 40-50c: n=813, avg mid 0.451, actual yes 0.423
    - mid 50-60c: n=872, avg mid 0.549, actual yes 0.542
    - mid 60-70c: n=824, avg mid 0.651, actual yes 0.626
    - mid 70-80c: n=798, avg mid 0.752, actual yes 0.748
    - mid 80-90c: n=609, avg mid 0.848, actual yes 0.821
    - mid 90-100c: n=263, avg mid 0.933, actual yes 0.962
- 5m_left: n=6751, Brier 0.1281, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1438, avg mid 0.042, actual yes 0.042
    - mid 10-20c: n=658, avg mid 0.148, actual yes 0.172
    - mid 20-30c: n=546, avg mid 0.247, actual yes 0.225
    - mid 30-40c: n=426, avg mid 0.349, actual yes 0.338
    - mid 40-50c: n=419, avg mid 0.45, actual yes 0.465
    - mid 50-60c: n=401, avg mid 0.551, actual yes 0.534
    - mid 60-70c: n=411, avg mid 0.65, actual yes 0.594
    - mid 70-80c: n=475, avg mid 0.75, actual yes 0.743
    - mid 80-90c: n=620, avg mid 0.853, actual yes 0.834
    - mid 90-100c: n=1357, avg mid 0.96, actual yes 0.962
- 2m_left: n=6204, Brier 0.0752, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2229, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=345, avg mid 0.147, actual yes 0.142
    - mid 20-30c: n=249, avg mid 0.248, actual yes 0.305
    - mid 30-40c: n=195, avg mid 0.348, actual yes 0.333
    - mid 40-50c: n=217, avg mid 0.45, actual yes 0.447
    - mid 50-60c: n=190, avg mid 0.549, actual yes 0.479
    - mid 60-70c: n=215, avg mid 0.653, actual yes 0.679
    - mid 70-80c: n=218, avg mid 0.748, actual yes 0.725
    - mid 80-90c: n=322, avg mid 0.854, actual yes 0.832
    - mid 90-100c: n=2024, avg mid 0.978, actual yes 0.981

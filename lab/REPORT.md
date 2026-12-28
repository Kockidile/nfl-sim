# BTC lab data report

Coverage: 2025-12-04 to 2026-12-28, 390 days, 560,337 Coinbase minutes, 8,740 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.01, 95th pct $19.08, mean signed $2.05.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 8740 windows; within $25 of the strike: 0.8897 of 1850.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8740, Brier 0.1899, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=326, avg mid 0.069, actual yes 0.043
    - mid 10-20c: n=817, avg mid 0.152, actual yes 0.148
    - mid 20-30c: n=1020, avg mid 0.251, actual yes 0.244
    - mid 30-40c: n=1124, avg mid 0.35, actual yes 0.321
    - mid 40-50c: n=1104, avg mid 0.452, actual yes 0.43
    - mid 50-60c: n=1136, avg mid 0.55, actual yes 0.547
    - mid 60-70c: n=1120, avg mid 0.651, actual yes 0.646
    - mid 70-80c: n=998, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=755, avg mid 0.847, actual yes 0.825
    - mid 90-100c: n=340, avg mid 0.933, actual yes 0.959
- 5m_left: n=8740, Brier 0.1283, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1807, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=865, avg mid 0.147, actual yes 0.168
    - mid 20-30c: n=701, avg mid 0.249, actual yes 0.224
    - mid 30-40c: n=568, avg mid 0.35, actual yes 0.349
    - mid 40-50c: n=528, avg mid 0.449, actual yes 0.458
    - mid 50-60c: n=525, avg mid 0.551, actual yes 0.547
    - mid 60-70c: n=548, avg mid 0.65, actual yes 0.588
    - mid 70-80c: n=640, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=816, avg mid 0.853, actual yes 0.835
    - mid 90-100c: n=1742, avg mid 0.96, actual yes 0.964
- 2m_left: n=8053, Brier 0.0759, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2839, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=453, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=333, avg mid 0.249, actual yes 0.279
    - mid 30-40c: n=261, avg mid 0.347, actual yes 0.314
    - mid 40-50c: n=281, avg mid 0.449, actual yes 0.431
    - mid 50-60c: n=237, avg mid 0.549, actual yes 0.485
    - mid 60-70c: n=273, avg mid 0.651, actual yes 0.663
    - mid 70-80c: n=304, avg mid 0.749, actual yes 0.73
    - mid 80-90c: n=439, avg mid 0.854, actual yes 0.836
    - mid 90-100c: n=2633, avg mid 0.978, actual yes 0.982

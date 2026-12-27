# BTC lab data report

Coverage: 2025-12-04 to 2026-12-27, 389 days, 559,856 Coinbase minutes, 8,708 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.01, 95th pct $19.08, mean signed $2.06.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 8708 windows; within $25 of the strike: 0.8902 of 1849.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8708, Brier 0.1901, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=324, avg mid 0.069, actual yes 0.043
    - mid 10-20c: n=813, avg mid 0.152, actual yes 0.149
    - mid 20-30c: n=1013, avg mid 0.251, actual yes 0.244
    - mid 30-40c: n=1123, avg mid 0.35, actual yes 0.321
    - mid 40-50c: n=1099, avg mid 0.452, actual yes 0.43
    - mid 50-60c: n=1134, avg mid 0.55, actual yes 0.547
    - mid 60-70c: n=1113, avg mid 0.651, actual yes 0.646
    - mid 70-80c: n=998, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=752, avg mid 0.848, actual yes 0.824
    - mid 90-100c: n=339, avg mid 0.933, actual yes 0.959
- 5m_left: n=8708, Brier 0.1287, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1795, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=860, avg mid 0.147, actual yes 0.169
    - mid 20-30c: n=699, avg mid 0.249, actual yes 0.223
    - mid 30-40c: n=568, avg mid 0.35, actual yes 0.349
    - mid 40-50c: n=528, avg mid 0.449, actual yes 0.458
    - mid 50-60c: n=525, avg mid 0.551, actual yes 0.547
    - mid 60-70c: n=548, avg mid 0.65, actual yes 0.588
    - mid 70-80c: n=637, avg mid 0.751, actual yes 0.75
    - mid 80-90c: n=813, avg mid 0.853, actual yes 0.834
    - mid 90-100c: n=1735, avg mid 0.96, actual yes 0.964
- 2m_left: n=8024, Brier 0.076, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2825, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=452, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=333, avg mid 0.249, actual yes 0.279
    - mid 30-40c: n=260, avg mid 0.347, actual yes 0.315
    - mid 40-50c: n=281, avg mid 0.449, actual yes 0.431
    - mid 50-60c: n=237, avg mid 0.549, actual yes 0.485
    - mid 60-70c: n=273, avg mid 0.651, actual yes 0.663
    - mid 70-80c: n=304, avg mid 0.749, actual yes 0.73
    - mid 80-90c: n=436, avg mid 0.854, actual yes 0.835
    - mid 90-100c: n=2623, avg mid 0.978, actual yes 0.982

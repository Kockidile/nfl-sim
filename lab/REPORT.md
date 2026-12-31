# BTC lab data report

Coverage: 2025-12-04 to 2026-12-31, 393 days, 565,798 Coinbase minutes, 9,096 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $4.95, 95th pct $18.85, mean signed $1.99.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 9096 windows; within $25 of the strike: 0.89 of 1927.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=9096, Brier 0.1896, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=340, avg mid 0.068, actual yes 0.044
    - mid 10-20c: n=847, avg mid 0.152, actual yes 0.148
    - mid 20-30c: n=1072, avg mid 0.251, actual yes 0.243
    - mid 30-40c: n=1181, avg mid 0.35, actual yes 0.323
    - mid 40-50c: n=1153, avg mid 0.452, actual yes 0.433
    - mid 50-60c: n=1165, avg mid 0.549, actual yes 0.547
    - mid 60-70c: n=1167, avg mid 0.651, actual yes 0.648
    - mid 70-80c: n=1029, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=781, avg mid 0.847, actual yes 0.827
    - mid 90-100c: n=361, avg mid 0.933, actual yes 0.958
- 5m_left: n=9096, Brier 0.1273, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1880, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=902, avg mid 0.147, actual yes 0.165
    - mid 20-30c: n=730, avg mid 0.249, actual yes 0.218
    - mid 30-40c: n=601, avg mid 0.349, actual yes 0.356
    - mid 40-50c: n=549, avg mid 0.449, actual yes 0.454
    - mid 50-60c: n=541, avg mid 0.551, actual yes 0.553
    - mid 60-70c: n=567, avg mid 0.65, actual yes 0.586
    - mid 70-80c: n=667, avg mid 0.751, actual yes 0.757
    - mid 80-90c: n=840, avg mid 0.853, actual yes 0.838
    - mid 90-100c: n=1819, avg mid 0.96, actual yes 0.965
- 2m_left: n=8377, Brier 0.0754, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2943, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=475, avg mid 0.146, actual yes 0.166
    - mid 20-30c: n=349, avg mid 0.248, actual yes 0.272
    - mid 30-40c: n=274, avg mid 0.348, actual yes 0.307
    - mid 40-50c: n=291, avg mid 0.449, actual yes 0.423
    - mid 50-60c: n=251, avg mid 0.549, actual yes 0.49
    - mid 60-70c: n=279, avg mid 0.651, actual yes 0.67
    - mid 70-80c: n=319, avg mid 0.748, actual yes 0.737
    - mid 80-90c: n=459, avg mid 0.854, actual yes 0.841
    - mid 90-100c: n=2737, avg mid 0.978, actual yes 0.982

# BTC lab data report

Coverage: 2025-12-04 to 2026-12-31, 393 days, 565,408 Coinbase minutes, 9,070 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $4.94, 95th pct $18.86, mean signed $1.98.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9762 of 9070 windows; within $25 of the strike: 0.8906 of 1919.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=9070, Brier 0.1896, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=340, avg mid 0.068, actual yes 0.044
    - mid 10-20c: n=845, avg mid 0.151, actual yes 0.148
    - mid 20-30c: n=1068, avg mid 0.251, actual yes 0.243
    - mid 30-40c: n=1177, avg mid 0.35, actual yes 0.323
    - mid 40-50c: n=1147, avg mid 0.452, actual yes 0.432
    - mid 50-60c: n=1163, avg mid 0.55, actual yes 0.547
    - mid 60-70c: n=1163, avg mid 0.651, actual yes 0.647
    - mid 70-80c: n=1026, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=780, avg mid 0.847, actual yes 0.828
    - mid 90-100c: n=361, avg mid 0.933, actual yes 0.958
- 5m_left: n=9070, Brier 0.1273, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1874, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=898, avg mid 0.147, actual yes 0.164
    - mid 20-30c: n=729, avg mid 0.249, actual yes 0.218
    - mid 30-40c: n=599, avg mid 0.349, actual yes 0.356
    - mid 40-50c: n=548, avg mid 0.449, actual yes 0.454
    - mid 50-60c: n=540, avg mid 0.551, actual yes 0.552
    - mid 60-70c: n=563, avg mid 0.65, actual yes 0.586
    - mid 70-80c: n=666, avg mid 0.751, actual yes 0.757
    - mid 80-90c: n=838, avg mid 0.853, actual yes 0.838
    - mid 90-100c: n=1815, avg mid 0.96, actual yes 0.965
- 2m_left: n=8354, Brier 0.0754, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2935, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=474, avg mid 0.146, actual yes 0.167
    - mid 20-30c: n=347, avg mid 0.248, actual yes 0.274
    - mid 30-40c: n=274, avg mid 0.348, actual yes 0.307
    - mid 40-50c: n=289, avg mid 0.449, actual yes 0.422
    - mid 50-60c: n=250, avg mid 0.549, actual yes 0.488
    - mid 60-70c: n=279, avg mid 0.651, actual yes 0.67
    - mid 70-80c: n=318, avg mid 0.748, actual yes 0.736
    - mid 80-90c: n=456, avg mid 0.854, actual yes 0.84
    - mid 90-100c: n=2732, avg mid 0.978, actual yes 0.982

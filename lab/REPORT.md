# BTC lab data report

Coverage: 2025-12-04 to 2026-12-31, 393 days, 564,891 Coinbase minutes, 9,044 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $4.95, 95th pct $18.92, mean signed $1.99.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9761 of 9044 windows; within $25 of the strike: 0.8905 of 1918.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=9044, Brier 0.1897, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=340, avg mid 0.068, actual yes 0.044
    - mid 10-20c: n=842, avg mid 0.151, actual yes 0.148
    - mid 20-30c: n=1064, avg mid 0.251, actual yes 0.243
    - mid 30-40c: n=1172, avg mid 0.35, actual yes 0.324
    - mid 40-50c: n=1142, avg mid 0.452, actual yes 0.432
    - mid 50-60c: n=1162, avg mid 0.55, actual yes 0.546
    - mid 60-70c: n=1161, avg mid 0.651, actual yes 0.649
    - mid 70-80c: n=1025, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=776, avg mid 0.847, actual yes 0.827
    - mid 90-100c: n=360, avg mid 0.933, actual yes 0.958
- 5m_left: n=9044, Brier 0.1275, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1865, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=895, avg mid 0.147, actual yes 0.164
    - mid 20-30c: n=727, avg mid 0.249, actual yes 0.219
    - mid 30-40c: n=598, avg mid 0.349, actual yes 0.356
    - mid 40-50c: n=548, avg mid 0.449, actual yes 0.454
    - mid 50-60c: n=539, avg mid 0.551, actual yes 0.551
    - mid 60-70c: n=561, avg mid 0.65, actual yes 0.586
    - mid 70-80c: n=665, avg mid 0.751, actual yes 0.756
    - mid 80-90c: n=838, avg mid 0.853, actual yes 0.838
    - mid 90-100c: n=1808, avg mid 0.96, actual yes 0.965
- 2m_left: n=8331, Brier 0.0756, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2922, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=473, avg mid 0.146, actual yes 0.167
    - mid 20-30c: n=347, avg mid 0.248, actual yes 0.274
    - mid 30-40c: n=274, avg mid 0.348, actual yes 0.307
    - mid 40-50c: n=289, avg mid 0.449, actual yes 0.422
    - mid 50-60c: n=250, avg mid 0.549, actual yes 0.488
    - mid 60-70c: n=279, avg mid 0.651, actual yes 0.67
    - mid 70-80c: n=318, avg mid 0.748, actual yes 0.736
    - mid 80-90c: n=456, avg mid 0.854, actual yes 0.84
    - mid 90-100c: n=2723, avg mid 0.978, actual yes 0.982

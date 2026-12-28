# BTC lab data report

Coverage: 2025-12-04 to 2026-12-28, 390 days, 561,524 Coinbase minutes, 8,819 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.0, 95th pct $19.07, mean signed $2.04.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 8819 windows; within $25 of the strike: 0.89 of 1872.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8819, Brier 0.1897, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=330, avg mid 0.068, actual yes 0.042
    - mid 10-20c: n=825, avg mid 0.152, actual yes 0.148
    - mid 20-30c: n=1029, avg mid 0.251, actual yes 0.243
    - mid 30-40c: n=1140, avg mid 0.35, actual yes 0.321
    - mid 40-50c: n=1110, avg mid 0.452, actual yes 0.431
    - mid 50-60c: n=1145, avg mid 0.55, actual yes 0.548
    - mid 60-70c: n=1129, avg mid 0.651, actual yes 0.647
    - mid 70-80c: n=1003, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=761, avg mid 0.847, actual yes 0.827
    - mid 90-100c: n=347, avg mid 0.932, actual yes 0.957
- 5m_left: n=8819, Brier 0.1281, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1824, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=872, avg mid 0.147, actual yes 0.169
    - mid 20-30c: n=709, avg mid 0.249, actual yes 0.223
    - mid 30-40c: n=573, avg mid 0.35, actual yes 0.349
    - mid 40-50c: n=531, avg mid 0.449, actual yes 0.458
    - mid 50-60c: n=529, avg mid 0.551, actual yes 0.548
    - mid 60-70c: n=554, avg mid 0.65, actual yes 0.588
    - mid 70-80c: n=647, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=823, avg mid 0.853, actual yes 0.835
    - mid 90-100c: n=1757, avg mid 0.96, actual yes 0.964
- 2m_left: n=8126, Brier 0.0758, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2863, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=459, avg mid 0.147, actual yes 0.166
    - mid 20-30c: n=335, avg mid 0.248, actual yes 0.281
    - mid 30-40c: n=265, avg mid 0.347, actual yes 0.309
    - mid 40-50c: n=283, avg mid 0.449, actual yes 0.428
    - mid 50-60c: n=239, avg mid 0.55, actual yes 0.49
    - mid 60-70c: n=275, avg mid 0.651, actual yes 0.665
    - mid 70-80c: n=308, avg mid 0.749, actual yes 0.731
    - mid 80-90c: n=447, avg mid 0.854, actual yes 0.839
    - mid 90-100c: n=2652, avg mid 0.978, actual yes 0.982

# BTC lab data report

Coverage: 2025-12-04 to 2026-12-29, 391 days, 561,880 Coinbase minutes, 8,843 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $4.99, 95th pct $19.04, mean signed $2.04.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 8843 windows; within $25 of the strike: 0.8903 of 1878.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8843, Brier 0.1897, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=330, avg mid 0.068, actual yes 0.042
    - mid 10-20c: n=829, avg mid 0.151, actual yes 0.148
    - mid 20-30c: n=1031, avg mid 0.251, actual yes 0.242
    - mid 30-40c: n=1141, avg mid 0.35, actual yes 0.322
    - mid 40-50c: n=1113, avg mid 0.452, actual yes 0.43
    - mid 50-60c: n=1146, avg mid 0.55, actual yes 0.549
    - mid 60-70c: n=1134, avg mid 0.651, actual yes 0.647
    - mid 70-80c: n=1008, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=764, avg mid 0.847, actual yes 0.826
    - mid 90-100c: n=347, avg mid 0.932, actual yes 0.957
- 5m_left: n=8843, Brier 0.1281, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1826, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=874, avg mid 0.147, actual yes 0.168
    - mid 20-30c: n=711, avg mid 0.249, actual yes 0.222
    - mid 30-40c: n=576, avg mid 0.35, actual yes 0.349
    - mid 40-50c: n=534, avg mid 0.449, actual yes 0.459
    - mid 50-60c: n=530, avg mid 0.551, actual yes 0.547
    - mid 60-70c: n=557, avg mid 0.65, actual yes 0.589
    - mid 70-80c: n=648, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=826, avg mid 0.853, actual yes 0.835
    - mid 90-100c: n=1761, avg mid 0.96, actual yes 0.964
- 2m_left: n=8149, Brier 0.0759, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2866, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=461, avg mid 0.146, actual yes 0.167
    - mid 20-30c: n=338, avg mid 0.248, actual yes 0.281
    - mid 30-40c: n=266, avg mid 0.347, actual yes 0.308
    - mid 40-50c: n=283, avg mid 0.449, actual yes 0.428
    - mid 50-60c: n=243, avg mid 0.55, actual yes 0.486
    - mid 60-70c: n=275, avg mid 0.651, actual yes 0.665
    - mid 70-80c: n=309, avg mid 0.749, actual yes 0.731
    - mid 80-90c: n=447, avg mid 0.854, actual yes 0.839
    - mid 90-100c: n=2661, avg mid 0.978, actual yes 0.982

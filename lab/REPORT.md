# BTC lab data report

Coverage: 2025-12-04 to 2026-12-26, 388 days, 558,448 Coinbase minutes, 8,614 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.04, 95th pct $19.18, mean signed $2.11.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 8614 windows; within $25 of the strike: 0.8893 of 1816.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8614, Brier 0.19, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=322, avg mid 0.069, actual yes 0.043
    - mid 10-20c: n=805, avg mid 0.152, actual yes 0.147
    - mid 20-30c: n=998, avg mid 0.251, actual yes 0.244
    - mid 30-40c: n=1111, avg mid 0.35, actual yes 0.322
    - mid 40-50c: n=1091, avg mid 0.452, actual yes 0.43
    - mid 50-60c: n=1119, avg mid 0.55, actual yes 0.547
    - mid 60-70c: n=1098, avg mid 0.651, actual yes 0.642
    - mid 70-80c: n=992, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=742, avg mid 0.848, actual yes 0.825
    - mid 90-100c: n=336, avg mid 0.933, actual yes 0.961
- 5m_left: n=8614, Brier 0.1285, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1784, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=848, avg mid 0.147, actual yes 0.169
    - mid 20-30c: n=692, avg mid 0.249, actual yes 0.225
    - mid 30-40c: n=557, avg mid 0.35, actual yes 0.345
    - mid 40-50c: n=525, avg mid 0.449, actual yes 0.459
    - mid 50-60c: n=517, avg mid 0.551, actual yes 0.545
    - mid 60-70c: n=542, avg mid 0.65, actual yes 0.589
    - mid 70-80c: n=627, avg mid 0.751, actual yes 0.748
    - mid 80-90c: n=805, avg mid 0.853, actual yes 0.835
    - mid 90-100c: n=1717, avg mid 0.96, actual yes 0.964
- 2m_left: n=7931, Brier 0.0754, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2796, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=447, avg mid 0.146, actual yes 0.163
    - mid 20-30c: n=325, avg mid 0.249, actual yes 0.28
    - mid 30-40c: n=259, avg mid 0.347, actual yes 0.313
    - mid 40-50c: n=280, avg mid 0.449, actual yes 0.432
    - mid 50-60c: n=237, avg mid 0.549, actual yes 0.485
    - mid 60-70c: n=272, avg mid 0.651, actual yes 0.665
    - mid 70-80c: n=296, avg mid 0.748, actual yes 0.73
    - mid 80-90c: n=428, avg mid 0.854, actual yes 0.841
    - mid 90-100c: n=2591, avg mid 0.978, actual yes 0.982

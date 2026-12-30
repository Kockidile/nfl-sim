# BTC lab data report

Coverage: 2025-12-04 to 2026-12-30, 392 days, 563,159 Coinbase minutes, 8,928 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $4.97, 95th pct $18.98, mean signed $2.03.
Coinbase proxy gives the same Yes/No as Kalshi in 0.9758 of 8928 windows; within $25 of the strike: 0.8896 of 1902.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=8928, Brier 0.1899, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=332, avg mid 0.068, actual yes 0.042
    - mid 10-20c: n=833, avg mid 0.152, actual yes 0.149
    - mid 20-30c: n=1043, avg mid 0.251, actual yes 0.243
    - mid 30-40c: n=1154, avg mid 0.35, actual yes 0.322
    - mid 40-50c: n=1127, avg mid 0.452, actual yes 0.431
    - mid 50-60c: n=1156, avg mid 0.55, actual yes 0.548
    - mid 60-70c: n=1149, avg mid 0.651, actual yes 0.648
    - mid 70-80c: n=1015, avg mid 0.751, actual yes 0.753
    - mid 80-90c: n=769, avg mid 0.847, actual yes 0.826
    - mid 90-100c: n=350, avg mid 0.932, actual yes 0.957
- 5m_left: n=8928, Brier 0.128, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1840, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=880, avg mid 0.147, actual yes 0.167
    - mid 20-30c: n=721, avg mid 0.249, actual yes 0.219
    - mid 30-40c: n=586, avg mid 0.35, actual yes 0.353
    - mid 40-50c: n=541, avg mid 0.449, actual yes 0.455
    - mid 50-60c: n=535, avg mid 0.551, actual yes 0.551
    - mid 60-70c: n=559, avg mid 0.65, actual yes 0.587
    - mid 70-80c: n=658, avg mid 0.751, actual yes 0.754
    - mid 80-90c: n=831, avg mid 0.853, actual yes 0.836
    - mid 90-100c: n=1777, avg mid 0.96, actual yes 0.965
- 2m_left: n=8229, Brier 0.0759, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2889, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=464, avg mid 0.146, actual yes 0.166
    - mid 20-30c: n=341, avg mid 0.248, actual yes 0.279
    - mid 30-40c: n=269, avg mid 0.347, actual yes 0.312
    - mid 40-50c: n=289, avg mid 0.449, actual yes 0.422
    - mid 50-60c: n=247, avg mid 0.549, actual yes 0.49
    - mid 60-70c: n=276, avg mid 0.651, actual yes 0.667
    - mid 70-80c: n=314, avg mid 0.748, actual yes 0.736
    - mid 80-90c: n=453, avg mid 0.854, actual yes 0.839
    - mid 90-100c: n=2687, avg mid 0.978, actual yes 0.982

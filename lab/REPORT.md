# BTC lab data report

Coverage: 2025-12-04 to 2026-12-30, 392 days, 564,467 Coinbase minutes, 9,016 settled Kalshi markets.
Incomplete full days: 309.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $4.95, 95th pct $18.92, mean signed $2.0.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 9016 windows; within $25 of the strike: 0.8904 of 1916.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=9016, Brier 0.1898, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=337, avg mid 0.068, actual yes 0.045
    - mid 10-20c: n=841, avg mid 0.151, actual yes 0.149
    - mid 20-30c: n=1061, avg mid 0.251, actual yes 0.243
    - mid 30-40c: n=1169, avg mid 0.35, actual yes 0.324
    - mid 40-50c: n=1139, avg mid 0.452, actual yes 0.43
    - mid 50-60c: n=1161, avg mid 0.55, actual yes 0.547
    - mid 60-70c: n=1158, avg mid 0.651, actual yes 0.649
    - mid 70-80c: n=1019, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=775, avg mid 0.847, actual yes 0.827
    - mid 90-100c: n=356, avg mid 0.933, actual yes 0.958
- 5m_left: n=9016, Brier 0.1277, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1859, avg mid 0.041, actual yes 0.04
    - mid 10-20c: n=895, avg mid 0.147, actual yes 0.164
    - mid 20-30c: n=726, avg mid 0.249, actual yes 0.219
    - mid 30-40c: n=597, avg mid 0.35, actual yes 0.357
    - mid 40-50c: n=547, avg mid 0.449, actual yes 0.453
    - mid 50-60c: n=536, avg mid 0.551, actual yes 0.552
    - mid 60-70c: n=560, avg mid 0.65, actual yes 0.588
    - mid 70-80c: n=663, avg mid 0.751, actual yes 0.756
    - mid 80-90c: n=833, avg mid 0.853, actual yes 0.837
    - mid 90-100c: n=1800, avg mid 0.96, actual yes 0.964
- 2m_left: n=8307, Brier 0.0757, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2917, avg mid 0.021, actual yes 0.026
    - mid 10-20c: n=472, avg mid 0.146, actual yes 0.167
    - mid 20-30c: n=346, avg mid 0.248, actual yes 0.275
    - mid 30-40c: n=273, avg mid 0.348, actual yes 0.308
    - mid 40-50c: n=289, avg mid 0.449, actual yes 0.422
    - mid 50-60c: n=249, avg mid 0.549, actual yes 0.49
    - mid 60-70c: n=279, avg mid 0.651, actual yes 0.67
    - mid 70-80c: n=318, avg mid 0.748, actual yes 0.736
    - mid 80-90c: n=456, avg mid 0.854, actual yes 0.84
    - mid 90-100c: n=2708, avg mid 0.978, actual yes 0.982

# BTC lab data report

Coverage: 2025-12-04 to 2026-12-18, 380 days, 546,096 Coinbase minutes, 7,799 settled Kalshi markets.
Incomplete full days: 308.

Settlement (BRTI 60s average) vs Coinbase 1m proxy: median gap $5.19, 95th pct $19.41, mean signed $2.52.
Coinbase proxy gives the same Yes/No as Kalshi in 0.976 of 7799 windows; within $25 of the strike: 0.8875 of 1635.
Strike chain breaks (strike != previous settlement): 0.

Kalshi mid-price calibration:
- 10m_left: n=7799, Brier 0.1901, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=297, avg mid 0.069, actual yes 0.047
    - mid 10-20c: n=733, avg mid 0.152, actual yes 0.141
    - mid 20-30c: n=930, avg mid 0.25, actual yes 0.244
    - mid 30-40c: n=990, avg mid 0.349, actual yes 0.328
    - mid 40-50c: n=978, avg mid 0.452, actual yes 0.433
    - mid 50-60c: n=1010, avg mid 0.549, actual yes 0.541
    - mid 60-70c: n=985, avg mid 0.651, actual yes 0.634
    - mid 70-80c: n=898, avg mid 0.751, actual yes 0.751
    - mid 80-90c: n=675, avg mid 0.848, actual yes 0.825
    - mid 90-100c: n=303, avg mid 0.933, actual yes 0.964
- 5m_left: n=7799, Brier 0.1284, spread median 1.0c (p90 1.0c)
    - mid 0-10c: n=1625, avg mid 0.041, actual yes 0.041
    - mid 10-20c: n=775, avg mid 0.147, actual yes 0.168
    - mid 20-30c: n=626, avg mid 0.248, actual yes 0.22
    - mid 30-40c: n=503, avg mid 0.35, actual yes 0.34
    - mid 40-50c: n=473, avg mid 0.45, actual yes 0.469
    - mid 50-60c: n=469, avg mid 0.551, actual yes 0.529
    - mid 60-70c: n=488, avg mid 0.65, actual yes 0.598
    - mid 70-80c: n=568, avg mid 0.751, actual yes 0.752
    - mid 80-90c: n=718, avg mid 0.854, actual yes 0.831
    - mid 90-100c: n=1554, avg mid 0.96, actual yes 0.961
- 2m_left: n=7166, Brier 0.0752, spread median 0.1c (p90 1.0c)
    - mid 0-10c: n=2555, avg mid 0.021, actual yes 0.025
    - mid 10-20c: n=402, avg mid 0.146, actual yes 0.154
    - mid 20-30c: n=292, avg mid 0.248, actual yes 0.284
    - mid 30-40c: n=226, avg mid 0.347, actual yes 0.336
    - mid 40-50c: n=250, avg mid 0.45, actual yes 0.428
    - mid 50-60c: n=222, avg mid 0.549, actual yes 0.473
    - mid 60-70c: n=249, avg mid 0.651, actual yes 0.679
    - mid 70-80c: n=262, avg mid 0.749, actual yes 0.729
    - mid 80-90c: n=371, avg mid 0.854, actual yes 0.838
    - mid 90-100c: n=2337, avg mid 0.978, actual yes 0.982
